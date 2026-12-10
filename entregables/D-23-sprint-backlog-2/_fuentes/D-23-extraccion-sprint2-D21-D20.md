# D-23 — Extracción Sprint 2 desde D-21/D-20

Método y fecha: extracción el 2026-12-10 (relectura UTC del ejecutor ~2026-12-10T12:44Z; movimientos Trello 12:44:07–12:44:58Z) desde:

- `entregables/D-21-release-plan/D-21-release-plan.xlsx` (spot-check directo con openpyxl en esta corrida: hojas Release_Plan, Asignacion_HU, Cronograma_Semana, Metodologia; fila Sprint 2 y las 9 HU coincidentes en literalidad con la spec).
- Descripciones de las tarjetas Sprint 2 en Trello (relectura `trelloReadCard list_by_board`: historia, módulo, prioridad, puntos, estado en código, criterio de aceptación, respaldo y fuente D-20). Manda la descripción de tarjeta si difiere del borrador D-20; en esta relectura no se hallaron discrepancias de criterio/respaldo/historia/prioridad/puntos frente a la spec del planificador (cruce con D-21 Asignacion_HU: criterios coincidentes en 9/9).

## Objetivo Sprint 2 (D-21, literal)

«Completar el flujo principal de citas sin solapamientos: el cliente solicita según tipos y disponibilidad, el administrador agenda en su nombre, y el asesor consulta y aprueba su agenda.»

Hito/criterio de salida (D-21 Release_Plan, literal): «Cita solo en horario disponible; dos incompatibles mismo asesor/fecha no se confirman; cancelada cambia de estado sin borrar trazabilidad.»

- Semanas relativas 3-4 (sin fechas calendario, DEC-013).
- Alcance: 9 HU, 27 puntos.

## Tabla Sprint 2 (literal desde D-20 vía D-21/tarjeta)

| ID | Módulo | Rol | Historia (Quiero…) | Prioridad | Puntos | Criterio de aceptación | Estado en código | Respaldo |
|---|---|---|---|---|---:|---|---|---|
| HU-03 | Citas, agenda y disponibilidad | Cliente | solicitar una cita para recibir asesoría | Alta | 5 | Cita creada con horario disponible | Hecha | POST /api/cita/agregarCita · FormularioCitas.jsx |
| HU-04 | Citas, agenda y disponibilidad | Asesor | consultar mi agenda para organizar mi atención | Alta | 3 | Citas visibles y ordenadas por fecha | Hecha | GET /api/cita?asesorId= · pantalla Citas |
| HU-05 | Citas, agenda y disponibilidad | Cliente | cancelar una cita para liberar el horario | Alta | 2 | Estado cambiado sin borrar su trazabilidad | Hecha | POST /api/cita/cancelarCita · MisCitas.jsx |
| HU-07 | Citas, agenda y disponibilidad | Sistema | bloquear solapamientos para evitar dobles reservas | Alta | 5 | Dos citas incompatibles no se confirman | Hecha | Índice único parcial de agenda (V3) |
| HU-24 | Citas, agenda y disponibilidad | Cliente | ver los tipos de cita disponibles para elegir el servicio adecuado | Media | 1 | Se listan los tipos de cita registrados (servicios ofrecidos) | Hecha | GET /api/cita/tipoCita |
| HU-25 | Citas, agenda y disponibilidad | Cliente | consultar la disponibilidad de un asesor en una fecha para elegir una franja libre | Alta | 3 | Solo se ofrecen franjas sin cita confirmada ese día | Hecha | GET /api/cita/disponibilidad · FranjaPicker |
| HU-27 | Citas, agenda y disponibilidad | Administrador | agendar una cita en nombre de un cliente para atender solicitudes telefónicas o presenciales | Alta | 3 | Cita creada por el admin queda asociada al cliente y al asesor elegidos | Hecha | POST /api/cita/agregarCitaAdmin · /citas/nueva |
| HU-28 | Citas, agenda y disponibilidad | Asesor | aprobar una cita solicitada para confirmar la atención | Alta | 2 | La cita pasa a estado aprobada y se avisa al cliente | Hecha | POST /api/cita/aprobarCita |
| HU-30 | Citas, agenda y disponibilidad | Cliente | ver mis citas con su estado para hacerles seguimiento | Alta | 3 | Mis citas se listan con estado (pendiente, aprobada, cancelada, completada) | Hecha | MisCitas.jsx (front) · GET /api/cita |

Historias completas con rol («Como cliente/asesor/sistema/administrador quiero …») según descripción de tarjeta, columna B del XLSX. Total: 9 HU, 27 puntos (5+3+2+5+1+3+3+2+3).

## Lote Sprint 1 (movido a «En revisión (Review)» en esta corrida, DEC-018)

| Tarjeta | URL corta |
|---|---|
| Goal Sprint 1 | https://trello.com/c/ycIfs1Qs |
| HU-01 | https://trello.com/c/3kY8D5XM |
| HU-02 | https://trello.com/c/rUaMWSqq |
| HU-08 | https://trello.com/c/glcaQd3a |
| HU-09 | https://trello.com/c/ObohBkCN |
| HU-10 | https://trello.com/c/GzXD0tFJ |
| HU-11 | https://trello.com/c/uEGH0OOz |
| HU-12 | https://trello.com/c/qH6IxbLB |
| HU-15 | https://trello.com/c/57usSkrV |
| HU-16 | https://trello.com/c/gcuDj54e |
| HU-19 | https://trello.com/c/kPOD0Wlz |
| HU-20 | https://trello.com/c/2rqaBdp6 |

## Discrepancias

- Ninguna discrepancia de criterio/respaldo/historia entre tarjeta, D-21 (Asignacion_HU) y spec del planificador en las 9 HU.
- El objetivo literal de D-21 Release_Plan coincide con el de la spec (spot-check XLSX ejecutado); no hubo que sustituirlo.
