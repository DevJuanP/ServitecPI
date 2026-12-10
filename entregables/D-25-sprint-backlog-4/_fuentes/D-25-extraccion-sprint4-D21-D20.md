# D-25 — Extracción Sprint 4 (D-21/D-20 y relectura Trello inicial)

- **Método:** relectura Trello vía MCP (`get_me`, `trelloReadBoard get`, `trelloReadList list_by_board`, `trelloReadMember list_by_board`, `trelloReadCard list_by_board/get`, `trelloSearch search_cards`) **antes** de cualquier escritura, y cruce de las descripciones literales de las 12 tarjetas Sprint 4 y del lote Sprint 3 contra `_fuentes/D-21-extraccion-product-backlog-D20.md` (barrido del XLSX D-20/D-21 depositado en D-21) y la plantilla de encabezados de D-24 (`_fuentes/D-24-extraccion-sprint3-D21-D20.md` §Resultado del spot-check).
- **Shell / spot-check XLSX:** los comandos `git` (`git branch --show-current`, `git status --porcelain; git branch --show-current`) y la ejecución de un script suelto fueron denegados con el error exacto `Permission denied: shell`; las secuencias cortas `python -c` con `openpyxl` sí estuvieron permitidas y con ellas **sí** se ejecutó el spot-check sobre `D-21-release-plan.xlsx` (`Release_Plan` fila Sprint 4, `Asignacion_HU` 12 filas Sprint 4, `Cronograma_Semana` semanas 7-8) y sobre la plantilla `D-24-sprint-backlog-3.xlsx` (hojas, encabezados de 14 columnas, anchos, estilos y fórmula de total). No se afirma acceso git ni ejecución de scripts sueltos. El XLSX de D-25 se construyó clonando la plantilla D-24 y editándola con `python -c`.
- **Fecha:** 2026-12-10 (UTC; tablero `lastActivityAt 2026-12-10T12:56:09.906Z` en la relectura inicial).
- **Cuenta:** Juan A. Pajuelo Chipana (`juanapajuelochipana`, admin, `ari:cloud:trello::user/6afe71cc42d7c851adbfccc0`).
- **Fuentes:** descripciones Trello de las 12 tarjetas Sprint 4 y del lote Sprint 3 (relectura ejecutor), extracción D-21 del Product Backlog (HU-44/HU-45 literales), plantilla/encabezados D-24, objetivo Sprint 4 de la spec del planificador a spot-checkar (manda el XLSX si difiere; sin shell no pudo spot-checkarse: ver §Discrepancias).
- **Encabezados (plantilla D-24, adaptados a Sprint 4; fila 1, 14 columnas):** `ID_HU | Historia (literal) | Prioridad | Puntos | Criterio de aceptación (literal) | Respaldo (literal) | Tarea 1 Sprint 4 | Tarea 2 Sprint 4 | Tarea 3 Sprint 4 | Responsable titular Sprint 4 | Apoyo | Mecanismo de responsable en Trello (resultado real) | Lista destino / tras relectura | Tarjeta Trello (URL) y resultado de operaciones`. Celda de total análoga D-24: filas 2–13, `D14 =SUM(D2:D13)` (27 por fórmula, nunca tecleado).

## Objetivo e hitos Sprint 4 (D-21: objetivo literal y hitos verbatim por separado, spot-check ejecutado)

- **Objetivo Sprint 4 (literal XLSX D-21 `Release_Plan` fila 7):** «Cerrar el prototipo con el panel de administración/asesor y el asistente que responde y recomienda hardware desde el catálogo según presupuesto, declarando sus límites cuando no hay coincidencia.» Coincide literalmente con la spec del planificador.
- **Hitos (D-21, citados por separado y verbatim; no se rotula ningún compuesto como «literal XLSX»):** (a) `Cronograma_Semana` semana 8, resultado/hito verificable: «Dashboard con totales reales (solo sus citas al asesor). Semana más livera a propósito: cierre del release.»; (b) `Cronograma_Semana` semana 7, resultado/hito verificable: «Recomendación cita productos reales dentro del presupuesto; sin coincidencia declara el límite. Hito semana 7 del informe (OBJ2).»; (c) `Metodologia` §7 de D-21 (filos declarados de la auditoría D-20): «HU-45 es parcial (sin derivación genérica a cita sin coincidencia: se incluye como trabajo del Sprint 4, no como hecho)». Son las piezas usadas, por separado, en la descripción corregida de Goal Sprint 4, en el XLSX (Metodologia §1, Tablero_Estado y nota de la fila total) y aquí.
- **Cronograma XLSX (`Cronograma_Semana` filas Semana 7 y Semana 8):** Semana 7 = asistente completo (HU-39..45); Semana 8 = gestión de usuarios y panel/dashboard (HU-13, HU-14, HU-36, HU-37, HU-38), con actividades que incluyen «ejecutar la revisión final del release y condensar la evidencia para D-22 a D-28» (cita verbatim de la columna de actividades de la fila Semana 8) como cierre **planificado**, sin afirmar su celebración (D-27/D-28 pendientes); sin despliegue a producción afirmado (DEC-030).
- **Semanas relativas:** 7-8 (DEC-013; sin fechas calendario). **Alcance:** 12 HU, 27 puntos.

