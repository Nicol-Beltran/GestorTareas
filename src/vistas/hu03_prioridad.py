"""Prioridad (HU-03): asignar prioridad alta/media/baja a cada tarea."""
import tareas
from base import escape, marcas, opciones

TITULO = "Prioridad"
RUTA = "/prioridad"
ORDEN = 2  # posición en el menú


def contenido(consulta):
    filas = ""
    for t in tareas.listar():
        actual = tareas.prioridad_de(t)
        filas += (
            f"<li><span>{escape(t['titulo'])} {marcas(t)}</span>"
            f"<form class='acciones' method='post' action='{RUTA}'>"
            f"<input type='hidden' name='id' value='{t['id']}'>"
            f"<select name='prioridad'>{opciones(tareas.PRIORIDADES, actual)}</select>"
            f"<button>Guardar</button></form></li>"
        )
    return f"<ul>{filas or '<li class=vacio>No hay tareas todavía</li>'}</ul>"


def accion(datos):
    tareas.cambiar_prioridad(int(datos["id"]), datos.get("prioridad", ""))
