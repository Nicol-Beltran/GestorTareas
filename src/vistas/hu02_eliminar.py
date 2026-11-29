"""Eliminar (HU-02): quitar tareas que ya no se necesitan."""
import tareas
from base import escape

TITULO = "Eliminar"
RUTA = "/eliminar"
ORDEN = 1  # posición en el menú


def contenido(consulta):
    filas = ""
    for t in tareas.listar():
        filas += (
            f"<li><span>{escape(t['titulo'])}</span>"
            f"<form method='post' action='{RUTA}'>"
            f"<input type='hidden' name='id' value='{t['id']}'>"
            f"<button class='rojo'>Eliminar</button>"
            f"</form></li>"
        )
    return f"<ul>{filas or '<li class=vacio>No hay tareas para eliminar</li>'}</ul>"


def accion(datos):
    tareas.eliminar(int(datos["id"]))
