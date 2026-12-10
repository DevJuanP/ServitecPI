# Decisiones — registro autónomo del orquestador

Este archivo es el registro oficial de las decisiones que toma el equipo de agentes
(orquestador, planificador, ejecutor y revisor) **sin detenerse a preguntar al usuario**
mientras trabaja en completar los entregables de `entregables/`.

## Política de autonomía

- El objetivo es **no detenerse hasta que todos los entregables estén completos** y
  depositados en `entregables/D-xx-<slug>/`, con su cierre registrado en
  `data-entregables.json` (`estado: hecho`) y las salidas regeneradas.
- Cuando surja una decisión —una ambigüedad en la spec o en `falta`, un formato por
  elegir, una fuente incompleta con sustituto razonable, un conflicto menor entre
  fuentes, un orden de trabajo dentro de un entregable—, **decide con el mejor criterio
  disponible** (la spec del planificador, `AGENTS.md`, el JSON, la fuente real y los
  precedentes ya depositados), **registra la decisión en este archivo y continúa**.
  No esperes respuesta del usuario para seguir.
- Las decisiones ya registradas aquí **obligan** a los pasos siguientes: no las
  contradigas en silencio. Si una decisión anterior debe cambiar, anexa una entrada
  nueva que la reemplace y explique el motivo; nunca reescribas el historial.
- Detenerse sigue siendo obligatorio únicamente ante bloqueos materiales imposibles de
  resolver con criterio propio: FAIL persistente del revisor tras las rondas de
  corrección, fuente inexistente sin sustituto razonable, PR no mergeable, árbol sucio
  o rama/PR preexistente. Ante un bloqueo de esos, **registra primero la entrada de
  bloqueo en este archivo** (cuando haya una rama de trabajo donde commitearla) y
  repórtala en el chat con el D-xx, el paso y la rama/PR pendiente.

## Cómo se registra

- **Solo se anexa.** Cada decisión es una entrada nueva al final del registro, con
  correlativo `DEC-001`, `DEC-002`, … Nunca se borra ni se reescribe una entrada previa.
- Una entrada por decisión. Si en un entregable se tomaron varias, se anexa una por cada una.
- Quién escribe: el **ejecutor**, dentro de la misma rama `entregable/D-xx-<slug>` del
  entregable en curso, antes del commit de cierre (el orquestador no edita archivos y
  el planificador/revisor no modifican nada; ellos entregan la decisión en su reporte
  y el ejecutor la anexa tal cual).
- El revisor verifica que las entradas del entregable existan, sigan el formato y
  estén anexadas sin tocar entradas anteriores; su ausencia o un historial reescrito
  es FAIL.
- El orquestador anuncia cada decisión en el chat al relatar el paso correspondiente
  (con su correlativo `DEC-xxx`) y la cita en el cuerpo del PR y en el cierre visible.

## Formato de cada entrada

Copiar la plantilla al final del archivo, asignar el siguiente correlativo y completar
todos los campos:

```markdown
## DEC-001 — Título breve de la decisión

- **Fecha:** 2026-12-10
- **Entregable:** D-xx — Nombre del entregable (o «general» si aplica a toda la corrida)
- **Decidió:** orquestador | planificador | ejecutor | revisor
- **Contexto:** qué pregunta o ambigüedad apareció y dónde (spec, ficha, fuente, diff…).
- **Decisión:** qué se decidió, en concreto.
- **Alternativas descartadas:** qué otra cosa se pudo hacer y por qué no.
- **Motivo / fuente:** criterio aplicado y evidencia (spec, `AGENTS.md`, JSON, fuente real, precedente…).
- **Impacto:** qué archivos/entregables afecta y cómo se revertiría si hiciera falta.
```

## Registro

## DEC-001 — Se crea este registro y la política de autonomía sin pausa para preguntar

- **Fecha:** 2026-12-10
- **Entregable:** general
- **Decidió:** orquestador (por instrucción del usuario)
- **Contexto:** Al ejecutar el comando `/completar-todos`, el orquestador necesita cerrar
  los 44 entregables sin detenerse a consultar cada decisión que surja en el camino.
- **Decisión:** Crear `docs/decisiones.md` como registro obligatorio de toda decisión
  autónoma; ante una decisión, decidir con el mejor criterio disponible, anexar la
  entrada `DEC-xxx` en este archivo (vía el ejecutor, en la misma rama del entregable
  en curso) y continuar sin esperar respuesta del usuario.
- **Alternativas descartadas:** (a) Detener la corrida y preguntar en cada ambigüedad —
  interrumpe el trabajo y contradice el objetivo de completar todos los entregables.
  (b) Dejar las decisiones solo en el chat — no queda evidencia versionada ni obliga a
  los pasos siguientes. (c) Que las decisiones solo las escriba el usuario a mano —
  el usuario no está presente durante la corrida.
- **Motivo / fuente:** Instrucción directa del usuario del 2026-12-10; reglas del repo
  en `AGENTS.md` («JSON primero»: el cierre de cada entregable se refleja en
  `data-entregables.json` y en las salidas regeneradas).
