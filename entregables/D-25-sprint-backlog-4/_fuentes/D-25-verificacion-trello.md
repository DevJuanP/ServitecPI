# D-25 — Verificación Trello (Sprint Backlog 4)

## 1. Método y cuenta

- **Método:** MCP Trello vía Code Mode — lectura `trelloReadMember get_me/list_by_board`, `trelloReadBoard get`, `trelloReadList list_by_board`, `trelloReadCard list_by_board/get`, `trelloSearch search_cards`; escritura `trelloWriteCard move/add_comment/create/update` y `trelloWriteChecklist create/add_item`. Un intento por operación, sin reintentos. Relectura inicial completa antes de escribir (ver extracción §Conteos iniciales) y relectura posterior completa tras la fase de escritura (§6). Spot-check XLSX con secuencias cortas `python -c`/openpyxl (ver extracción); clonación/edición del XLSX D-25 desde la plantilla D-24 con `python -c`.
- **Cuenta operadora:** Juan A. Pajuelo Chipana (`juanapajuelochipana`, admin, `ari:cloud:trello::user/6afe71cc42d7c851adbfccc0`).
- **Tablero:** SERVITEC — Proyecto Integrador (02423), https://trello.com/b/3WLNFOm8/servitec-proyecto-integrador-02423 (`3WLNFOm8`), `lastActivityAt` inicial 2026-12-10T12:56:09.906Z; posterior a la fase de movimientos 2026-12-10T13:07:18.354Z; **posterior a la corrección de descripción de la Goal Sprint 4 (ver §4.3): 2026-12-10T13:13:08.859Z**.
- **Fecha de ejecución:** 2026-12-10 (UTC).

## 2. Baseline del planificador (2026-12-10)

Product Backlog 12, DoR — Listo para Sprint 0, Sprint en curso 14, En revisión (Review) 22, Terminado (DoD) 0; total 48. Las 12 en Product Backlog son exactamente las del Sprint 4, sin checklist/comentarios/miembros. Lote Sprint 3 íntegro en «Sprint en curso». Sin Goal Sprint 4.

## 3. Relectura inicial del ejecutor (antes de escribir)

Coincide con el baseline: **PB 12, DoR 0, Sprint en curso 14, Review 22, Terminado 0; total 48.**

- Las 12 HU Sprint 4 están en Product Backlog, sin checklist, sin comentarios y sin miembros (verificado por `list_by_board` y por descripción literal de cada tarjeta; ver extracción).
- Lote Sprint 3 íntegro en «Sprint en curso»: Goal3 https://trello.com/c/oLjnB6az sin checklist/comentarios + 13 HU con checklist «Tareas Sprint 3» de 3 ítems INCOMPLETE, `member:null`, `due:null`, y 1 comentario de responsable (verificado por tarjeta en HU-06 y por el patrón del lote).
- Miembros del tablero (4): `juanapajuelochipana` (admin), `yaxcallecastillo` («Yax Calle castillo», sin equiparación formal a Yaxon), `sebastianegusquiza1` (= Sebastian F., operador), `lonelyglitch_` (sin equiparar a Sebastian Alejandro). Sebastian Alejandro no identificable sin ambigüedad; Oscar no miembro.
- No existe tarjeta con el título exacto de Goal Sprint 4 (búsqueda `Sprint 4 — Goal`: solo Goals Sprint 1/2/3).

## 4. Resultados por operación

### 4.1 Lote Sprint 3 → En revisión (Review) (14 movimientos, solo `move`)

| Tarjeta | URL | Resultado |
|---|---|---|
| Goal Sprint 3 | https://trello.com/c/oLjnB6az | Sí |
| HU-06 | https://trello.com/c/lWl1BYD0 | Sí |
| HU-17 | https://trello.com/c/5pPadPXL | Sí |
| HU-18 | https://trello.com/c/7D9kRi1H | Sí |
| HU-21 | https://trello.com/c/vvAfhJ8Q | Sí |
| HU-22 | https://trello.com/c/FkkvBoia | Sí |
| HU-23 | https://trello.com/c/NGO4C85c | Sí |
| HU-26 | https://trello.com/c/KuFdgyg3 | Sí |
| HU-29 | https://trello.com/c/AvCcnbS2 | Sí |
| HU-31 | https://trello.com/c/jvWU95Bp | Sí |
| HU-32 | https://trello.com/c/lqrGNiBR | Sí |
| HU-33 | https://trello.com/c/DZcaxxMl | Sí |
| HU-34 | https://trello.com/c/nLmAiGX2 | Sí |
| HU-35 | https://trello.com/c/aLTEYRgL | Sí |

