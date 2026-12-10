# D-28 — Actas de Sprint Review y Retrospectiva (registro documental condensado)

- **Fecha de redacción:** 2026-12-10 (fecha real de redacción; no es fecha de ceremonia).
- **Marco:** corrida condensada DEC-013. Estas actas se redactan desde la evidencia depositada (D-21, D-22 a D-25, D-26, D-27 y el tablero Trello verificado el 2026-12-10), **no** son transcripción de sesiones celebradas en las semanas 1-8 ni afirman asistencia, demo ni feedback (nada de ello consta en las fuentes).
- **Operador Scrum / titular D-28:** Sebastian Francisco Egusquiza Jimenez.
- **Participantes por rol convocados:** titulares por carril del lote de cada sprint según la tabla de cada acta; el resto de carriles consta solo como rol disponible, **sin afirmar asistencia**.
- **Regla de lectura:** la Sprint Review inspecciona documentalmente el alcance frente al Goal del sprint y la Definition of Done de D-26; estar en la lista «En revisión (Review)» **no** equivale a Done. Ningún texto de estas actas declara Done, Goal cumplido en sentido DoD, ni pase a «Terminado (DoD)».
- **Cláusula común de las cuatro Sprint Review:** «Done estricto (HD1–HD6): 0 pts. La aceptación de este acta es documental y no convierte código Hecha en Done: HD2 sigue pendiente de D-39/D-40 y HD6 de una Review celebrada; por tanto ninguna HU del lote pasa a Terminado en D-28.»

---

## Sprint 1 (semanas relativas 1-2)

### Sprint Review — Sprint 1

**1. Goal inspeccionado (literal D-21):** «Dejar utilizable la base del sistema: registro e inicio de sesión con roles, alta de asesor por el administrador y catálogo público/administrable con inventario visible.»

**2. Alcance inspeccionado documentalmente:** HU-01, HU-02, HU-08, HU-09, HU-10, HU-11, HU-12, HU-15, HU-16, HU-19 y HU-20 (11 HU / 28 pts); tarjeta Goal https://trello.com/c/ycIfs1Qs; ubicación actual de las 11 HU y del Goal: «En revisión (Review)». Las checklists «Tareas Sprint 1» constan sin marcar en el tablero como hecho de planificación; **no** son verificación HD2.

**3. Cantidades (D-27):** comprometido 11 HU / 28 pts; código sin excepción 28 pts; Done estricto 0 pts; sin excepciones HU-44/HU-45 en este sprint.

**4. Estado frente a la DoD (D-26):** HD1 (Hecha ≠ Done) no satisfecha en sentido estricto salvo las excepciones declaradas (ninguna en este lote); HD2 pendiente —D-39 sin matriz HU↔caso y D-40 sin casos ejecutados con evidencia—, lo que bloquea todo Done estricto (0 declarado en D-27)—; HD3 y HD4 sin verificación registrada que afirmar (no se declara «sin regresiones» ni «seguro» en general); HD5 coherencia tarjeta/XLSX/D-20 constatada, con las checklists de planificación sin marcar (no equivalen a verificación); HD6: este acta deja constancia de la inspección **documental** del alcance, pero **no** sustituye una Sprint Review celebrada con stakeholders → HD6 queda a lo sumo parcial documental y Done sigue en 0 por HD2. Solo pasaría a Terminado una historia con HD1–HD6 completos (evidencia D-40 + inspección + D-27), lo que no ocurre en D-28.

**5. Qué no se acepta como Done:** todo el lote en sentido DoD (Done 0 en los cuatro sprints); HU-44 No Done y HU-45 Parcial solo afectan al Sprint 4.

**6. Adaptaciones / backlog:** sin feedback constatado no se añaden ítems nuevos. La gestión de retorno o reformulación de HU-44/HU-45 queda pendiente tras D-28/D-40 con decisión nueva (DEC-043), sin mover tarjetas en D-28.

**7. Evidencia:** `_evidencias/D-28-01-tablero-completo.png` (estado acumulado al cierre documental) y `_evidencias/D-28-02-goal-sprint-1.png` (Goal Sprint 1); método y verificación visual en `_fuentes/D-28-verificacion-trello.md`.

**Titulares por carril del lote:** Juan Alonso Esteban Pajuelo Chipana — HU-01, HU-08, HU-10, HU-11, HU-12, HU-15, HU-19, HU-20; Sebastian Alejandro Alegria Quispe — HU-02, HU-09, HU-16; operador Scrum Sebastian Francisco Egusquiza Jimenez.

### Retrospectiva — Sprint 1

**Qué salió bien (hechos depositados):** el tablero existente se reutilizó sin duplicar (D-22, DEC-014); el Goal del Sprint 1 quedó creado sin puntos, fuera de la suma comprometida; las 11/11 checklists «Tareas Sprint 1» existen en sus tarjetas.

