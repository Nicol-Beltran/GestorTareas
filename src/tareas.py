"""Gestor de tareas simple (proyecto base de la Actividad 4)."""
import json
from pathlib import Path

ARCHIVO = Path("tareas.json")
PRIORIDADES = ["alta", "media", "baja"]


def cargar():
    return json.loads(ARCHIVO.read_text(encoding="utf-8")) if ARCHIVO.exists() else []


def guardar(tareas):
    ARCHIVO.write_text(json.dumps(tareas, indent=2, ensure_ascii=False), encoding="utf-8")


def agregar(titulo, prioridad="media", categoria="", nota=""):
    tareas = cargar()
    # Se usa el id más alto + 1 para no repetir ids después de eliminar (HU-02)
    nuevo_id = max((t["id"] for t in tareas), default=0) + 1
    tareas.append({"id": nuevo_id, "titulo": titulo, "hecha": False,
                   "prioridad": prioridad,
                   "categoria": categoria.strip(), "nota": nota.strip()})
    guardar(tareas)


def listar():
    return cargar()


def completar(id_tarea):
    """HU-01: marca una tarea como hecha. Devuelve False si el id no existe."""
    tareas = cargar()
    encontrada = False
    for t in tareas:
        if t["id"] == id_tarea:
            t["hecha"] = True
            encontrada = True
    guardar(tareas)
    return encontrada


def eliminar(id_tarea):
    """HU-02: quita una tarea de la lista. Devuelve False si el id no existe."""
    tareas = cargar()
    restantes = [t for t in tareas if t["id"] != id_tarea]
    guardar(restantes)
    return len(restantes) < len(tareas)


def cambiar_prioridad(id_tarea, prioridad):
    """HU-03: guarda la prioridad (alta/media/baja) de una tarea."""
    if prioridad not in PRIORIDADES:
        return False
    tareas = cargar()
    encontrada = False
    for t in tareas:
        if t["id"] == id_tarea:
            t["prioridad"] = prioridad
            encontrada = True
    guardar(tareas)
    return encontrada


def prioridad_de(tarea):
    """Las tareas viejas no tienen prioridad: se consideran 'media'."""
    return tarea.get("prioridad", "media")


def buscar(texto):
    """HU-04: tareas cuyo título contiene el texto (sin importar mayúsculas)."""
    texto = texto.lower()
    return [t for t in cargar() if texto in t["titulo"].lower()]


def pendientes():
    """HU-05: solo las tareas que aún no están hechas."""
    return [t for t in cargar() if not t["hecha"]]


# ---------- Categorías, notas, filtros y resumen ----------

def categoria_de(tarea):
    """Las tareas viejas no tienen categoría: se devuelve texto vacío."""
    return tarea.get("categoria", "")


def nota_de(tarea):
    return tarea.get("nota", "")


def obtener(id_tarea):
    """Devuelve la tarea con ese id, o None si no existe."""
    for t in cargar():
        if t["id"] == id_tarea:
            return t
    return None


def actualizar_detalle(id_tarea, categoria, nota):
    """Guarda la categoría y la nota de una tarea."""
    tareas = cargar()
    encontrada = False
    for t in tareas:
        if t["id"] == id_tarea:
            t["categoria"] = categoria.strip()
            t["nota"] = nota.strip()
            encontrada = True
    guardar(tareas)
    return encontrada


def categorias():
    """Lista ordenada de las categorías que ya se usan."""
    return sorted({categoria_de(t) for t in cargar() if categoria_de(t)})


def filtrar(estado="todas", prioridad="", categoria="", orden="id"):
    """Lista filtrada y ordenada.

    estado:    todas | pendientes | hechas
    prioridad: alta | media | baja | "" (cualquiera)
    categoria: nombre | "" (cualquiera)
    orden:     id | prioridad | titulo | estado
    """
    lista = cargar()
    if estado == "pendientes":
        lista = [t for t in lista if not t["hecha"]]
    elif estado == "hechas":
        lista = [t for t in lista if t["hecha"]]
    if prioridad:
        lista = [t for t in lista if prioridad_de(t) == prioridad]
    if categoria:
        lista = [t for t in lista if categoria_de(t) == categoria]

    if orden == "prioridad":
        lista.sort(key=lambda t: PRIORIDADES.index(prioridad_de(t)))
    elif orden == "titulo":
        lista.sort(key=lambda t: t["titulo"].lower())
    elif orden == "estado":
        lista.sort(key=lambda t: t["hecha"])  # pendientes primero
    else:
        lista.sort(key=lambda t: t["id"])
    return lista


def resumen():
    """Totales para el panel de resumen."""
    lista = cargar()
    total = len(lista)
    hechas = sum(1 for t in lista if t["hecha"])
    por_prioridad = {p: 0 for p in PRIORIDADES}
    por_categoria = {}
    for t in lista:
        por_prioridad[prioridad_de(t)] += 1
        nombre = categoria_de(t) or "Sin categoría"
        por_categoria[nombre] = por_categoria.get(nombre, 0) + 1
    return {
        "total": total,
        "hechas": hechas,
        "pendientes": total - hechas,
        "porcentaje": round(hechas * 100 / total) if total else 0,
        "por_prioridad": por_prioridad,
        "por_categoria": por_categoria,
    }
