# D-26 — Acuerdo DoR y DoD

| Campo | Detalle |
|---|---|
| Entregable | D-26 — DoR y DoD |
| Curso | Proyecto Integrador 02423 (Computación e Informática / Tecnologías de la Información, Sexto ciclo, 2026) |
| Vigencia | 2026-12-10 |
| Actualización | 2026-12-15 (auditoría de los tres repositorios finales; `docs/repos-finales.md` §1–§3) |
| Responsable | Sebastian Francisco Egusquiza Jimenez |
| Fuentes | `data-entregables.json` (D-20, D-21, D-22 a D-25, D-12, D-34, D-39, D-40, D-38); `docs/decisiones.md` (DEC-013, DEC-017, DEC-022, DEC-028, DEC-034 y cautelas P[217]/P[227]/P[229]); Scrum Guide 2020, Scrum.org (DoR/DoD) y Atlassian (DoR) — ver §12; repos finales `../repos-finales/Fron-Servitec` (`main@163cf4e9d0d055ffaa932dc70186d17554291760`), `../repos-finales/Servitec-admin-front` (`main@da7b5c28b94abc8a0e9afc4c48490ad95babf544`) y `../repos-finales/Servitec-api` (`main@8366a31d1f2f7a724b063dafbe0a296d41fbe152`) — auditoría 2026-12-15, `docs/repos-finales.md` §1–§3; D-20, D-34, D-38, D-39, D-40 y D-42 actualizados 2026-12-15; DEC-206 |
| Nota | Este acuerdo no afirma cierres, reviews celebradas ni despliegues. |

> **Actualización 2026-12-15 (auditoría de repos finales).** El estado actual del sistema se contrastó por lectura con los tres repositorios finales (`docs/repos-finales.md` §1–§3): `Servitec-api` tiene 32 operaciones en 6 controladores (8 de chat: mensaje, escalar, feedback, analytics solo ADMIN, historial y limpieza), respuesta de mensaje de cinco campos con `mensajeId`, rate limit en memoria de 20/min y 300/día por usuario → 429 en `POST /api/chat/mensaje`, `V5__chat_feedback.sql` (solo `ALTER TABLE IF EXISTS`) y `chat_messages` creada por Hibernate (`ddl-auto: update`; 8 campos; 10 tablas/57 campos en runtime), DeepSeek + respaldo local (sin Watson ni Gemini) y E-03 vigente en `ChatService.recomendar()`. La estructura DoR/DoD (DR/HD/ID/R), las excepciones HU-44/HU-45, las cautelas P[217]/P[227]/P[229], las referencias web y la corrida Trello del 2026-12-10 se conservan sin cambios; se actualizan solo las remisiones a D-34, D-39, D-40, D-42, D-38 y D-20 y la constancia de estados. Auditoría de solo lectura: no se ejecutaron pruebas ni smoke, no se levantó el sistema y no se afirma despliegue. El monorepo legado queda solo como procedencia histórica declarada en `_fuentes/D-26-verificacion-trello.md`.

## 1. Objeto y alcance

Este documento regula, para el proyecto SERVITEC, cuándo una historia de usuario puede **entrar a un sprint** (Definition of Ready, DoR) y cuándo puede considerarse **terminada** (Definition of Done, DoD). No regula otros procesos y tiene los siguientes límites expresos:

- No mueve tarjetas históricas ni reescribe lo planificado en D-22 a D-25 (ver cláusulas condensadas de §4 y §7).
- No afirma que se haya celebrado ninguna Sprint Review, retrospectiva ni prueba, ni que exista despliegue alguno.
- No edita otros entregables: remite a D-27, D-28, D-34, D-38, D-39 y D-40 sin duplicarlos (§9).

Vocabulario: **DoD** es el compromiso del Incremento en la Scrum Guide 2020. **DoR** (Definition of Ready) es un acuerdo de refinamiento, práctica complementaria: el término no aparece en la Scrum Guide.

## 2. Base y trazabilidad

