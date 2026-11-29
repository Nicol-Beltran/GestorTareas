"""Prioridad (HU-03): asignar prioridad alta/media/baja a cada tarea."""
import tareas
from base import escape, etiqueta_categoria, insignia

TITULO = "Prioridad"
RUTA = "/prioridad"
ORDEN = 2  # posición en el menú


def contenido(consulta):
    filas = ""
    for t in tareas.listar():
        actual = tareas.prioridad_de(t)
        opciones = "".join(
            f"<option value='{p}'{' selected' if p == actual else ''}>{p}</option>"
            for p in tareas.PRIORIDADES)
        filas += (
            f"<li><span>{escape(t['titulo'])} {insignia(actual)}{etiqueta_categoria(tareas.categoria_de(t))}</span>"
            f"<form class='acciones' method='post' action='{RUTA}'>"
            f"<input type='hidden' name='id' value='{t['id']}'>"
            f"<select name='prioridad'>{opciones}</select>"
            f"<button>Guardar</button></form></li>"
        )
    return f"<ul>{filas or '<li class=vacio>No hay tareas todavía</li>'}</ul>"


def accion(datos):
    tareas.cambiar_prioridad(int(datos["id"]), datos.get("prioridad", ""))