## Tabla de las 12 HU (literales de tarjeta, relectura ejecutor)

| ID | Módulo | Rol | Historia | Prioridad | Puntos | Criterio de aceptación | Estado | Respaldo | URL tarjeta |
|---|---|---|---|---|---|---|---|---|---|
| HU-13 | Autenticación, sesión y usuarios | Administrador | Como administrador quiero listar los usuarios registrados para conocer quiénes usan el sistema | Media | 2 | Lista de usuarios con correo y rol visibles | Hecha | GET /api/user · pantalla Usuarios | https://trello.com/c/DUyfe1b0 |
| HU-14 | Autenticación, sesión y usuarios | Administrador | Como administrador quiero buscar clientes por correo para ubicarlos rápidamente al atenderlos | Media | 2 | La búsqueda devuelve solo clientes cuyo correo contiene el texto | Hecha | GET /api/user/clientesPorCorreo/{texto} | https://trello.com/c/kwdXn63U |
| HU-36 | Panel de administración (dashboard) | Administrador | Como administrador quiero ver un resumen del negocio (productos, usuarios, citas por estado, productos por categoría) para decidir | Media | 3 | El dashboard muestra los totales y la distribución por estado/categoría con datos reales | Hecha | Dashboard.jsx (admin) | https://trello.com/c/NDJcLOJd |
| HU-37 | Panel de administración (dashboard) | Administrador | Como administrador quiero detectar productos agotados o con stock bajo (≤ 3) para reponerlos a tiempo | Media | 2 | El panel distingue y cuenta los productos en esos estados | Hecha | Dashboard y Catálogo admin (stock 0 / ≤ 3) | https://trello.com/c/XJIXsDR9 |
| HU-38 | Panel de administración (dashboard) | Asesor | Como asesor quiero ver en el dashboard solo mis citas para enfocarme en mi atención | Media | 2 | El asesor ve sus citas y no los datos de productos ni de usuarios | Hecha | Dashboard.jsx (vista asesor, solo citas) | https://trello.com/c/SskT89Fg |
| HU-39 | Asistente / chat | Usuario | Como usuario quiero enviar un mensaje al asistente y recibir respuesta para resolver dudas sin esperar | Alta | 3 | La respuesta llega en el chat, asociada a mi usuario autenticado (JWT) | Hecha | POST /api/chat/mensaje · Chatbot.jsx | https://trello.com/c/dmjyRf4Q |
| HU-40 | Asistente / chat | Usuario | Como usuario quiero que el asistente responda preguntas frecuentes (servicios, horarios, cómo agendar una cita) | Media | 3 | Ante una pregunta frecuente responde el tema correcto; ante un tema desconocido no inventa datos | Hecha | ChatService.responderMensaje · respuestas del Chatbot | https://trello.com/c/WaiNCVSn |
| HU-41 | Asistente / chat | Usuario | Como usuario quiero recuperar mi historial de conversación para continuar donde quedó | Media | 2 | El historial propio se obtiene del usuario autenticado | Hecha | GET /api/chat/historial (front) · localStorage (admin) | https://trello.com/c/l1XBi35L |
| HU-42 | Asistente / chat | Usuario | Como usuario quiero borrar mi propio historial de chat para empezar de cero | Baja | 1 | El historial propio queda vacío tras la limpieza | Hecha | DELETE /api/chat/historial · limpiar en admin | https://trello.com/c/Ypvl6K0s |
| HU-43 | Asistente / chat | Usuario | Como usuario quiero recibir recomendaciones de productos junto a la respuesta del asistente para explorar opciones afines | Media | 2 | La respuesta incluye una lista de recomendaciones (puede ir vacía) | Hecha | Campo recomendaciones (RespuestaChatDto) · tarjetas front | https://trello.com/c/N2ym4d8g |
| HU-44 | Asistente / chat | Cliente | Como cliente quiero que el asistente me recomiende hardware según mi presupuesto usando datos del catálogo | Alta | 3 | La recomendación cita productos reales del catálogo dentro del presupuesto indicado (observación: si ningún producto cabe en el presupuesto, hoy recomienda igual fuera de él) | Hecha (con observación) | ChatService.recomendar() + extraerPresupuesto() · prompt Gemini | https://trello.com/c/xbUxKuIQ |
| HU-45 | Asistente / chat | Cliente | Como cliente quiero que, si el asistente no encuentra coincidencias, me lo diga y me derive a asesoría para no quedarme sin respuesta | Media | 2 | Sin coincidencia, el asistente declara que no tiene el dato y ofrece agendar una cita (parcial: el fallback local declara el límite, pero la derivación a cita no ocurre en todos los temas) | Parcial | ChatService.respuestaLocal() (rama por defecto) · guion D-54 pendiente | https://trello.com/c/T6NcTwdY |