- **Impacto:** Afecta al comando `.opencode/commands/completar-todos.md` y a los agentes
  orquestador, planificador, ejecutor (permiso de edición acotado a este archivo) y
  revisor. Reversible: basta retirar esos anexos; las entradas ya versionadas quedan
  como historial.

## DEC-002 — Se restaura desde HEAD el DOCX borrado de D-02 sin que entre al diff de D-03

- **Fecha:** 2026-12-10
- **Entregable:** D-03 — Informe de viabilidad (restauración previa de un archivo de D-02)
- **Decidió:** orquestador (decisión previa de la corrida, plasmada por el planificador)
- **Contexto:** Al abrir la rama de D-03, el árbol de trabajo trae un borrado sin stagear de `entregables/D-02-acta-de-constitucion/D-02-acta-de-constitucion.docx`, pese a que `data-entregables.json` en main marca D-02 como `hecho` con ese DOCX depositado.
- **Decisión:** Restaurar el archivo desde HEAD al inicio de la ejecución de D-03 y verificar que no aparece en `git status` ni en el diff; el archivo no entra al commit de D-03.
- **Alternativas descartadas:** (a) Incluir el borrado en el commit de D-03 — falsearía el cierre ya hecho de D-02 y mezclaría entregables. (b) Dejar el borrado en el árbol — contaminaría el diff acotado que exige la revisión.
- **Motivo / fuente:** `data-entregables.json` (D-02 `hecho`, DOCX depositado en el `donde`) y regla «JSON primero» de `AGENTS.md`.
- **Impacto:** Solo `entregables/D-02-acta-de-constitucion/D-02-acta-de-constitucion.docx` (vuelve a su estado HEAD). Reversible: el borrado podría repetirse, pero no es parte de esta entrega.

## DEC-003 — El informe de viabilidad se deposita en Markdown con slug reducido y transcripción literal en _fuentes/

- **Fecha:** 2026-12-10
- **Entregable:** D-03 — Informe de viabilidad
- **Decidió:** planificador
- **Contexto:** El `contenido` del JSON no fija extensión. La web entrega este tipo de informe en Word/PDF (a veces con Excel financiero aparte), mientras que los documentos narrativos ya cerrados del repo —D-01, D-11, D-12, D-30, D-34, D-35, D-36, D-38— están en Markdown; solo el acta formal D-02 está en DOCX A4. Además, un `.md` con el slug de la carpeta colisionaría con la ficha generada homónima.
- **Decisión:** Depositar el informe como `D-03-informe-viabilidad.md` (slug reducido, patrón de D-01/D-11/D-12) y la extracción literal como `_fuentes/D-03-extraccion-capitulo-1-4-y-4-7.md`; sin `_evidencias/`, sin DOCX/PDF/XLSX adicionales.
- **Alternativas descartadas:** (a) DOCX como D-02 — precedente de acta formal con aprobación, no de informe; rompería la línea D-11/D-12 del mismo DOCX fuente. (b) PDF solo — no editable y tablas no auditables. (c) XLSX único — el contenido exige informe narrativo de tres viabilidades. (d) Markdown + XLSX duplicado — dos fuentes de cifras divergibles sin que el contenido lo pida.
- **Motivo / fuente:** Jerarquía del curso: JSON sin extensión fijada → `AGENTS.md` y precedentes depositados → estructura de la fuente preservada por transcripción en `_fuentes/`. Investigación web: Asana, Atlassian, OBS e Investopedia (fuentes citadas en la spec de D-03).
- **Impacto:** Dos archivos nuevos en `entregables/D-03-informe-de-viabilidad/`. Reversible: conversión a DOCX/PDF en D-70 si el consolidado lo exige.

## DEC-004 — El presupuesto es un supuesto declarado en soles, con contingencia del 10% y coste recurrente separado

- **Fecha:** 2026-12-10
- **Entregable:** D-03 — Informe de viabilidad
- **Decidió:** planificador
- **Contexto:** La fuente no contiene ninguna tabla de presupuesto ni precios: §4.7 (P[231]) lista las categorías de coste futuro pero declara que no se aportaron cotizaciones ni ventas históricas. El JSON exige «presupuesto desglosado» y «contingencia del 10 por ciento».
- **Decisión:** Construir el presupuesto como supuesto declarado del caso académico: horas imputadas valorizadas (S/ 8,800), desembolsos directos supuestos por infraestructura/hosting/dominio/BD-respaldo/seguridad/ambiente (S/ 1,650), subtotal S/ 10,450, contingencia del 10% (S/ 1,045) y total económico S/ 11,495; el coste recurrente anual (S/ 7,950) se presenta como escenario post-proyecto separado, no sumado. Cada tabla se rotula como supuesto sin cotizaciones.
- **Alternativas descartadas:** (a) Presupuesto cero de personal por ser trabajo académico — infravalora el coste económico que la viabilidad debe mostrar. (b) Buscar precios web y presentarlos como cotizaciones del proyecto — la fuente no los aporta y serían fuentes inventadas para el caso. (c) Sumar la operación anual al total — mezcla el horizonte del prototipo (semana 7) con un año futuro de producción que el alcance excluye.
- **Motivo / fuente:** Categorías de P[231] en `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` §4.7; cautela de D-11 §1.3.2; `contenido` y `falta` del registro D-03 en `data-entregables.json`.
- **Impacto:** Importes de §4.1–4.2 del informe y cifras citadas en el `donde` del JSON al cerrar. Reversible: sustituir supuestos por cotizaciones reales cuando existan, anexando la DEC que reemplace esta.

