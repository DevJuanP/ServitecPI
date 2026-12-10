# D-28 — Verificación Trello y manifiesto de capturas

## §1 Método y cuenta

- Herramientas MCP de Trello **solo lectura** en toda la corrida: `trelloReadMember` (`get_me`, `list_by_board`, `list_by_card` vía `get` de tarjeta), `trelloReadBoard` (`get`) y `trelloReadCard` (`list_by_board`, `get`). Ninguna herramienta de escritura Trello fue invocada.
- Cuenta autenticada (`get_me`, salida real): `juanapajuelochipana` — Juan A. Pajuelo Chipana (`ari:cloud:trello::user/6afe71cc42d7c851adbfccc0`), administrador del tablero.
- Tablero: https://trello.com/b/3WLNFOm8/servitec-proyecto-integrador-02423 — «SERVITEC — Proyecto Integrador (02423)», ARI `ari:cloud:trello::board/workspace/6afe72b79deccf9ca3690a71/6b1a16f0fb4f6f131a7ade89`.
- Fecha UTC de relectura: 2026-12-10.
- Baseline del planificador (2026-12-10): PB 0 / DoR 1 (solo la tarjeta documento D-26 `D8IPAasg`) / Sprint en curso 0 / En revisión 49 / Terminado 0 = 50; `lastActivityAt` 2026-12-10T13:31:27.339Z. En revisión = 45 HU (S1 11, S2 9, S3 13, S4 12) + 4 Goal sin puntos (Goal1 `ycIfs1Qs`, Goal2 `wF3ZVt7O`, Goal3 `oLjnB6az`, Goal4 `0Wxhyk2k`).
- Miembros del tablero (`list_by_board`): Juan A. Pajuelo Chipana (admin), Yax Calle castillo (`yaxcallecastillo`), Sebastian Egusquiza (`sebastianegusquiza1`), LonelyGlitch_ (`lonelyglitch_`). Sin equiparación de identidades no verificadas.

## §2 Relectura antes de capturar

- Conteos reales (`list_by_board`): Product Backlog 0, DoR — Listo para Sprint 1, Sprint en curso 0, En revisión (Review) 49, Terminado (DoD) 0; total 50. **Coinciden con el baseline sin forzar ninguna discrepancia.** `lastActivityAt` del tablero: 2026-12-10T13:31:27.339Z (sin cambios respecto del baseline).
- Lotes en Review: las 45 HU y los 4 Goal (Goal Sprint 1 `ycIfs1Qs` «28 pts, semanas relativas 1-2», Goal Sprint 2 `wF3ZVt7O` «27 pts, 3-4», Goal Sprint 3 `oLjnB6az` «29 pts, 5-6», Goal Sprint 4 `0Wxhyk2k` «27 pts, 7-8»), todos con lista «En revisión (Review)».
- Muestra §06 (HU-02 / HU-16 / HU-01, re-verificada por MCP **antes** de capturar): HU-02 `rUaMWSqq` conserva **1 comentario** de responsable («Responsable Sprint 1 (plan): Sebastian Alejandro Alegria Quispe — Frontend/Demo…») → **no aplica sustitución**; se captura HU-02. A título de constancia, HU-16 `gcuDj54e` también muestra ese comentario y HU-01 `3kY8D5XM` no tiene comentario (miembro Yax Calle castillo), checklist «Tareas Sprint 1» INCOMPLETE en las tres.
- Muestras HU-03 / HU-06 / HU-39 / HU-44 (`get`): checklist «Tareas Sprint N» con ítems `INCOMPLETE`, `memberId: null`, `due: null`, y 1 comentario de responsable por tarjeta (Juan en HU-03/HU-06; Yaxon Paul Calle Castillo en HU-39/HU-44). HU-44 muestra en su descripción la observación «si ningún producto cabe en el presupuesto, hoy recomienda igual fuera de él».
- Coincidencias/discrepancias con el baseline: ninguna discrepancia; los textos de Goal y checklists coinciden con la investigación del planificador.

## §3 Conexión del navegador

- `tools.browse.status()` (salida): `connected: true`, `pairingState: "connected"`, relay 0.4.0 en `http://127.0.0.1:19988`, extensión 0.3.1, navegador `chrome-this-computer-2` («Chrome on this computer», driver `cdp-extension`) conectado, 0 pestañas al inicio.
- Se abrió **1 pestaña nueva** (grupo «D-28-capturas», tab 1197641391) al board https://trello.com/b/3WLNFOm8/servitec-proyecto-integrador-02423. El snapshot verificó el nombre del tablero «SERVITEC — Proyecto Integrador (02423)» y las cabeceras Product Backlog / DoR — Listo para Sprint / Sprint en curso / En revisión (Review) / Terminado (DoD): **sesión Trello iniciada, sin muro de login**. No se introdujeron credenciales.
- Guardado binario: la herramienta `tools.browse.screenshot` rechazó la ruta absoluta del repo («screenshot path: … is outside the file roots …\AppData\Local\Temp») y guardó cada PNG por ruta relativa en el raíz temporal del navegador; los PNG se copiaron desde ahí a `_evidencias/` con una secuencia corta de Python (shutil), verificando existencia y tamaño > 0 de cada archivo depositado. Ninguna imagen fue generada por otra vía.
- Cierre: la pestaña abierta por esta corrida (1197641391) fue cerrada al terminar las capturas (`tools.browse.tabs` action close → `closed: [1197641391]`). Pestañas abiertas por la corrida: 1; cerradas: 1.

## §4 Tabla de capturas (lista cerrada de 10)

