# D-24 — Verificación Trello (Sprint Backlog 3)

## 1. Método y cuenta

- **Método:** MCP Trello vía Code Mode — lectura `trelloReadMember get_me/list_by_board/list_by_card`, `trelloReadBoard get`, `trelloReadCard list_by_board/list_comments`, `trelloReadChecklist list_by_card`, `trelloSearch search_cards`; escritura `trelloWriteCard move/add_comment/create` y `trelloWriteChecklist create/add_item`. Un intento por operación, sin reintentos. Relectura inicial completa antes de escribir (ver §3) y relectura posterior completa tras la fase de escritura (§6).
- **Cuenta operadora:** Juan A. Pajuelo Chipana (`juanapajuelochipana`, admin, `ari:cloud:trello::user/6afe71cc42d7c851adbfccc0`).
- **Tablero:** SERVITEC — Proyecto Integrador (02423), https://trello.com/b/3WLNFOm8/servitec-proyecto-integrador-02423 (`3WLNFOm8`), `lastActivityAt` inicial 2026-12-10T12:44:58.251Z.
- **Fecha de ejecución:** 2026-12-10 (UTC; movimientos del lote Sprint 2 ≈12:55:05–12:55:11Z).

## 2. Baseline del planificador (2026-12-10)

Product Backlog 25, DoR — Listo para Sprint 0, Sprint en curso 10, En revisión (Review) 12, Terminado (DoD) 0; total 47. Las 13 HU Sprint 3 en Product Backlog sin checklist/comentarios/miembros; sin Goal Sprint 3.

## 3. Relectura inicial del ejecutor (antes de escribir)

Coincide con el baseline: **PB 25, DoR 0, Sprint en curso 10, Review 12, Terminado 0; total 47.**

