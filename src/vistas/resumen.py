"""Resumen: totales, progreso y reparto por prioridad y categoría."""
import tareas
from base import barra, escape

TITULO = "Resumen"
RUTA = "/resumen"
ORDEN = 5  # posición en el menú

COLORES = {"alta": "#e53e3e", "media": "#dd6b20", "baja": "#38a169"}


def contenido(consulta):
    r = tareas.resumen()
    if r["total"] == 0:
        return "<p class='vacio'>Aún no hay tareas para resumir.</p>"

    por_prioridad = "".join(
        f"<div class='fila-barra'><span>{p.capitalize()}</span>"
        f"{barra(n, r['total'], COLORES[p])}<span>{n}</span></div>"
        for p, n in r["por_prioridad"].items())
    por_categoria = "".join(
        f"<div class='fila-barra'><span>{escape(c)}</span>"
        f"{barra(n, r['total'], '#718096')}<span>{n}</span></div>"
        for c, n in sorted(r["por_categoria"].items()))

    return f"""
    <div class="stats">
      <div class="stat"><b>{r['total']}</b>Total</div>
      <div class="stat"><b>{r['hechas']}</b>Hechas</div>
      <div class="stat"><b>{r['pendientes']}</b>Pendientes</div>
    </div>
    <h2>Progreso: {r['porcentaje']}%</h2>
    {barra(r['hechas'], r['total'])}
    <h2>Por prioridad</h2>{por_prioridad}
    <h2>Por categoría</h2>{por_categoria}"""


def accion(datos):
    pass  # Solo muestra información.
