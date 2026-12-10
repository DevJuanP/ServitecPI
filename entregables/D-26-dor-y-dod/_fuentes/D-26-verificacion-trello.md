# D-26 — Verificación Trello (DoR/DoD)

Manifiesto de la relectura, las operaciones y la relectura posterior del reflejo en el tablero. El documento normativo es `../D-26-acuerdo-dor-dod.md`; este archivo solo registra el volcado mecánico.

## 1. Método y cuenta

- Cuenta autenticada: Juan A. Pajuelo Chipana (admin del board), vía MCP Trello (Code Mode: `trelloReadBoard`, `trelloReadList`, `trelloReadCard`, `trelloSearch` y, para la fase de escritura, `trelloWriteBoard` y `trelloWriteCard`).
- Board: https://trello.com/b/3WLNFOm8/servitec-proyecto-integrador-02423 — ARI `ari:cloud:trello::board/workspace/6afe72b79deccf9ca3690a71/6b1a16f0fb4f6f131a7ade89`.
- Orden: relectura previa → depósito del documento → operación 1 (descripción del board) → operación 2 (tarjeta-documento) → relectura posterior. Un solo intento por operación; sin reintentos.
- Prohibido y no ejecutado: mover, renombrar, comentar, marcar, archivar o asignar miembro/checklist/due/etiqueta a ninguna tarjeta HU ni Goal; editar las 4 tarjetas Goal; renombrar listas; crear un segundo tablero; crear due, campos personalizados o etiquetas nuevas (`mark_done`/archivar tampoco).

## 2. Baseline del planificador (2026-12-10)

Investigación verificada por el planificador el 2026-12-10 (cuenta Juan A. Pajuelo Chipana, admin; `lastActivityAt` 2026-12-10T13:13:08.859Z):

- Conteos: Product Backlog 0, DoR 0, Sprint en curso 13, En revisión (Review) 36, Terminado (DoD) 0; total 49.
- Miembros (4): Juan A. Pajuelo Chipana, `yaxcallecastillo`, `sebastianegusquiza1` (= Sebastian Francisco Egusquiza Jimenez) y `lonelyglitch_` (no equiparable a Sebastian Alejandro). Sin custom fields (0).
- Descripción literal del board entonces: «Tablero Scrum del proyecto SERVITEC. Curso: PROYECTO INTEGRADOR (02423) — Computación e Informática / Tecnologías de la Información, Sexto ciclo, 2026. Única fecha límite: entrega final (semana siguiente a la creación). Flujo: Product Backlog → DoR → Sprint en curso → En revisión → Terminado (DoD). Repositorio: https://github.com/DevJuanP/SERVITEC-Monorepo»
- Búsquedas exactas «Acuerdo DoR» y «DoR»: 0 resultados. No existe tarjeta D-26 previa.
- Listas (ARI, prefijo `ari:cloud:trello::list/workspace/6afe72b79deccf9ca3690a71/`): Product Backlog `6b1a16f3a1f6c5fa6258691a`; DoR — Listo para Sprint `6b1a16f4e85d41ff069eac6c`; Sprint en curso `6b1a16f4fe4f602e51ef1641`; En revisión (Review) `6b1a16f571a7288e16c28e53`; Terminado (DoD) `6b1a16f6d36f497158166a8e`.

## 3. Relectura del ejecutor antes de escribir

- Fecha UTC de la relectura: 2026-12-10T13:23:41.854Z (conteos) — misma sesión que la lectura del board.
- Board (`trelloReadBoard` get): nombre «SERVITEC — Proyecto Integrador (02423)», `lastActivityAt` 2026-12-10T13:13:08.859Z, URL https://trello.com/b/3WLNFOm8/servitec-proyecto-integrador-02423. Las 5 listas coinciden en ARI y nombre con la baseline del §2.
- Descripción vigente (literal, íntegra): «Tablero Scrum del proyecto SERVITEC. Curso: PROYECTO INTEGRADOR (02423) — Computación e Informática / Tecnologías de la Información, Sexto ciclo, 2026. Única fecha límite: entrega final (semana siguiente a la creación). Flujo: Product Backlog → DoR → Sprint en curso → En revisión → Terminado (DoD). Repositorio: https://github.com/DevJuanP/SERVITEC-Monorepo» — idéntica a la baseline; no difiere.
- Conteos (`trelloReadCard` list_by_board, agrupados por lista): Product Backlog 0, DoR — Listo para Sprint 0, Sprint en curso 13, En revisión (Review) 36, Terminado (DoD) 0; **total 49**. Coinciden con la baseline.
- Búsqueda de título exacto (`trelloSearch` search_cards, acotada al board): «D-26 — Acuerdo DoR y DoD vigente» → 0 tarjetas; «Acuerdo DoR» → 0 tarjetas. No hay tarjeta D-26 preexistente.
- JSON confirmado antes de escribir: D-20 `hecho`; D-26 `falta` con `falta: "Redactar ambos acuerdos y reflejarlos en el tablero."` y `donde: "No están definidos."` — coincide con la spec (sin divergencia del árbol).

