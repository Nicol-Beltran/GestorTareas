"""Gestor de tareas simple (proyecto base de la Actividad 4)."""
import json
from pathlib import Path

ARCHIVO = Path("tareas.json")


def cargar():
    return json.loads(ARCHIVO.read_text()) if ARCHIVO.exists() else []


def guardar(tareas):
    ARCHIVO.write_text(json.dumps(tareas, indent=2, ensure_ascii=False))


def agregar(titulo):
    tareas = cargar()
    tareas.append({"id": len(tareas) + 1, "titulo": titulo, "hecha": False})
    guardar(tareas)


def listar():
    return cargar()


def completar(id_tarea):
    tareas = cargar()
    for t in tareas:
        if t["id"] == id_tarea:
            t["hecha"] = True
    guardar(tareas)
