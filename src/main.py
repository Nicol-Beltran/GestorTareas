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


def mostrar(lista):
    if not lista:
        print("(sin tareas)")
    for t in lista:
        marca = "x" if t["hecha"] else " "
        categoria = f" #{tareas.categoria_de(t)}" if tareas.categoria_de(t) else ""
        print(f"[{marca}] {t['id']}. {t['titulo']} ({tareas.prioridad_de(t)}){categoria}")


def resultado(ok, mensaje_ok):
    print(mensaje_ok if ok else "No existe una tarea con ese id.")


def main(args):
    if not args:
        mostrar(tareas.listar())
        return

    comando, resto = args[0], args[1:]
    if comando == "agregar" and resto:
        prioridad = "media"
        if len(resto) > 1 and resto[-1] in tareas.PRIORIDADES:
            prioridad = resto.pop()
        tareas.agregar(" ".join(resto), prioridad)
        mostrar(tareas.listar())
    elif comando == "completar" and resto and resto[0].isdigit():
        resultado(tareas.completar(int(resto[0])), "Tarea completada.")
    elif comando == "eliminar" and resto and resto[0].isdigit():
        resultado(tareas.eliminar(int(resto[0])), "Tarea eliminada.")
    elif comando == "prioridad" and len(resto) == 2 and resto[0].isdigit():
        if resto[1] not in tareas.PRIORIDADES:
            print("La prioridad debe ser alta, media o baja.")
        else:
            resultado(tareas.cambiar_prioridad(int(resto[0]), resto[1]),
                      "Prioridad actualizada.")
    elif comando == "buscar" and resto:
        mostrar(tareas.buscar(" ".join(resto)))
    elif comando == "pendientes":
        mostrar(tareas.pendientes())
    elif comando == "resumen":
        r = tareas.resumen()
        print(f"Total: {r['total']} | Hechas: {r['hechas']} | "
              f"Pendientes: {r['pendientes']} | Progreso: {r['porcentaje']}%")
        print("Por prioridad:", r["por_prioridad"])
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
