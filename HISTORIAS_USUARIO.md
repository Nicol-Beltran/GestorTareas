# Historias de usuario

| ID | Historia | Criterio de aceptación | Rama |
|---|---|---|---|
| HU-01 | Como usuario quiero marcar una tarea como hecha para llevar control de mi avance. | `completar <id>` cambia `hecha` a true. | feature/hu01-completar |
| HU-02 | Como usuario quiero eliminar una tarea para quitar las que ya no necesito. | `eliminar <id>` la quita de la lista. | feature/hu02-eliminar |
| HU-03 | Como usuario quiero asignar prioridad (alta/media/baja) para organizar mi trabajo. | La tarea guarda y muestra su prioridad. | feature/hu03-prioridad |
| HU-04 | Como usuario quiero buscar tareas por texto para encontrarlas rápido. | `buscar <texto>` lista coincidencias. | feature/hu04-buscar |
| HU-05 | Como usuario quiero ver solo las tareas pendientes para enfocarme. | `pendientes` omite las hechas. | feature/hu05-pendientes |
