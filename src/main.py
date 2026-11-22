import sys
import tareas

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "agregar":
        tareas.agregar(" ".join(sys.argv[2:]))
    for t in tareas.listar():
        print(f"[{'x' if t['hecha'] else ' '}] {t['id']}. {t['titulo']}")
