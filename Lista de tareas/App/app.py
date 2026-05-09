from flask import Flask, jsonify, request, render_template_string
from datetime import datetime

app = Flask(__name__)

tareas = []
contador_id = 1

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lista de Tareas — Dashboard</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet">
<style>
:root {
  --bg:       #0e0f14;
  --bg2:      #16171f;
  --bg3:      #1e1f2b;
  --border:   rgba(255,255,255,0.07);
  --accent:   #7c6aff;
  --accent2:  #4ecdc4;
  --accent3:  #ff6b6b;
  --accent4:  #ffd93d;
  --text:     #e8e9f0;
  --muted:    #6b6d82;
  --radius:   14px;
  --card:     #1a1b26;
}
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }
body {
  font-family: 'DM Sans', sans-serif;
  background: var(--bg);
  color: var(--text);
  min-height: 100vh;
  overflow-x: hidden;
}

/* ── Background mesh ── */
body::before {
  content: '';
  position: fixed; inset: 0; z-index: 0;
  background:
    radial-gradient(ellipse 60% 40% at 80% 10%, rgba(124,106,255,.12) 0%, transparent 70%),
    radial-gradient(ellipse 50% 35% at 10% 80%, rgba(78,205,196,.08) 0%, transparent 70%);
  pointer-events: none;
}

/* ── Layout ── */
.app { position: relative; z-index: 1; display: grid; grid-template-columns: 240px 1fr; min-height: 100vh; }

/* ── Sidebar ── */
.sidebar {
  background: var(--bg2);
  border-right: 1px solid var(--border);
  padding: 28px 20px;
  display: flex; flex-direction: column; gap: 8px;
  position: sticky; top: 0; height: 100vh;
}
.sidebar-logo {
  font-family: 'Syne', sans-serif;
  font-size: 18px; font-weight: 800;
  color: var(--text);
  letter-spacing: -.5px;
  padding: 0 8px 20px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 8px;
}
.sidebar-logo span { color: var(--accent); }
.nav-item {
  display: flex; align-items: center; gap: 10px;
  padding: 10px 12px; border-radius: 10px;
  font-size: 14px; font-weight: 500; color: var(--muted);
  cursor: pointer; transition: all .2s; border: none; background: none; width: 100%; text-align: left;
}
.nav-item:hover { background: rgba(255,255,255,.05); color: var(--text); }
.nav-item.active { background: rgba(124,106,255,.15); color: var(--accent); }
.nav-item .icon { font-size: 16px; width: 20px; text-align: center; }
.nav-badge {
  margin-left: auto; background: var(--accent);
  color: white; font-size: 11px; font-weight: 700;
  padding: 2px 7px; border-radius: 20px; min-width: 20px; text-align: center;
}
.sidebar-section {
  font-size: 10px; font-weight: 700; letter-spacing: 1.5px;
  color: var(--muted); padding: 16px 12px 6px; text-transform: uppercase;
}

/* ── Main ── */
.main { padding: 32px 36px; display: flex; flex-direction: column; gap: 28px; }

