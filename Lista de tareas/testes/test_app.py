"""
Pruebas Unitarias — Lista de Tareas
Asignatura: Construcción de Software (ASUC00947)
Universidad Continental
"""

import sys, os, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'app'))
from app import crear_tarea, completar_tarea, eliminar_tarea, obtener_tareas_pendientes, obtener_tareas_completadas

class TestCrearTarea(unittest.TestCase):
    def setUp(self): self.lista = []

    def test_crear_tarea_valida(self):
        tarea, nuevo_contador = crear_tarea("Estudiar para el examen", self.lista, 1)
        self.assertEqual(tarea["id"], 1)
        self.assertEqual(tarea["titulo"], "Estudiar para el examen")
        self.assertFalse(tarea["completada"])
        self.assertIn("fecha_creacion", tarea)
        self.assertEqual(len(self.lista), 1)
        self.assertEqual(nuevo_contador, 2)

    def test_crear_tarea_titulo_vacio(self):
        with self.assertRaises(ValueError):
            crear_tarea("", self.lista, 1)

    def test_crear_tarea_titulo_solo_espacios(self):
        with self.assertRaises(ValueError):
            crear_tarea("   ", self.lista, 1)

    def test_ids_incrementales(self):
        contador = 1
        t1, contador = crear_tarea("Primera", self.lista, contador)
        t2, contador = crear_tarea("Segunda", self.lista, contador)
        t3, contador = crear_tarea("Tercera", self.lista, contador)
        self.assertEqual(t1["id"], 1); self.assertEqual(t2["id"], 2)
        self.assertEqual(t3["id"], 3); self.assertEqual(contador, 4)

class TestCompletarTarea(unittest.TestCase):
    def setUp(self):
        self.lista = []
        crear_tarea("Subir código a Git", self.lista, 1)

    def test_completar_tarea_existente(self):
        resultado = completar_tarea(1, self.lista)
        self.assertIsNotNone(resultado)
        self.assertTrue(resultado["completada"])

    def test_completar_tarea_inexistente(self):
        resultado = completar_tarea(999, self.lista)
        self.assertIsNone(resultado)

class TestEliminarTarea(unittest.TestCase):
    def setUp(self):
        self.lista = []
        crear_tarea("Crear Dockerfile", self.lista, 1)

    def test_eliminar_tarea_existente(self):
        eliminada = eliminar_tarea(1, self.lista)
        self.assertTrue(eliminada)
        self.assertEqual(len(self.lista), 0)

    def test_eliminar_tarea_inexistente(self):
        eliminada = eliminar_tarea(99, self.lista)
        self.assertFalse(eliminada)
        self.assertEqual(len(self.lista), 1)

class TestFiltrarTareas(unittest.TestCase):
    def setUp(self):
        self.lista = []
        contador = 1
        for titulo in ["Tarea A", "Tarea B", "Tarea C"]:
            _, contador = crear_tarea(titulo, self.lista, contador)
        completar_tarea(1, self.lista)

    def test_obtener_tareas_pendientes(self):
        pendientes = obtener_tareas_pendientes(self.lista)
        self.assertEqual(len(pendientes), 2)
        self.assertTrue(all(not t["completada"] for t in pendientes))

    def test_obtener_tareas_completadas(self):
        completadas = obtener_tareas_completadas(self.lista)
        self.assertEqual(len(completadas), 1)
        self.assertTrue(all(t["completada"] for t in completadas))

if __name__ == '__main__':
    unittest.main(verbosity=2)