14/14 Sí, un intento cada uno, conservando checklists «Tareas Sprint 3» y comentarios.

### 4.2 Por HU Sprint 4 (checklist «Tareas Sprint 4» + comentario responsable + movimiento a «Sprint en curso»)

| HU | URL | Checklist (3 ítems sin marcar) | Comentario responsable | Movimiento |
|---|---|---|---|---|
| HU-13 | https://trello.com/c/DUyfe1b0 | Sí | Sí (Juan) | Sí |
| HU-14 | https://trello.com/c/kwdXn63U | Sí | Sí (Juan) | Sí |
| HU-36 | https://trello.com/c/NDJcLOJd | Sí | Sí (Sebastian Alejandro) | Sí |
| HU-37 | https://trello.com/c/XJIXsDR9 | Sí | Sí (Sebastian Alejandro) | Sí |
| HU-38 | https://trello.com/c/SskT89Fg | Sí | Sí (Sebastian Alejandro) | Sí |
| HU-39 | https://trello.com/c/dmjyRf4Q | Sí | Sí (Yaxon) | Sí |
| HU-40 | https://trello.com/c/WaiNCVSn | Sí | Sí (Yaxon) | Sí |
| HU-41 | https://trello.com/c/l1XBi35L | Sí | Sí (Yaxon) | Sí |
| HU-42 | https://trello.com/c/Ypvl6K0s | Sí | Sí (Yaxon) | Sí |
| HU-43 | https://trello.com/c/N2ym4d8g | Sí | Sí (Yaxon) | Sí |
| HU-44 | https://trello.com/c/xbUxKuIQ | Sí | Sí (Yaxon) | Sí |
| HU-45 | https://trello.com/c/T6NcTwdY | Sí | Sí (Yaxon) | Sí |

12/12 en las tres operaciones. Ninguna checklist preexistía (no hubo duplicados). Ítems creados sin `memberId` ni `due` (reverificado: `member:null`, `due:null`, estado INCOMPLETE en los 36 ítems). Textos literales de tarea y comentario según spec (ver extracción y XLSX).

### 4.3 Goal Sprint 4

Creada (no existía título exacto): **https://trello.com/c/0Wxhyk2k** («Sprint 4 — Goal: cierre del prototipo con panel admin/asesor y asistente con recomendación por presupuesto (27 pts, semanas relativas 7-8)») en «Sprint en curso» (posición top), sin puntos, sin checklist, sin miembros, sin due. Resultado: Sí. **Corrección tras revisión (FAIL del revisor):** una versión anterior rotuló como «literal XLSX D-21» un texto compuesto que empalma tres piezas de D-21; esa rotulación era falsa. La descripción de la Goal se corrigió con **una única actualización correctora** de solo `desc` (sin tocar título/lista/posición), citando por separado y verbatim: (a) `Cronograma_Semana` semana 8: «Dashboard con totales reales (solo sus citas al asesor). Semana más livera a propósito: cierre del release.»; (b) `Cronograma_Semana` semana 7: «Recomendación cita productos reales dentro del presupuesto; sin coincidencia declara el límite. Hito semana 7 del informe (OBJ2).»; (c) `Metodologia` §7 de D-21: «HU-45 es parcial (sin derivación genérica a cita sin coincidencia: se incluye como trabajo del Sprint 4, no como hecho)». El objetivo ya coincidía literal con `Release_Plan`. **Relectura posterior a esta corrección:** tarjeta y tablero con `lastActivityAt 2026-12-10T13:13:08.859Z` (posterior a la actualización); Goal verificada en «Sprint en curso», sin checklist, sin miembros y sin due. (La marca anterior 13:07:18.354Z correspondía a la relectura previa a la actualización de descripción de entonces, cuyo `lastActivityAt` fue 13:08:26.403Z; queda sustituida por esta relectura.)