**Qué mejorar / desviaciones reales:** `add_member` fue rechazado por MCP en 8 HU de Juan (D-22 §4, error exacto registrado); Sebastian Alejandro no es identificable como miembro Trello (lonelyglitch_ no equiparado), responsable por comentario solo en HU-02/HU-09/HU-16; Oscar no es miembro del tablero.

| Acción | Responsable (por rol) | Momento / remisión |
|---|---|---|
| Mantener el responsable por comentario si MCP no permite miembro, sin equiparar identidades | Sebastian Francisco Egusquiza Jimenez | Antes de cualquier nueva asignación por miembro; D-22 §4 |
| Al abrir el siguiente sprint, lote a Review, nunca directo a Terminado sin DoD | Sebastian Francisco Egusquiza Jimenez | Al abrir el sprint siguiente; DEC-018 |
| Gestionar D-39/D-40; checklist de planificación ≠ verificación HD2 | Sebastian Francisco Egusquiza Jimenez / Juan Alonso Esteban Pajuelo Chipana | Antes de reclasificar ningún Done; D-39/D-40 |

---

## Sprint 2 (semanas relativas 3-4)

### Sprint Review — Sprint 2

**1. Goal inspeccionado (literal D-21):** «Completar el flujo principal de citas sin solapamientos: el cliente solicita según tipos y disponibilidad, el administrador agenda en su nombre, y el asesor consulta y aprueba su agenda.»

**2. Alcance inspeccionado documentalmente:** HU-03, HU-04, HU-05, HU-07, HU-24, HU-25, HU-27, HU-28 y HU-30 (9 HU / 27 pts); tarjeta Goal https://trello.com/c/wF3ZVt7O; ubicación actual: «En revisión (Review)». Checklists «Tareas Sprint 2» sin marcar: hecho de planificación, no verificación HD2.

**3. Cantidades (D-27):** comprometido 9 HU / 27 pts; código sin excepción 27 pts; Done estricto 0 pts; sin excepciones HU-44/HU-45 en este sprint.

**4. Estado frente a la DoD (D-26):** HD1 Hecha ≠ Done; HD2 pendiente (D-39 sin matriz; D-40 sin casos con evidencia) —bloqueo Done estricto 0 declarado en D-27—; HD3/HD4 sin verificación registrada que afirmar; HD5 coherencia tarjeta/XLSX/D-20 constatada con checklists de planificación sin marcar; HD6 inspección documental registrada en este acta, sin sustituir Review celebrada con stakeholders → parcial documental, Done 0 por HD2. Ninguna historia del lote cumple HD1–HD6 completos en D-28.

**5. Qué no se acepta como Done:** todo el lote en sentido DoD (Done 0).

**6. Adaptaciones / backlog:** sin feedback constatado no se añaden ítems nuevos; retorno/reformulación HU-44/HU-45 pendiente tras D-28/D-40 con decisión nueva, sin mover tarjetas en D-28.

**7. Evidencia:** `_evidencias/D-28-03-goal-sprint-2.png`; manifiesto `_fuentes/D-28-verificacion-trello.md`.

**Titulares por carril del lote:** Juan Alonso Esteban Pajuelo Chipana — HU-03, HU-05, HU-07, HU-24, HU-25, HU-27, HU-28; Sebastian Alejandro Alegria Quispe — HU-04, HU-30; operador Scrum Sebastian Francisco Egusquiza Jimenez.

### Retrospectiva — Sprint 2

**Qué salió bien:** el lote del Sprint 1 pasó a Review conservando checklists y comentarios (DEC-018); el Goal del Sprint 2 quedó creado sin puntos, fuera de la suma de 27 pts.

**Qué mejorar / desviaciones reales:** el intento único de `memberId` en ítems de HU-03 fue rechazado en runtime («args due/memberId are not enabled», D-23 §5) → Juan quedó como responsable por comentario; el schema MCP no garantiza el runtime.

| Acción | Responsable (por rol) | Momento / remisión |
|---|---|---|
| No reintentar operaciones rechazadas en runtime sin evidencia nueva de habilitación | Sebastian Francisco Egusquiza Jimenez | Antes de cualquier reintento; D-23 §5 |
| Mantener el patrón de lote completo a Review (nunca directo a Terminado) | Sebastian Francisco Egusquiza Jimenez | Al abrir el sprint siguiente; DEC-018/DEC-024 |
| Dejar criterio y respaldo literales en la tarjeta como base de la inspección documental posterior | Titulares por carril | Antes de cerrar el sprint siguiente; D-23/D-24 |

---

## Sprint 3 (semanas relativas 5-6)

### Sprint Review — Sprint 3