- El mini-DoR provisional aplicado en D-22 a D-25 (historia + puntos + prioridad + criterio + respaldo + responsable + tareas, con «D-26 pendiente» en cada sprint; DEC-017, DEC-022, DEC-028, DEC-034) se eleva aquí a acuerdo formal.
- Los campos de partida son los de D-20 (identificador, rol, quiero, para qué, módulo, prioridad, puntos Fibonacci, criterio de aceptación, respaldo y estado en código) y la asignación por sprint de D-21.
- Todo criterio **nuevo** introducido por este acuerdo se rotula «redacción nueva del caso»: los códigos DR/HD/ID/R y sus umbrales son redacción nueva del caso construida sobre esos campos; no se presentan como texto literal de ninguna fuente.

## 3. DoR — Definition of Ready: criterios de entrada a un sprint

Definición normativa: una historia está **Ready** (lista para entrar a un sprint) solo si cumple DR1–DR8 y es completable como Done en un sprint. Si falta alguno, no entra (salvo excepción declarada, ver regla de admisión).

| Código | Criterio | Verificación mínima | Evidencia |
|---|---|---|---|
| DR1 | Historia identificable y en formato: ID HU-xx único sin duplicadas, rol + quiero + para qué, módulo | Campos presentes en la tarjeta y/o en el XLSX de D-20 | Fila de D-20 + descripción de la tarjeta |
| DR2 | Criterio de aceptación verificable: redactado antes de entrar, observable sí/no; prohibido «funciona bien» sin condición comprobable. Los filos o parcialidades conocidos se declaran en el propio criterio (precedente HU-44/HU-45) | Texto del criterio legible y comprobable antes de la admisión | Texto en la tarjeta y en el XLSX del sprint |
| DR3 | Prioridad y orden: prioridad de D-20 y sprint asignado en D-21, o lugar declarado en el orden del Product Backlog. Adelantar contra la prioridad declara su motivo (dependencia o Sprint Goal) | Prioridad y asignación contrastadas | D-20 + hoja `Asignacion_HU` de D-21 |
| DR4 | Estimación y tamaño: puntos Fibonacci vigentes de D-20; completable como Done en un sprint de 2 semanas relativas (DEC-013, sin fechas calendario). **Umbral (redacción nueva del caso):** el backlog vigente no supera 5 puntos por historia; una historia nueva de más de 5 puntos se divide o refina antes de entrar | Puntos ≤ 5 y tamaño planificable en un sprint | Puntos en D-20 y en la tarjeta |
| DR5 | Respaldo trazable: endpoint, pantalla o servicio identificado en la tarjeta/D-20. Si toca la API, remisión a D-34 (32 operaciones en 6 controladores; 8 de chat) sin copiarla. Un respaldo «No consta» se declara y pasa a refinamiento antes de entrar | Respaldo nombrado o declarado ausente | Campo Respaldo |
| DR6 | Dependencias identificadas, sin bloqueo conocido: dependencias (HU previas, datos, contrato de API) nombradas; satisfecha o secuencia en el sprint declarada (precedente DEC-012: catálogo antes que asistente). Bloqueo conocido = impedimento para el Done dentro del sprint | Dependencias nombradas y sin impedimento vigente | Nota o comentario en la tarjeta, o campo de tareas |
| DR7 | Responsable asignable: titular por carril del plan de acción, con apoyo, en la tarjeta y/o el XLSX del sprint. Sebastian F. es el operador del tablero y no el titular de desarrollo por defecto. En Trello, si el titular no es identificable sin ambigüedad, el registro es por **comentario** (DEC-027/DEC-029), nunca equiparando a `lonelyglitch_` con Sebastian Alejandro | Titular + apoyo identificables sin ambigüedad | Comentario en la tarjeta y/o XLSX del sprint |
| DR8 | Trabajo esbozado: tareas iniciales identificables suficientes para planificar (referencia: checklist de 3 tareas de D-22 a D-25), sin descomposición día a día | Al menos las tareas iniciales nombradas | Checklist «Tareas Sprint N» o plan en el XLSX |

**Regla de admisión:** verifican el operador (Sebastian F.) junto con el titular del carril, en refinamiento o Sprint Planning. La admisión con algún DR incumplido solo procede como **excepción declarada previa** (motivo + refinamiento asociado registrados en la tarjeta); sin esa declaración, la historia no entra. No se crean campos nuevos en Trello (hoy: 0 custom fields).

## 4. Si no cumple el DoR

