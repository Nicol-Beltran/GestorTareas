"""Línea de comandos del gestor de tareas.

Uso:
  python src/main.py                      lista todas las tareas
  python src/main.py agregar "texto" [alta|media|baja]
  python src/main.py completar <id>
  python src/main.py eliminar <id>
  python src/main.py prioridad <id> <alta|media|baja>
  python src/main.py buscar <texto>
  python src/main.py pendientes
  python src/main.py resumen
"""
import sys

import tareas


def formatear(tarea):
    """Una línea de texto por tarea: [x] 1. Título (prioridad) #categoría"""
    marca = "x" if tarea["hecha"] else " "
    categoria = tareas.categoria_de(tarea)
    etiqueta = f" #{categoria}" if categoria else ""
    return f"[{marca}] {tarea['id']}. {tarea['titulo']} ({tareas.prioridad_de(tarea)}){etiqueta}"


def mostrar(lista):
    if not lista:
        print("(sin tareas)")
    for t in lista:
        print(formatear(t))


def resultado(ok, mensaje_ok):
    print(mensaje_ok if ok else "No existe una tarea con ese id.")


# ---------- Un manejador por comando ----------

def cmd_agregar(resto):
    prioridad = tareas.PRIORIDAD_POR_DEFECTO
    if len(resto) > 1 and resto[-1] in tareas.PRIORIDADES:
        prioridad = resto.pop()
    tareas.agregar(" ".join(resto), prioridad)
    mostrar(tareas.listar())


def cmd_prioridad(resto):
    if resto[1] not in tareas.PRIORIDADES:
        print(f"La prioridad debe ser {', '.join(tareas.PRIORIDADES[:-1])} "
              f"o {tareas.PRIORIDADES[-1]}.")
    else:
        resultado(tareas.cambiar_prioridad(int(resto[0]), resto[1]),
                  "Prioridad actualizada.")


def cmd_resumen(resto):
    r = tareas.resumen()
    print(f"Total: {r['total']} | Hechas: {r['hechas']} | "
          f"Pendientes: {r['pendientes']} | Progreso: {r['porcentaje']}%")
    print("Por prioridad:", r["por_prioridad"])


def con_texto(resto):
    return bool(resto)


def con_id(resto):
    return bool(resto) and resto[0].isdigit()


def con_id_y_valor(resto):
    return len(resto) == 2 and resto[0].isdigit()


def siempre(resto):
    return True


# comando -> (validación de los argumentos, acción)
COMANDOS = {
    "agregar": (con_texto, cmd_agregar),
    "completar": (con_id, lambda r: resultado(tareas.completar(int(r[0])), "Tarea completada.")),
    "eliminar": (con_id, lambda r: resultado(tareas.eliminar(int(r[0])), "Tarea eliminada.")),
    "prioridad": (con_id_y_valor, cmd_prioridad),
    "buscar": (con_texto, lambda r: mostrar(tareas.buscar(" ".join(r)))),
    "pendientes": (siempre, lambda r: mostrar(tareas.pendientes())),
    "resumen": (siempre, cmd_resumen),
}


def main(args):
    if not args:
        mostrar(tareas.listar())
        return

    comando, resto = args[0], args[1:]
    valida, accion = COMANDOS.get(comando, (None, None))
    if valida and valida(resto):
        accion(resto)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
