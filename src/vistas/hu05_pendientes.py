"""Pendientes (HU-05): ver solo las tareas que aún no están hechas."""
import tareas
from base import escape, etiqueta_categoria, insignia

TITULO = "Pendientes"
RUTA = "/pendientes"
ORDEN = 4  # posición en el menú


def contenido(consulta):
    filas = ""
    for t in tareas.pendientes():
        filas += (f"<li><span>{escape(t['titulo'])} "
                  f"{insignia(tareas.prioridad_de(t))}{etiqueta_categoria(tareas.categoria_de(t))}</span></li>")
    return f"<ul>{filas or '<li class=vacio>¡No tienes tareas pendientes!</li>'}</ul>"


def accion(datos):
    pass  # Esta página solo muestra información.