Una historia que no cumple el DoR no entra al sprint: permanece en el Product Backlog o vuelve a refinamiento, con el motivo registrado en su tarjeta. Re-entra solo cuando se completan los DR faltantes y se reverifica.

**Cláusula condensada:** las tarjetas de D-22 a D-25 entraron a sus sprints sin pasar por la lista DoR, por la planificación condensada documentada (DEC-013/DEC-017). Ese historial **no se reescribe**; el gesto Product Backlog → DoR → Sprint en curso rige de aquí en adelante.

## 5. DoD — Definition of Done: definición de terminado

Definición: una historia está **Done** solo si cumple HD1–HD6. El incremento de un sprint está Done solo si, además, cumple ID1–ID4. El cierre del release exige, además, R1–R4.

### 5.1. Historia (HD1–HD6)

| Código | Criterio | Verificación mínima |
|---|---|---|
| HD1 | Criterio cumplido y verificable: el criterio de DR2 cumplido tal cual, con evidencia observable (comportamiento, dato, captura o log). «Hecha en código» (D-20) ≠ Done | Evidencia observable contra el criterio literal |
| HD2 | Pruebas/verificación registradas: verificación proporcional con resultado real registrado —el caso aplicable de D-39 (P01–P07, Tabla 17; cobertura Directa 7 · Parcial 6 · Sin caso directo 32 según la matriz HU↔caso de D-39 actualizada 2026-12-15) si existe para esa función, o verificación manual contra el criterio si no—. No se exige P01–P07 en cada HU ni se anticipan resultados de D-40 (su suite real de 17 métodos en 4 clases no se ejecutó en la auditoría y el reporte registra la 3.ª pasada bloqueada 0/7). Un defecto crítico abierto ⇒ no Done | Resultado registrado en la tarjeta o remisión a D-40 |
| HD3 | Sin regresiones conocidas: sin regresiones en los flujos verificados. Una regresión crítica conocida impide el Done (solo puede presentarse como no-Done con el defecto declarado, para inspección, §7); las menores se registran con remisión a D-40, sin ocultarse | Sin regresión crítica abierta |
| HD4 | Roles/seguridad donde aplique: comportamiento observado contra el criterio si toca autenticación o roles. Sin corroboración general de seguridad (P[217], por corroborar con las pruebas de D-03/D-30; afirmar «seguro» en general excede este acuerdo; D-42 actualizado 2026-12-15: controles constatados solo por lectura, 12 riesgos RS-01…RS-12 con residuales abiertos, sin conformidad) | Comportamiento observado en lo que toque a auth/roles |
| HD5 | Trazabilidad actualizada: tarjeta al día (checklist de verificación, comentario con el resultado, responsable), XLSX del sprint y estado de D-20 coherentes. Los cambios de contrato viven en D-34; este acuerdo solo remite | Tarjeta, XLSX y D-20 sin contradicciones |
| HD6 | Inspección antes de «Terminado»: estar en Review ≠ Done; es pendiente de inspección. Solo tras inspeccionarse (Sprint Review evidenciada en D-28) y constar en el informe de avance (D-27) puede pasar a Terminado (DoD); en la corrida condensada ese paso lo evidencian D-27/D-28, no D-26 | Inspección evidenciada en D-27/D-28 |

### 5.2. Incremento del sprint (ID1–ID4)

| Código | Criterio |
|---|---|
| ID1 | Solo suma al incremento lo que cumple HD1–HD6; los incrementos trabajan juntos y son usables (Scrum Guide). |
| ID2 | El Sprint Goal (D-21) se inspecciona en la Review; los puntos «entregados» de D-27 cuentan solo historias Done, nunca solo «Hecha en código» de D-20. |
| ID3 | Lo que no cumple el DoD no se cuenta como entregado; su retorno al Product Backlog se registra en D-27 (gestión de cierre), no retroactivamente en D-26. |
| ID4 | La evidencia (informe D-27, capturas/actas D-28) se remite; si aún no existe, se declara pendiente. D-26 no afirma ninguna celebración ya ocurrida. |

### 5.3. Cierre del release (R1–R4)