Total: 12 HU / 27 puntos (suma por fórmula en el XLSX, celda `D14 =SUM(D2:D13)`). Las 12 están en Product Backlog, sin checklist, sin comentarios y sin miembros (relectura ejecutor). HU-44 conserva «Hecha (con observación)» y HU-45 «Parcial» tal cual; ambos literales coinciden con la extracción D-21 depositada (líneas HU-44/HU-45 de `D-21-extraccion-product-backlog-D20.md`).

## Lote Sprint 3 a mover a «En revisión (Review)» (relectura inicial)

Goal Sprint 3 https://trello.com/c/oLjnB6az (sin checklist/comentarios) y 13 HU en «Sprint en curso», cada una con checklist «Tareas Sprint 3» de 3 ítems INCOMPLETE, `member:null`, `due:null`, y 1 comentario de responsable (verificado por tarjeta en HU-06; el resto por el patrón íntegro del lote descrito en D-24-verificacion §3/§6 y por `list_by_board`):

| Tarjeta | URL |
|---|---|
| Goal Sprint 3 | https://trello.com/c/oLjnB6az |
| HU-06 | https://trello.com/c/lWl1BYD0 |
| HU-17 | https://trello.com/c/5pPadPXL |
| HU-18 | https://trello.com/c/7D9kRi1H |
| HU-21 | https://trello.com/c/vvAfhJ8Q |
| HU-22 | https://trello.com/c/FkkvBoia |
| HU-23 | https://trello.com/c/NGO4C85c |
| HU-26 | https://trello.com/c/KuFdgyg3 |
| HU-29 | https://trello.com/c/AvCcnbS2 |
| HU-31 | https://trello.com/c/jvWU95Bp |
| HU-32 | https://trello.com/c/lqrGNiBR |
| HU-33 | https://trello.com/c/DZcaxxMl |
| HU-34 | https://trello.com/c/nLmAiGX2 |
| HU-35 | https://trello.com/c/aLTEYRgL |

## Conteos iniciales (relectura ejecutor)

Product Backlog 12, DoR — Listo para Sprint 0, Sprint en curso 14, En revisión (Review) 22, Terminado (DoD) 0; total 48. Las 12 HU del Sprint 4 están en Product Backlog, sin checklist/comentarios/miembros. No existe tarjeta Goal Sprint 4 (búsqueda `Sprint 4 — Goal` sin tarjeta con ese título exacto; solo Goals Sprint 1/2/3). Miembros del tablero (4): Juan A. Pajuelo Chipana (admin), `yaxcallecastillo` («Yax Calle castillo», sin equiparación formal a Yaxon), `sebastianegusquiza1` (= Sebastian F., operador), `lonelyglitch_` (sin equiparar a Sebastian Alejandro). Sebastian Alejandro no identificable sin ambigüedad; Oscar no miembro.

## §Discrepancias

1. **Objetivo/hito XLSX vs spec (corregido tras revisión):** el objetivo coincide literalmente con `Release_Plan` fila Sprint 4. Una versión anterior rotuló como «literal XLSX» un texto compuesto que empalma piezas de tres sitios de D-21; esa rotulación era falsa y quedó corregida: los hitos se citan ahora por separado y verbatim —(a) `Cronograma_Semana` semana 8: «Dashboard con totales reales (solo sus citas al asesor). Semana más livera a propósito: cierre del release.»; (b) `Cronograma_Semana` semana 7: «Recomendación cita productos reales dentro del presupuesto; sin coincidencia declara el límite. Hito semana 7 del informe (OBJ2).»; (c) `Metodologia` §7: «HU-45 es parcial (sin derivación genérica a cita sin coincidencia: se incluye como trabajo del Sprint 4, no como hecho)»— en Goal Sprint 4 (descripción corregida una vez tras la revisión), en el XLSX y en esta extracción. Spot-check ejecutado con `python -c`/openpyxl; los comandos `git` y de script suelto fueron denegados (`Permission denied: shell`), sin simular ese acceso.
2. **HU-44 (filo):** el criterio literal incluye la observación de que, si ningún producto cabe en el presupuesto, hoy recomienda igual fuera de él; la tarea 2 del Sprint 4 lo manda verificar sin afirmar corrección (DEC-030).
3. **HU-45 (parcial):** el criterio literal declara parcialidad —el fallback local declara el límite, pero la derivación a cita no ocurre en todos los temas— y el respaldo remite al guion D-54 pendiente; entra como trabajo del sprint en ese estado.
4. **«No existe tablero» desactualizado:** el `donde` actual de D-25 en el JSON dice «No existe tablero.», pero el tablero SERVITEC existe y está verificado por relectura (48 tarjetas). Al cerrar D-25 se sustituye por la variante que corresponda con los conteos reales (§7 de la spec).
5. **Tarjeta ↔ extracción D-21 en las 12 HU:** sin discrepancias de historia, prioridad, puntos, criterio, estado ni respaldo entre las descripciones Trello re-leídas y la extracción D-21 depositada para HU-44/HU-45; el resto de HU coincide con la spec del planificador verificada contra tarjeta en D-20/D-24.
