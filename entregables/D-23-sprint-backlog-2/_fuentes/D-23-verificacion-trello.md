# D-23 — Verificación Trello (manifiesto)

## 1. Método y cuenta

Relectura y escritura vía herramientas MCP de Trello (`trelloReadMember get_me/list_by_board`, `trelloReadBoard get`, `trelloReadCard list_by_board/list_comments`, `trelloReadChecklist list_by_card`, `trelloSearch search_cards`, `trelloWriteChecklist create/add_item`, `trelloWriteCard move/add_comment/create`) a través de Code Mode (`search`/`execute`), 2026-12-10. Cuenta autenticada: Juan A. Pajuelo Chipana (`juanapajuelochipana`, ARI `ari:cloud:trello::user/6afe71cc42d7c851adbfccc0`, admin). Tablero: «SERVITEC — Proyecto Integrador (02423)», https://trello.com/b/3WLNFOm8/servitec-proyecto-integrador-02423, ARI `ari:cloud:trello::board/workspace/6afe72b79deccf9ca3690a71/6b1a16f0fb4f6f131a7ade89`, lastActivity antes `2026-12-10T12:34:18.122Z`.

Nota de método (spec): `list_by_board` devuelve checklists embebidas vacías `[]`; la verificación válida de checklist es `trelloReadChecklist list_by_card` por tarjeta — aplicada en pre- y post-lectura de las 21 tarjetas afectadas + Goal Sprint 2.

## 2. Baseline del planificador (2026-12-10 ~12:40 UTC)

Product Backlog 34, DoR 0, Sprint en curso 12, En revisión 0, Terminado 0; total 46. Miembros (4): Juan (admin), Yax Calle castillo, Sebastian Egusquiza (= Sebastian F.), LonelyGlitch_ (no verificable, no equiparado a Sebastian Alejandro).

## 3. Relectura del ejecutor antes (2026-12-10, ~12:44Z; manda sobre el baseline)

Coincide con el baseline: Product Backlog 34, DoR 0, Sprint en curso 12, En revisión 0, Terminado 0; 46 tarjetas.

