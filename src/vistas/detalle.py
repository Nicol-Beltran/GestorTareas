"""Detalle de una tarea: ver y editar su categoría y su nota."""
import tareas
from base import escape, insignia
from vistas.inicio import opciones

TITULO = "Detalle"
RUTA = "/detalle"
ORDEN = 6  # posición en el menú
EN_MENU = False  # no aparece en el menú; se abre al hacer clic en una tarea


def contenido(consulta):
    id_texto = consulta.get("id", "")
    tarea = tareas.obtener(int(id_texto)) if id_texto.isdigit() else None
    if tarea is None:
        return "<p class='vacio'>La tarea no existe.</p><a class='volver' href='/'>← Volver</a>"
    estado = "Hecha ✔" if tarea["hecha"] else "Pendiente"
    return f"""
    <h2>{escape(tarea['titulo'])} {insignia(tareas.prioridad_de(tarea))}</h2>
    <p>Estado: <b>{estado}</b></p>
    <form method="post" action="{RUTA}">
      <input type="hidden" name="id" value="{tarea['id']}">
      <label>Categoría</label>
      <input name="categoria" value="{escape(tareas.categoria_de(tarea))}"
             list="cats" style="width:100%;box-sizing:border-box;padding:.6em">
      <datalist id="cats">{opciones(tareas.categorias(), "")}</datalist>
      <label>Nota</label>
      <textarea name="nota" rows="4">{escape(tareas.nota_de(tarea))}</textarea>
      <br><br><button>Guardar cambios</button>
    </form>
    <a class="volver" href="/">← Volver a las tareas</a>"""


def accion(datos):
    id_tarea = int(datos["id"])
    tareas.actualizar_detalle(id_tarea, datos.get("categoria", ""), datos.get("nota", ""))
    return f"{RUTA}?id={id_tarea}"
