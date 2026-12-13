"""Pruebas de caracterización (Actividad 6).

Fijan el comportamiento observable de la línea de comandos (main.py) y de las
vistas web (src/vistas/*.py) antes de refactorizar, comparándolo con un
"golden master" (caracterizacion.json) generado con la versión original.

Ejecutar:            python3 -m unittest discover tests
Regenerar el golden: python3 tests/test_caracterizacion.py --generar
(solo debe regenerarse con la versión original del código).
"""
import contextlib
import importlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
sys.path.insert(0, str(CARPETA.parent / "src"))
import tareas  # noqa: E402

GOLDEN = CARPETA / "caracterizacion.json"

# Secuencia de comandos de la CLI: casos válidos, ids inexistentes y entradas inválidas.
COMANDOS_CLI = [
    [],
    ["agregar", "Comprar", "leche", "alta"],
    ["agregar", "Estudiar", "git"],
    ["agregar", "baja"],
    ["agregar"],
    ["completar", "1"],
    ["completar", "99"],
    ["completar", "x"],
    ["eliminar", "3"],
    ["eliminar", "3"],
    ["prioridad", "2", "baja"],
    ["prioridad", "2", "urgente"],
    ["prioridad", "9", "alta"],
    ["prioridad", "2"],
    ["buscar", "LECHE"],
    ["buscar", "zzz"],
    ["buscar"],
    ["pendientes"],
    ["resumen"],
    ["desconocido"],
    [],
]

# Consultas GET a cada vista (por nombre de módulo) y formularios POST.
CONSULTAS = [
    ("inicio", {}),
    ("inicio", {"estado": "pendientes"}),
    ("inicio", {"estado": "hechas", "orden": "titulo"}),
    ("inicio", {"prioridad": "alta", "categoria": "Casa", "orden": "prioridad"}),
    ("inicio", {"orden": "estado"}),
    ("hu02_eliminar", {}),
    ("hu03_prioridad", {}),
    ("hu04_buscar", {}),
    ("hu04_buscar", {"q": "  leche "}),
    ("hu04_buscar", {"q": "zzz"}),
    ("hu04_buscar", {"q": "GIT"}),
    ("hu05_pendientes", {}),
    ("resumen", {}),
    ("detalle", {"id": "1"}),
    ("detalle", {"id": "99"}),
    ("detalle", {"id": "abc"}),
]

ACCIONES = [
    ("inicio", {"accion": "agregar", "titulo": " Nueva <b> ", "prioridad": "urgente",
                "categoria": " Casa "}),
    ("inicio", {"accion": "agregar", "titulo": "   "}),
    ("inicio", {"accion": "completar", "id": "2", "volver": "estado=pendientes"}),
    ("hu03_prioridad", {"id": "1", "prioridad": "baja"}),
    ("hu03_prioridad", {"id": "1", "prioridad": "xx"}),
    ("detalle", {"id": "1", "categoria": " Trabajo ", "nota": " revisar  "}),
    ("hu02_eliminar", {"id": "3"}),
    ("hu04_buscar", {}),
    ("hu05_pendientes", {}),
    ("resumen", {}),
]


def _ejecutar_cli():
    main = importlib.import_module("main")
    salidas = []
    for argumentos in COMANDOS_CLI:
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            main.main(list(argumentos))
        salidas.append({"args": argumentos, "salida": buffer.getvalue()})
    salidas.append({"json_final": tareas.cargar()})
    return salidas


def _datos_iniciales():
    tareas.agregar("Comprar leche", "alta", "Casa", "Ir al mercado")
    tareas.agregar("Estudiar git", "baja", "Estudio")
    tareas.agregar("Leer <libro> & notas", "media", "", "x" * 100)
    tareas.agregar("Pagar recibos")
    tareas.completar(2)


def _ejecutar_vistas():
    resultados = []
    _datos_iniciales()
    for nombre, consulta in CONSULTAS:
        vista = importlib.import_module(f"vistas.{nombre}")
        resultados.append({"get": nombre, "consulta": consulta,
                           "html": vista.contenido(dict(consulta))})
    for nombre, datos in ACCIONES:
        vista = importlib.import_module(f"vistas.{nombre}")
        destino = vista.accion(dict(datos))
        resultados.append({"post": nombre, "datos": datos, "destino": destino,
                           "json": tareas.cargar()})
    for nombre, consulta in CONSULTAS:
        vista = importlib.import_module(f"vistas.{nombre}")
        resultados.append({"get": nombre, "consulta": consulta,
                           "html": vista.contenido(dict(consulta))})
    # Vista con la lista vacía
    tareas.guardar([])
    for nombre in ("inicio", "hu02_eliminar", "hu03_prioridad", "hu05_pendientes", "resumen"):
        vista = importlib.import_module(f"vistas.{nombre}")
        resultados.append({"get_vacio": nombre, "html": vista.contenido({})})
    return resultados


def _con_archivo_temporal(funcion):
    with tempfile.TemporaryDirectory() as carpeta:
        original = tareas.ARCHIVO
        tareas.ARCHIVO = Path(carpeta) / "tareas.json"
        try:
            return funcion()
        finally:
            tareas.ARCHIVO = original


def generar():
    return {"cli": _con_archivo_temporal(_ejecutar_cli),
            "vistas": _con_archivo_temporal(_ejecutar_vistas)}


class PruebasCaracterizacion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.esperado = json.loads(GOLDEN.read_text(encoding="utf-8"))
        cls.obtenido = generar()

    def test_cli_misma_salida(self):
        self.assertEqual(len(self.obtenido["cli"]), len(self.esperado["cli"]))
        for obtenido, esperado in zip(self.obtenido["cli"], self.esperado["cli"]):
            self.assertEqual(obtenido, esperado)

    def test_vistas_mismo_html_y_mismos_datos(self):
        self.assertEqual(len(self.obtenido["vistas"]), len(self.esperado["vistas"]))
        for obtenido, esperado in zip(self.obtenido["vistas"], self.esperado["vistas"]):
            self.assertEqual(obtenido, esperado)


if __name__ == "__main__":
    if "--generar" in sys.argv:
        GOLDEN.write_text(json.dumps(generar(), indent=1, ensure_ascii=False) + "\n",
                          encoding="utf-8")
        print("Golden master generado en", GOLDEN)
    else:
        unittest.main()
