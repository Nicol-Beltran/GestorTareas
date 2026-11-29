"""Buscar (HU-04): encontrar tareas por texto."""
import tareas
from base import escape, etiqueta_categoria, insignia

TITULO = "Buscar"
RUTA = "/buscar"
ORDEN = 3  # posición en el menú


def contenido(consulta):
    texto = consulta.get("q", "").strip()
    resultados = ""
    if texto:
        encontradas = tareas.buscar(texto)
        for t in encontradas:
            clase = " class='hecha'" if t["hecha"] else ""
            resultados += (f"<li{clase}><span>{escape(t['titulo'])} "
                           f"{insignia(tareas.prioridad_de(t))}{etiqueta_categoria(tareas.categoria_de(t))}</span></li>")
        if not encontradas:
            resultados = "<li class='vacio'>Sin coincidencias</li>"
    return f"""
    <form class="nueva" method="get" action="{RUTA}">
      <input name="q" placeholder="Texto a buscar" value="{escape(texto)}" required>
      <button>Buscar</button>
    </form>
    <ul>{resultados}</ul>"""


def accion(datos):
    pass  # La búsqueda usa GET (?q=...), no hay formularios POST.
