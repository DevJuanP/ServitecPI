# D-24 — Extracción Sprint 3 (D-21/D-20 y relectura Trello inicial)

- **Método:** spot-check con `openpyxl` sobre `entregables/D-21-release-plan/D-21-release-plan.xlsx` (hoja `Release_Plan` fila Sprint 3 y hoja `Asignacion_HU` 13 filas Sprint 3), `entregables/D-20-product-backlog/D-20-product-backlog.xlsx` (hoja `Product Backlog`) y `entregables/D-23-sprint-backlog-2/D-23-sprint-backlog-2.xlsx` (hojas/encabezados/estilos), más relectura Trello vía MCP (`get_me`, `list_by_board` miembros, `get` tablero, `list_by_board` tarjetas, `list_by_card`/`list_comments`/`list_by_card` miembros por tarjeta afectada) **antes** de cualquier escritura.
- **Fecha:** 2026-12-10 (UTC; tablero `lastActivityAt 2026-12-10T12:44:58.251Z`).
- **Cuenta:** Juan A. Pajuelo Chipana (`juanapajuelochipana`, admin, `ari:cloud:trello::user/6afe71cc42d7c851adbfccc0`).
- **Fuentes:** D-21 XLSX (manda sobre la spec si difiere), D-20 XLSX, descripciones Trello de las 13 tarjetas Sprint 3 y del lote Sprint 2, plantilla D-23 XLSX.
- **Resultado del spot-check:** el objetivo de D-21 coincide literalmente con la spec. El hito de D-21 difiere solo en paráfrasis menor (ver §Discrepancias). Las 13 HU, prioridades, puntos y criterios coinciden entre D-20, D-21 y tarjeta. Encabezados D-23 en `Sprint_Backlog` (fila 1, 14 columnas): `ID_HU | Historia (literal) | Prioridad | Puntos | Criterio de aceptación (literal) | Respaldo (literal) | Tarea 1 Sprint 2 | Tarea 2 Sprint 2 | Tarea 3 Sprint 2 | Responsable titular Sprint 2 | Apoyo | Mecanismo de responsable en Trello (resultado real) | Lista destino / tras relectura | Tarjeta Trello (URL) y resultado de operaciones`. Celda de total D-23: `Sprint_Backlog!D11 =SUM(D2:D10)`; para D-24 la fórmula análoga sobre las 13 filas es `=SUM(D2:D14)`.

## Objetivo e hito D-21 (literales XLSX)

- **Objetivo Sprint 3:** «Completar la operación diaria: mantenimiento completo de catálogo e inventario, seguimiento de la agenda y avisos al usuario cuando su cita es aprobada o cancelada.»
- **Hito (XLSX D-21, `Release_Plan` fila Sprint 3):** «Cambios de catálogo se reflejan en público y admin; al aprobar/cancelar se crea notificación; contador no leídas coincide con bandeja.»
- **Semanas relativas:** 5-6 (DEC-013; sin fechas calendario). **Alcance:** 13 HU, 29 puntos.

## Tabla de las 13 HU (literales)

