"""Pruebas del gestor de tareas. Ejecutar:  python -m unittest discover tests"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import tareas  # noqa: E402


class PruebasTareas(unittest.TestCase):
    def setUp(self):
        # Cada prueba usa un archivo temporal, así no toca tareas.json real
        self.carpeta = tempfile.TemporaryDirectory()
        tareas.ARCHIVO = Path(self.carpeta.name) / "tareas.json"

    def tearDown(self):
        self.carpeta.cleanup()

    def test_agregar_y_listar(self):
        tareas.agregar("Comprar leche")
        self.assertEqual(len(tareas.listar()), 1)
        self.assertFalse(tareas.listar()[0]["hecha"])

    def test_hu01_completar(self):
        tareas.agregar("A")
        self.assertTrue(tareas.completar(1))
        self.assertTrue(tareas.listar()[0]["hecha"])

    def test_completar_id_inexistente(self):
        self.assertFalse(tareas.completar(99))

    def test_hu02_eliminar(self):
        tareas.agregar("A")
        tareas.agregar("B")
        self.assertTrue(tareas.eliminar(1))
        self.assertEqual([t["titulo"] for t in tareas.listar()], ["B"])
        self.assertFalse(tareas.eliminar(99))

    def test_ids_no_se_repiten_tras_eliminar(self):
        tareas.agregar("A")
        tareas.agregar("B")
        tareas.eliminar(1)
        tareas.agregar("C")
        ids = [t["id"] for t in tareas.listar()]
        self.assertEqual(len(ids), len(set(ids)))

    def test_hu03_prioridad(self):
        tareas.agregar("A", "alta")
        self.assertEqual(tareas.prioridad_de(tareas.listar()[0]), "alta")
        self.assertTrue(tareas.cambiar_prioridad(1, "baja"))
        self.assertEqual(tareas.prioridad_de(tareas.listar()[0]), "baja")
        self.assertFalse(tareas.cambiar_prioridad(1, "urgente"))

    def test_tarea_vieja_sin_prioridad_es_media(self):
        self.assertEqual(tareas.prioridad_de({"id": 1, "titulo": "x", "hecha": False}),
                         "media")

    def test_hu04_buscar(self):
        tareas.agregar("Comprar leche")
        tareas.agregar("Estudiar git")
        self.assertEqual([t["titulo"] for t in tareas.buscar("LECHE")], ["Comprar leche"])
        self.assertEqual(tareas.buscar("zzz"), [])

    def test_hu05_pendientes(self):
        tareas.agregar("A")
        tareas.agregar("B")
        tareas.completar(1)
        self.assertEqual([t["titulo"] for t in tareas.pendientes()], ["B"])

    def test_categoria_y_nota(self):
        tareas.agregar("A", "alta", "Estudio")
        self.assertEqual(tareas.categorias(), ["Estudio"])
        self.assertTrue(tareas.actualizar_detalle(1, "Casa", "revisar"))
        self.assertEqual(tareas.categoria_de(tareas.obtener(1)), "Casa")
        self.assertEqual(tareas.nota_de(tareas.obtener(1)), "revisar")
        self.assertIsNone(tareas.obtener(99))

    def test_filtrar_y_ordenar(self):
        tareas.agregar("B", "baja", "Casa")
        tareas.agregar("A", "alta", "Estudio")
        tareas.completar(1)
        self.assertEqual([t["titulo"] for t in tareas.filtrar(orden="prioridad")], ["A", "B"])
        self.assertEqual([t["titulo"] for t in tareas.filtrar(orden="titulo")], ["A", "B"])
        self.assertEqual([t["titulo"] for t in tareas.filtrar(estado="hechas")], ["B"])
        self.assertEqual([t["titulo"] for t in tareas.filtrar(prioridad="alta")], ["A"])
        self.assertEqual([t["titulo"] for t in tareas.filtrar(categoria="Casa")], ["B"])

    def test_resumen(self):
        self.assertEqual(tareas.resumen()["total"], 0)
        tareas.agregar("A", "alta", "Estudio")
        tareas.agregar("B")
        tareas.completar(1)
        r = tareas.resumen()
        self.assertEqual((r["total"], r["hechas"], r["pendientes"], r["porcentaje"]),
                         (2, 1, 1, 50))
        self.assertEqual(r["por_prioridad"]["alta"], 1)
        self.assertEqual(r["por_categoria"], {"Estudio": 1, "Sin categoría": 1})


if __name__ == "__main__":
    unittest.main()