## DEC-005 — El retorno se analiza por escenarios y punto de equilibrio, sin VPN/TIR, y el veredicto económico es condicionado

- **Fecha:** 2026-12-10
- **Entregable:** D-03 — Informe de viabilidad
- **Decidió:** planificador
- **Contexto:** `falta` exige «análisis de retorno», pero la fuente prohíbe presentar VPN, TIR o rentabilidad como cifras reales (P[231]: sin cotizaciones ni ventas históricas) y D-11 §1.3.2 prohíbe afirmar ahorros monetarios sin registro operativo. No hay volúmenes de citas ni horas medidas en ninguna fuente.
- **Decisión:** Analizar el retorno solo como escenarios declarados de una variable (horas administrativas evitadas × S/ 15/h supuesto): ROI a 1 año bruto de −73,9 % (200 h), −34,8 % (500 h) y +4,4 % (800 h), con punto de equilibrio de 766,3 horas/año; complementar con el retorno no monetario (metas SMART OBJ1–OBJ3 y Tabla 4, etiquetados como metas/cualitativos). Veredicto económico: condicionado; viable técnica y operativamente como prototipo, sin afirmar rentabilidad comercial.
- **Alternativas descartadas:** (a) Un ROI único positivo con ventas/volúmenes inventados — fabricaría la conclusión que la fuente manda no afirmar. (b) Omitir lo monetario — incumpliría `falta`. (c) Calcular VPN/TIR con tasa y flujos supuestos — contradice directamente P[231].
- **Motivo / fuente:** P[231] y D-11 §1.3.2; teoría de viabilidad financiera (coste-beneficio y ROI con supuestos explícitos) de Asana e Investopedia, fuentes citadas en la spec de D-03.
- **Impacto:** Apartado 4.3 y conclusión del informe. Reversible: con registro operativo real (horas, errores, cotizaciones) el análisis se rehace y esta DEC queda reemplazada por una nueva.

## DEC-006 — Shell denegada en la corrida del ejecutor: restauración D-02, barrido directo, regeneración y commit quedan pendientes del orquestador

- **Fecha:** 2026-12-10
- **Entregable:** D-03 — Informe de viabilidad
- **Decidió:** ejecutor
- **Contexto:** Al ejecutar los pasos mecánicos de la spec (restaurar el DOCX de D-02 desde HEAD, extraer el DOCX con Python, correr `python build.py` y `python entregables/generar-entregables.py`, y commitear), la herramienta de shell de la sesión del ejecutor respondió «Permission denied: shell» en todos los intentos. La rama sí es `entregable/D-03-informe-de-viabilidad` (verificado leyendo `.git/HEAD`). El DOCX de D-02 no está en el árbol (solo su ficha), por lo que la restauración de DEC-002 no pudo ejecutarse en esta pasada.
- **Decisión:** Ejecutar todo lo realizable sin shell —reconconfirmar §1.4 y §4.7 contra las extracciones literales ya depositadas D-12 (Bloque B) y D-30 (§B.2, §A con SHA-256/tamaño/conteos), depositar `_fuentes/D-03-extraccion-capitulo-1-4-y-4-7.md` y `D-03-informe-viabilidad.md`, cerrar el registro D-03 en el JSON y anexar DEC-002 a DEC-005— y dejar constancia de lo pendiente en `_fuentes/` y aquí, sin inventar el barrido directo ni la regeneración como ejecutados.
- **Alternativas descartadas:** (a) Detenerlo todo sin depositar nada — desperdicia el trabajo documental realizable y verificable contra D-12/D-30. (b) Afirmar en `_fuentes/` que el barrido Python de las 23 tablas se ejecutó — sería falso. (c) Editar a mano la ficha D-03 o `index.html` para simular la regeneración — prohibido por la spec y por `AGENTS.md`.
- **Motivo / fuente:** Permiso de shell denegado por la sesión (mismo bloqueo ya registrado en D-30 §D); regla del ejecutor de ejecutar el resto, dejar constancia y no inventar el contenido faltante.
- **Impacto:** Pendiente del orquestador antes del merge: (1) `git restore --source=HEAD --worktree -- entregables/D-02-acta-de-constitucion/D-02-acta-de-constitucion.docx`; (2) re-correr el barrido directo del DOCX si el revisor lo exige; (3) `python build.py` y `python entregables/generar-entregables.py`; (4) commit único `cierra D-03: informe de viabilidad` sin el DOCX de D-02 en el diff. Reversible: al completarse esos pasos, esta DEC queda como constancia histórica de la desviación.