| Código | Criterio |
|---|---|
| R1 | Las metas SMART de D-12 se **miden** al cierre: OBJ1 ≥ 30 % de tiempo de registro en el ensayo de 10 solicitudes (semanas 5–7); OBJ2 ≥ 6 pruebas con el 100 % de críticas aprobadas; OBJ3 ≤ 3 s promedio y usabilidad ≥ 4/5 con mínimo 5 usuarios. Son metas de verificación del release, no requisitos por historia ni resultados. |
| R2 | D-40 ejecutado y reportado (resultados, defectos, severidad y evidencia) es condición de cierre del release; una historia individual puede verificar HD2 de forma proporcional sin esperar el cierre completo de D-40. |
| R3 | Sin afirmar despliegue a producción (§6). |
| R4 | Review final, retrospectiva y evidencia condensada (D-28) como cierre **planificado** hasta que D-27/D-28 los evidencien (DEC-013/DEC-030). |

## 6. Fuera del DoD del prototipo (explícito)

Quedan fuera de la Definition of Done del prototipo, de forma explícita:

- El despliegue a producción y los pagos reales (P[229] sin comprobantes; alcance excluido en D-03 §1 y DEC-030).
- La instalación/despliegue local, que vive en D-38 como guía separada y no es un ítem del DoD.
- El cumplimiento de las metas OBJ de D-12 a nivel de historia (es Nivel 3, R1).
- La corroboración general de seguridad (P[217]; ver HD4).
- La celebración de ceremonias (D-28 las evidencia; D-26 no las afirma).

## 7. Si no cumple el DoD

Lo que no cumple el DoD no se presenta como Done en la Sprint Review, no pasa a Terminado (DoD), no suma puntos entregados en D-27 y vuelve al Product Backlog para futura consideración (Scrum Guide).

**Cláusula condensada:** las tarjetas ya están distribuidas por la planificación documentada de D-22 a D-25; este acuerdo rige desde su vigencia y para D-27/D-28, **sin mover ninguna tarjeta** en D-26. Al evidenciarse el avance, quien no cumpla quedará como no entregado en D-27 y su retorno al backlog se gestionará allí.

## 8. Excepciones declaradas HU-44/HU-45 (únicas)

| HU | Estado literal | Tratamiento |
|---|---|---|
| HU-44 — Que el asistente recomiende hardware según el presupuesto usando datos del catálogo (Alta, 3 pts) | «Hecha (con observación)» (reauditoría D-20 de 2026-12-15: hecha en código con observación). El criterio exige productos reales **dentro** del presupuesto; la observación literal declara que, si ninguno cabe, «hoy recomienda igual fuera de él» (E-03 vigente en `ChatService.recomendar()`, `ChatService.java:606-618`) | La rama «sin producto en presupuesto» **falla HD1 tal cual está escrito**. No es Done plena hasta (a) corregir el comportamiento y reverificar, o (b) reformular el criterio en refinamiento con el cambio registrado. En D-26 no se mueve ni se marca; en D-27 no cuenta como entregada sin verificación. (D-27 actualizado 2026-12-15: HU-44 No Done). |
| HU-45 — Que, si el asistente no encuentra coincidencias, lo diga y derive a asesoría (Media, 2 pts) | «Parcial» (reauditoría D-20 de 2026-12-15: HU-45 parcial). El fallback declara el límite, pero «la derivación a cita no ocurre en todos los temas»; el escalamiento es solo explícito en `POST /api/chat/escalar` y el respaldo remite al guion de D-54 actualizado 2026-12-15 (sin ejecutar). D-21, §7 Metodologia: «se incluye como trabajo del Sprint 4, no como hecho» | Parcial ≠ Done: falla HD1/HD2 en la derivación. Requiere la derivación en todos los temas del criterio (o el guion aplicable) o una reformulación declarada. No se mueve; no suma en D-27 hasta reverificarse. (D-27 actualizado 2026-12-15: HU-45 Parcial). |

Nunca se crean en D-26 excepciones retroactivas nuevas por otros filos: cualquier otro caso se registra en D-27/D-28.

## 9. Relación con otros entregables

