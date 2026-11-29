# Gestor de tareas

Proyecto base de la Actividad 4 – Mantenimiento de Software.
Gestor de tareas en Python con **interfaz web** y **línea de comandos**.
No requiere instalar nada: usa solo la librería estándar (Python 3.10 o superior).

## Funcionalidades

| Historia | Qué hace | Web | Comando |
|---|---|---|---|
| HU-01 | Marcar una tarea como hecha | Inicio → *Completar* | `completar <id>` |
| HU-02 | Eliminar una tarea | Eliminar | `eliminar <id>` |
| HU-03 | Prioridad alta / media / baja | Prioridad (y al agregar) | `prioridad <id> <nivel>` |
| HU-04 | Buscar tareas por texto | Buscar | `buscar <texto>` |
| HU-05 | Ver solo las pendientes | Pendientes | `pendientes` |
| Extra | Categorías y notas por tarea | clic en una tarea (Detalle) | — |
| Extra | Filtrar por estado/prioridad/categoría y ordenar | Inicio → barra de filtros | — |
| Extra | Totales, progreso y reparto | Resumen | `resumen` |

## Cómo usarlo

### Interfaz web
```
python3 src/interfaz.py
```
Abrir http://localhost:8000. El menú superior tiene: Inicio, Eliminar, Prioridad,
Buscar, Pendientes y Resumen. Al hacer clic en el título de una tarea se abre su
detalle, donde se edita la categoría y la nota.

### Línea de comandos
```
python3 src/main.py                                  # lista todas las tareas
python3 src/main.py agregar "Comprar leche" alta     # prioridad opcional (por defecto media)
python3 src/main.py completar 1
python3 src/main.py eliminar 1
python3 src/main.py prioridad 2 baja
python3 src/main.py buscar leche
python3 src/main.py pendientes
python3 src/main.py resumen
```
Las tareas se guardan en `tareas.json` (en la carpeta desde donde ejecutes el comando).

### Pruebas
```
python3 -m unittest discover tests
```
Usan un archivo temporal, así que no modifican tus tareas reales.

## Estructura del proyecto
```
proyecto/
├── README.md
├── HISTORIAS_USUARIO.md      historias de usuario y criterios de aceptación
├── tareas.json               datos (se crea al agregar la primera tarea)
├── src/
│   ├── tareas.py             lógica y almacenamiento (único archivo que toca el JSON)
│   ├── main.py               línea de comandos
│   ├── interfaz.py           servidor web y menú
│   ├── base.py               estilos y diseño común de las páginas
│   └── vistas/               una página por archivo
│       ├── inicio.py            HU-01 + agregar, filtros y orden
│       ├── hu02_eliminar.py     HU-02
│       ├── hu03_prioridad.py    HU-03
│       ├── hu04_buscar.py       HU-04
│       ├── hu05_pendientes.py   HU-05
│       ├── resumen.py           panel de resumen
│       └── detalle.py           detalle, categoría y nota
└── tests/
    └── test_tareas.py
```

## Cómo funciona (en corto)
- Cada tarea es un diccionario:
  `{"id", "titulo", "hecha", "prioridad", "categoria", "nota"}`.
- Cada archivo de `src/vistas/` define `TITULO`, `RUTA`, `contenido(consulta)`
  (devuelve el HTML) y `accion(datos)` (procesa formularios), además de `ORDEN`
  (posición en el menú). `interfaz.py` detecta los archivos de `vistas/` solo.
- Para agregar una página nueva basta con crear su archivo en `vistas/`.

## Trabajo en equipo (Git)
Una rama por historia de usuario, nombradas como en `HISTORIAS_USUARIO.md`:

| Historia | Archivo principal | Rama |
|---|---|---|
| HU-01 | `vistas/inicio.py` | `feature/hu01-completar` |
| HU-02 | `vistas/hu02_eliminar.py` | `feature/hu02-eliminar` |
| HU-03 | `vistas/hu03_prioridad.py` | `feature/hu03-prioridad` |
| HU-04 | `vistas/hu04_buscar.py` | `feature/hu04-buscar` |
| HU-05 | `vistas/hu05_pendientes.py` | `feature/hu05-pendientes` |

Cada integrante trabaja en su rama, hace commit y push, y se fusiona a `main`
(merge o Pull Request). Las funciones de datos compartidas están en `tareas.py`.
