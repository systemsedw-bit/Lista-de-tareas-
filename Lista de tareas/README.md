# Lista de Tareas — Construcción de Software (ASUC00947)
## Universidad Continental

### Estructura del proyecto

```
proyecto/
├── app/
│   └── app.py          # Aplicación Flask principal
├── tests/
│   └── test_app.py     # Pruebas unitarias (pytest)
├── Dockerfile          # Contenedor Docker
├── requirements.txt    # Dependencias Python
└── README.md           # Este archivo
```

### Instalación y ejecución local

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar la aplicación
python app/app.py
# Abrir: http://localhost:5000
```

### Ejecutar pruebas unitarias

```bash
# Todas las pruebas
pytest tests/ -v

# Con reporte de cobertura
pytest tests/ -v --cov=app --cov-report=term-missing
```

### Docker

```bash
# Construir imagen
docker build -t lista-tareas:1.0 .

# Ejecutar contenedor
docker run -p 5000:5000 lista-tareas:1.0

# Abrir: http://localhost:5000
```

### Flujo de trabajo Git

```bash
# Clonar repositorio
git clone <url-repositorio>
cd proyecto

# Rama develop (trabajo diario)
git checkout develop
git add .
git commit -m "feat: agregar nueva funcionalidad"
git push origin develop

# Merge a main (versión estable)
git checkout main
git merge develop
git tag v1.0.0
git push origin main
```
