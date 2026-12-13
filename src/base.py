"""Diseño común de todas las páginas: estilos y menú de navegación."""
from html import escape  # noqa: F401  (las vistas lo importan desde aquí)

import tareas

ESTILO = """
  body { font-family: 'Segoe UI', sans-serif; background: #eef2f7; margin: 0; }
  nav { background: #2d3748; display: flex; flex-wrap: wrap; padding: 0 1em; }
  nav a { color: #cbd5e0; text-decoration: none; padding: 1em; }
  nav a:hover { background: #4a5568; color: white; }
  nav a.activo { background: #3b82f6; color: white; }
  .tarjeta { max-width: 640px; margin: 2em auto; background: white;
             padding: 1.5em 2em; border-radius: 12px;
             box-shadow: 0 4px 16px rgba(0,0,0,.1); }
  h1 { text-align: center; color: #2d3748; margin-top: 0; }
  .nueva { display: flex; gap: .5em; margin-bottom: 1em; }
  .nueva input { flex: 1; padding: .6em; border: 1px solid #cbd5e0;
                 border-radius: 6px; font-size: 1em; }
  button { background: #3b82f6; color: white; border: none; padding: .6em 1em;
           border-radius: 6px; cursor: pointer; font-size: .95em; }
  button:hover { background: #2563eb; }
  ul { list-style: none; padding: 0; margin: 0; }
  li { display: flex; justify-content: space-between; align-items: center;
       padding: .8em; border-bottom: 1px solid #edf2f7; color: #2d3748; }
  li.hecha { color: #a0aec0; text-decoration: line-through; }
  li.hecha span.ok { color: #38a169; text-decoration: none; }
  li form { margin: 0; }
  li button { background: #38a169; padding: .4em .8em; }
  li button:hover { background: #2f855a; }
  .etiqueta { font-size: .75em; padding: .15em .6em; border-radius: 99px;
              margin-left: .5em; color: white; text-decoration: none; }
  .alta { background: #e53e3e; } .media { background: #dd6b20; } .baja { background: #38a169; }
  select { padding: .5em; border: 1px solid #cbd5e0; border-radius: 6px; }
  li .acciones { display: flex; gap: .4em; align-items: center; }
  li button.rojo { background: #e53e3e; } li button.rojo:hover { background: #c53030; }
  .vacio { color: #718096; text-align: center; }
  .cat { background: #718096; }
  .filtros { display: flex; flex-wrap: wrap; gap: .5em; margin-bottom: 1em;
             padding: .8em; background: #f7fafc; border-radius: 8px; }
  .filtros select { flex: 1; min-width: 110px; }
  .nueva.doble { flex-wrap: wrap; }
  .nueva.doble input[name=titulo] { flex-basis: 100%; }
  li a { color: inherit; text-decoration: none; } li a:hover { text-decoration: underline; }
  .nota { color: #718096; font-size: .85em; margin-top: .2em; }
  .stats { display: flex; gap: .8em; margin-bottom: 1em; }
  .stat { flex: 1; text-align: center; background: #f7fafc; border-radius: 8px; padding: .8em; }
  .stat b { display: block; font-size: 1.8em; color: #2d3748; }
  .barra { background: #e2e8f0; border-radius: 99px; height: 14px; overflow: hidden; }
  .barra > div { height: 100%; background: #3b82f6; }
  .fila-barra { display: flex; align-items: center; gap: .6em; margin: .5em 0; }
  .fila-barra span:first-child { width: 120px; color: #4a5568; }
  .fila-barra .barra { flex: 1; } .fila-barra span:last-child { width: 2em; text-align: right; }
  h2 { color: #2d3748; font-size: 1.1em; margin: 1.2em 0 .4em; }
  textarea { width: 100%; box-sizing: border-box; padding: .6em; border: 1px solid #cbd5e0;
             border-radius: 6px; font: inherit; }
  label { display: block; margin: .8em 0 .3em; color: #4a5568; font-size: .9em; }
  a.volver { display: inline-block; margin-top: 1em; color: #3b82f6; }
  .pendiente { text-align: center; color: #718096; background: #fffaf0;
               border: 2px dashed #ed8936; border-radius: 8px; padding: 1.2em; }
"""


def pagina(vistas, activa, contenido):
    """Arma la página completa: menú arriba y el contenido de la vista activa."""
    enlaces = ""
    for v in vistas:
        if not getattr(v, 'EN_MENU', True):
            continue  # vistas auxiliares (p. ej. detalle) no salen en el menú
        clase = " class='activo'" if v is activa else ""
        enlaces += f"<a href='{v.RUTA}'{clase}>{v.TITULO}</a>"
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<title>Gestor de tareas - {activa.TITULO}</title>
<style>{ESTILO}</style></head>
<body>
  <nav>{enlaces}</nav>
  <div class="tarjeta">
    <h1>{activa.TITULO}</h1>
    {contenido}
  </div>
</body></html>"""


def aviso_pendiente(historia, rama, que_hacer):
    """Cuadro que se muestra en las secciones que aún no se implementan."""
    return (
        f"<div class='pendiente'><b>{historia}</b> pendiente de implementar<br>"
        f"Rama: <code>{rama}</code><br><br>{que_hacer}</div>"
    )


def opciones(valores, elegido, vacio=None):
    """Genera las <option> de un desplegable."""
    html = f"<option value=''>{vacio}</option>" if vacio else ""
    for valor in valores:
        marca = " selected" if valor == elegido else ""
        html += f"<option value='{escape(valor)}'{marca}>{escape(valor)}</option>"
    return html


def insignia(prioridad):
    """Etiqueta de color con la prioridad de una tarea."""
    return f"<span class='etiqueta {prioridad}'>{prioridad}</span>"


def etiqueta_categoria(categoria):
    """Etiqueta gris con la categoría (vacía si la tarea no tiene)."""
    return f"<span class='etiqueta cat'>{escape(categoria)}</span>" if categoria else ""


def marcas(tarea):
    """Etiquetas de prioridad y categoría que acompañan al título de una tarea."""
    return insignia(tareas.prioridad_de(tarea)) + etiqueta_categoria(tareas.categoria_de(tarea))


def barra(valor, total, color=""):
    """Barra de progreso horizontal (valor sobre total)."""
    ancho = round(valor * 100 / total) if total else 0
    estilo = f" style='width:{ancho}%;background:{color}'" if color else f" style='width:{ancho}%'"
    return f"<div class='barra'><div{estilo}></div></div>"