| # | Archivo | URL / vista | Resultado | Detalle / error exacto | Verificación visual (qué se ve realmente al releer el PNG) |
|---|---|---|---|---|---|
| 01 | `_evidencias/D-28-01-tablero-completo.png` | https://trello.com/b/3WLNFOm8/servitec-proyecto-integrador-02423 | Sí ejecutada | — | Nombre del tablero y las 5 listas legibles con conteos 0 / 1 / 0 / 49 / 0; tarjeta D-26 en DoR y Goals/HU al inicio de Review |
| 02 | `_evidencias/D-28-02-goal-sprint-1.png` | https://trello.com/c/ycIfs1Qs | Sí ejecutada | — | Título «Sprint 1 — Goal: base utilizable con registro/login, roles, alta de asesor y catálogo administrable (28 pts, semanas relativas 1-2)» y descripción legibles |
| 03 | `_evidencias/D-28-03-goal-sprint-2.png` | https://trello.com/c/wF3ZVt7O | Sí ejecutada | — | Título «Sprint 2 — Goal: flujo principal de citas sin solapamientos (27 pts, semanas relativas 3-4)» y descripción legibles |
| 04 | `_evidencias/D-28-04-goal-sprint-3.png` | https://trello.com/c/oLjnB6az | Sí ejecutada | — | Título «Sprint 3 — Goal: operación diaria de catálogo/agenda y avisos al cliente (29 pts, semanas relativas 5-6)» y descripción legibles |
| 05 | `_evidencias/D-28-05-goal-sprint-4.png` | https://trello.com/c/0Wxhyk2k | Sí ejecutada | — | Título «Sprint 4 — Goal: cierre del prototipo con panel admin/asesor y asistente con recomendación por presupuesto (27 pts, semanas relativas 7-8)» y descripción legibles |
| 06 | `_evidencias/D-28-06-hu02-sprint1-checklist.png` | https://trello.com/c/rUaMWSqq (HU-02) | Sí ejecutada | Sin sustitución: HU-02 re-verificada por MCP con comentario (§2) | Título HU-02, checklist «Tareas Sprint 1» al 0 % sin marcar y comentario de responsable (Sebastian Alejandro) visibles |
| 07 | `_evidencias/D-28-07-hu03-sprint2-checklist.png` | https://trello.com/c/zoPCO3LY (HU-03) | Sí ejecutada | — | Título HU-03, checklist «Tareas Sprint 2» sin marcar y comentario de responsable (Juan) visibles |
| 08 | `_evidencias/D-28-08-hu06-sprint3-checklist.png` | https://trello.com/c/lWl1BYD0 (HU-06) | Sí ejecutada | — | Título HU-06, checklist «Tareas Sprint 3» sin marcar y comentario de responsable (Juan) visibles |
| 09 | `_evidencias/D-28-09-hu39-sprint4-checklist.png` | https://trello.com/c/dmjyRf4Q (HU-39) | Sí ejecutada | — | Título HU-39, checklist «Tareas Sprint 4» sin marcar y comentario de responsable (Yaxon) visibles |
| 10 | `_evidencias/D-28-10-hu44-excepcion-sprint4.png` | https://trello.com/c/xbUxKuIQ (HU-44) | Sí ejecutada | — | Título HU-44, descripción con la observación «si ningún producto cabe en el presupuesto, hoy recomienda igual fuera de él», checklist «Tareas Sprint 4» y comentario de responsable (Yaxon) visibles |

Resultado: **10/10 ejecutadas y verificadas visualmente** (cada PNG fue releído como imagen tras depositarlo; en 06-10 el título y la checklist «Tareas Sprint N» son legibles sin reescalado, 1920×945). Ninguna URL abrió una tarjeta distinta de la esperada; no hubo sustituciones además de la prevista en §06 (no aplicada).

## §5 Relectura posterior

- Conteos reales tras los intentos de captura (`list_by_board`): Product Backlog 0, DoR — Listo para Sprint 1, Sprint en curso 0, En revisión (Review) 49, Terminado (DoD) 0; total 50 — **idénticos a la relectura previa**.
- `lastActivityAt` del tablero tras las capturas: 2026-12-10T13:31:27.339Z (sin cambios; las capturas de solo lectura del navegador no alteran el tablero).
- Constancia: en esta corrida **no se movió, comentó, marcó, archivó ni editó ninguna tarjeta**; no se creó ninguna tarjeta ni tablero; no se tocó la lista «Terminado (DoD)».

## §6 Incidencias

- **Login:** no requerido; la sesión Trello del navegador conectado estaba iniciada (§3). No se introdujeron credenciales inventadas ni reales y no se registró ninguna contraseña ni correo.
- **Guardado binario:** el primer intento con ruta absoluta al repo fue rechazado por la herramienta («outside the file roots»); el guardado se resolvió vía la carpeta temporal del navegador + copia con Python (§3). Un primer script de copia falló con `SameFileError` por construcción incorrecta de rutas; se corrigió y la copia se ejecutó verificando los 10 archivos. Ambas incidencias son de la corrida local, no del tablero.
- **Shell/git:** la sesión tuvo una denegación puntual de shell (`Permission denied: shell` en un `pwd` intermedio, patrón DEC-006); el resto de comandos simples (git status, copia de PNG) se ejecutó. La regeneración (`build.py`, `generar-entregables.py`) y el commit se intentaron al cierre según lo ejecutado/selectivamente denegado (§5 del reporte del ejecutor).
- **Discrepancias de URLs:** ninguna; las 10 URLs de la lista cerrada abrieron las tarjetas esperadas.
- **No consta:** no constan sesiones de ceremonia celebradas en las semanas 1-8, ni asistencia, demo o feedback; por eso las actas son registro documental condensado (DEC-013/DEC-047) y las capturas son del estado acumulado al 2026-12-10, sin afirmar fechas de ceremonia en nombres ni textos.