/* ── Header ── */
.header { display: flex; align-items: center; justify-content: space-between; }
.header-title { font-family: 'Syne', sans-serif; font-size: 26px; font-weight: 800; letter-spacing: -.5px; }
.header-title span { color: var(--accent); }
.header-sub { font-size: 13px; color: var(--muted); margin-top: 2px; }
.header-right { display: flex; align-items: center; gap: 12px; }
.btn-primary {
  display: flex; align-items: center; gap: 8px;
  background: var(--accent); color: white;
  border: none; border-radius: 10px; padding: 10px 18px;
  font-family: 'DM Sans', sans-serif; font-size: 14px; font-weight: 500;
  cursor: pointer; transition: all .2s;
}
.btn-primary:hover { background: #6a58ee; transform: translateY(-1px); box-shadow: 0 8px 24px rgba(124,106,255,.35); }

/* ── Stats ── */
.stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
.stat-card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 20px 22px;
  position: relative; overflow: hidden;
  transition: transform .2s, box-shadow .2s;
}
.stat-card:hover { transform: translateY(-2px); box-shadow: 0 12px 32px rgba(0,0,0,.3); }
.stat-card::before {
  content: ''; position: absolute;
  top: 0; left: 0; right: 0; height: 2px;
}
.stat-card.c1::before { background: linear-gradient(90deg, var(--accent), #a78bfa); }
.stat-card.c2::before { background: linear-gradient(90deg, var(--accent2), #06b6d4); }
.stat-card.c3::before { background: linear-gradient(90deg, #22c55e, var(--accent2)); }
.stat-card.c4::before { background: linear-gradient(90deg, var(--accent3), var(--accent4)); }
.stat-icon { font-size: 22px; margin-bottom: 12px; }
.stat-value { font-family: 'Syne', sans-serif; font-size: 32px; font-weight: 800; line-height: 1; }
.stat-label { font-size: 12px; color: var(--muted); margin-top: 6px; font-weight: 500; }
.stat-progress { margin-top: 14px; height: 4px; background: rgba(255,255,255,.07); border-radius: 4px; overflow: hidden; }
.stat-bar { height: 100%; border-radius: 4px; transition: width .8s cubic-bezier(.4,0,.2,1); }
.c1 .stat-bar { background: linear-gradient(90deg, var(--accent), #a78bfa); }
.c2 .stat-bar { background: linear-gradient(90deg, var(--accent2), #06b6d4); }
.c3 .stat-bar { background: linear-gradient(90deg, #22c55e, var(--accent2)); }
.c4 .stat-bar { background: linear-gradient(90deg, var(--accent3), var(--accent4)); }

/* ── Content area ── */
.content-grid { display: grid; grid-template-columns: 1fr 320px; gap: 20px; }

/* ── Task panel ── */
.panel {
  background: var(--card); border: 1px solid var(--border);
  border-radius: var(--radius); overflow: hidden;
}
.panel-header {
  display: flex; align-items: center; justify-content: space-between;
  padding: 18px 22px; border-bottom: 1px solid var(--border);
}
.panel-title { font-family: 'Syne', sans-serif; font-size: 15px; font-weight: 700; }
.panel-actions { display: flex; gap: 8px; }

/* ── Add task form ── */
.add-form { padding: 18px 22px; border-bottom: 1px solid var(--border); display: flex; flex-direction: column; gap: 12px; }
.form-row { display: flex; gap: 10px; }
.input-wrap { flex: 1; position: relative; }
.task-input {
  width: 100%; background: var(--bg3); border: 1px solid var(--border);
  color: var(--text); border-radius: 10px; padding: 11px 16px;
  font-family: 'DM Sans', sans-serif; font-size: 14px; outline: none;
  transition: border-color .2s;
}
.task-input:focus { border-color: var(--accent); }
.task-input::placeholder { color: var(--muted); }
select.task-input { cursor: pointer; }
.btn-add {
  background: var(--accent); color: white; border: none;
  border-radius: 10px; padding: 11px 20px; font-size: 14px; font-weight: 600;
  cursor: pointer; transition: all .2s; white-space: nowrap;
  font-family: 'DM Sans', sans-serif;
}
.btn-add:hover { background: #6a58ee; }

/* ── Filters ── */
.filters { padding: 14px 22px; border-bottom: 1px solid var(--border); display: flex; gap: 8px; align-items: center; }
.filter-btn {
  padding: 6px 14px; border-radius: 20px; font-size: 12px; font-weight: 600;
  border: 1px solid var(--border); background: none; color: var(--muted);
  cursor: pointer; transition: all .2s; font-family: 'DM Sans', sans-serif;
}
.filter-btn.active { background: rgba(124,106,255,.15); border-color: var(--accent); color: var(--accent); }
.filter-btn:hover:not(.active) { border-color: rgba(255,255,255,.2); color: var(--text); }
.search-wrap { margin-left: auto; position: relative; }
.search-input {
  background: var(--bg3); border: 1px solid var(--border);
  color: var(--text); border-radius: 8px; padding: 6px 12px 6px 32px;
  font-size: 13px; outline: none; width: 180px; transition: border-color .2s;
  font-family: 'DM Sans', sans-serif;
}
.search-input:focus { border-color: var(--accent); }
.search-icon { position: absolute; left: 10px; top: 50%; transform: translateY(-50%); color: var(--muted); font-size: 14px; }

/* ── Task list ── */
.task-list { padding: 12px; min-height: 200px; }
.task-item {
  display: flex; align-items: center; gap: 12px;
  padding: 13px 14px; border-radius: 10px;
  border: 1px solid transparent;
  transition: all .2s; cursor: default;
  animation: slideIn .25s ease;
  margin-bottom: 6px;
}
@keyframes slideIn {
  from { opacity: 0; transform: translateY(-8px); }
  to   { opacity: 1; transform: translateY(0); }
}
.task-item:hover { background: rgba(255,255,255,.04); border-color: var(--border); }
.task-item.done { opacity: .55; }

.check-btn {
  width: 20px; height: 20px; border-radius: 6px; border: 2px solid var(--muted);
  background: none; cursor: pointer; flex-shrink: 0; transition: all .2s;
  display: flex; align-items: center; justify-content: center; font-size: 11px; color: white;
}
.check-btn:hover { border-color: var(--accent2); }
.check-btn.checked { background: var(--accent2); border-color: var(--accent2); }

.task-body { flex: 1; min-width: 0; }
.task-title { font-size: 14px; font-weight: 500; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.task-item.done .task-title { text-decoration: line-through; color: var(--muted); }
.task-meta { display: flex; align-items: center; gap: 8px; margin-top: 3px; }
.task-date { font-size: 11px; color: var(--muted); }
.task-cat {
  font-size: 10px; font-weight: 700; padding: 2px 7px; border-radius: 20px;
  text-transform: uppercase; letter-spacing: .5px;
}
.cat-trabajo  { background: rgba(124,106,255,.2); color: #a78bfa; }
.cat-personal { background: rgba(78,205,196,.2);  color: var(--accent2); }
.cat-estudio  { background: rgba(253,217,61,.2);  color: var(--accent4); }
.cat-otro     { background: rgba(255,107,107,.2); color: var(--accent3); }

.prio-dot { width: 7px; height: 7px; border-radius: 50%; flex-shrink: 0; }
.prio-alta   { background: var(--accent3); }
.prio-media  { background: var(--accent4); }
.prio-baja   { background: #6b7280; }

.task-actions { display: flex; gap: 6px; opacity: 0; transition: opacity .15s; }
.task-item:hover .task-actions { opacity: 1; }
.action-btn {
  width: 28px; height: 28px; border-radius: 7px; border: 1px solid var(--border);
  background: var(--bg3); color: var(--muted); cursor: pointer;
  display: flex; align-items: center; justify-content: center;
  font-size: 13px; transition: all .15s;
}
.action-btn:hover { color: var(--text); border-color: rgba(255,255,255,.2); }
.action-btn.del:hover { color: var(--accent3); border-color: var(--accent3); background: rgba(255,107,107,.1); }

.empty-state {
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  padding: 48px 24px; color: var(--muted); text-align: center;
}
.empty-icon { font-size: 36px; margin-bottom: 12px; opacity: .4; }
.empty-text { font-size: 14px; }

/* ── Right sidebar ── */
.right-col { display: flex; flex-direction: column; gap: 16px; }

/* ── Progress ring ── */
.progress-panel { padding: 22px; text-align: center; }
.ring-wrap { position: relative; display: inline-block; margin: 16px 0; }
.ring-wrap svg { transform: rotate(-90deg); }
.ring-bg { fill: none; stroke: rgba(255,255,255,.07); }
.ring-fill { fill: none; stroke: url(#ringGrad); stroke-linecap: round; transition: stroke-dashoffset .8s cubic-bezier(.4,0,.2,1); }
.ring-label {
  position: absolute; inset: 0; display: flex; flex-direction: column;
  align-items: center; justify-content: center;
}
.ring-pct { font-family: 'Syne', sans-serif; font-size: 28px; font-weight: 800; }
.ring-sub  { font-size: 11px; color: var(--muted); margin-top: 2px; }

/* ── Category breakdown ── */
.cat-list { padding: 0 22px 18px; display: flex; flex-direction: column; gap: 12px; }
.cat-row { display: flex; align-items: center; gap: 10px; }
.cat-name { font-size: 13px; flex: 1; }
.cat-bar-wrap { width: 80px; height: 4px; background: rgba(255,255,255,.07); border-radius: 4px; overflow: hidden; }
.cat-bar-fill { height: 100%; border-radius: 4px; transition: width .6s; }
.cat-count { font-size: 12px; color: var(--muted); width: 20px; text-align: right; }

/* ── Activity feed ── */
.activity-list { padding: 0 22px 18px; display: flex; flex-direction: column; gap: 10px; max-height: 220px; overflow-y: auto; }
.activity-item { display: flex; align-items: flex-start; gap: 10px; }
.act-dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; margin-top: 5px; }
.act-text { font-size: 12px; color: var(--muted); line-height: 1.5; }
.act-text strong { color: var(--text); font-weight: 500; }
.act-time { font-size: 11px; color: var(--muted); opacity: .6; margin-top: 2px; }

/* ── Toast ── */
.toast-wrap { position: fixed; bottom: 24px; right: 24px; display: flex; flex-direction: column; gap: 8px; z-index: 1000; }
.toast {
  background: var(--bg3); border: 1px solid var(--border);
  border-left: 3px solid var(--accent2);
  border-radius: 10px; padding: 12px 16px;
  font-size: 13px; min-width: 220px;
  animation: toastIn .3s ease;
  box-shadow: 0 8px 32px rgba(0,0,0,.4);
}
.toast.error { border-left-color: var(--accent3); }
@keyframes toastIn {
  from { opacity: 0; transform: translateX(20px); }
  to   { opacity: 1; transform: translateX(0); }
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(255,255,255,.1); border-radius: 10px; }

/* ── Responsive ── */
@media (max-width: 900px) {
  .app { grid-template-columns: 1fr; }
  .sidebar { display: none; }
  .content-grid { grid-template-columns: 1fr; }
  .stats { grid-template-columns: repeat(2, 1fr); }
  .main { padding: 20px; }
}
</style>
</head>
<body>
<div class="app">

<!-- SIDEBAR -->
<aside class="sidebar">
  <div class="sidebar-logo">Task<span>Flow</span></div>
  <button class="nav-item active" onclick="setView('todas')">
    <span class="icon">📋</span> Todas las tareas
    <span class="nav-badge" id="badge-total">0</span>
  </button>
  <button class="nav-item" onclick="setView('pendientes')">
    <span class="icon">⏳</span> Pendientes
    <span class="nav-badge" id="badge-pend" style="background:var(--accent3)">0</span>
  </button>
  <button class="nav-item" onclick="setView('completadas')">
    <span class="icon">✅</span> Completadas
    <span class="nav-badge" id="badge-comp" style="background:var(--accent2)">0</span>
  </button>

  <div class="sidebar-section">Categorías</div>
  <button class="nav-item" onclick="setView('trabajo')">  <span class="icon">💼</span> Trabajo   </button>
  <button class="nav-item" onclick="setView('personal')"> <span class="icon">🏠</span> Personal  </button>
  <button class="nav-item" onclick="setView('estudio')">  <span class="icon">📚</span> Estudio   </button>
  <button class="nav-item" onclick="setView('otro')">     <span class="icon">🔖</span> Otro      </button>
</aside>

<!-- MAIN -->
<main class="main">

  <!-- Header -->
  <div class="header">
    <div>
      <div class="header-title">Mi <span>Dashboard</span></div>
      <div class="header-sub" id="fecha-hoy"></div>
    </div>
    <div class="header-right">
      <button class="btn-primary" onclick="focusInput()">＋ Nueva tarea</button>
    </div>
  </div>

  <!-- Stats -->
  <div class="stats">
    <div class="stat-card c1">
      <div class="stat-icon">📋</div>
      <div class="stat-value" id="s-total">0</div>
      <div class="stat-label">Total de tareas</div>
      <div class="stat-progress"><div class="stat-bar" id="sb-total" style="width:100%"></div></div>
    </div>
    <div class="stat-card c2">
      <div class="stat-icon">⏳</div>
      <div class="stat-value" id="s-pend">0</div>
      <div class="stat-label">Pendientes</div>
      <div class="stat-progress"><div class="stat-bar" id="sb-pend" style="width:0%"></div></div>
    </div>
    <div class="stat-card c3">
      <div class="stat-icon">✅</div>
      <div class="stat-value" id="s-comp">0</div>
      <div class="stat-label">Completadas</div>
      <div class="stat-progress"><div class="stat-bar" id="sb-comp" style="width:0%"></div></div>
    </div>
    <div class="stat-card c4">
      <div class="stat-icon">🔥</div>
      <div class="stat-value" id="s-alta">0</div>
      <div class="stat-label">Prioridad alta</div>
      <div class="stat-progress"><div class="stat-bar" id="sb-alta" style="width:0%"></div></div>
    </div>
  </div>

  <!-- Content -->
  <div class="content-grid">

    <!-- Task Panel -->
    <div class="panel">
      <div class="panel-header">
        <span class="panel-title" id="panel-view-title">Todas las tareas</span>
      </div>

      <!-- Add form -->
      <div class="add-form">
        <div class="form-row">
          <div class="input-wrap">
            <input class="task-input" id="inp-titulo" placeholder="¿Qué necesitas hacer?" autocomplete="off">
          </div>
          <button class="btn-add" onclick="agregarTarea()">Agregar</button>
        </div>
        <div class="form-row">
          <select class="task-input" id="inp-cat">
            <option value="trabajo">💼 Trabajo</option>
            <option value="personal">🏠 Personal</option>
            <option value="estudio">📚 Estudio</option>
            <option value="otro">🔖 Otro</option>
          </select>
          <select class="task-input" id="inp-prio">
            <option value="alta">🔥 Prioridad Alta</option>
            <option value="media">⚡ Prioridad Media</option>
            <option value="baja">🌿 Prioridad Baja</option>
          </select>
        </div>
      </div>

      <!-- Filters -->
      <div class="filters">
        <button class="filter-btn active" onclick="setFilter('todas',this)">Todas</button>
        <button class="filter-btn" onclick="setFilter('pendientes',this)">Pendientes</button>
        <button class="filter-btn" onclick="setFilter('completadas',this)">Completadas</button>
        <div class="search-wrap">
          <span class="search-icon">🔍</span>
          <input class="search-input" id="search" placeholder="Buscar..." oninput="renderTareas()">
        </div>
      </div>

      <!-- List -->
      <div class="task-list" id="lista"></div>
    </div>

    <!-- Right col -->
    <div class="right-col">

      <!-- Progress -->
      <div class="panel">
        <div class="panel-header"><span class="panel-title">Progreso general</span></div>
        <div class="progress-panel">
          <svg style="display:none">
            <defs>
              <linearGradient id="ringGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" stop-color="#7c6aff"/>
                <stop offset="100%" stop-color="#4ecdc4"/>
              </linearGradient>
            </defs>
          </svg>
          <div class="ring-wrap">
            <svg width="120" height="120" viewBox="0 0 120 120">
              <defs>
                <linearGradient id="ringGrad2" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" stop-color="#7c6aff"/>
                  <stop offset="100%" stop-color="#4ecdc4"/>
                </linearGradient>
              </defs>
              <circle class="ring-bg"   cx="60" cy="60" r="50" stroke-width="8"/>
              <circle class="ring-fill" cx="60" cy="60" r="50" stroke-width="8"
                stroke-dasharray="314" stroke-dashoffset="314" id="ring-circle"
                stroke="url(#ringGrad2)"/>
            </svg>
            <div class="ring-label">
              <div class="ring-pct" id="ring-pct">0%</div>
              <div class="ring-sub">completado</div>
            </div>
          </div>
        </div>

        <div class="panel-header" style="border-top:1px solid var(--border)"><span class="panel-title">Por categoría</span></div>
        <div class="cat-list" id="cat-list"></div>
      </div>

      <!-- Activity -->
      <div class="panel">
        <div class="panel-header"><span class="panel-title">Actividad reciente</span></div>
        <div class="activity-list" id="activity-list">
          <div style="padding:20px;text-align:center;color:var(--muted);font-size:13px">Sin actividad aún</div>
        </div>
      </div>

    </div>
  </div>
</main>
</div>

<!-- Toasts -->
<div class="toast-wrap" id="toasts"></div>

<script>
let todasTareas = [];
let filtroActual = 'todas';
let vistaActual  = 'todas';
let activityLog  = [];

const CATS = {
  trabajo:  { label: '💼 Trabajo',  color: '#a78bfa', bar: '#7c6aff' },
  personal: { label: '🏠 Personal', color: '#4ecdc4', bar: '#4ecdc4' },
  estudio:  { label: '📚 Estudio',  color: '#ffd93d', bar: '#f59e0b' },
  otro:     { label: '🔖 Otro',     color: '#ff6b6b', bar: '#ef4444' },
};

// ── Fecha ──
const dias   = ['Domingo','Lunes','Martes','Miércoles','Jueves','Viernes','Sábado'];
const meses  = ['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
const hoy    = new Date();
document.getElementById('fecha-hoy').textContent =
  dias[hoy.getDay()] + ', ' + hoy.getDate() + ' de ' + meses[hoy.getMonth()] + ' ' + hoy.getFullYear();

// ── API ──
async function api(url, method='GET', body=null) {
  const opts = { method, headers: {'Content-Type':'application/json'} };
  if (body) opts.body = JSON.stringify(body);
  const r = await fetch(url, opts);
  return r.json();
}

async function cargar() {
  todasTareas = await api('/api/tareas');
  renderTodo();
}

async function agregarTarea() {
  const titulo = document.getElementById('inp-titulo').value.trim();
  if (!titulo) { toast('Escribe el nombre de la tarea', true); return; }
  const cat  = document.getElementById('inp-cat').value;
  const prio = document.getElementById('inp-prio').value;
  const nueva = await api('/api/tareas', 'POST', { titulo, categoria: cat, prioridad: prio });
  if (nueva.error) { toast(nueva.error, true); return; }
  todasTareas.push(nueva);
  document.getElementById('inp-titulo').value = '';
  addActivity('nueva', nueva.titulo);
  renderTodo();
  toast('Tarea agregada ✓');
}

async function completarTarea(id) {
  const t = await api('/api/tareas/' + id, 'PUT');
  const idx = todasTareas.findIndex(x => x.id === id);
  if (idx !== -1) { todasTareas[idx] = t; addActivity('completada', t.titulo); }
  renderTodo();
  toast('¡Tarea completada! 🎉');
}

async function eliminarTarea(id) {
  const t = todasTareas.find(x => x.id === id);
  await api('/api/tareas/' + id, 'DELETE');
  todasTareas = todasTareas.filter(x => x.id !== id);
  if (t) addActivity('eliminada', t.titulo);
  renderTodo();
  toast('Tarea eliminada');
}

// ── Vista / filtro ──
function setView(v) {
  vistaActual = v;
  document.querySelectorAll('.nav-item').forEach(b => b.classList.remove('active'));
  event.currentTarget.classList.add('active');
  const titles = {
    todas:'Todas las tareas', pendientes:'Pendientes', completadas:'Completadas',
    trabajo:'Trabajo', personal:'Personal', estudio:'Estudio', otro:'Otro'
  };
  document.getElementById('panel-view-title').textContent = titles[v] || v;
  renderTareas();
}

let filtroBtn = null;
function setFilter(f, btn) {
  filtroActual = f;
  document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  filtroBtn = btn;
  renderTareas();
}

// ── Render ──
function renderTodo() { renderStats(); renderTareas(); renderProgress(); renderCats(); }

function getFiltradas() {
  let lista = [...todasTareas];
  // Vista lateral
  if (['trabajo','personal','estudio','otro'].includes(vistaActual))
    lista = lista.filter(t => t.categoria === vistaActual);
  else if (vistaActual === 'pendientes')  lista = lista.filter(t => !t.completada);
  else if (vistaActual === 'completadas') lista = lista.filter(t =>  t.completada);
  // Filtro tab
  if (filtroActual === 'pendientes')  lista = lista.filter(t => !t.completada);
  if (filtroActual === 'completadas') lista = lista.filter(t =>  t.completada);
  // Búsqueda
  const q = document.getElementById('search').value.trim().toLowerCase();
  if (q) lista = lista.filter(t => t.titulo.toLowerCase().includes(q));
  return lista;
}

function renderTareas() {
  const lista    = getFiltradas();
  const el       = document.getElementById('lista');
  if (lista.length === 0) {
    el.innerHTML = '<div class="empty-state"><div class="empty-icon">📭</div><div class="empty-text">No hay tareas aquí todavía</div></div>';
    return;
  }
  // Ordenar: alta → media → baja, luego pendientes primero
  const pOrder = {alta:0, media:1, baja:2};
  lista.sort((a,b) => {
    if (a.completada !== b.completada) return a.completada ? 1 : -1;
    return (pOrder[a.prioridad]||1) - (pOrder[b.prioridad]||1);
  });
  el.innerHTML = lista.map(t => {
    const catCls  = 'cat-' + (t.categoria || 'otro');
    const catObj  = CATS[t.categoria] || CATS.otro;
    const prioCls = 'prio-' + (t.prioridad || 'media');
    return `
    <div class="task-item ${t.completada?'done':''}" id="task-${t.id}">
      <button class="check-btn ${t.completada?'checked':''}"
        onclick="completarTarea(${t.id})" ${t.completada?'disabled':''}>
        ${t.completada?'✓':''}
      </button>
      <div class="task-body">
        <div class="task-title">${escHtml(t.titulo)}</div>
        <div class="task-meta">
          <span class="task-date">${t.fecha_creacion}</span>
          <span class="task-cat ${catCls}">${catObj.label}</span>
          <span class="prio-dot ${prioCls}" title="Prioridad ${t.prioridad||'media'}"></span>
        </div>
      </div>
      <div class="task-actions">
        ${!t.completada?`<button class="action-btn" onclick="completarTarea(${t.id})" title="Completar">✓</button>`:''}
        <button class="action-btn del" onclick="eliminarTarea(${t.id})" title="Eliminar">✕</button>
      </div>
    </div>`;
  }).join('');
}

function renderStats() {
  const tot  = todasTareas.length;
  const comp = todasTareas.filter(t =>  t.completada).length;
  const pend = todasTareas.filter(t => !t.completada).length;
  const alta = todasTareas.filter(t => !t.completada && t.prioridad === 'alta').length;
  document.getElementById('s-total').textContent = tot;
  document.getElementById('s-pend').textContent  = pend;
  document.getElementById('s-comp').textContent  = comp;
  document.getElementById('s-alta').textContent  = alta;
  document.getElementById('badge-total').textContent = tot;
  document.getElementById('badge-pend').textContent  = pend;
  document.getElementById('badge-comp').textContent  = comp;
  document.getElementById('sb-pend').style.width = tot ? (pend/tot*100)+'%' : '0%';
  document.getElementById('sb-comp').style.width = tot ? (comp/tot*100)+'%' : '0%';
  document.getElementById('sb-alta').style.width = pend ? (alta/pend*100)+'%' : '0%';
}

function renderProgress() {
  const tot  = todasTareas.length;
  const comp = todasTareas.filter(t => t.completada).length;
  const pct  = tot ? Math.round(comp/tot*100) : 0;
  document.getElementById('ring-pct').textContent = pct + '%';
  const circ  = 2 * Math.PI * 50;
  const off   = circ - (pct/100)*circ;
  document.getElementById('ring-circle').style.strokeDashoffset = off;
}

function renderCats() {
  const el = document.getElementById('cat-list');
  const tot = todasTareas.length || 1;
  el.innerHTML = Object.entries(CATS).map(([key, cfg]) => {
    const cnt = todasTareas.filter(t => t.categoria === key).length;
    const pct = Math.round(cnt/tot*100);
    return `<div class="cat-row">
      <span class="cat-name" style="font-size:13px">${cfg.label}</span>
      <div class="cat-bar-wrap">
        <div class="cat-bar-fill" style="width:${pct}%;background:${cfg.bar}"></div>
      </div>
      <span class="cat-count">${cnt}</span>
    </div>`;
  }).join('');
}

// ── Activity log ──
function addActivity(tipo, titulo) {
  const icons = { nueva:'🟣', completada:'🟢', eliminada:'🔴' };
  const msgs  = { nueva:'Tarea creada', completada:'Tarea completada', eliminada:'Tarea eliminada' };
  const now   = new Date().toLocaleTimeString('es-PE', {hour:'2-digit',minute:'2-digit'});
  activityLog.unshift({ tipo, titulo, time: now });
  if (activityLog.length > 15) activityLog.pop();
  const el = document.getElementById('activity-list');
  el.innerHTML = activityLog.map(a => `
    <div class="activity-item">
      <div class="act-dot" style="background:${a.tipo==='nueva'?'#7c6aff':a.tipo==='completada'?'#4ecdc4':'#ff6b6b'}"></div>
      <div>
        <div class="act-text">${icons[a.tipo]} ${msgs[a.tipo]}: <strong>${escHtml(a.titulo)}</strong></div>
        <div class="act-time">${a.time}</div>
      </div>
    </div>`).join('');
}

// ── Helpers ──
function escHtml(s) {
  return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}

function toast(msg, err=false) {
  const w = document.getElementById('toasts');
  const d = document.createElement('div');
  d.className = 'toast' + (err ? ' error' : '');
  d.textContent = msg;
  w.appendChild(d);
  setTimeout(() => { d.style.opacity='0'; d.style.transform='translateX(20px)'; d.style.transition='all .3s'; setTimeout(()=>d.remove(),300); }, 2800);
}

function focusInput() { document.getElementById('inp-titulo').focus(); }

// ── Enter key ──
document.getElementById('inp-titulo').addEventListener('keydown', e => {
  if (e.key === 'Enter') agregarTarea();
});

// ── Boot ──
cargar();
</script>
</body>
</html>
"""

# ─── Lógica de negocio (funciones puras, testeables) ───────────────────────

def crear_tarea(titulo, lista_tareas, contador, categoria='otro', prioridad='media'):
    if not titulo or not titulo.strip():
        raise ValueError("El título no puede estar vacío")
    nueva = {
        "id":            contador,
        "titulo":        titulo.strip(),
        "completada":    False,
        "categoria":     categoria,
        "prioridad":     prioridad,
        "fecha_creacion": datetime.now().strftime("%d/%m/%Y %H:%M")
    }
    lista_tareas.append(nueva)
    return nueva, contador + 1

def completar_tarea(tarea_id, lista_tareas):
    for t in lista_tareas:
        if t["id"] == tarea_id:
            t["completada"] = True
            return t
    return None

def eliminar_tarea(tarea_id, lista_tareas):
    original = len(lista_tareas)
    lista_tareas[:] = [t for t in lista_tareas if t["id"] != tarea_id]
    return len(lista_tareas) < original

def obtener_tareas_pendientes(lista_tareas):
    return [t for t in lista_tareas if not t["completada"]]

def obtener_tareas_completadas(lista_tareas):
    return [t for t in lista_tareas if t["completada"]]

# ─── Rutas API ──────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/tareas', methods=['GET'])
def get_tareas():
    return jsonify(tareas)

@app.route('/api/tareas', methods=['POST'])
def post_tarea():
    global contador_id
    data = request.get_json()
    if not data or not data.get('titulo'):
        return jsonify({"error": "Título requerido"}), 400
    try:
        nueva, contador_id = crear_tarea(
            data['titulo'], tareas, contador_id,
            data.get('categoria', 'otro'),
            data.get('prioridad', 'media')
        )
        return jsonify(nueva), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.route('/api/tareas/<int:tarea_id>', methods=['PUT'])
def put_tarea(tarea_id):
    tarea = completar_tarea(tarea_id, tareas)
    if tarea is None:
        return jsonify({"error": "Tarea no encontrada"}), 404
    return jsonify(tarea)

@app.route('/api/tareas/<int:tarea_id>', methods=['DELETE'])
def delete_tarea(tarea_id):
    eliminada = eliminar_tarea(tarea_id, tareas)
    if not eliminada:
        return jsonify({"error": "Tarea no encontrada"}), 404
    return jsonify({"mensaje": "Tarea eliminada"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
