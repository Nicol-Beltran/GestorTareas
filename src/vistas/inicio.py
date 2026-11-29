"""Inicio: agregar, filtrar, ordenar y completar tareas (HU-01)."""
from urllib.parse import urlencode

import tareas
from base import escape, etiqueta_categoria, insignia

TITULO = "Inicio"
RUTA = "/"
ORDEN = 0  # posición en el menú


def opciones(valores, elegido, vacio=None):
    """Genera las <option> de un desplegable."""
    html = f"<option value=''>{vacio}</option>" if vacio else ""
    for valor in valores:
        marca = " selected" if valor == elegido else ""
        html += f"<option value='{escape(valor)}'{marca}>{escape(valor)}</option>"
    return html


def contenido(consulta):
    estado = consulta.get("estado", "todas")
    prioridad = consulta.get("prioridad", "")
    categoria = consulta.get("categoria", "")
    orden = consulta.get("orden", "id")
    volver = urlencode(consulta)  # para regresar con los mismos filtros

    filas = ""
    for t in tareas.filtrar(estado, prioridad, categoria, orden):
        marcas = insignia(tareas.prioridad_de(t)) + etiqueta_categoria(tareas.categoria_de(t))
        titulo = f"<a href='/detalle?id={t['id']}'>{escape(t['titulo'])}</a> {marcas}"
        nota = tareas.nota_de(t)
        if nota:
            titulo += f"<div class='nota'>{escape(nota[:80])}</div>"
        if t["hecha"]:
            filas += f"<li class='hecha'><span>{titulo}</span><span class='ok'>✔</span></li>"
        else:
            filas += (
                f"<li><span>{titulo}</span>"
                f"<form method='post' action='{RUTA}'>"
                f"<input type='hidden' name='accion' value='completar'>"
                f"<input type='hidden' name='id' value='{t['id']}'>"
                f"<input type='hidden' name='volver' value='{escape(volver)}'>"
                f"<button>Completar</button></form></li>"
            )

    return f"""
    <form class="nueva doble" method="post" action="{RUTA}">
      <input type="hidden" name="accion" value="agregar">
      <input name="titulo" placeholder="Nueva tarea" required>
      <select name="prioridad">{opciones(tareas.PRIORIDADES, "media")}</select>
      <input name="categoria" placeholder="Categoría (opcional)" list="cats">
      <datalist id="cats">{opciones(tareas.categorias(), "")}</datalist>
      <button>Agregar</button>
    </form>

    <form class="filtros" method="get" action="{RUTA}">
      <select name="estado">{opciones(["todas", "pendientes", "hechas"], estado)}</select>
      <select name="prioridad">{opciones(tareas.PRIORIDADES, prioridad, "Toda prioridad")}</select>
      <select name="categoria">{opciones(tareas.categorias(), categoria, "Toda categoría")}</select>
      <select name="orden">{opciones(["id", "prioridad", "titulo", "estado"], orden)}</select>
      <button>Filtrar</button>
    </form>
    <ul>{filas or "<li class='vacio'>No hay tareas para mostrar</li>"}</ul>"""


def accion(datos):
    if datos.get("accion") == "agregar":
        titulo = datos.get("titulo", "").strip()
        prioridad = datos.get("prioridad", "media")
        if prioridad not in tareas.PRIORIDADES:
            prioridad = "media"
        if titulo:
            tareas.agregar(titulo, prioridad, datos.get("categoria", ""))
    elif datos.get("accion") == "completar":
        tareas.completar(int(datos["id"]))
    volver = datos.get("volver", "")
    return f"{RUTA}?{volver}" if volver else RUTA
