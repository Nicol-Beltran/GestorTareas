"""Interfaz web del gestor de tareas, con menú de navegación.

Uso:  python src/interfaz.py   y abrir  http://localhost:8000
No necesita instalar nada: usa solo la librería estándar de Python.

Cada sección del menú es un archivo dentro de src/vistas/. Las vistas se
detectan solas: para agregar una página basta con crear su archivo allí
(con TITULO, RUTA, ORDEN, contenido() y accion()). No hay que registrarla.
"""
import importlib
import pkgutil
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

import base
import vistas

PUERTO = 8000


def cargar_vistas():
    """Importa todos los archivos de src/vistas/ y los ordena por su ORDEN."""
    lista = [importlib.import_module(f"vistas.{m.name}")
             for m in pkgutil.iter_modules(vistas.__path__)]
    return sorted(lista, key=lambda v: getattr(v, "ORDEN", 50))


VISTAS = cargar_vistas()


def buscar_vista(ruta):
    """Devuelve la vista que corresponde a la ruta, o None si no existe."""
    for v in VISTAS:
        if v.RUTA == ruta:
            return v
    return None


def a_diccionario(texto):
    """'a=1&b=2' -> {'a': '1', 'b': '2'} (se toma el primer valor de cada campo)."""
    return {k: v[0] for k, v in parse_qs(texto).items()}


class Manejador(BaseHTTPRequestHandler):
    def vista_o_404(self, ruta):
        """Devuelve la vista de la ruta; si no existe responde 404 y devuelve None."""
        vista = buscar_vista(ruta)
        if vista is None:
            self.send_error(404, "Página no encontrada")
        return vista

    def do_GET(self):
        """Muestra una página del menú."""
        url = urlparse(self.path)
        vista = self.vista_o_404(url.path)
        if vista is None:
            return
        consulta = a_diccionario(url.query)
        html = base.pagina(VISTAS, vista, vista.contenido(consulta))
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

    def do_POST(self):
        """Recibe un formulario, lo procesa y vuelve a la misma página."""
        vista = self.vista_o_404(urlparse(self.path).path)
        if vista is None:
            return
        largo = int(self.headers.get("Content-Length", 0))
        datos = a_diccionario(self.rfile.read(largo).decode("utf-8"))
        destino = vista.accion(datos)  # una vista puede indicar a dónde volver
        self.send_response(303)
        self.send_header("Location", destino or vista.RUTA)
        self.end_headers()


if __name__ == "__main__":
    print(f"Abre http://localhost:{PUERTO}  (Ctrl+C para salir)")
    HTTPServer(("", PUERTO), Manejador).serve_forever()