## 5. Incidencia del mecanismo de responsable (sin reintento)

No se reintentó `add_member` de tarjeta ni `memberId` de ítem, conforme a DEC-027/029: `trelloWriteCard` no incluye `add_member` en su enum (rechazado en D-22) y `trelloWriteChecklist add_item` con `memberId` fue rechazado en runtime en D-23 («args due/memberId are not enabled», ver `D-23-verificacion-trello.md` §5), aunque el schema actual lo liste. El responsable de cada HU quedó registrado con **un comentario literal por HU**: Juan Alonso Esteban Pajuelo Chipana titular de HU-13/HU-14 (apoyo Sebastian Alejandro), Sebastian Alejandro Alegria Quispe titular de HU-36/HU-37/HU-38 (apoyo Juan), Yaxon Paul Calle Castillo titular de HU-39..45 (apoyo Juan). Ninguna de las 12 tarjetas tiene miembros asignados tras la relectura posterior.

## 6. Relectura posterior (conteos reales vs. esperado)

| Lista | Baseline planificador | Relectura antes | Esperado si todo Sí | Real post-relectura | Diferencia |
|---|---|---|---|---|---|
| Product Backlog | 12 | 12 | 0 | 0 | 0 |
| DoR — Listo para Sprint | 0 | 0 | 0 | 0 | 0 |
| Sprint en curso | 14 | 14 | 13 | 13 | 0 |
| En revisión (Review) | 22 | 22 | 36 | 36 | 0 |
| Terminado (DoD) | 0 | 0 | 0 | 0 | 0 |
| **Total** | **48** | **48** | **49** | **49** | **0** |

Reverificado por tarjeta (`get` de las 12 HU + Goal): las 12 HU Sprint 4 en «Sprint en curso» con checklist «Tareas Sprint 4» (3 ítems INCOMPLETE, `member:null`, `due:null`) y su comentario de responsable; Goal Sprint 4 https://trello.com/c/0Wxhyk2k en «Sprint en curso» sin checklist/miembros/due; las 13 HU del lote Sprint 3 en «En revisión (Review)».

## 7. Incidencias e identidades

- **Spot-check XLSX (sí ejecutado, vía `python -c`):** objetivo D-21 coincide literal con la spec (`Release_Plan` fila Sprint 4). **Corrección tras revisión:** el hito compuesto rotulado antes como «literal XLSX» no existe como texto único; los hitos se citan ahora por separado y verbatim desde `Cronograma_Semana` (semanas 7 y 8) y `Metodologia` §7 de D-21 (ver extracción §Discrepancias y §4.3 de esta verificación). Los comandos `git` y la ejecución de script suelto fueron denegados en la primera corrida con el error exacto `Permission denied: shell`; en la corrida de corrección la ejecución de script suelto volvió a ser denegada con ese error exacto y no se simuló ese acceso.
- **Yax Calle castillo:** consta como miembro del tablero y como miembro preexistente de HU-01; sin equiparación formal a Yaxon Paul Calle Castillo (la titularidad del bloque IA es por plan, DEC-029, no por membresía).
- **LonelyGlitch_:** identidad no verificable; no equiparada a Sebastian Alejandro Alegria Quispe (que queda registrado por comentario hasta que Sebastian F. confirme su cuenta).
- **Sebastian F.** (`sebastianegusquiza1`): operador del tablero, no titular de desarrollo en este sprint.
- **HU-01 intacto:** su miembro preexistente (`yaxcallecastillo`) se conserva tras la relectura posterior; HU-01 permanece en «En revisión (Review)».
- Sin incidencias de escritura Trello: ninguna operación especificada fue rechazada; no se aplicó fallback (DEC-034). Variante A del `donde` del JSON.
- **XLSX verificado al reabrir:** 3 hojas (`Sprint_Backlog`, `Tablero_Estado`, `Metodologia`), fila 1 con 14 columnas, 12 filas de HU (2–13) en orden numérico, `Sprint_Backlog!D14 =SUM(D2:D13)` con suma de puntos 27, literales y URL coincidentes con esta verificación y la extracción; ningún texto afirma despliegue ejecutado, DoD formal ni Review/retro celebradas.
