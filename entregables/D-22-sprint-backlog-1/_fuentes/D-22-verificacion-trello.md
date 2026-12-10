# D-22 — Verificación Trello (manifiesto)

## 1. Método y cuenta

Relectura y escritura vía herramientas MCP de Trello (`trelloReadBoard`, `trelloReadCard`, `trelloReadMember`, `trelloReadList`, `trelloReadChecklist`, `trelloWriteChecklist`, `trelloWriteCard`) en la sesión del ejecutor, 2026-12-10. Cuenta autenticada: Juan A. Pajuelo Chipana (`juanapajuelochipana`, sin correo en este registro), admin del tablero. Tablero: «SERVITEC — Proyecto Integrador (02423)», https://trello.com/b/3WLNFOm8/servitec-proyecto-integrador-02423, shortLink `3WLNFOm8`. Acción de referencia MCP: board `get` por URL, cards `list_by_board`, members `list_by_board`, `get_me`; escritura: checklist `create`/`add_item`, card `move`/`add_comment`/`create`, e intento de `add_member`.

## 2. Baseline del planificador (2026-12-10, antes de esta corrida)

45 tarjetas: Product Backlog 44, DoR — Listo para Sprint 1, Sprint en curso 0, En revisión (Review) 0, Terminado (DoD) 0. Las 11 del Sprint 1: HU-01 en DoR; HU-02, HU-08, HU-09, HU-10, HU-11, HU-12, HU-15, HU-16, HU-19 y HU-20 en Product Backlog. Checklists 0 en las 11. Miembros en tarjeta: 0 en 10; HU-01 con 1 miembro preexistente (Yax Calle castillo) + etiqueta verde sin nombre. Custom fields: ninguno. Etiquetas del tablero: 6 sin nombre.

## 3. Relectura del ejecutor (antes, 2026-12-10T12:34:33+00:00 aprox.)

Coincide con el baseline: Product Backlog 44, DoR 1 (HU-01), Sprint en curso 0, En revisión 0, Terminado 0; 45 tarjetas. Por HU: HU-01 https://trello.com/c/3kY8D5XM (DoR, miembro Yax Calle castillo, sin checklist); HU-02 https://trello.com/c/rUaMWSqq, HU-08 https://trello.com/c/glcaQd3a, HU-09 https://trello.com/c/ObohBkCN, HU-10 https://trello.com/c/GzXD0tFJ, HU-11 https://trello.com/c/uEGH0OOz, HU-12 https://trello.com/c/qH6IxbLB, HU-15 https://trello.com/c/57usSkrV, HU-16 https://trello.com/c/gcuDj54e, HU-19 https://trello.com/c/kPOD0Wlz, HU-20 https://trello.com/c/2rqaBdp6 (todas en Product Backlog, sin miembros ni checklists). Sin tarjeta Goal previa con el título exacto de la spec.

## 4. Resultado por operación por HU (esta corrida)

| HU | Movida a «Sprint en curso» | Checklist «Tareas Sprint 1» (3 ítems, sin marcar) | Responsable |
|---|---|---|---|
| HU-01 | Sí | Creada (id 6b1a9c16b3ccaa285cbbeba5) | No ejecutado: `trelloWriteCard` rechaza la acción `add_member` (enum MCP sin esa acción: «Invalid enum value … received 'add_member'»). Miembro preexistente Yax Calle castillo se conserva, distinto del titular Juan. |
| HU-02 | Sí | Creada | Comentario añadido con el responsable del plan (Sebastian Alejandro Alegria Quispe); sin asignación a LonelyGlitch_. |
| HU-08 | Sí | Creada | No ejecutado: mismo rechazo de `add_member` (titular Juan). |
| HU-09 | Sí | Creada | Comentario añadido con el responsable del plan (Sebastian Alejandro Alegria Quispe). |
| HU-10 | Sí | Creada | No ejecutado: mismo rechazo de `add_member` (titular Juan). |
| HU-11 | Sí | Creada | No ejecutado: mismo rechazo de `add_member` (titular Juan). |
| HU-12 | Sí | Creada | No ejecutado: mismo rechazo de `add_member` (titular Juan). |
| HU-15 | Sí | Creada | No ejecutado: mismo rechazo de `add_member` (titular Juan). |
| HU-16 | Sí | Creada | Comentario añadido con el responsable del plan (Sebastian Alejandro Alegria Quispe). |
| HU-19 | Sí | Creada | No ejecutado: mismo rechazo de `add_member` (titular Juan). |
| HU-20 | Sí | Creada | No ejecutado: mismo rechazo de `add_member` (titular Juan). |

Tarjeta Goal: creada sí, en «Sprint en curso» en posición top, https://trello.com/c/ycIfs1Qs (sin puntos, no es HU). No se crearon tarjetas HU (ninguna ausente en la relectura). No se renombraron listas ni títulos, sin due dates, sin custom fields, sin mover a Review/Terminado y sin marcar completado. Mini-DoR provisional (historia+puntos+prioridad+criterio+respaldo+responsable+tareas); D-26 sigue pendiente, sin afirmar DoR formal.

## 5. Post-lectura (2026-12-10)

Conteos después: Product Backlog 34, DoR — Listo para Sprint 0, Sprint en curso 12 (11 HU + Goal), En revisión (Review) 0, Terminado (DoD) 0. Total 46 tarjetas (45 + Goal). Las 11 HU en «Sprint en curso», cada una con checklist «Tareas Sprint 1» de 3 ítems sin marcar (verificado con `trelloReadChecklist list_by_card` por tarjeta) y URL corta conservada (§3). HU-01 conserva a Yax Calle castillo como miembro preexistente, distinto del titular del plan. HU-02, HU-09 y HU-16 llevan el comentario de responsable; las HU de Juan quedan sin miembro asignado en Trello por el rechazo de `add_member` (§4), con el responsable titular registrado en el XLSX.

## 6. Incidencias

- Oscar no es miembro del tablero (board members verificados: Juan A. Pajuelo Chipana admin; Yax Calle castillo; Sebastian Egusquiza `sebastianegusquiza1`; LonelyGlitch_).
- LonelyGlitch_ es identidad no verificada: no se equiparó a Sebastian Alejandro Alegria Quispe ni a nadie; por eso HU-02/HU-09/HU-16 recibieron comentario en vez de asignación.
- Miembro preexistente en HU-01 (Yax Calle castillo) + etiqueta verde sin nombre: conservados, registrados como distintos del titular.
- `add_member` no está en el enum de acciones de `trelloWriteCard` del MCP disponible: las asignaciones de miembro a Juan (HU-01, HU-08, HU-10, HU-11, HU-12, HU-15, HU-19, HU-20) quedaron «No ejecutado» con el error exacto en §4; el resto de operaciones de escritura sí se ejecutó (la primera escritura, checklist de HU-01, tuvo éxito, por lo que no aplica el fallback total de la spec).
- Custom fields del tablero: 0. Etiquetas: 6 sin nombre (solo la verde con 1 uso, en HU-01), no tratadas como significativas.