- **D-27 (Informes de avance, hecho; actualizado 2026-12-15):** usa el DoD para contar planificado contra entregado (Done estricto 0 pts; HU-44 No Done y HU-45 Parcial, sin contar sin verificación); allí nace la velocidad observada.
- **D-28 (Evidencia de ceremonias):** evidencia la Review, la retrospectiva y las capturas; el checklist HD es la base de inspección. D-26 no afirma ceremonias.
- **D-39 (Plan de pruebas, hecho; actualizado 2026-12-15):** HD2/HD3 remiten a los casos P01–P07 (Tabla 17) y a la matriz HU↔caso (Directa 7 · Parcial 6 · Sin caso directo 32) y criterios de salida definidos en D-39; la suite real de Servitec-api (17 métodos en 4 clases) no se ejecutó en la auditoría. D-26 no duplica la matriz ni los criterios de salida, ni anticipa su cierre.
- **D-40 (Reporte de ejecución, hecho; actualizado 2026-12-15):** registra la 3.ª pasada bloqueada (0/7, autenticación PostgreSQL; por lectura, perfil `test` con `validate` frente a `chat_messages` fuera de Flyway); sus resultados y defectos alimentan HD2/HD3 y la condición de release (R2), sin afirmar veredictos.
- **D-34 (Especificación de API, hecho; 32 operaciones en 6 controladores, actualizado 2026-12-15):** remisión del contrato en DR5/HD5; el chat tiene 8 operaciones (mensaje, escalar, feedback, analytics solo ADMIN, historial y limpieza), rate limit 20/min y 300/día → 429 y respuesta de cinco campos con `mensajeId`; este acuerdo no copia endpoints.
- **D-38 (Guía de instalación, hecho; actualizada 2026-12-15 a los tres repositorios finales):** la instalación local queda fuera del DoD (§6).
- **D-12 (Objetivos y justificación):** las metas OBJ son el Nivel 3 de R1, no resultados medidos en D-12.

## 10. Reflejo en el tablero

El volcado al tablero Trello se ejecutó según la spec de esta corrida, con resultado real verificado por relectura (detalle, errores exactos y conteos en `_fuentes/D-26-verificacion-trello.md`):

- **Descripción del board: No ejecutada.** El intento único de `trelloWriteBoard` update fue rechazado por validación de schema/enum (`action: Expected "create"`; la acción `update` no está habilitada en runtime). No se creó un segundo tablero; el texto vigente del board se conserva íntegro y el párrafo del acuerdo queda especificado en el manifiesto como paso mecánico pendiente del titular Sebastian F.
- **Tarjeta-documento: Sí ejecutada.** «D-26 — Acuerdo DoR y DoD vigente (documento; no es HU)» en «DoR — Listo para Sprint»: https://trello.com/c/D8IPAasg/50-d-26-acuerdo-dor-y-dod-vigente-documento-no-es-hu (no es HU ni suma puntos; sin due, miembros, etiquetas ni checklist).

Conteos reales antes/después: Product Backlog 0→0, DoR 0→1, Sprint en curso 13→13, En revisión (Review) 36→36, Terminado (DoD) 0→0; total 49→50. Ninguna tarjeta HU ni Goal se movió, editó, comentó, marcó ni archivó en esta corrida.

Esta sección conserva la corrida del 2026-12-10 como procedencia histórica; en la actualización 2026-12-15 no se realizaron operaciones Trello (la descripción literal del board con la URL del monorepo legado consta solo en `_fuentes/D-26-verificacion-trello.md` §§2, 3 y 5).

## 11. Revisión del acuerdo

Este acuerdo se adapta en las retrospectivas (D-28) o al cerrar D-39/D-40, con una entrada DEC nueva en `docs/decisiones.md`. Nunca mediante edición silenciosa.

## 12. Notas de trazabilidad y fuentes

**Del proyecto (literal o remisión, según se indica):**