**1. Goal inspeccionado (literal D-21):** «Completar la operación diaria: mantenimiento completo de catálogo e inventario, seguimiento de la agenda y avisos al usuario cuando su cita es aprobada o cancelada.»

**2. Alcance inspeccionado documentalmente:** HU-06, HU-17, HU-18, HU-21, HU-22, HU-23, HU-26, HU-29, HU-31, HU-32, HU-33, HU-34 y HU-35 (13 HU / 29 pts); tarjeta Goal https://trello.com/c/oLjnB6az; ubicación actual: «En revisión (Review)». Nota: HU-18 «Hecha*» sin endpoint público dedicado, con respaldo ProductoDetalle.jsx, contada sin excepción con nota en D-27 (no es excepción nueva). Checklists «Tareas Sprint 3» sin marcar: planificación, no verificación HD2.

**3. Cantidades (D-27):** comprometido 13 HU / 29 pts; código sin excepción 29 pts; Done estricto 0 pts; sin HU-44/HU-45 en este sprint.

**4. Estado frente a la DoD (D-26):** HD1 Hecha ≠ Done; HD2 pendiente (D-39/D-40) —Done estricto 0—; HD3/HD4 sin verificación registrada que afirmar; HD5 coherencia tarjeta/XLSX/D-20 constatada; HD6 parcial documental (este acta), sin sustituir Review celebrada. Ninguna historia cumple HD1–HD6 en D-28.

**5. Qué no se acepta como Done:** todo el lote en sentido DoD (Done 0).

**6. Adaptaciones / backlog:** sin feedback constatado no se añaden ítems nuevos; HU-44/HU-45 se tratan en el Sprint 4 y su gestión queda pendiente tras D-28/D-40 con decisión nueva.

**7. Evidencia:** `_evidencias/D-28-04-goal-sprint-3.png` y muestra HU-06 en `_evidencias/D-28-08-hu06-sprint3-checklist.png`; manifiesto `_fuentes/D-28-verificacion-trello.md`.

**Titulares por carril del lote:** Juan Alonso Esteban Pajuelo Chipana — HU-06, HU-21, HU-22, HU-26, HU-29, HU-31, HU-33, HU-34, HU-35; Sebastian Alejandro Alegria Quispe — HU-17, HU-18, HU-23, HU-32; operador Scrum Sebastian Francisco Egusquiza Jimenez.

### Retrospectiva — Sprint 3

**Qué salió bien:** el lote del Sprint 2 pasó a Review (DEC-024); 13/13 checklists «Tareas Sprint 3» creadas sin memberId/due y con comentario de responsable por HU (DEC-027).

**Qué mejorar / desviaciones reales:** el mini-DoR provisional rigió sin pasar por la lista DoR en la corrida condensada (cláusula D-26 §4: el historial no se reescribe); las limitaciones MCP de membresía persisten; sin resultados de pruebas por historia (HD2 pendiente).

| Acción | Responsable (por rol) | Momento / remisión |
|---|---|---|
| Desde la vigencia de D-26, aplicar PB → DoR → Sprint para trabajo nuevo, sin reescribir D-22 a D-25 | Sebastian Francisco Egusquiza Jimenez | Antes de abrir trabajo nuevo; D-26 §4 |
| Responsable siempre por comentario mientras `add_member`/`memberId` sigan rechazados | Sebastian Francisco Egusquiza Jimenez | Antes de cualquier asignación; DEC-027 |
| Remitir la verificación por historia a D-39/D-40; no marcar checklists de planificación como evidencia | Sebastian Francisco Egusquiza Jimenez / Juan Alonso Esteban Pajuelo Chipana | Antes de reclasificar Done; D-39/D-40 |

---

## Sprint 4 (semanas relativas 7-8)

### Sprint Review — Sprint 4

**1. Goal inspeccionado (literal D-21):** «Cerrar el prototipo con el panel de administración/asesor y el asistente que responde y recomienda hardware desde el catálogo según presupuesto, declarando sus límites cuando no hay coincidencia.»

**2. Alcance inspeccionado documentalmente:** HU-13, HU-14, HU-36, HU-37, HU-38, HU-39, HU-40, HU-41, HU-42, HU-43, HU-44 y HU-45 (12 HU / 27 pts); tarjeta Goal https://trello.com/c/0Wxhyk2k; ubicación actual del lote completo: «En revisión (Review)». Checklists «Tareas Sprint 4» sin marcar: planificación, no verificación HD2.