| ID | Módulo | Rol | Historia | Prioridad | Puntos | Criterio de aceptación | Estado | Respaldo | URL tarjeta |
|---|---|---|---|---|---|---|---|---|---|
| HU-06 | Catálogo e inventario | Administrador | Como administrador quiero mantener un catálogo confiable | Alta | 3 | Altas y cambios validados antes de guardarse | Hecha | ProductoController · pantalla Catálogo (admin) | https://trello.com/c/lWl1BYD0 |
| HU-17 | Catálogo e inventario | Cliente | Como cliente quiero ordenar el catálogo por precio para ajustarme a mi presupuesto | Media | 2 | El orden ascendente/descendente se aplica sobre todo el listado | Hecha | Parámetro sort=price · Productos.jsx | https://trello.com/c/5pPadPXL |
| HU-18 | Catálogo e inventario | Cliente | Como cliente quiero ver el detalle de un producto con su descripción, precio, stock y categoría para decidir la compra | Media | 3 | La ficha muestra descripción, precio, stock y categoría/subcategoría | Hecha* | ProductoDetalle.jsx (carga el catálogo; sin endpoint por id) | https://trello.com/c/7D9kRi1H |
| HU-21 | Catálogo e inventario | Administrador | Como administrador quiero editar un producto (precio, stock, descripción) para mantener los datos al día | Alta | 2 | Los cambios guardados se reflejan en catálogo público y admin | Hecha | PUT /api/productos/{id} | https://trello.com/c/vvAfhJ8Q |
| HU-22 | Catálogo e inventario | Administrador | Como administrador quiero eliminar un producto con confirmación previa para no borrar por accidente | Media | 2 | Sin confirmar no se borra; confirmado, el producto ya no aparece | Hecha | DELETE /api/productos/{id} · ConfirmDialog | https://trello.com/c/FkkvBoia |
| HU-23 | Catálogo e inventario | Administrador | Como administrador quiero buscar y filtrar el inventario por texto, categoría y estado de stock para encontrar un producto | Media | 3 | El listado responde a los tres filtros combinados; sin coincidencias lo indica | Hecha | Filtros en Catalogo.jsx (admin) | https://trello.com/c/NGO4C85c |
| HU-26 | Citas, agenda y disponibilidad | Cliente | Como cliente quiero ver la disponibilidad semanal de un asesor para planear mi visita | Media | 3 | El calendario semanal muestra los días y sus franjas ocupadas/libres | Hecha | GET /api/cita/disponibilidadSemana · CalendarioSemanal | https://trello.com/c/KuFdgyg3 |
| HU-29 | Citas, agenda y disponibilidad | Asesor | Como asesor quiero completar una cita registrando una observación para dejar constancia de lo atendido | Media | 2 | La cita completada guarda la observación ingresada | Hecha | POST /api/cita/completarCita | https://trello.com/c/AvCcnbS2 |
| HU-31 | Citas, agenda y disponibilidad | Administrador o asesor | Como administrador o asesor quiero filtrar la agenda por asesor, cliente y estado para revisar un caso puntual | Media | 2 | El listado responde a los filtros aplicados | Hecha | Parámetros asesorId/clienteId/estado en GET /api/cita | https://trello.com/c/jvWU95Bp |
| HU-32 | Notificaciones | Usuario | Como usuario quiero ver mis notificaciones con el contador de no leídas para enterarme de novedades | Media | 3 | Campana lista mis notificaciones ordenadas por fecha; el contador coincide con las no leídas | Hecha | GET /api/notificaciones · Notificaciones.jsx (front) | https://trello.com/c/lqrGNiBR |
| HU-33 | Notificaciones | Usuario | Como usuario quiero marcar una notificación como leída para mantener al día mi bandeja | Media | 1 | La notificación deja de contar como no leída | Hecha | POST /api/notificaciones/leer (por ID) | https://trello.com/c/DZcaxxMl |
| HU-34 | Notificaciones | Usuario | Como usuario quiero marcar todas mis notificaciones como leídas de una sola vez | Baja | 1 | El contador de no leídas vuelve a cero | Hecha | POST /api/notificaciones/leer (todas) | https://trello.com/c/nLmAiGX2 |
| HU-35 | Notificaciones | Cliente | Como cliente quiero recibir una notificación cuando mi cita es aprobada o cancelada para estar informado | Alta | 2 | Al aprobar/cancelar se crea la notificación al cliente con el motivo | Hecha | CitaService → NotificacionService.crear() | https://trello.com/c/aLTEYRgL |

Total: 13 HU / 29 puntos (suma por fórmula en el XLSX, celda `=SUM(D2:D14)`). HU-18 conserva «Hecha*» tal cual.

## Lote Sprint 2 a mover a «En revisión (Review)» (relectura inicial)

Goal Sprint 2 https://trello.com/c/wF3ZVt7O (sin checklist/comentarios) y 9 HU en «Sprint en curso», cada una con checklist «Tareas Sprint 2» de 3 ítems INCOMPLETE, `member:null`, `due:null`, y 1 comentario de responsable:

| Tarjeta | URL |
|---|---|
| Goal Sprint 2 | https://trello.com/c/wF3ZVt7O |
| HU-03 | https://trello.com/c/zoPCO3LY |
| HU-04 | https://trello.com/c/lVFLhJdX |
| HU-05 | https://trello.com/c/KdH5DavM |
| HU-07 | https://trello.com/c/qFaOA6kw |
| HU-24 | https://trello.com/c/YTe3ZFXN |
| HU-25 | https://trello.com/c/dV8V45x1 |
| HU-27 | https://trello.com/c/2KSFIGlc |
| HU-28 | https://trello.com/c/E8HMcyl1 |
| HU-30 | https://trello.com/c/dPvtsqHr |

## Conteos iniciales (relectura ejecutor)

Product Backlog 25, DoR — Listo para Sprint 0, Sprint en curso 10, En revisión (Review) 12, Terminado (DoD) 0; total 47. Las 13 HU Sprint 3 están en Product Backlog, sin checklist, sin comentarios y sin miembros. No existe tarjeta Goal Sprint 3 (búsqueda sin resultados con ese título exacto).

## §Discrepancias

1. **Watson desactualizado (DEC-023):** el `falta` actual de D-24 en el JSON trae foco «integración de Watson» y el `donde` dice «No existe tablero.», pero el equipo descartó Watson el 2026-12-09 y D-21 asigna el asistente al Sprint 4 (sin Watson); el tablero existe desde D-22. Ninguna HU del asistente (HU-39..45) entra al Sprint 3.
2. **Código corto HU-29:** la spec indica `AvCcnb2`, pero la tarjeta real es `https://trello.com/c/AvCcnbS2` (ARI `…/6b1a248862d3f593122f8520`); `AvCcnb2` no resuelve («This Trello resource could not be found»). Se usa la URL real verificada por búsqueda `HU-29`.
3. **Hito D-21 vs paráfrasis de la spec:** el XLSX dice «al aprobar/cancelar se crea notificación; contador no leídas coincide con bandeja» y la spec parafrasea «al aprobar/cancelar una cita se crea la notificación al cliente; el contador de no leídas coincide con la bandeja». Manda el XLSX para el literal; se registra aquí y no se altera el objetivo, que sí coincide literal.
4. **Tarjeta ↔ XLSX en las 13 HU:** sin discrepancias de prioridad, puntos, criterio ni respaldo (salvo el código HU-29 anterior, que es de la spec, no de la tarjeta).