- Las 13 HU Sprint 3 están en Product Backlog, sin checklist, sin comentarios y sin miembros (verificado por tarjeta; HU-29 con URL real https://trello.com/c/AvCcnbS2 — la spec traía `AvCcnb2`, que no resuelve; ver extracción §Discrepancias).
- Lote Sprint 2 íntegro en «Sprint en curso»: Goal2 https://trello.com/c/wF3ZVt7O sin checklist/comentarios + 9 HU (HU-03, HU-04, HU-05, HU-07, HU-24, HU-25, HU-27, HU-28, HU-30) con checklist «Tareas Sprint 2» de 3 ítems INCOMPLETE, `member:null`, `due:null`, y 1 comentario de responsable cada una.
- Miembros del tablero (4): `juanapajuelochipana` (admin), `yaxcallecastillo`, `sebastianegusquiza1` (= Sebastian F.), `lonelyglitch_` (identidad no verificable; no equiparada a Sebastian Alejandro).
- No existe tarjeta con el título exacto de Goal Sprint 3.

## 4. Resultados por operación

### 4.1 Lote Sprint 2 → En revisión (Review) (10 movimientos, solo `move`)

| Tarjeta | URL | Resultado |
|---|---|---|
| Goal Sprint 2 | https://trello.com/c/wF3ZVt7O | Sí |
| HU-03 | https://trello.com/c/zoPCO3LY | Sí |
| HU-04 | https://trello.com/c/lVFLhJdX | Sí |
| HU-05 | https://trello.com/c/KdH5DavM | Sí |
| HU-07 | https://trello.com/c/qFaOA6kw | Sí |
| HU-24 | https://trello.com/c/YTe3ZFXN | Sí |
| HU-25 | https://trello.com/c/dV8V45x1 | Sí |
| HU-27 | https://trello.com/c/2KSFIGlc | Sí |
| HU-28 | https://trello.com/c/E8HMcyl1 | Sí |
| HU-30 | https://trello.com/c/dPvtsqHr | Sí |

10/10 Sí, un intento cada uno, conservando checklists «Tareas Sprint 2» y comentarios (reverificado en §6).

### 4.2 Por HU Sprint 3 (checklist «Tareas Sprint 3» + comentario responsable + movimiento a «Sprint en curso»)

| HU | URL | Checklist (3 ítems sin marcar) | Comentario responsable | Movimiento |
|---|---|---|---|---|
| HU-06 | https://trello.com/c/lWl1BYD0 | Sí | Sí | Sí |
| HU-17 | https://trello.com/c/5pPadPXL | Sí | Sí | Sí |
| HU-18 | https://trello.com/c/7D9kRi1H | Sí | Sí | Sí |
| HU-21 | https://trello.com/c/vvAfhJ8Q | Sí | Sí | Sí |
| HU-22 | https://trello.com/c/FkkvBoia | Sí | Sí | Sí |
| HU-23 | https://trello.com/c/NGO4C85c | Sí | Sí | Sí |
| HU-26 | https://trello.com/c/KuFdgyg3 | Sí | Sí | Sí |
| HU-29 | https://trello.com/c/AvCcnbS2 | Sí | Sí | Sí |
| HU-31 | https://trello.com/c/jvWU95Bp | Sí | Sí | Sí |
| HU-32 | https://trello.com/c/lqrGNiBR | Sí | Sí | Sí |
| HU-33 | https://trello.com/c/DZcaxxMl | Sí | Sí | Sí |
| HU-34 | https://trello.com/c/nLmAiGX2 | Sí | Sí | Sí |
| HU-35 | https://trello.com/c/aLTEYRgL | Sí | Sí | Sí |

13/13 en las tres operaciones. Ninguna checklist preexistía (no hubo duplicados). Ítems creados sin `memberId` ni `due` (reverificado: `member:null`, `due:null`, estado INCOMPLETE en los 39 ítems).

### 4.3 Goal Sprint 3

Creada (no existía título exacto): **https://trello.com/c/oLjnB6az** («Sprint 3 — Goal: operación diaria de catálogo/agenda y avisos al cliente (29 pts, semanas relativas 5-6)») en «Sprint en curso» (posición top), sin puntos, sin checklist, sin miembros. Resultado: Sí.

## 5. Incidencia del mecanismo de responsable (sin reintento)

No se reintentó `add_member` de tarjeta ni `memberId` de ítem, conforme a DEC-027: `trelloWriteCard` no incluye `add_member` en su enum (rechazado en D-22) y `trelloWriteChecklist add_item` con `memberId` fue rechazado en runtime en D-23 («args due/memberId are not enabled», ver `D-23-verificacion-trello.md` §5), aunque el schema actual lo liste. El responsable de cada HU quedó registrado con **un comentario literal por HU** (titular Juan Alonso Esteban Pajuelo Chipana en HU-06, HU-21, HU-22, HU-26, HU-29, HU-31, HU-33, HU-34, HU-35; titular Sebastian Alejandro Alegria Quispe en HU-17, HU-18, HU-23, HU-32; apoyo = carril contrario siempre). Ninguna de las 13 tarjetas tiene miembros asignados tras la relectura posterior.

## 6. Relectura posterior (conteos reales vs. esperado)

| Lista | Baseline planificador | Relectura antes | Esperado si todo Sí | Real post-relectura | Diferencia |
|---|---|---|---|---|---|
| Product Backlog | 25 | 25 | 12 | 12 | 0 |
| DoR — Listo para Sprint | 0 | 0 | 0 | 0 | 0 |
| Sprint en curso | 10 | 10 | 14 | 14 | 0 |
| En revisión (Review) | 12 | 12 | 22 | 22 | 0 |
| Terminado (DoD) | 0 | 0 | 0 | 0 | 0 |
| **Total** | **47** | **47** | **48** | **48** | **0** |

Reverificado por tarjeta: las 13 HU Sprint 3 en «Sprint en curso» con checklist «Tareas Sprint 3» (3 ítems INCOMPLETE, `member:null`, `due:null`) y su comentario de responsable; el lote Sprint 2 (9 HU + Goal2) en «En revisión (Review)» con checklists «Tareas Sprint 2» y comentarios conservados; Goal Sprint 3 https://trello.com/c/oLjnB6az en «Sprint en curso».

## 7. Incidencias e identidades

- **HU-29:** la spec indicaba el código `AvCcnb2` (inexistente); la tarjeta real es https://trello.com/c/AvCcnbS2, verificado por búsqueda. Se operó sobre la tarjeta real, sin crear duplicada.
- **LonelyGlitch_:** identidad no verificable en el tablero; no equiparada a Sebastian Alejandro Alegria Quispe (que queda por comentario hasta que Sebastian F. confirme su cuenta).
- **Sebastian F.** (`sebastianegusquiza1`): operador del tablero, no titular de desarrollo en este sprint.
- **HU-01 intacto:** su miembro preexistente (`yaxcallecastillo`) se conserva tras la relectura posterior; HU-01 permanece en «En revisión (Review)».
- Sin incidencias de escritura: ninguna operación fue rechazada; no se aplicó fallback (DEC-028).