## 4. Resultados por operación

Dos operaciones especificadas, en orden, un intento cada una, sin reintentos. Existía ausencia confirmada del título exacto (§3), por lo que la operación 2 procedía como creación.

| Op | Operación | Resultado | Detalle / error exacto |
|---|---|---|---|
| Op1 | `trelloWriteBoard` update de la descripción del board (ARI del board, `desc` = texto vigente íntegro + párrafo del acuerdo) | **No ejecutada** | Error exacto de validación de schema/enum de la acción (fallo puntual específico; no se creó un segundo tablero): `Invalid arguments for tool "trello_trelloWriteBoard": - action: Expected "create"` — el enum de `action` de `trelloWriteBoard` solo admite `"create"`; la acción `"update"` no está habilitada en runtime. Sin reintento; se continuó con Op2. |
| Op2 | `trelloWriteCard` create en la lista DoR (ARI `…/6b1a16f4e85d41ff069eac6c`), pos `top`, sin due/miembros/etiquetas/checklist | **Sí ejecutada** | Tarjeta creada: «D-26 — Acuerdo DoR y DoD vigente (documento; no es HU)», ARI `ari:cloud:trello::card/workspace/6afe72b79deccf9ca3690a71/6b1aa803095f72f9aee28aea`, https://trello.com/c/D8IPAasg/50-d-26-acuerdo-dor-y-dod-vigente-documento-no-es-hu |

Ninguna tarjeta HU ni Goal se movió, renombró, comentó, marcó, archivó ni recibió miembro/checklist/due/etiqueta; no se editaron las 4 tarjetas Goal; no se renombraron listas; no se creó un segundo tablero.

Mecanismo no disponible declarado (no simulado): `trelloWriteList` solo renombra listas (create/update/archive/move); no existe descripción de lista vía MCP, por lo que el reflejo «en la lista DoR» no se intentó por esa vía.

## 5. Relectura posterior

- Fecha UTC: 2026-12-10T13:24:23.195Z.
- Descripción del board: **el anexo NO está presente** (búsqueda de «Acuerdo DoR/DoD vigente (D-26» → ausente). El texto sigue siendo el vigente íntegro del §3, sin sobrescrituras. Confirma el «No ejecutada» de Op1.
- Tarjeta-documento (`trelloReadCard` get sobre el ARI creado): nombre exacto «D-26 — Acuerdo DoR y DoD vigente (documento; no es HU)», lista «DoR — Listo para Sprint», URL https://trello.com/c/D8IPAasg/50-d-26-acuerdo-dor-y-dod-vigente-documento-no-es-hu, descripción íntegra §10/Op2 de la spec depositada literal, `due.date` null, `members` [], `labels` [], `checklists` [] (sin checklist, miembros, due ni etiquetas), `complete` false. No es una HU ni suma puntos.
- Conteos reales después: Product Backlog 0, DoR — Listo para Sprint 1, Sprint en curso 13, En revisión (Review) 36, Terminado (DoD) 0; **total 50**. Antes: 0/0/13/36/0, total 49. Esperado si todo Sí: 0/1/13/36/0, total 50 — coincide en conteos pese al «No» de Op1, porque la única tarjeta nueva es la documento.

## 6. Incidencias e identidades

- Op1: fallo puntual específico de schema/enum (`action: Expected "create"` para `"update"`), registrado con el error exacto en §4; no genérico de conexión/auth, por lo que no detuvo Op2. Nunca se invocó `create` (habría sido un segundo tablero, prohibido). Sin reintento.
- Op2: ejecutada al primer intento, verificada por relectura (§5).
- Identidades: `lonelyglitch_` no fue equiparado a Sebastian Alejandro (solo consta como miembro del board en la baseline); el titular Sebastian F. es `sebastianegusquiza1`. En D-26 no se asignó ningún miembro: la tarjeta-documento se creó sin miembros, y no se registraron responsable por comentario ni ninguno en HU alguna.
- `add_member`/`memberId` no fueron reintentados en D-26 por no usarse en esta corrida (mecanismos ya rechazados en D-22/D-23, DEC-027/DEC-034).
- Miembro de HU-01 intacto: ninguna tarjeta HU fue editada (§4).
- Shell: los comandos `git status`/`git branch` fueron denegados al inicio con el error exacto `Permission denied: shell` (dos intentos simples, sin encadenar); la rama se confirmó leyendo `.git/HEAD` → `ref: refs/heads/entregable/D-26-dor-y-dod`. Las denegaciones posteriores de regeneración/commit, si las hay, se declaran en el reporte al orquestador sin simular su ejecución (patrón DEC-006).