- Sprint en curso (12): Goal Sprint 1 (https://trello.com/c/ycIfs1Qs) + HU-01, HU-02, HU-08, HU-09, HU-10, HU-11, HU-12, HU-15, HU-16, HU-19, HU-20, cada HU con checklist «Tareas Sprint 1» de 3 ítems sin marcar (verificado por `list_by_card` en las 11). HU-01 conserva miembro preexistente Yax Calle castillo y etiqueta verde. Sin Goal Sprint 2 previa (búsqueda sin resultados).
- Las 9 HU Sprint 2 en Product Backlog, sin checklist, sin comentarios, sin miembros (verificado por tarjeta). Descripciones con historia/módulo/prioridad/puntos/estado/criterio/respaldo coincidentes con la extracción (`_fuentes/D-23-extraccion-sprint2-D21-D20.md`).
- Miembros del tablero (4): Juan A. Pajuelo Chipana (admin), Yax Calle castillo, Sebastian Egusquiza (`sebastianegusquiza1`), LonelyGlitch_ (`lonelyglitch_`).

## 4. Resultados por operación (un intento por operación, sin reintentos)

### 4.1 Lote Sprint 1 → «En revisión (Review)» (12 movimientos, DEC-018)

Goal Sprint 1 (ycIfs1Qs), HU-01 (3kY8D5XM), HU-02 (rUaMWSqq), HU-08 (glcaQd3a), HU-09 (ObohBkCN), HU-10 (GzXD0tFJ), HU-11 (uEGH0OOz), HU-12 (qH6IxbLB), HU-15 (57usSkrV), HU-16 (gcuDj54e), HU-19 (kPOD0Wlz), HU-20 (2rqaBdp6): **Sí ejecutado** en los 12 (un intento cada uno, 12:44:07–12:44:14Z). Ninguna estaba ya en Review en la pre-lectura. Sin mark_done, sin archivo, sin borrar checklist ni miembro/etiqueta de HU-01. No se afirma Review celebrada ni DoD cumplido (D-26/D-27/D-28 pendientes).

### 4.2 Sprint 2 por HU: checklist «Tareas Sprint 2» + responsable + movimiento

| HU | Checklist (3 ítems sin marcar) | Responsable en Trello | Movida a «Sprint en curso» |
|---|---|---|---|
| HU-03 | Sí, creada (ARI checklist …/6b1a9ea23bec68bfb9e4270d) | Comentario fallback Juan (ver §5); intento memberId en ítem 1 rechazado | Sí |
| HU-04 | Sí, creada | Comentario Sebastian Alejandro (spec, sin intento de miembro) | Sí |
| HU-05 | Sí, creada | Comentario fallback Juan | Sí |
| HU-07 | Sí, creada | Comentario fallback Juan | Sí |
| HU-24 | Sí, creada | Comentario fallback Juan | Sí |
| HU-25 | Sí, creada | Comentario fallback Juan | Sí |
| HU-27 | Sí, creada | Comentario fallback Juan | Sí |
| HU-28 | Sí, creada | Comentario fallback Juan | Sí |
| HU-30 | Sí, creada | Comentario Sebastian Alejandro | Sí |

Ninguna tarjeta Sprint 2 ausente ni duplicada en la pre-lectura; no se crearon tarjetas HU. Operaciones independientes sin fallos salvo el intento `memberId` de HU-03 (§5).

### 4.3 Goal Sprint 2

Creada (no existía título exacto): «Sprint 2 — Goal: flujo principal de citas sin solapamientos (27 pts, semanas relativas 3-4)», https://trello.com/c/wF3ZVt7O, en «Sprint en curso» posición top, sin puntos/checklist/due date.

## 5. Incidencia mecanismo de responsable (DEC-021)

- Único intento con `trelloWriteChecklist add_item` + `memberId=ari:cloud:trello::user/6afe71cc42d7c851adbfccc0` en HU-03 ítem 1: **rechazado** con error exacto: `Error: {"error":true,"message":"trelloWriteChecklist \"add_item\" args \"due\"/\"memberId\" are not enabled"}`.
- El ítem 1 se creó **una sola vez** sin `memberId` (única creación efectiva, sin bucle). El mecanismo para esta y las demás HU de titular Juan pasó a comentario fallback de la spec; los ítems de Juan no llevan miembro (relectura posterior: `member: null` en todos).
- Sebastian Alejandro (HU-04, HU-30): comentario sin intento de miembro, según spec.
- **Nunca se intentó ni se afirma asignación de miembro de tarjeta** (`trelloWriteCard` sin `add_member` en su enum).

## 6. Post-lectura (reverificación, 2026-12-10)

Conteos reales: Product Backlog **25**, DoR **0**, Sprint en curso **10** (9 HU Sprint 2 + Goal Sprint 2), En revisión (Review) **12** (11 HU Sprint 1 + Goal Sprint 1), Terminado **0**. Total **47**. Coinciden con los esperados si todo Sí (25/0/10/12/0=47).

Verificado por tarjeta (`list_by_card`): las 9 HU Sprint 2 en «Sprint en curso» con checklist «Tareas Sprint 2» de 3 ítems sin marcar, sin miembros de tarjeta, con el comentario de responsable correspondiente. HU-01 conserva a Yax Calle castillo y su checklist «Tareas Sprint 1». Goal Sprint 2 (wF3ZVt7O) en «Sprint en curso».

## 7. Incidencias e identidades

- LonelyGlitch_ (`lonelyglitch_`): identidad Trello no verificable; **no equiparada** a Sebastian Alejandro Alegria Quispe. Por eso HU-04/HU-30 llevan comentario («asignar cuando Sebastian F. confirme la cuenta»).
- Sebastian Egusquiza (`sebastianegusquiza1`) = Sebastian F., operador/titular del plan, nunca titular de desarrollo Sprint 2.
- Miembro HU-01 (Yax Calle castillo) y etiqueta verde: conservados, distintos del titular del plan.
- Sin due dates, custom fields, etiquetas nuevas, renombrados, archivado ni mark_done en esta corrida.