**3. Cantidades (D-27):** comprometido 12 HU / 27 pts; código sin excepción 10 HU / 22 pts; código incluyendo HU-44 con observación 25 pts en el sprint (109 pts en total); Done estricto 0 pts. HU-44 (3 pts) es **No Done**: excepción que falla HD1 —si ningún producto cabe en el presupuesto, «hoy recomienda igual fuera de él»—. HU-45 (2 pts) es **Parcial**: la derivación no está en todos los temas del guion (D-54 pendiente). Ninguna de las dos se entrega como hecha (DEC-037/DEC-041).

**4. Estado frente a la DoD (D-26):** HD1 incumplida en HU-44 (excepción declarada); HD2 pendiente para todo el lote (D-39 sin matriz; D-40 sin casos con evidencia); HD3/HD4 sin verificación registrada que afirmar; HD5 coherencia tarjeta/XLSX/D-20 constatada; HD6 parcial documental por este acta, sin sustituir la Review celebrada con stakeholders. Ritmo (DEC-042): código por sprint 28/27/29/22, media 26,50 pts frente a la referencia supuesta 27,75 (−1,25; −4,5 %) —no es «velocidad observada», porque Done = 0 (la observada sería 0,00 y no es utilizable hasta cerrar HD2/HD6)—.

**5. Qué no se acepta como Done:** todo el lote en sentido DoD (Done 0); en particular HU-44 No Done y HU-45 Parcial, solo en este Sprint 4.

**6. Adaptaciones / backlog:** sin feedback constatado no se añaden ítems nuevos. El retorno a Product Backlog o la reformulación de HU-44/HU-45 se decide tras D-28/D-40 con decisión nueva (DEC-043), sin mover tarjetas en D-28.

**7. Evidencia:** `_evidencias/D-28-05-goal-sprint-4.png`, `_evidencias/D-28-09-hu39-sprint4-checklist.png` y `_evidencias/D-28-10-hu44-excepcion-sprint4.png` (se lee en la descripción la observación «si ningún producto cabe en el presupuesto, hoy recomienda igual fuera de él»); manifiesto `_fuentes/D-28-verificacion-trello.md`.

**Titulares por carril del lote:** Juan Alonso Esteban Pajuelo Chipana — HU-13, HU-14; Sebastian Alejandro Alegria Quispe — HU-36, HU-37, HU-38; Yaxon Paul Calle Castillo — HU-39 a HU-45 (bloque asistente, con Juan de apoyo en todo el bloque IA); operador Scrum Sebastian Francisco Egusquiza Jimenez.

### Retrospectiva — Sprint 4

**Qué salió bien:** el lote del Sprint 3 pasó a Review (DEC-031); tras D-27 el lote del Sprint 4 quedó completo en Review (estado del tablero 0/1/0/49/0 = 50); las excepciones HU-44/HU-45 son visibles en sus tarjetas.

**Qué mejorar / desviaciones reales:** HU-44 y HU-45 incumplen su criterio tal cual; HD2/D-40 sigue sin ejecutar; la descripción del tablero no pudo anexar el párrafo de D-26 (Op1 de D-26 «No ejecutada», `action: Expected "create"`), pendiente mecánico del titular.

| Acción | Responsable (por rol) | Momento / remisión |
|---|---|---|
| Corregir HU-44 o reformular su criterio en refinamiento y reverificarla; hasta entonces, No Done | Yaxon Paul Calle Castillo, con apoyo de Juan Alonso Esteban Pajuelo Chipana | Antes de reclasificarla; DEC-037/DEC-041 |
| Completar la derivación de HU-45 en todos los temas del criterio/guion aplicable, o reformulación declarada y reverificación; hasta entonces, Parcial | Yaxon Paul Calle Castillo, con apoyo de Juan Alonso Esteban Pajuelo Chipana | Antes de reclasificarla; D-54 |
| Cerrar D-39 (matriz, con Juan) y D-40 (ejecución, con Sebastian Alejandro) antes de reclasificar Done, nombrar velocidad observada y mover a Terminado; el retorno de HU-44/45 a PB se decide entonces con decisión nueva | Sebastian Francisco Egusquiza Jimenez, con Juan Alonso Esteban Pajuelo Chipana y Sebastian Alejandro Alegria Quispe | Antes de cualquier paso a Terminado; DEC-043/DEC-046 |

---

### 7.3 Decisión de cierre común (las cuatro Sprint Review)

Ninguna tarjeta pasa a «Terminado (DoD)» en D-28: HD2 sigue pendiente para las 43 HU «Hecha» pendientes de D-39/D-40, y HD1 está incumplida en HU-44 con HU-45 parcial, aunque la inspección documental HD6 queda registrada en estas actas y las cantidades constan en D-27; mover tarjetas afirmaría un Done incompleto contra D-26 §§5/7 y DEC-041. El tablero tras D-28 debe seguir en 0/1/0/49/0 = 50, salvo cambio externo detectado y declarado en la relectura (`_fuentes/D-28-verificacion-trello.md` §5).