- Campos y literales de historias: extracción de D-21 / campos de D-20 (en particular HU-44 y HU-45, con sus observaciones literales), con la reauditoría de D-20 de 2026-12-15 (HU-44 con observación/E-03 vigente; HU-45 parcial).
- Mini-DoR provisional: D-22 a D-25 y DEC-017/DEC-022/DEC-028/DEC-034 («D-26 pendiente» en cada sprint).
- Metas OBJ1–OBJ3: D-12, §§1–3 (metas SMART; son criterios, no resultados medidos).
- Cautelas P[217] (seguridad por corroborar), P[227] (resultados no medidos) y P[229] (sin despliegue/pagos evidenciados): D-03 (§1 alcance, §2.2) y D-30 (§8.2 y §9.2, procedencia histórica); DEC-030.
- Estados en el JSON (todos `hecho`; actualizados 2026-12-15 contra los repos finales): D-39 (Tabla 17, matriz HU↔caso y criterios de salida definidos; suite 17 métodos/4 clases no ejecutada), D-40 (3.ª pasada 2026-12-15 bloqueada 0/7 por autenticación PostgreSQL), D-34 (32 operaciones), D-42 (12 riesgos RS-01…RS-12 con residuales abiertos), D-38 (tres repositorios), D-20/D-27/D-54 actualizados; carriles y responsables del plan de acción. Procedencia histórica: monorepo legado (`../SERVITEC-Monorepo`) y corrida Trello 2026-12-10 en `_fuentes/D-26-verificacion-trello.md`.
- Conteos y descripción del tablero: relecturas Trello de la verificación en `_fuentes/D-26-verificacion-trello.md` (baseline del planificador y relectura del ejecutor).
- Auditoría 2026-12-15: `docs/repos-finales.md` §1–§3 y §5 (fila 21); `Servitec-api` (`ChatController.java:24,44-141`, `ChatService.java:590-618,742-801`, `ChatRateLimitService.java:16-71`, `model/ChatMessage.java:11-40`, `db/migrations/V5__chat_feedback.sql:1-8`, `application.yml:16-22,27-34`, `src/test/resources/application-test.yml:8,12` y tests en `src/test/java/com/servitec/`); `Fron-Servitec` y `Servitec-admin-front` solo por remisión a D-36/D-38/D-39/D-51; D-20, D-27, D-34, D-38, D-39, D-40, D-42 y D-54 depositados y actualizados; `docs/decisiones.md` DEC-206.

Las referencias web de la lista siguiente se conservan de la redacción 2026-12-10; en la actualización 2026-12-15 no se re-investigó el formato.

**Web (consultadas; los desvíos se declaran en §13 y en DEC-036):**

- Scrum Guide 2020 — el DoD como compromiso del Incremento; un ítem sin DoD vuelve al Product Backlog y no se presenta en la Review; «Definition of Ready» no aparece en la Guide (es práctica complementaria): https://scrumguides.org/scrum-guide.html
- Scrum.org, «Ready or not: Demystifying the Definition of Ready in Scrum» (2023; INVEST y anti-gatekeeping): https://www.scrum.org/resources/blog/ready-or-not-demystifying-definition-ready-scrum
- Scrum.org, «What is the Definition of Done?»: https://www.scrum.org/resources/what-definition-done-0
- Atlassian, «Definition of Ready» (INVEST): https://www.atlassian.com/agile/project-management/definition-of-ready

Lo literal se cita entre comillas o con remisión expresa; todo código DR/HD/ID/R, umbral y regla de admisión de este documento es **redacción nueva del caso** (§2).

## 13. Anexo — Checklist rápido copiable

Para pegar en tarjetas futuras (una viñeta por criterio):

**DoR (entrada al sprint)**

- [ ] DR1 Historia en formato: ID HU-xx único, rol + quiero + para qué, módulo
- [ ] DR2 Criterio de aceptación verificable (observable sí/no), redactado antes de entrar
- [ ] DR3 Prioridad (D-20) y sprint asignado (D-21) u orden en el backlog
- [ ] DR4 Puntos Fibonacci ≤ 5 y completable como Done en un sprint
- [ ] DR5 Respaldo trazable (endpoint/pantalla/servicio; remisión D-34 si toca API)
- [ ] DR6 Dependencias identificadas, sin bloqueo conocido
- [ ] DR7 Responsable asignable por carril (titular + apoyo)
- [ ] DR8 Tareas iniciales identificables

**DoD (Done)**

- [ ] HD1 Criterio cumplido tal cual, con evidencia observable
- [ ] HD2 Verificación/pruebas registradas con resultado real (remisión D-39/D-40)
- [ ] HD3 Sin regresiones conocidas (críticas abiertas ⇒ no Done)
- [ ] HD4 Roles/seguridad verificados donde aplique, sin afirmar corroboración general
- [ ] HD5 Tarjeta, XLSX del sprint y D-20 actualizados y coherentes
- [ ] HD6 Inspeccionado en Review (D-28) y registrado en D-27 antes de «Terminado»
