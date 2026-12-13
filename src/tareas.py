"""Gestor de tareas simple (proyecto base de la Actividad 4)."""
import json
from pathlib import Path

ARCHIVO = Path("tareas.json")
PRIORIDADES = ["alta", "media", "baja"]
PRIORIDAD_POR_DEFECTO = "media"
SIN_CATEGORIA = "Sin categoría"


def cargar():
    return json.loads(ARCHIVO.read_text(encoding="utf-8")) if ARCHIVO.exists() else []


def guardar(tareas):
    ARCHIVO.write_text(json.dumps(tareas, indent=2, ensure_ascii=False), encoding="utf-8")


def agregar(titulo, prioridad=PRIORIDAD_POR_DEFECTO, categoria="", nota=""):
    tareas = cargar()
    # Se usa el id más alto + 1 para no repetir ids después de eliminar (HU-02)
    nuevo_id = max((t["id"] for t in tareas), default=0) + 1
    tareas.append({"id": nuevo_id, "titulo": titulo, "hecha": False,
                   "prioridad": prioridad,
                   "categoria": categoria.strip(), "nota": nota.strip()})
    guardar(tareas)


def listar():
    return cargar()


def _actualizar(id_tarea, **campos):
    """Asigna los campos a la tarea con ese id y guarda. False si el id no existe."""
    tareas = cargar()
    encontrada = False
    for t in tareas:
        if t["id"] == id_tarea:
            t.update(campos)
            encontrada = True
    guardar(tareas)
    return encontrada


def completar(id_tarea):
    """HU-01: marca una tarea como hecha. Devuelve False si el id no existe."""
    return _actualizar(id_tarea, hecha=True)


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
    return _actualizar(id_tarea, prioridad=prioridad)


def normalizar_prioridad(prioridad):
    """Devuelve la prioridad si es válida; si no, la prioridad por defecto."""
    return prioridad if prioridad in PRIORIDADES else PRIORIDAD_POR_DEFECTO


def prioridad_de(tarea):
    """Las tareas viejas no tienen prioridad: se consideran 'media'."""
    return tarea.get("prioridad", PRIORIDAD_POR_DEFECTO)


def buscar(texto):
    """HU-04: tareas cuyo título contiene el texto (sin importar mayúsculas)."""
    texto = texto.lower()
    return [t for t in cargar() if texto in t["titulo"].lower()]


def esta_pendiente(tarea):
    return not tarea["hecha"]


def esta_hecha(tarea):
    return tarea["hecha"]


def pendientes():
    """HU-05: solo las tareas que aún no están hechas."""
    return [t for t in cargar() if esta_pendiente(t)]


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
    return _actualizar(id_tarea, categoria=categoria.strip(), nota=nota.strip())


def categorias():
    """Lista ordenada de las categorías que ya se usan."""
    return sorted({categoria_de(t) for t in cargar() if categoria_de(t)})


# Estados y órdenes válidos de filtrar(); el orden de las claves es el de los menús.
ESTADOS = {
    "todas": None,
    "pendientes": esta_pendiente,
    "hechas": esta_hecha,
}
ORDENES = {
    "id": lambda t: t["id"],
    "prioridad": lambda t: PRIORIDADES.index(prioridad_de(t)),
    "titulo": lambda t: t["titulo"].lower(),
    "estado": esta_hecha,  # False < True: pendientes primero
}


def filtrar(estado="todas", prioridad="", categoria="", orden="id"):
    """Lista filtrada y ordenada.

    estado:    todas | pendientes | hechas
    prioridad: alta | media | baja | "" (cualquiera)
    categoria: nombre | "" (cualquiera)
    orden:     id | prioridad | titulo | estado
    """
    lista = cargar()
    condicion = ESTADOS.get(estado)  # "todas" o un estado desconocido: sin filtro
    if condicion:
        lista = [t for t in lista if condicion(t)]
    if prioridad:
        lista = [t for t in lista if prioridad_de(t) == prioridad]
    if categoria:
        lista = [t for t in lista if categoria_de(t) == categoria]
    lista.sort(key=ORDENES.get(orden, ORDENES["id"]))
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
        nombre = categoria_de(t) or SIN_CATEGORIA
        por_categoria[nombre] = por_categoria.get(nombre, 0) + 1
    return {
        "total": total,
        "hechas": hechas,
        "pendientes": total - hechas,
        "porcentaje": round(hechas * 100 / total) if total else 0,
        "por_prioridad": por_prioridad,
        "por_categoria": por_categoria,
    }
