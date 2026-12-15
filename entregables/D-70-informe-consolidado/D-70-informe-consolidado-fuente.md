# D-70 — Informe consolidado

## Portada

> **Redacción nueva del curso 02423.** No reproduce la portada de la fuente Grupo 10 (que corresponde a otro curso y grupo); la procedencia del antecedente se declara en la nota final de esta sección.

| Campo | Dato |
| --- | --- |
| Proyecto Integrador 02423 — SERVITEC | Informe del proyecto |
| Curso | Proyecto Integrador (02423), Computación e Informática / Tecnologías de la Información, sexto ciclo, periodo 2026 |
| Equipo (5) | Juan Alonso Esteban Pajuelo Chipana · Oscar Eduardo Carrillo Bautista · Yaxon Paul Calle Castillo · Sebastian Francisco Egusquiza Jimenez · Sebastian Alejandro Alegria Quispe |
| Responsable de este informe | Oscar Eduardo Carrillo Bautista — Gestión e Informe |
| Fecha de depósito | 2026-12-10 (fecha real del depósito original; no se inventa fecha de inicio de sprints) |
| Documento | `D-70-informe-consolidado-fuente.md` (MD fuente canónica), `D-70-informe-consolidado.docx` (editable regenerado desde ella) y `D-70-informe-consolidado.pdf` (PDF regenerado desde ella); cadena, tamaños y SHA-256 vigentes en `_fuentes/D-70-manifiesto-fuentes-inventario.md` §9 (la versión anterior del depósito 2026-12-10 se conserva allí como histórico) |
| Dependencias | D-11, D-12 y D-13 (hechos) |
| Actualización | 2026-12-15 — auditoría de solo lectura de los tres repositorios finales (`docs/repos-finales.md`) |

> **Actualización 2026-12-15 (auditoría de solo lectura de los tres repositorios finales).** El estado actual del sistema se contrastó con `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760` (`../repos-finales/Fron-Servitec`), `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544` (`../repos-finales/Servitec-admin-front`) y `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (`../repos-finales/Servitec-api`), según `docs/repos-finales.md` §1–§3. La procedencia histórica (extracción del DOCX del Grupo 10, rangos `P[]`/`T[]`, monorepo legado) se conserva rotulada como tal y no describe el estado actual. Esta actualización es documental y de solo lectura: no se ejecutaron pruebas, smoke, build ni la aplicación, no se levantó ningún servicio y no se afirma funcionamiento en vivo, despliegue, API viva, grabación ni conformidad. Fecha de auditoría: 2026-12-15.

**Nota de procedencia.** Este informe reencuadra al curso 02423 un informe antecedente del Grupo 10 (`servitec - docs/SERVITEC_Informe_Final_Grupo10.docx`, SHA-256 `22d9a31f…a68`, 276 párrafos y 23 tablas según barrido directo depositado en `_fuentes/D-10-extraccion-estructura-informe.md`). El reencuadre no atribuye autoría cruzada: los textos literales se rotulan «Texto de la fuente» con su ubicación `P[]`/`T[]`, y todo lo demás es «Redacción nueva del curso 02423» o «Remisión» a un entregable del curso. Donde el plan de acción y la ficha de D-10 difieren de la portada de la fuente (curso, equipo de cinco, responsable), prevalecen los datos del curso 02423.

## Nota de alcance y estructura

> **Redacción nueva del curso 02423.** Qué es y qué no es este documento, y cómo leer cada bloque.

**Qué es este consolidado (base D-10).** Un informe legible de principio a fin, reencuadrado al curso 02423 según la plantilla Nivel 2 (introducción, tres capítulos, cierre y anexos), con trazabilidad exacta a la evidencia depositada en los entregables cerrados. Las piezas nucleares del cierre —conclusiones y recomendaciones del curso, glosario operativo y referencias— se incorporan legibles desde D-13, porque sin ellas el informe no se leería completo.

**Qué no es.** No es el DOCX del Grupo 10 editado ni su transcripción integral, ni duplica los cuerpos de D-20 a D-42 (cada pieza vive una sola vez en su entregable y aquí se remite por ruta), ni es —en su texto base D-10— el consolidado editable/PDF final: esa consolidación es D-70, depositado como fuente Markdown canónica más DOCX y PDF regenerados desde ella en la actualización 2026-12-15; lo que no pudo regenerarse se declara en el manifiesto. «Completo» significa aquí macroestructura completa y legible con remisiones, no copia de todos los anexos técnicos (DEC-094).

**Alcance D-70 (actualización).** Este consolidado parte del texto de D-10 sin re-extraer el DOCX Grupo 10 y añade, rotuladas «Actualización D-70 — redacción nueva del curso 02423», las secciones posteriores cerradas tras D-10: asistente y skill/evidencia (D-50…D-54) en §2.5, y datos demo (D-63) y video de respaldo (D-62) en §3.4, los estados actualizados del Anexo B (con fila 8 nueva), filas al final del Anexo C y la subsección de método en el Anexo D. En la actualización 2026-12-15 se rehace el consolidado desde D-10 actualizado (arquitectura en tres repos, datos `V1`–`V5` con `chat_messages` creada por Hibernate, 10 tablas/57 campos, API de 32 operaciones con 8 de chat, rate limit 20/min y 300/día→429, feedback, escalamiento y analytics solo ADMIN, suite de 17 métodos/4 clases no ejecutada, D-40 3.ª pasada 0/7 por autenticación PostgreSQL, D-42 con 12 riesgos RS-01…RS-12, D-41 CI no instalado en los tres repos, D-50–D-54/D-62/D-63/D-35/D-37/D-38 alineados), se conserva el histórico rotulado y se regeneran DOCX y PDF desde la fuente. La renumeración formal de anexos sigue siendo de D-72.


**Mapeo plantilla → fuente (obligatorio, DEC-093).** La fuente real tiene **cuatro capítulos** más anexo complementario (barrido directo, `_fuentes` §A), aunque su introducción afirma «tres capítulos» (P[46]) y su índice no anuncia el capítulo 4. El `donde` previo de este entregable («estructura correcta en tres capítulos») **no** se repite como afirmación estructural. La correspondencia usada es:

| Macroestructura D-10 (plantilla Nivel 2) | Fuente Grupo 10 | Procedencia principal |
| --- | --- | --- |
| Portada / datos | Contexto de la fuente solo como procedencia | Redacción nueva del curso (plan de acción) |
| Introducción | Introducción de la fuente (P[42]–P[47]) | Redacción nueva desde D-11 §1.1, D-12 y D-13 §1 |
| Capítulo 1. Diagnóstico y justificación | Capítulo 1, §§1.1–1.4 (P[49]–P[87]) | D-11 completo; §1.4 desde D-12 |
| Capítulo 2. Análisis, diseño y planificación | Capítulos 2 y 3 de la fuente (§§2.1–2.6 y §§3.1–3.2.8) | D-12 (objetivos/beneficiarios), D-20/D-21/D-26, síntesis remitidas de D-30…D-35/D-39 |
| Capítulo 3. Implementación, ejecución y estado actual | Capítulo 4 de la fuente, §§4.1–4.8 (P[212]–P[238]) | D-22…D-28, D-30, D-36…D-42, con su estado real |
| Cierre — Conclusiones y recomendaciones | Secciones finales **ausentes** en el cuerpo (solo índice P[36]–P[39]); §4.8 es un conjunto distinto | D-13 (C1–C3/R1–R3 de redacción nueva del curso, DEC-091) |
| Referencias | Bibliografía de la fuente: 0 entradas | Lista APA rehecha en D-13 §5 |
| Anexos | Anexo complementario P[239]–P[276]; glosario de la fuente: 0 términos | Glosario operativo e índice preliminar de este informe; renumeración formal en D-72 |

La agrupación de los capítulos 2 y 3 de la fuente dentro del macrocapítulo 2 de D-10 se declara aquí y en el Anexo C; no se renumera la fuente en silencio: cada bloque declara su capítulo/epígrafe fuente o su entregable del curso.

**Guía de lectura.** «Texto de la fuente» = transcripción literal con ubicación `P[]`/`T[]` (numeración del barrido depositado en `_fuentes`; equivale a la de D-13/D-30 menos un número). «Redacción nueva del curso 02423» = texto de este informe, nunca atribuido a la fuente. «Remisión» = resumen breve más la ruta exacta del entregable donde vive el detalle.

**Advertencia de estado (léase antes de los capítulos).** En el curso rige: Done estricto **0** (D-27; 45 HU / 111 pts comprometidos, 106 pts de código sin excepción y 109 incluyendo HU-44 con observación; reauditoría D-20 2026-12-15: 44 HU hechas en código —42 exactas y 2 con observación: HU-18* sin endpoint dedicado y HU-44 con E-03 vigente— y HU-45 parcial), batería de pruebas bloqueada **0/7** (D-40, 3.ª pasada 2026-12-15 por autenticación PostgreSQL; por lectura, perfil `test` con `validate` frente a `chat_messages` fuera de Flyway; suite real de 17 métodos en 4 clases no ejecutada) y CI propuesto **no instalado** en ninguno de los tres repositorios finales (D-41; sin `.github/workflows`). Ningún capítulo de este informe debe leerse como cierre verificado de sprints, pruebas, seguridad ni despliegue: cada afirmación de estado lleva su evidencia y su cautela en el punto donde aparece.

## Índice del documento (manual, sin paginación)

> **Actualización D-70 — redacción nueva del curso 02423.** Índice manual de la fuente Markdown. La paginación se fija al generar DOCX/PDF; en Word/LibreOffice puede actualizarse el campo de contenido si se inserta uno.

- Portada
- Nota de alcance y estructura
- Índice del documento (manual, sin paginación) y lista de figuras
- Introducción
- Capítulo 1. Diagnóstico y justificación (§§1.1–1.4)
- Capítulo 2. Análisis, diseño y planificación (§§2.1–2.5)
- Capítulo 3. Implementación, ejecución y estado actual (§§3.1–3.5)
- Cierre — Conclusiones y recomendaciones del curso 02423
- Referencias
- Anexos A–D (A. Glosario operativo · B. Índice preliminar de anexos · C. Mapa de trazabilidad · D. Método)

**Lista de figuras (numeración preliminar de D-70; la correlativa formal de anexos corresponde a D-72).** Figura 1. Arquitectura de los tres repositorios finales SERVITEC (§3.1; SVG enlazado, no incrustado en DOCX/PDF). Figura 2. Infografía histórica del monorepositorio SERVITEC (§3.1; PNG histórico incrustado). Figura 3. Portal público: sección de catálogo/combos (§3.4). Figura 4. Registro de citas del portal (§3.4). Figura 5. Panel de administración: agenda de citas (§3.4). Figura 6. Panel de administración: catálogo e inventario (§3.4). Figura 7. Panel de administración: usuarios y roles (§3.4).

## Introducción

> **Redacción nueva del curso 02423**, construida desde D-11 §1.1, D-12 (objetivo general) y D-13 §1. No es la introducción de la fuente, que aquí solo se cita en una frase literal permitida, rotulada abajo.

El problema que origina el proyecto es de gestión: en la organización del caso, la atención técnica se apoyaba en canales fragmentados —mensajería instantánea y hojas de cálculo aisladas— sin repositorio centralizado de citas, catálogo ni historial. Esa fragmentación impedía reconstruir la secuencia de atención de un cliente, controlar la disponibilidad real del inventario y ofrecer una experiencia consistente (diagnóstico situacional, D-11 §1.1; fuente §1.1, P[51]).

Frente a ello, el proyecto propone un prototipo web que centraliza tres funciones: el registro y la asignación de citas técnicas, la consulta de un catálogo de componentes organizado por categorías y subcategorías con fichas técnicas, y la administración de usuarios con roles. El objetivo general, literal de la fuente vía D-12 §2.1.1/P[96] de este barrido, es: «Diseñar y desarrollar, hasta la semana 7 del período académico, un prototipo web funcional de Servitec con React con Vite, Spring Boot (Java) y PostgreSQL que permita registrar usuarios, consultar un catálogo por categorías y administrar citas, verificando su funcionamiento mediante al menos seis escenarios funcionales documentados».

La solución propuesta se apoya en un stack de tres capas —React con Vite en la presentación, Spring Boot (Java) bajo MVC en la lógica y PostgreSQL en la persistencia—, elegido en el diseño por separación de responsabilidades e integridad referencial (fuente §2, P[89]–P[91] y Tabla 5/T5; arquitectura del curso en D-30). Este informe D-10 consolida, con la nomenclatura del curso 02423, el diagnóstico (D-11), los objetivos y la justificación (D-12), la planificación y el backlog (D-20, D-21, D-26), el diseño técnico (D-30…D-35) y la evidencia de ejecución y estado (D-22…D-28, D-36…D-42), cerrando con el aparato crítico de D-13. El detalle de cada pieza vive en su entregable; aquí se integra su lectura completa y trazable.

**Actualización 2026-12-15.** El estado actual del sistema vive en tres repositorios finales independientes —`Fron-Servitec` (portal público, React 19 + Vite 7), `Servitec-admin-front` (panel de administración, React 19 + Vite 8) y `Servitec-api` (API REST Spring Boot 4.1.0 con `java.version=17` en `pom.xml` y `Dockerfile` Java 21 para Render)—, con PostgreSQL sin versión declarada en los repos y Flyway `V1`–`V5` + semillas `R__01`–`R__04`; `chat_messages` la crea Hibernate (`ddl-auto: update`), no Flyway. El monorepo legado y las extracciones del informe Grupo 10 se conservan solo como procedencia histórica (D-36, D-30, `docs/repos-finales.md`).

El mapa del documento es el de la plantilla Nivel 2: el Capítulo 1 diagnostica y justifica; el Capítulo 2 analiza el producto y su contexto, y diseña y planifica; el Capítulo 3 da cuenta de la implementación, la ejecución por sprints y el estado actual con sus cautelas; siguen el cierre (conclusiones y recomendaciones del curso), las referencias y los anexos.

> **Texto de la fuente — cita literal permitida (introducción de la fuente, P[46] de este barrido; P[45] en la numeración de D-13):** «Finalmente, se incluyen conclusiones, recomendaciones, glosario, bibliografía y anexos de soporte.» **Advertencia inmediata (redacción nueva del curso):** en el cuerpo auditado de la fuente esas secciones finales **no existen** (0/0/0/0; solo figuran como entradas del índice P[36]–P[39] de este barrido), como demuestra el barrido directo depositado en `_fuentes` §B y la extracción de D-13 (DEC-090/DEC-091). Por eso este informe las integra desde D-13, rotuladas como redacción nueva del curso, y conserva aparte las cinco viñetas de §4.8 de la fuente en la sección 3.5.

**Actualización D-70 — redacción nueva del curso 02423.** Tras D-10 se incorporan a este consolidado, solo como síntesis con remisión exacta a su entregable dueño (sin copiar sus cuerpos, DEC-094): el diseño e integración del asistente y su skill/evidencia/guiones (D-50, D-51, D-52, D-53 y D-54, en §2.5), el video de respaldo como guion sin grabación obtenida (D-62, en §3.4) y los datos de demostración como relato más SQL no ejecutado en esta corrida (D-63, en §3.4). Ninguna de esas piezas se afirma aquí como bot, demo o video en vivo; la actualización 2026-12-15 actualiza el estado contra los tres repositorios finales y conserva la procedencia histórica.

## Capítulo 1. Diagnóstico y justificación

> Procedencia: capítulo 1 de la fuente, §§1.1–1.4. Fuente principal: **D-11** (capítulo 1 completo §§1.1–1.3.5, Tablas 1–3). La §1.4 se toma de **D-12** (Bloque B de su extracción) y se remite a D-03 solo para la viabilidad. La numeración `P[]` es la del barrido de `_fuentes`.

### 1.1. Diagnóstico situacional: situación actual y deseada

**Remisión + síntesis (desde D-11 §1.1 íntegro).** La fuente describe una operación con capacidad técnica y stock, pero con atención al cliente limitada por mensajería y hojas aisladas: sin repositorio central no se reconstruye la secuencia de atención, se dificulta el control de disponibilidad y la experiencia resulta inconsistente (P[51]). La Tabla 1 (T1) contrapone cinco dimensiones:

| Dimensión | Situación actual (línea base declarada) | Situación deseada (con Servitec) |
| --- | --- | --- |
| Registro de citas | Mensajería y hojas de cálculo dispersas | Módulo de citas centralizado en base de datos |
| Catálogo e inventario | Actualización manual, propensa a errores | Catálogo estructurado por categoría y subcategoría |
| Control de usuarios | Sin gestión centralizada de roles | Autenticación con roles cliente / asesor / administrador |
| Trazabilidad | No se reconstruye el historial de atención | Registro cronológico de solicitudes y estados |
| Información técnica | Recomendaciones informales no documentadas | Fichas técnicas que sustentan la asesoría |

*Detalle íntegro: `entregables/D-11-diagnostico-y-analisis-septe/D-11-diagnostico-septe.md`, §1.1.*

**Cautela obligatoria (fuente, P[55]).** La línea base de 45 minutos de respuesta inicial y 15 % de cancelación de citas se mantiene como **hipótesis de trabajo sujeta a verificación**, no como medición cerrada: su confirmación exige registro operativo de fecha/hora de ingreso y respuesta, tipo de consulta y motivo de cancelación.

### 1.2. Adversidades potenciales y su respuesta

**Remisión + síntesis (desde D-11 §1.2).** Dos adversidades encadenadas: (a) citas y catálogo gestionados con procesos manuales inconexos, sin validación ni sincronización centralizada; (b) asesorías agendadas sobre especialistas saturados y componentes ofrecidos sin existencia real, con pérdida de clientes, duplicidad de esfuerzos y deterioro de la fiabilidad de la marca (P[57]–P[58]). La Tabla 2 (T2) de la fuente las vincula con su consecuencia operativa y con el módulo que las atiende —motor de citas con control de solapamiento, gestión de catálogo e inventario vinculado, historial de estados y asesoría estructurada con fichas—; esa matriz íntegra vive en D-11 §1.2.

### 1.3. Análisis SEPTE (cinco dimensiones)

**Remisión + síntesis (desde D-11 §§1.3.1–1.3.5).** Un párrafo por dimensión, cada uno cerrado con su implicancia:

- **Social (fuente §1.3.1, P[64]–P[66]).** Hogares cada vez más dependientes de equipos operativos para estudiar y trabajar, con usuarios sin conocimiento técnico básico para decidir mantenimiento o repotenciación. *Implicancia:* navegación comprensible, catálogo legible, errores claros y experiencia responsiva.
- **Económico (fuente §1.3.2, P[67]–P[69]).** Compras sobredimensionadas o incompatibles por falta de información clara. *Implicancia:* categorías, subcategorías y fichas técnicas para comparar objetivamente. La propia fuente manda no afirmar ahorros ni ingresos sin registro operativo.
- **Político y legal (fuente §1.3.3, P[70]–P[72]).** Tratamiento previsto de datos personales bajo la Ley N.° 29733 y su Reglamento (D.S. N.° 016-2024-JUS). *Implicancia:* identidad y permisos por rol desde la arquitectura. Toda declaración de conformidad legal requiere evaluación posterior y no se presupone por usar un framework.
- **Tecnológico (fuente §1.3.4, P[73]–P[75]).** Demanda de plataformas robustas y datos íntegros; MVC sobre base relacional, React+Vite, Spring Boot y PostgreSQL. *Implicancia:* separar interfaz, lógica y persistencia para trabajo paralelo por componente.
- **Ecológico (fuente §1.3.5, P[76]–P[78]).** Desplazamientos evitables para diagnósticos y chatarra electrónica. *Implicancia:* registrar modalidad virtual/presencial para medir después; la fuente declara estos impactos como hipótesis no medidas.

La Tabla 3 (T3, matriz SEPTE de síntesis) íntegra está en D-11 §1.3. **No se afirma** en este informe ningún ahorro, cumplimiento legal ni impacto ambiental medido:son hipótesis y planificación de la fuente (D-11), no resultados.

### 1.4. Justificación del proyecto

> **Texto de la fuente** (transcripción literal permitida desde D-12, Bloque B; epígrafe fuente §1.4, P[81] de este barrido; párrafo previo P[85] y Tabla 4/T4 con remisión):

«De acuerdo al diagnóstico situacional y al análisis SEPTE realizados, la necesidad de ejecutar el presente proyecto se justifica en los siguientes términos:

- Justificación técnica y operativa: el proyecto se justifica por la necesidad de migrar de un esquema de atención manual y propenso a errores hacia una arquitectura moderna basada en el patrón Modelo–Vista–Controlador y una base de datos relacional. La implementación del stack conformado por React con Vite en el frontend, Spring Boot (Java, MVC) en el backend y PostgreSQL como motor de datos erradicará los retrasos de registro en las citas y unificará la disponibilidad del catálogo, garantizando la integridad referencial mediante un esquema normalizado y automatizando los flujos internos, de modo que el personal técnico dedique su tiempo a la resolución de problemas complejos.
- Justificación estratégica y de entorno: desde la perspectiva de negocio, Servitec responde a las tendencias de transformación digital y consumo sostenible. Ofrecer asesoramiento experto estructurado antes de la transacción comercial no solo genera una ventaja competitiva frente a minoristas genéricos, sino que posiciona a la marca como referente de honestidad y eficiencia, maximizando la retención de clientes y asegurando el cumplimiento de los estándares de seguridad y transparencia que exige el mercado digital contemporáneo.»

La Tabla 4 (T4, «Aporte e impacto del proyecto por actor»: clientes finales, Servitec como organización, asesores técnicos y entorno local/PYMES) se reproduce en D-12 §4 y no se reorganiza aquí en categorías externas a la fuente. La viabilidad (técnica, operativa y económica como supuesto declarado) vive en **D-03** (`entregables/D-03-informe-de-viabilidad/`), a la que este capítulo solo remite.

## Capítulo 2. Análisis, diseño y planificación

> Procedencia: capítulos 2 y 3 de la fuente (§§2.1–2.6, P[88]–P[171]; §§3.1–3.2.8, P[172]–P[211] de este barrido) más las síntesis de los entregables del curso posteriores a la fuente. Cada bloque declara su procedencia; el detalle técnico vive en su entregable/D-10 remite a la carpeta correspondiente.

### 2.1. Objetivos SMART y beneficiarios (fuente §§2.1 y 2.6, vía D-12)

> **Texto de la fuente** (transcripción literal permitida, objetivo general §2.1.1, P[96] de este barrido, vía D-12 §1 y su extracción en `_fuentes/` Bloque A):

«Diseñar y desarrollar, hasta la semana 7 del período académico, un prototipo web funcional de Servitec con React con Vite, Spring Boot (Java) y PostgreSQL que permita registrar usuarios, consultar un catálogo por categorías y administrar citas, verificando su funcionamiento mediante al menos seis escenarios funcionales documentados.»

Los tres objetivos específicos literales, con su indicador y su fórmula según D-12 §2 (fuente §§2.1.2–2.1.4, P[97]–P[118]):

| Objetivo | Indicador / fórmula (literal, D-12 §2) | Meta y plazo | Evidencia prevista |
| --- | --- | --- | --- |
| OBJ 1. Reducir ≥30 % el tiempo de registro y asignación de citas frente al procedimiento manual (ensayo con 10 solicitudes, semanas 5–7) | Reducción (%) = [(Tmanual − Tprototipo) / Tmanual] × 100 | ≥30 %; documentado y cerrado dentro de la semana 7 | Planilla de cronometraje y fórmula |
| OBJ 2. Ejecutar ≥6 casos de prueba de funciones prioritarias con meta de aprobación del 100 % de críticos | (casos con resultado conforme / casos ejecutados) × 100, sobre mínimo de 6 casos | 100 % de críticos; al finalizar la semana 7 | Plan de pruebas, capturas y registros |
| OBJ 3. Tiempo de respuesta promedio ≤3 s y usabilidad ≥4/5 (mín. 5 usuarios) | Promedio de segundos sobre 20 ejecuciones con p95; promedio de usabilidad | ≤3 s y ≥4/5; hasta la semana 7 | Registro p95 y acta de usabilidad |

La matriz de verificación SMART íntegra (general + tres específicos) es D-12 §3, construida desde la Tabla 6 (T6) de la fuente (§2.1.5); aquí solo se condensa.

**Beneficiarios (síntesis, procedencia §2.6 de la fuente, P[160]–P[170], vía D-12 §5 — no proceden de §1.4).** Directos: clientes que buscan componentes, asesores/técnicos de Servitec, y administradores/personal operativo. Indirectos: proveedores de hardware, equipo desarrollador, y entorno local y pequeñas empresas (Tabla 11/T11 de la fuente, reproducida en D-12 §5).

**Advertencia (redacción nueva del curso).** OBJ 1–OBJ 3 son **metas** con plazo en la semana 7 (D-12). En esta corrida ninguna consta medida ni alcanzada; la batería que habría verificado OBJ 2 está bloqueada 0/7 (D-40, ver §3.3).

### 2.2. Análisis del producto y contexto tecnológico (fuente §§2.2–2.5)

> Epígrafes exactos constatados por barrido directo (esta corrida, `_fuentes` §A): «2.2.- Alcance» (P[122]), «2.3.- Ventaja Comparativa» (P[133]), «2.4.- Ubicación» (P[140], con §§2.4.1–2.4.3) y «2.5.- Organización del Proyecto» (P[151]). Cada pieza siguiente es síntesis breve con su «Detalle/remisión»; no se copian las tablas completas de benchmarking ni Canvas.

- **§2.2 Alcance (P[122]–P[132]).** Incluye gestión de identidad, motor de citas (agendar, cancelar, visualizar, con control de solapamiento) y catálogo dinámico por categorías/subcategorías; excluye expresamente pasarelas de pago, logística con GPS, facturación electrónica y despliegue en producción con dominio/certificados definitivos: el alcance llega al prototipo en entorno de pruebas. *Detalle/remisión: texto fuente en el barrido `_fuentes` §A; el alcance vigente del curso se contrasta en D-20/D-21.*
- **§2.3 Ventaja comparativa (P[133]–P[138]; Tablas 7 y 8).** Benchmarking preliminar frente al proceso manual y frente a una alternativa generalista (WooCommerce), con la cautela de la fuente de que es propuesta prevista y no prueba de productos instalados; la matriz Canvas (T8) resume la propuesta de valor. *Detalle/remisión: T7 (Tablas 7) y T8 (Tabla 8) de la lista ordenada en `_fuentes` §D; no se reproducen completas.*
- **§2.4 Ubicación (P[140]–P[150]; Tabla 9/T9).** Organizacional: área de operaciones y asesorías, con gestión de catálogo e inventario. Física: Lima, Perú, con sede operativa exacta **pendiente de confirmación** y sin dirección verificada declarada. Tecnológica: entorno local de pruebas por capas; proveedor cloud, modalidad PaaS/IaaS y dominio **no definidos** en los materiales revisados. *Detalle/remisión: fuente §§2.4.1–2.4.3 y `_fuentes` §D.*
- **§2.5 Organización del proyecto (P[151]–P[157]; Tabla 10/T10).** Estructura funcional propuesta de cuatro integrantes del caso Grupo 10 (roles de gestión, análisis/datos, backend y frontend/QA, con seguridad y control de versiones compartidos), presentada como propuesta organizativa que requería conformidad explícita. *Detalle/remisión: el equipo vigente del curso 02423 (cinco integrantes y carriles) es el del `plan-de-accion.md` y la portada de este informe; la tabla de roles de la fuente no se usa como nómina del curso.*
- **Pieza transversal — stack (Tabla 5/T5, §2 introductorio P[89]–P[91]).** React+Vite, Spring Boot (Java, MVC) y PostgreSQL, seleccionados por separación de responsabilidades, documentación oficial y despliegue de bajo coste. *Detalle/remisión: D-30.*

### 2.3. Planificación temporal y releases (fuente §3.1 y D-21)

**Cronograma de la fuente (§3.1, P[173]–P[185]; Tablas 12, 13 y 14).** El proyecto de la fuente se planifica en **siete semanas**, con hitos en la semana 3 (Entregable 1), semana 5 (Entregable 2) y cierre en la semana 7 (presentación final): plan de trabajo por etapas (Tabla 12/T12), Gantt S1–S7 (Tabla 13/T13) y planificación semanal con hito y verificación (Tabla 14/T14). La fuente no contiene un plan de cuatro sprints por historia de usuario.

**Planificación del curso (D-21, DEC-013).** El curso planifica en **4 sprints × 2 semanas relativas (semanas relativas 1–8)**, con la semana 7 de la fuente como hito dentro del Sprint 4; son semanas relativas de planificación, no ocho semanas calendario ejecutadas. La asignación es S1 = 28, S2 = 27, S3 = 29 y S4 = 27 puntos, total 45 historias / 111 puntos. *Detalle/remisión: `entregables/D-21-release-plan/D-21-release-plan.xlsx` (hojas Release_Plan, Asignacion_HU y Cronograma_Semana) y su ficha en la misma carpeta.*

**Advertencia (D-21/D-27).** Los 27,75 puntos/sprint son una **referencia supuesta** derivada de 111/4, no una velocidad observada: la velocidad de entregas verificadas es 0 (Done estricto 0, D-27).

### 2.4. Backlog, criterios de entrada/salida y gestión (fuente §3.2, D-20, D-26, D-04, D-05)

- **Backlog de la fuente (§3.2.3, Tabla 16/T16, P[193]–P[194]).** Siete historias literales HU-01…HU-07 con su criterio de aceptación observable, remitidas como **borrador** (`entregables/D-20-product-backlog/D-20-borrador-historias.md`). No son el backlog vigente del curso.
- **Backlog del curso (D-20 vía D-21 y JSON).** 45 historias y 111 puntos: prioridad Alta 22/64, Media 21/45, Baja 2/2; por módulo, Autenticación 9, Catálogo 10, Citas 12, Notificaciones 4, Panel 3 y Asistente 7. *Detalle/remisión: `entregables/D-20-product-backlog/D-20-product-backlog.xlsx`; el resumen numérico verificable está en la extracción de D-21 (`_fuentes` de esa carpeta). No se copian aquí las 45 filas.*

  Reauditoría de código 2026-12-15 (D-20): 44 HU hechas en código (42 exactas y 2 con observación: HU-18* sin endpoint dedicado y HU-44 con E-03 vigente) y HU-45 parcial; hoja nueva «Funciones fuera del backlog» (escalamiento, feedback, analytics solo admin, rate limit 20/min y 300/día con 429, DeepSeek y respaldo local, persistencia `chat_messages` por Hibernate y V5). D-27 conserva los conteos 111/106/109/0 y HU-44 No Done / HU-45 Parcial (excepciones DEC-041).
- **Criterios de entrada y salida (D-26).** DoR con ocho criterios (DR1–DR8) y DoD con criterios de historia (HD1–HD6), de incremento (ID1–ID4) y de release (R1–R4), con dos excepciones constatadas: **HU-44 No Done** (reauditoría D-20 2026-12-15: hecha en código con observación, E-03 vigente) y **HU-45 Parcial** (sin derivación automática a cita; escalamiento solo explícito en `POST /api/chat/escalar`), conforme a D-26/D-27 actualizados. *Detalle/remisión: `entregables/D-26-dor-y-dod/D-26-acuerdo-dor-dod.md`.*
- **Interesados y riesgos (síntesis en párrafo, sin reproducir las matrices).** Los interesados del caso (organización, clientes, asesores, administración, equipo, proveedores y entorno) y su estrategia de comunicación viven en **D-04** (`entregables/D-04-registro-de-interesados/D-04-registro-de-interesados.xlsx`). Los riesgos viven en **D-05** (`entregables/D-05-registro-de-riesgos/D-05-registro-de-riesgos.xlsx`), alimentados por la matriz de la fuente (§3.2.7, Tabla 20/T20, seis riesgos, P[206]–P[207]).
- **Trazabilidad de gestión.** La fuente prevé una matriz de trazabilidad entre requisitos, diseño y evidencias (§3.2.6, Tabla 19/T19, P[203]–P[204]). El contraste vigente es el Anexo C de este informe.

### 2.5. Diseño técnico base (síntesis del diseño del curso, por entregable)

> **Remisión + síntesis.** Este bloque es diseño posterior del curso; no se afirma que la fuente lo ordene así. La fuente sí anticipa la arquitectura lógica de tres capas (§3.2.2, P[191]–P[192]) y la matriz de productos (§3.2.1, Tabla 15/T15).

- **Arquitectura (D-30):** tres repositorios independientes en la raíz de cada uno —`Fron-Servitec` (portal público, React 19 + Vite 7), `Servitec-admin-front` (panel, React 19 + Vite 8) y `Servitec-api` (API REST Spring Boot 4.1.0 con `java.version=17` en `pom.xml` y `Dockerfile` Java 21 para Render)—; `db/migrations` vive en `Servitec-api`, sin `tools/db-setup` (solo `tools/chat-eval`), flujo usuario → SPA → API REST → JPA → PostgreSQL con DeepSeek como servicio externo opcional y respaldo local; despliegue local (`8080`/`5173`/`5174`) y Docker/Render sin despliegue vivo verificado. *Remisión: `entregables/D-30-documento-de-arquitectura/D-30-arquitectura-monorepo.md` (nombre conservado) y figuras `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-repos-finales.svg` y `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-despliegue-docker-render.svg`.*
- **Datos (D-31, D-32, D-33):** 10 tablas y 57 campos en runtime: 9 tablas de Flyway `V1`–`V4` (49 campos) más `chat_messages` (8 campos, índice `idx_chat_messages_usuario`, sin FK) creada por Hibernate (`ddl-auto=update`); `V5__chat_feedback.sql` solo hace `ALTER TABLE IF EXISTS`; scripts repetibles `R__01`–`R__04` sin cambios; 10 entidades JPA; por lectura, el perfil `test` con `validate` fallaría en una BD limpia por `chat_messages` (no ejecutado). *Remisión: `entregables/D-31-modelo-de-datos/D-31-modelo-datos.md`, `entregables/D-32-diccionario-de-datos/D-32-diccionario-datos.md` y `entregables/D-33-scripts-de-base-de-datos/D-33-manifiesto-scripts-sql.md`.*
- **API (D-34):** 32 operaciones en 6 controladores; chat de 8 operaciones con respuesta de cinco campos (`respuesta`, `recomendaciones`, `proveedor`, `mensajeId`, `usuarioId`), rate limit en memoria de 20/min y 300/día → `429` solo en `POST /api/chat/mensaje`, feedback, escalamiento y analytics solo `ADMIN`; proveedor DeepSeek + respaldo local (sin Watson ni Gemini); sin OpenAPI/Springdoc en `Servitec-api`; las evidencias Swagger de D-34 son de la versión anterior. *Remisión: `entregables/D-34-especificacion-de-api/`.*
- **Prototipos (D-35):** diez capturas P-01…P-10 en `_evidencias/` de su carpeta, del depósito histórico 2026-12-10 y declaradas versión previa no recapturada; se conserva la cautela de cobertura parcial de estados: el estado vacío solo se evidencia en `08-formulario-cita` y **sin evidencia visual de estados de error ni de carga**; hay vistas sin captura (chat público, chatbot del panel, `/citas/nueva`, login/registro de cliente y demás); P-05 remitida a D-63. *Remisión: `entregables/D-35-prototipos-de-interfaz/` y su manifiesto en `_fuentes/`.*
- **Plan de pruebas (fuente §3.2.4 vía D-39):** la Tabla 17 (T17) real de la fuente («Plan de pruebas técnicas», P[197], siete casos P01–P07) con la cautela literal P[199] —casos definidos para ejecución futura, sin condición de resultado conforme ni métricas sin pruebas realizadas— es la base del plan del curso. La matriz del curso clasifica Directa 7, Parcial 6, Sin caso directo 32, con C-01–C-04 complementarias; la suite real de 17 métodos en 4 clases no ha sido ejecutada y no hay resultados afirmados. *Remisión: `entregables/D-39-plan-de-pruebas/D-39-plan-pruebas.md`, `entregables/D-39-plan-de-pruebas/D-39-plan-pruebas.xlsx` y su extracción. Este plan se define aquí (Capítulo 2) y su ejecución bloqueada se da cuenta en §3.3.*

- **Actualización D-70 — Asistente: diseño e integración (D-50/D-51).** Sin IBM Watson (DEC-023); proveedor DeepSeek con respaldo local (D-50 §10 salvedad 2; D-51 §13 salvedad 2), sin Watson ni Gemini como estado actual. El chat tiene 8 operaciones (25–32) con respuesta de cinco campos (`respuesta`, `recomendaciones`, `proveedor`, `mensajeId`, `usuarioId`), rate limit en memoria de 20/min y 300/día → `429` solo en `POST /api/chat/mensaje`, feedback, escalamiento y analytics solo `ADMIN`. La persistencia vive en `chat_messages`, creada por Hibernate (`ddl-auto=update`) con `V5__chat_feedback.sql` solo `ALTER TABLE IF EXISTS`; no hay persistencia verificada por corrida. Salvedades intactas: **E-03 vigente** (si ningún producto cabe en el presupuesto, `ChatService.recomendar()` recomienda igual fuera de presupuesto), **HU-44** hecha en código con observación y **HU-45** parcial en la reauditoría de D-20 (2026-12-15; 44 hechas/1 parcial), mientras D-27 mantiene **HU-44 No Done** y **HU-45 Parcial** (excepción histórica DEC-041). *Remisión: `entregables/D-50-diseno-del-asistente/D-50-diseno-asistente.md` (§§2, 4–10) y `entregables/D-51-integracion-con-la-api/D-51-integracion-api.md` (§§2, 3, 5, 6, 8, 10, 13).*
- **Actualización D-70 — Skill, evidencia y guiones del bot (D-52/D-53/D-54).** D-52 es un JSON de configuración (`"schema": "servitec.skill/v1"`, intenciones I-01…I-06, mensajes E-01…E-08 y reglas) **construido** con proveedor/modelo/URL actuales (DeepSeek + respaldo local), no exportado de ninguna consola. D-53 consta **sin capturas del bot ni video** al 2026-12-15: su conversación es una recreación rotulada no observada, y `tools/chat-eval` (7 casos) no fue ejecutado con la URL de Render no verificada. D-54 son 16 casos (G-01…G-16) **no ejecutados**; solo registra como constancia el unitario aislado `ChatRateLimitServiceTest` (3/0/0/0, RC 0), que no es corrida de la suite ni de D-40/D-53. *Remisión: `entregables/D-52-json-del-skill/D-52-skill-asistente.json` y su manifiesto en `_fuentes/`; `entregables/D-53-evidencia-de-funcionamiento/D-53-evidencia-funcionamiento.md` (§§1–4); `entregables/D-54-guion-y-pruebas-del-bot/D-54-guion-pruebas-bot.md` (§§4–7).*

## Capítulo 3. Implementación, ejecución y estado actual

> Procedencia: capítulo 4 de la fuente (§§4.1–4.8, P[212]–P[238] de este barrido) más la evidencia posterior del curso (D-22…D-28, D-30, D-36…D-42). Las cautelas literales de la fuente se conservan junto a cada afirmación.

### 3.1. Arquitectura implementada y organización (fuente §§4.1–4.4, vía D-30)

**Estado actual (auditoría 2026-12-15; D-30/D-36/D-38).** El sistema vive en tres repositorios finales independientes en la raíz de cada uno (sin `apps/`): `Fron-Servitec` (portal público, React 19 + Vite 7), `Servitec-admin-front` (panel, React 19 + Vite 8) y `Servitec-api` (API REST Spring Boot 4.1.0, `java.version=17` en `pom.xml`, `Dockerfile` Java 21). La API tiene 6 controladores y 32 operaciones, 10 entidades/repositorios JPA incluida `ChatMessage`, 10 tablas y 57 campos en runtime, migraciones Flyway `V1`–`V5` (V5 condicional `ALTER TABLE IF EXISTS`) más semillas `R__01`–`R__04`, con `chat_messages` creada por Hibernate (`ddl-auto=update`). Despliegue local en puertos 8080/5173/5174 y Docker/Render documentado en el README del API, sin `render.yaml`, sin `tools/db-setup` y sin CI en ninguno de los tres repos; DeepSeek es servicio externo opcional con respaldo local. Detalle: D-30 §3.3, D-36 y D-38.

| Repositorio / ruta | Contenido verificado | Fuente citada |
| --- | --- | --- |
| `Fron-Servitec` | Portal público React 19.1.1 + Vite 7.1.2 | `package.json`, `src/main.jsx` |
| `Servitec-admin-front` | Panel de administración React 19.2.8 + Vite 8.3.0 | `package.json`, `src/App.jsx` |
| `Servitec-api` | API REST Spring Boot 4.1.0 (`java.version=17`), Dockerfile Java 21 | `pom.xml`, `Dockerfile` |
| `Servitec-api/db/migrations` | Flyway `V1`–`V5` + `R__01`–`R__04` | `db/migrations/` |
| `Servitec-api/tools/chat-eval` | Script de humo de 7 casos contra API desplegada (no ejecutado; URL Render no verificada) | `tools/chat-eval/README.md` |

**Síntesis histórica de la fuente (procedencia; D-30).** §4.1 (P[214]–P[218]): tres aplicaciones y el flujo previsto usuario/administrador → SPA React → API REST Spring Boot → servicios y repositorios JPA → PostgreSQL, con autorización «preparada para JWT y roles» y la cautela literal de que «el funcionamiento efectivo de seguridad y conectividad debe corroborarse con pruebas» (P[218]). §4.2 (P[219]–P[221]): punto de entrada `ServitecApplication`, configuración y controladores por dominio, nueve modelos/repositorios JPA identificados en el inventario. §4.4 (P[223]–P[225]): `db/migrations` con V1–V4 y R__01–R__04, y el asistente Node de `tools/db-setup`; el contenido exacto de las sentencias SQL no estaba disponible en los materiales de la fuente para comprobar índices, claves y restricciones.

**Tabla histórica de rutas del monorepositorio (fuente, Tabla de §4.1 = T21 de este barrido ≡ T20 en la extracción de D-30, §B.3; filas y celdas literales; corresponde al monorepo legado y no describe el estado actual, ver D-30 §3.3):**

| Ruta principal | Tecnología | Responsabilidad |
| --- | --- | --- |
| apps/api | Java / Spring Boot / Maven | Servicios REST, lógica de negocio, JPA y seguridad |
| apps/front | React / Vite | Portal público: catálogo, servicios, citas y acceso de clientes |
| apps/admin | React / Vite | Panel de administración: dashboard, catálogo, citas y usuarios |
| db/migrations | SQL / Flyway (propuesto en estructura) | Versionamiento del esquema y carga de datos |
| tools/db-setup | Node.js | Configuración inicial, migraciones y validación del entorno |

§4.3 y su tabla (T22 de este barrido; «Módulo | Elementos aportados | Alcance sustentado», ocho filas de portal y panel) se consultan en D-30, donde esa tabla está transcrita y contrastada; no se copia íntegra aquí porque no añadiría lectura a la remisión.

**Figura 1 vigente — solo enlace, sin duplicar el binario (DEC-095):**

![Figura 1. Arquitectura de los tres repositorios finales SERVITEC](../D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-repos-finales.svg)

*Figura 1. Arquitectura de los tres repositorios finales SERVITEC. Fuente: D-30 actualizado, `_evidencias/D-30-arquitectura-repos-finales.svg` (auditoría 2026-12-15). Complemento de despliegue: `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-despliegue-docker-render.svg` (Figura 2 de D-30). SVG vectorial enlazado; no se incrusta en el DOCX/PDF por no haber rasterizador SVG en el entorno de generación (ver manifiesto §9). No se duplica el binario en D-70.*

**Figura 2 histórica — solo enlace en la fuente, sin duplicar el binario (DEC-095; procedencia del monorepo legado; su PNG se incrusta en el DOCX/PDF):**

![Figura histórica. Infografía general del monorepositorio SERVITEC](../D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-monorepo.png)

*Figura 2. Infografía histórica del monorepositorio SERVITEC. Fuente: informe Grupo 10, Figura 1/P[216] de este barrido (caption P[217]; P[216] en la numeración depositada de D-30) e `assets/servitec/01-arquitectura-monorepo.png`; copia depositada en D-30 `_evidencias/`. Se conserva como procedencia histórica del monorepo legado y no describe el estado actual; no se duplica el binario en D-70. Esta PNG es una de las 6 imágenes incrustadas en el DOCX/PDF.*

**Cautelas que se mantienen.** La fuente advierte que la estructura de seguridad/conectividad debe corroborarse con pruebas (P[218]) y que, sin reportes de ejecución, no debe afirmarse que los escenarios de prueba identificaron resultados conformes (P[228]). Este informe no afirma que ningún escenario haya superado prueba alguna.

### 3.2. Desarrollo por sprints y avance real (D-22…D-28)

**Resumen por sprint (remisión a D-21/D-22…D-25).** Cada sprint backlog (D-22 Sprint 1, D-23 Sprint 2, D-24 Sprint 3, D-25 Sprint 4, en sus carpetas `entregables/D-22-sprint-backlog-1/` … `entregables/D-25-sprint-backlog-4/`) registra historias comprometidas, puntos y Goal del sprint según la asignación de D-21 (28/27/29/27). No se afirma cierre verificado de sprint alguno: el estado que sigue es el auditado.

**Estado del tablero Trello al cierre depositado (D-28, vía JSON):** Product Backlog 0, DoR — Listo para Sprint 1, Sprint en curso 0, En revisión (Review) 49, Terminado 0; total 50 tarjetas. **No se afirma** tarjeta alguna en Terminado ni —con esa única tarjeta en DoR— que el tablero acredite el 100 % del backlog en revisión: son 49 de 50, y el Done estricto es 0 (abajo).

**Tabla obligatoria de avance (D-27):**

| Sprint | Comprometido (pts) | Código sin excepción (pts) | Observación |
| --- | --- | --- | --- |
| Sprint 1 | 28 | 28 | — |
| Sprint 2 | 27 | 27 | — |
| Sprint 3 | 29 | 29 | — |
| Sprint 4 | 27 | 22 | 109 pts de código incluyendo HU-44 con observación |
| **Total** | **45 HU / 111** | **106** | HU-44 **No Done**, HU-45 **Parcial** |

Done estricto: **0 puntos** (HD2 sin resultados de verificación por historia). Ritmo de código: 26,50 pts/sprint frente a la referencia supuesta de 27,75 (no observada; ver §2.3). *Remisión: `entregables/D-27-informes-de-avance/` (informe principal) y sus `_fuentes/`.*

Reauditoría D-20/D-27 (2026-12-15): 44 HU hechas en código (42 exactas y 2 con observación: HU-18* y HU-44 con E-03 vigente) y HU-45 parcial; los conteos de D-27 no cambian (45 HU/111 comprometidos; 106 sin excepción; 109 incl. HU-44 con observación; Done estricto 0), con HU-44 No Done y HU-45 Parcial como excepciones DEC-041. Sin operaciones Trello en la actualización.

**Ceremonias (D-28, con su cautela).** Las actas constan como **registro documental condensado** redactado el 2026-12-10 (`entregables/D-28-evidencia-de-ceremonias/D-28-actas-review-retrospectiva.md`): documentan la inspección prevista, pero no se afirman sesiones celebradas, asistencias ni retroalimentación no constatadas.

### 3.3. Pruebas ejecutadas, seguridad, CI y despliegue (D-39/D-40, D-41, D-42; fuente §§4.5–4.7)

- **Pruebas (plan en §2.5; ejecución aquí).** La batería P01–P07 sigue **bloqueada 0/7** en la 3.ª pasada de D-40 (2026-12-15) contra `Servitec-api` (`main @ 8366a31…`): compuertas Java/Maven OK, PostgreSQL alcanzable por TCP en `localhost:5432`, pero el smoke `BootstrapContextTest` falló con RC 1, `Tests run: 1, Failures: 0, Errors: 1` y error de autenticación PostgreSQL («FATAL: la autentificación password falló…») antes de alcanzar Flyway/Hibernate; la batería `ApiIntegrationTest`/`P07DatabaseFailureTest` se suspendió según D-39 §8. Por lectura, el perfil `test` usa `ddl-auto: validate` y Flyway V1–V5 no crea `chat_messages` (V5 solo `ALTER TABLE IF EXISTS`; la crea Hibernate con `ddl-auto=update` en ejecución principal), por lo que en una BD de prueba limpia `validate` fallaría por «missing table [chat_messages]»; este error es el motivo histórico 2026-12-10 del monorepo. S1 «No cumple», S2 «No cumple», S3 «No constatado», S4 «No cumple»; la suite real de 17 métodos en 4 clases no se ejecutó y no hay veredictos aprobados afirmables. D-54 registra un unitario aislado `ChatRateLimitServiceTest` (3 métodos, RC 0, 3/0/0/0, `BUILD SUCCESS`) como constancia de D-54, que no es corrida de la suite ni de D-40/D-53. *Remisión: D-39, D-40 y D-54 actualizados.*
- **Seguridad (D-42).** D-42 actualizado: cinco controles (C-01…C-05) constatados solo por lectura de código y matriz de doce riesgos RS-01…RS-12 con residuales abiertos (RS-01 secreto JWT por defecto; MFA/auditoría incompletas; RS-09…RS-12 datos enviados a DeepSeek, PII en `chat_messages`, abuso/coste y `.env` de fronts con claves `VITE_*` sin secretos constatados); el chat tiene rate limit en memoria de 20/min y 300/día por usuario→429 solo en `POST /api/chat/mensaje`, no cubre login ni otras rutas y se reinicia con la API; sin pruebas de seguridad ejecutadas y sin afirmación de conformidad con norma alguna; ISO/IEC 27001 se usa solo como marco de lectura de riesgos. *Remisión: `D-42-documento-seguridad.md`. No se reproducen secretos ni credenciales.*
- **Integración continua (D-41).** D-41 actualizado: plan y workflow `D-41-servitec-ci.yml` **propuestos, no instalados** en ninguno de los tres repositorios finales (sin `.github/workflows`), validados solo por parseo YAML, con un job por repo (`backend-test`, `front-build`, `admin-build`) activado por `github.repository`, Java 17 real vs Dockerfile Java 21, `eslint` en el portal y `oxlint` en el panel; sin corrida real ni protección de rama. *Remisión: `D-41-plan-integracion-continua.md`.*
- **Despliegue y pagos (fuente §§4.6–4.7, P[230]–P[232]).** Literal de la fuente: «No se adjuntaron comprobantes de despliegue a producción ni de procesamiento real de pagos» (P[230]); delivery y modalidades de pago son vistas informativas fuera del alcance transaccional. La viabilidad financiera de la fuente solo lista categorías futuras de coste, sin cotizaciones ni ventas históricas (P[232]); el presupuesto del curso es un **supuesto declarado** de D-03, no una cotización real. Este informe no afirma despliegue a producción ni pago real alguno. El estado actual incluye `Dockerfile` en `Servitec-api` (build/runtime Java 21; `pom.xml` Java 17) y documentación de Render en su README, sin `render.yaml`; `tools/chat-eval` (7 casos) usa una URL de Render por defecto no verificada viva y no fue ejecutado. No se afirma despliegue a producción, API viva, pago real ni grabación.

### 3.4. Aplicación, manual e instalación (remisiones breves, D-36, D-37, D-38)

- **Aplicación desarrollada (D-36).** El artefacto vive en tres repositorios finales en `main`: `https://github.com/Yax-CalleCas/Fron-Servitec` (`main @ 163cf4e9d0d055ffaa932dc70186d17554291760`, 84 archivos tracked), `https://github.com/Yax-CalleCas/Servitec-admin-front` (`main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`, 58 archivos tracked) y `https://github.com/Yax-CalleCas/Servitec-api` (`main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`, 109 archivos tracked), un commit cada uno; el monorepo `SERVITEC-Monorepo` (`https://github.com/DevJuanP/SERVITEC-Monorepo`, `main @ 33a17d8…`) se conserva solo como procedencia histórica. No se copia código. *Remisión: `entregables/D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada-identificacion.md` y `_fuentes/D-36-manifiesto-repos-finales.md`.*
- **Manual de usuario (D-37).** Guía por rol (cliente, asesor y administrador) de la interfaz real de los dos fronts, actualizada 2026-12-15 contra los tres repos finales; describe rutas reales, estados `Pendiente/Aprobada/Realizada/Cancelada`, chat público con historial y feedback, chatbot del panel en Dashboard, 8 operaciones de chat, 5 campos, rate limit 429, escalamiento y analytics solo ADMIN sin consumidor en los fronts, HU-44/HU-45 reauditadas; conserva las 10 capturas P-01…P-10 del depósito histórico 2026-12-10 declaradas versión previa no recapturada. *Remisión: `entregables/D-37-manual-de-usuario/`.*
- **Guía de instalación (D-38).** Guía de instalación para los tres repositorios finales: `Servitec-api` (Java 17 en `pom.xml`/README, Dockerfile Java 21, Maven wrapper, PostgreSQL local, Flyway V1–V5 + R__01–R__04, `chat_messages` Hibernate/`validate`, Docker/Render y variables solo por nombre), `.env`/`.env.example` de ambos fronts (solo claves `VITE_*`, sin secretos constatados) y puertos 8080/5173/5174; sin `tools/db-setup`. *Remisión: `entregables/D-38-guia-de-instalacion/`.*
- **Asistente IA (HU-39…HU-45; D-50…D-54).** Las historias existen en el backlog (D-20 reauditado 2026-12-15: HU-44 hecha en código con observación, E-03 vigente; HU-45 parcial) y D-27 mantiene HU-44 No Done y HU-45 Parcial. D-50–D-54 actualizados al estado real: diseño alineado con 8 operaciones de chat, respuesta de cinco campos, rate limit 20/min y 300/día→429, feedback, escalamiento, analytics solo ADMIN, DeepSeek + respaldo local, persistencia `chat_messages` Hibernate/V5 y E-03 vigente; D-51 mapa real front/admin; D-52 JSON de configuración; D-53 índice honesto sin capturas del bot ni video (0/0 al 2026-12-15) y `tools/chat-eval` 7 casos **no ejecutado** con URL Render no verificada; D-54 16 casos G-01..G-16 **no ejecutados** (solo unitario aislado `ChatRateLimitServiceTest` 3 métodos, RC 0, como constancia de D-54). No se afirma funcionamiento en vivo, despliegue ni pruebas verdes.

- **Actualización D-70 — Datos de demostración (D-63).** Relato de demo (inventario, usuarios por rol referidos sin credenciales transcritas, agenda con fechas relativas al día de aplicación, limpieza acotada solo de literales exactos en `citas` y procedimiento de aplicación) más `D-63-carga-demo.sql`, **no ejecutado** en esta corrida; las semillas vigentes se remiten a D-33 (`R__01`–`R__04` sin cambios). Las capturas incrustadas en este capítulo son anteriores a la aplicación de D-63 (salvo el saneamiento puntual de P-05, que es de D-37): cada pie lo declara; los datos demo `@servitec.pe` se muestran sin difuminar. *Remisión: `entregables/D-63-datos-de-demostracion/D-63-relato-demo.md` (§§2, 3, 5–8) y `D-63-carga-demo.sql`.*
- **Actualización D-70 — Video de respaldo (D-62).** Guion plano a plano de 13 planos más título/cierre (10:00; 8:00 sin los condicionados al preflight), con preflight (BD saneada, `chat_messages` resuelto, smoke) y contingencia; **sin video obtenido al 2026-12-15**. Los planos de asesor, usuarios y asistente están condicionados a ese preflight. *Remisión: `entregables/D-62-video-de-respaldo/D-62-guion-video-respaldo.md` (§§5.3–5.6).*

**Figuras 3–7 de §3.4 (actualización D-70; capturas estáticas del depósito histórico 2026-12-10, versión previa no recapturada contra los HEADs finales; no prueban ejecución en vivo ni funcionamiento del chat):**

![Figura 3. Portal público: sección de catálogo/combos](../D-37-manual-de-usuario/_evidencias/D-37-07-catalogo-combos.png)

*Figura 3. Portal público: sección de catálogo/combos. Fuente: captura estática P-06 de D-35/D-37 (copia byte-idéntica en D-37), del depósito histórico 2026-12-10 y declarada versión previa no recapturada contra los HEADs finales; anterior a la aplicación de D-63; no evidencia ejecución viva ni funcionamiento del chat.*

![Figura 4. Registro de citas del portal](../D-37-manual-de-usuario/_evidencias/D-37-08-formulario-cita.png)

*Figura 4. Registro de citas del portal («No tienes citas registradas» visible). Fuente: P-07 de D-35/D-37, versión previa del depósito 2026-12-10 no recapturada; único estado vacío evidenciado visualmente del conjunto, sin evidencia visual de error ni de carga (D-35 §4).*

![Figura 5. Panel de administración: agenda de citas](../D-37-manual-de-usuario/_evidencias/D-37-05-agenda-citas.png)

*Figura 5. Panel de administración: agenda de citas. Fuente: P-04 de D-35/D-37, versión previa del depósito 2026-12-10 no recapturada. Los registros de prueba visibles son anteriores a la limpieza de D-63 (SQL no ejecutado).*

![Figura 6. Panel de administración: catálogo e inventario](../D-37-manual-de-usuario/_evidencias/D-37-03-catalogo-inventario.png)

*Figura 6. Panel de administración: catálogo e inventario. Fuente: P-03 de D-35/D-37 (copia byte-idéntica), versión previa del depósito 2026-12-10 no recapturada.*

![Figura 7. Panel de administración: usuarios y roles](../D-37-manual-de-usuario/_evidencias/D-37-04-usuarios-roles.png)

*Figura 7. Panel de administración: usuarios y roles. Fuente: P-05 saneada de D-37 (única celda con correo personal real retirada; datos demo `@servitec.pe` visibles por diseño, sin difuminar), versión previa del depósito 2026-12-10 no recapturada.*

### 3.5. Recomendaciones de cierre de la fuente: §4.8, conjunto distinto

> **Texto de la fuente — §4.8, conjunto distinto** (epígrafe «4.8. Recomendaciones para el cierre del proyecto», P[233] de este barrido; P[232] en la numeración de D-13/D-30). Transcripción literal de las cinco viñetas (P[234]–P[238] de este barrido; P[233]–P[237] en D-13/D-30):

- **SR-1:** «• Agregar una matriz de trazabilidad entre cada objetivo SMART, requisito, prueba y evidencia.»
- **SR-2:** «• Adjuntar capturas de ejecución y resultados de las pruebas automáticas, API y persistencia PostgreSQL.»
- **SR-3:** «• Mantener pagos, reparto y facturación electrónica como fases posteriores hasta contar con integraciones verificables.»
- **SR-4:** «• Documentar instalación reproducible, versiones del stack, estructura SQL, endpoints y control de accesos.»
- **SR-5:** «• Completar mediciones de eficiencia, usabilidad y rendimiento antes de declarar el cumplimiento de metas SMART.»

**Remisión (una línea por viñeta a su nota de estado en D-13 §3.2):** SR-1 → nota D-13 SR-1 (trazabilidad SMART→prueba abierta; Done 0; D-20 reauditado 44 hechas/1 parcial); SR-2 → nota D-13 SR-2 (batería bloqueada 0/7 en 3.ª pasada 2026-12-15 por autenticación PostgreSQL; perfil test `validate` vs `chat_messages` Hibernate/V5; suite 17 métodos/4 clases no ejecutada; sin resultados adjuntables); SR-3 → nota D-13 SR-3 (coherente con alcance que excluye pagos/producción); SR-4 → nota D-13 SR-4 (instalación remitida a D-38 en tres repos; accesos solo leídos, D-42 con 12 riesgos RS-01…RS-12 y sin corroboración); SR-5 → nota D-13 SR-5 (ninguna meta SMART medida en la corrida). Las notas completas viven en `entregables/D-13-conclusiones-y-aparato-critico/D-13-conclusiones-aparato-critico.md`, §3.2, y no se repiten aquí.

**Advertencia inmediata.** Estas cinco viñetas **no** son las recomendaciones finales anunciadas en el índice de la fuente (P[37] de este barrido, sin cuerpo) ni las R1–R3 del curso que siguen en el Cierre: son un conjunto del capítulo 4, con otro alcance.

## Cierre — Conclusiones y recomendaciones del curso 02423

> **Redacción nueva del curso 02423 — no es texto del informe Grupo 10** (DEC-091). Todo el bloque siguiente se integra íntegro desde D-13 §§2–3.1, con sus rótulos y su evidencia; no se abrevian las cifras.

### Conclusiones del curso (D-13 §2)

**C1. Avance técnico integrado, sin cierre verificado en sentido Done.** El sistema quedó integrado y documentado de extremo a extremo —45 historias y 111 puntos comprometidos (D-21), con 106 puntos de código sin excepción y 109 incluyendo HU-44 con observación según D-27; en la reauditoría de D-20 (2026-12-15) son 44 HU hechas en código (42 exactas y 2 con observación: HU-18* sin endpoint dedicado y HU-44 con E-03 vigente: si ningún producto cabe en el presupuesto, `ChatService.recomendar()` recomienda igual fuera de presupuesto) y HU-45 parcial—, pero el Done estricto bajo la Definition of Done de D-26 es 0 puntos: HD2 carece de resultados de verificación por historia porque la suite real de 17 métodos en 4 clases de `Servitec-api` no se ejecutó y la batería P01–P07 está bloqueada (D-40, 3.ª pasada 2026-12-15: 0/7, smoke fallido por autenticación PostgreSQL; por lectura, el perfil `test` usa `ddl-auto: validate` y Flyway V1–V5 no crea `chat_messages`, que crea Hibernate con `ddl-auto: update` en ejecución principal), y HD6 no queda sustituido por la inspección documental; HU-44 es No Done y HU-45 Parcial (D-27). La API final tiene 32 operaciones en 6 controladores y el chat incorpora escalamiento, feedback, analytics solo ADMIN, rate limit en memoria de 20/min y 300/día (429) e historial persistente en `chat_messages`, con DeepSeek como proveedor y respaldo local (D-34, D-39); son funciones nuevas fuera del backlog registradas por D-20. Un Incremento solo cuenta como Done si cumple la Definition of Done (Schwaber & Sutherland, 2020), por lo que el avance de código no se afirma como incremento entregado. *Evidencia: D-20 (reauditoría 2026-12-15: 44 hechas/1 parcial, E-03 vigente), D-27 (cifras y excepciones), D-39 (suite 17 métodos/4 clases y matriz), D-40 (0/7 bloqueado), D-26 (HD1–HD6), D-28 (registro documental condensado).*

**C2. Planificación y trazabilidad documental completas; ejecución verificada, no.** La cadena backlog → release → sprints (D-20, D-21 y D-22…D-25), el tablero con los cuatro lotes en Review y sus Goals, y los informes de avance (D-27) dejan la planificación y su evidencia documental completas, con un ritmo de código auditado de 26,50 puntos por sprint frente a la referencia supuesta de 27,75 —no una velocidad observada de entregas Done, que es 0—; las ceremonias constan como registro documental condensado en D-28, sin sesiones afirmadas. La Sprint Review inspecciona el trabajo y sus resultados frente al Goal (Schwaber & Sutherland, 2020), y esa inspección quedó registrada documentalmente, no celebrada. *Evidencia: D-20/D-21/D-27 (trazabilidad y ritmo), D-28 (actas condensadas, sin tarjetas Terminado).*

**C3. Riesgos residuales abiertos: el prototipo no está terminado ni es conforme.** Quedan abiertos los riesgos de seguridad con controles constatados solo por lectura y brechas residuales —secreto JWT por defecto (RS-01), ausencia de MFA y de auditoría completa, y riesgos nuevos RS-09…RS-12 de D-42 (datos enviados a DeepSeek, PII en `chat_messages`, abuso/coste y `.env` de fronts con claves `VITE_*` sin secretos constatados)—; el chat tiene rate limit en memoria de 20 mensajes/minuto y 300/día por usuario con respuesta 429, pero solo cubre `POST /api/chat/mensaje`, no el login ni otras rutas, y se reinicia con la API (D-42; `ChatRateLimitService.java`); un pipeline de CI propuesto en D-41 pero no instalado en ninguno de los tres repositorios finales (sin `.github/workflows`); y la batería sin ejecutar (D-40, 0/7; suite de 17 métodos en 4 clases no corrida); la propia fuente declara que no se adjuntaron comprobantes de despliegue a producción ni de procesamiento real de pagos (P[230]). Tomar ISO/IEC 27001:2022 solo como marco de gestión del riesgo, sin afirmar conformidad del prototipo (International Organization for Standardization, 2022), el sistema no está terminado en sentido Definition of Done ni apto para declarar conformidad o despliegue a producción sin cerrar esas brechas. *Evidencia: D-42 (cinco controles y matriz de 12 riesgos con residuales abiertos), D-41 (plan y YAML propuestos, sin corrida ni instalación), D-40 (0/7), D-39 (suite sin ejecutar), D-30/P[230].*

### Recomendaciones del curso (D-13 §3.1)

**R1. Cerrar la brecha de esquema en `Servitec-api` y ejecutar la batería antes de reclasificar ningún Done.** Incorporar la tabla `chat_messages` al esquema Flyway de `Servitec-api` (`db/migrations`) para que el perfil `test` con `ddl-auto: validate` valide en `servitec_test`, resolver el acceso de autenticación PostgreSQL que bloqueó la 3.ª pasada de D-40 (2026-12-15) y ejecutar la batería D-39 (P01–P07) y la suite real de 17 métodos en 4 clases registrando evidencia por caso, distribuyendo los casos por niveles en la pirámide de pruebas (Vocke, 2018; Cohn, 2010), antes de reclasificar cualquier historia como Done (D-26, HD2). Es trabajo del equipo en `Servitec-api` y en el entorno de prueba, fuera de esta corrida documental; aquí no se crea migración ni se ejecutan pruebas. *Responsable: Juan (backend/datos), con Sebastian A. como ejecutor del reporte D-40 y supervisión de Sebastian F. (Scrum/QA). Deriva de C1 y C3; evidencia: D-40, D-39, D-26, D-20.*

**R2. Retirar el secreto JWT por defecto y endurecer autenticación, chat y auditoría.** Eliminar el secreto JWT por defecto (RS-01) y emitirlo por entorno con rotación, añadir rate-limit o bloqueo tras intentos fallidos de login (el rate limit actual de 20/min y 300/día con 429 es en memoria, solo cubre `POST /api/chat/mensaje` y no el login), registrar logins y denegaciones, revisar periódicamente los derechos por rol y tratar los riesgos del chat (datos enviados a DeepSeek, PII en `chat_messages`, abuso/coste), en el marco de un sistema de gestión de seguridad de la información sin afirmar conformidad (International Organization for Standardization, 2022). *Responsable: Juan (backend/datos). Deriva de C3; evidencia: D-42 (controles C-01…C-05 y riesgos RS-01…RS-12).*

**R3. Instalar el pipeline CI propuesto y ejecutar su primera corrida en los tres repositorios.** Instalar en los tres repositorios finales el workflow propuesto en D-41 (`D-41-servitec-ci.yml`, un único YAML con un job por repositorio activado por `github.repository`: `backend-test`, `front-build` y `admin-build`) y ejecutar su primera corrida resolviendo la roja esperada de la compuerta G1 (backend con Java 17 real contra el esquema corregido por R1; perfil `test` con `validate` y `chat_messages` fuera de Flyway), antes de activar la protección de la rama `main`. *Responsable: Juan (CI), con Sebastian F. (Scrum). Deriva de C3; evidencia: D-41 (plan y YAML propuestos no instalados; ningún repo tiene `.github/workflows`), D-40, D-39.*

**Distinción obligatoria (redacción nueva del curso).** Hay tres conjuntos que no deben mezclarse: (1) **SR-1…SR-5** de la sección 3.5, recomendaciones del capítulo 4 de la fuente (§4.8); (2) **C1–C3/R1–R3** de este Cierre, conclusiones y recomendaciones del curso 02423 según D-13/DEC-091; (3) las **secciones finales anunciadas en el índice** de la fuente (P[36]–P[39] de este barrido), que no existen en el cuerpo. Este informe conserva los tres conjuntos separados y rotulados.

## Referencias

> **Redacción nueva del curso 02423 (lista rehecha).** La bibliografía actual de la fuente fue relevada con **0 entradas** (sin epígrafe ni lista en el cuerpo; solo la entrada de índice P[39] de este barrido): la lista siguiente es la única de D-13 §5, íntegra y sin añadir entradas en esta corrida. En Markdown no se representa la sangría colgante ni la página propia de la lista; la paginación y el formato formal se aplican al consolidar en D-70; en la actualización 2026-12-15 se conservan las 9 entradas sin añadir. La correspondencia cita↔referencia completa vive en D-13 §6.2 y aquí no se duplica.

American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.)

Cohn, M. (2010). *Succeeding with agile: Software development using Scrum*. Addison-Wesley.

Fielding, R. T., & Taylor, R. N. (2002). Principled design of the modern Web architecture. *ACM Transactions on Internet Technology*, *2*(2), 115–150.

International Organization for Standardization. (2022). *ISO/IEC 27001:2022: Information security, cybersecurity and privacy protection — Information security management systems — Requirements* (Edition 3). https://www.iso.org/standard/27001

Jones, M., Bradley, J., & Sakimura, N. (2015). *JSON Web Token (JWT)* (RFC 7519). https://doi.org/10.17487/RFC7519

Nielsen, J. (1994). *10 usability heuristics for user interface design*. Nielsen Norman Group. https://www.nngroup.com/articles/ten-usability-heuristics/

Provos, N., & Mazières, D. (1999). A future-adaptable password scheme. In *Proceedings of the 1999 USENIX Annual Technical Conference* (pp. 81–92). USENIX Association. https://www.usenix.org/legacy/event/usenix99/provos/provos_html

Schwaber, K., & Sutherland, J. (2020). *The Scrum Guide*. https://scrumguides.org/scrum-guide.html

Vocke, H. (2018). The practical test pyramid. https://martinfowler.com/articles/practical-test-pyramid.html

## Anexos

### Anexo A. Glosario operativo del curso

> **Redacción nueva del curso 02423.** Declaración obligatoria: la fuente tiene **0 términos de glosario** (solo la entrada de índice P[38] de este barrido; DEC-091). Los ocho términos siguientes son el glosario operativo aplicable, condensados desde D-13 §4.2, donde vive el texto completo con su cita APA por término.

| Término | Definición operativa (condensada) | Cita |
| --- | --- | --- |
| Definición de Done (DoD) | Criterios de calidad que un Incremento debe cumplir para considerarse terminado; sin ellos no está Done | Schwaber & Sutherland (2020) |
| Scrum / Sprint Review | Marco en el que la Sprint Review inspecciona el resultado del sprint y adapta el Product Backlog | Schwaber & Sutherland (2020) |
| JSON Web Token (JWT) | Token firmado, compacto y autocontenido para transmitir afirmaciones como método de autenticación | Jones et al. (2015) |
| BCrypt | Esquema de contraseñas con coste adaptable, seguro a medida que crece la capacidad de cálculo | Provos & Mazières (1999) |
| REST | Estilo arquitectónico hipermedia en red: cliente–servidor, sin estado, recursos identificados | Fielding & Taylor (2002) |
| Usabilidad (heurísticas) | Calidad de uso frente a principios generales de interfaz; distinta de una medición empírica con usuarios | Nielsen (1994) |
| Pirámide de pruebas | Muchos casos unitarios en la base y pocos de extremo a extremo en la cima; propuesta atribuida a Cohn | Vocke (2018); Cohn (2010) |
| Sistema de gestión de seguridad de la información | Sistema que establece, implementa, mantiene y mejora la seguridad de la información; definirlo no afirma conformidad de ningún prototipo | ISO (2022) |

### Anexo B. Índice preliminar de anexos (remisiones)

| N.º preliminar | Anexo / contenido | Procedencia exacta | Ubicación / remisión | Estado |
| --- | --- | --- | --- | --- |
| 1 | Evidencias visuales del sistema (15 evidencias con pie) | Anexo complementario de la fuente, P[239]–P[276] de este barrido | En la fuente; aquí remitido | Existente en la fuente; no copiado |
| 2 | Figuras vigentes de arquitectura y despliegue (D-30) e infografía histórica del monorepositorio (PNG) | D-30 actualizado; Figura 1 `D-30-arquitectura-repos-finales.svg` y Figura 2 `D-30-despliegue-docker-render.svg`; D-30 `_evidencias/D-30-arquitectura-monorepo.png` (solo procedencia histórica) | Enlazadas en §3.1 a `../D-30-documento-de-arquitectura/_evidencias/` | Depositadas en D-30; enlazadas, no duplicadas |
| 3 | Capturas de interfaz y prototipos P01…P10 | D-35/D-37 (`_evidencias/` + manifiestos; capturas históricas 2026-12-10) | Figuras 3–7 incrustadas en §3.4 desde `../D-37-manual-de-usuario/_evidencias/` (P-06, P-07, P-04, P-03, P-05 saneada); resto en `../D-35-prototipos-de-interfaz/` | Depositadas en D-35/D-37; cinco incrustadas, resto remitido |
| 4 | Capturas de ceremonias y tablero | D-28 | `../D-28-evidencia-de-ceremonias/` | Depositadas en D-28 como registro documental; remitidas |
| 5 | Evidencias del intento de ejecución de la batería | D-40 actualizado: 3.ª pasada 2026-12-15 bloqueada 0/7 por autenticación PostgreSQL (DEC-184) + evidencia histórica 2026-12-10 | `../D-40-reporte-de-ejecucion/` | Depositadas en D-40; remitidas |
| 6 | Diagramas, modelo de datos y especificaciones técnicas | D-30, D-31, D-34 | Carpetas de cada entregable | Depositados en sus entregables; remitidos |
| 7 | Glosario operativo | Anexo A de este informe, desde D-13 §4.2 (fuente: 0 términos) | Este archivo, Anexo A | Redacción nueva del curso, incorporado |
| 8 | Documentación nueva posterior a D-10: asistente, skill/evidencia/guiones, video de respaldo (guion) y datos demo | D-50, D-51, D-52, D-53, D-54, D-62, D-63 | Síntesis con remisión en §§2.5 y 3.4; detalle en cada carpeta dueña | Incorporada como remisión+síntesis (actualización D-70, estado 2026-12-15): D-53 0 capturas bot/0 video; D-62 guion sin video; D-63 SQL no ejecutado; sin copiar cuerpos |

> **Nota obligada.** Índice preliminar de D-10. La numeración correlativa formal y las remisiones definitivas corresponden a D-72 tras D-70; no renumerar aquí como si fuera D-72.

### Anexo C. Mapa de trazabilidad plantilla ↔ fuente ↔ entregables del curso

> **Redacción nueva del curso 02423.** Numeración `P[]`/`T[]` del barrido directo depositado en `_fuentes` (equivalente a la de D-13/D-30 menos un número en `P[]`; T21–T23 = T20–T22 de D-30). «No consta en la fuente» se escribe donde la fuente no tiene la pieza.

| Sección D-10 | Epígrafe / P[] / T[] en la fuente o «no consta en la fuente» | Entregable del curso (evidencia) | Tipo |
| --- | --- | --- | --- |
| Portada | Contexto Grupo 10 (P[1]–P[17]) solo como procedencia | Plan de acción (curso 02423, equipo de 5, carriles) | Redacción nueva |
| Nota de alcance y estructura | Estructura real §§A–B del barrido (Caps. 1–4 + anexo) | DEC-093; `_fuentes/D-10-extraccion-estructura-informe.md` | Redacción nueva |
| Introducción | Introducción P[42]–P[47]; frase literal P[46] | D-11 §1.1; D-12 (objetivo general); D-13 §1 | Redacción nueva + cita literal |
| Cap. 1, §1.1 | §1.1 P[50]; Tabla 1/T1 P[53] | D-11 §1.1 | Remisión + síntesis |
| Cap. 1, §1.2 | §1.2 P[56]; Tabla 2/T2 P[60] | D-11 §1.2 | Remisión + síntesis |
| Cap. 1, §1.3 | §§1.3–1.3.5 P[62]–P[78]; Tabla 3/T3 P[79] | D-11 §§1.3–1.3.5 | Remisión + síntesis |
| Cap. 1, §1.4 | §1.4 P[81]–P[86]; Tabla 4/T4 P[86] | D-12 §4 (Bloque B) | Transcripción literal |
| Cap. 2, §2.1 objetivos | §2.1, §§2.1.1–2.1.5 P[93]–P[120]; Tabla 6/T6 | D-12 §§1–3 | Transcripción (OG) + condensación |
| Cap. 2, §2.1 beneficiarios | §2.6, §§2.6.1–2.6.2 P[160]–P[170]; Tabla 11/T11 | D-12 §5 | Remisión + síntesis |
| Cap. 2, §2.2 alcance | §2.2 P[122]–P[132] | Barrido `_fuentes` §A; contraste D-20/D-21 | Remisión + síntesis |
| Cap. 2, §2.2 ventaja comparativa | §2.3 P[133]–P[138]; Tablas 7–8/T7–T8 | Barrido `_fuentes` §D | Remisión + síntesis |
| Cap. 2, §2.2 ubicación | §2.4, §§2.4.1–2.4.3 P[140]–P[150]; Tabla 9/T9 | Barrido `_fuentes` §D | Remisión + síntesis |
| Cap. 2, §2.2 organización | §2.5, §2.5.1 P[151]–P[157]; Tabla 10/T10 | Barrido `_fuentes` §A; equipo vigente: plan de acción | Remisión + síntesis |
| Cap. 2, §2.3 cronograma fuente | §3.1, §§3.1.1–3.1.3 P[173]–P[185]; Tablas 12–14/T12–T14 | D-21 (4 sprints × 2 sem. relativas) | Remisión + contraste |
| Cap. 2, §2.4 backlog fuente | §3.2.3; Tabla 16/T16 P[194] (HU-01…HU-07) | D-20 borrador | Remisión |
| Cap. 2, §2.4 backlog del curso | No consta en la fuente (posterior) | D-20 (XLSX); resumen D-21 `_fuentes` | Remisión |
| Cap. 2, §2.4 DoR/DoD | No consta en la fuente (posterior) | D-26 (`D-26-acuerdo-dor-dod.md`) | Remisión + síntesis |
| Cap. 2, §2.4 interesados / riesgos | §3.2.7; Tabla 20/T20 P[207] (riesgos); interesados: §2.6/Tabla 4 | D-04; D-05 | Remisión (carpeta) |
| Cap. 2, §2.5 arquitectura lógica fuente | §3.2.2 P[191]–P[192]; §3.2.1 Tabla 15/T15 | D-30 (tres repos finales; figuras SVG vigentes; PNG monorepo histórico) | Remisión + síntesis |
| Cap. 2, §2.5 datos / API / prototipos | No constan como tales en la fuente (posteriores) | D-31/D-32 (10 tablas/57 campos), D-33 (V1–V5), D-34 (32 ops/6 controladores), D-35 (10 capturas versión previa) | Remisión (carpetas) |
| Cap. 2, §2.5 plan de pruebas | §3.2.4 P[196]–P[199]; Tabla 17/T17 P[197] | D-39 actualizado (Directa 7/Parcial 6/Sin caso directo 32; suite 17 métodos/4 clases no ejecutada) | Remisión + síntesis |
| Cap. 2 (fuente §3.2.5) recursos y sostenibilidad técnica | §3.2.5 P[200] de este barrido (P[199] en D-13/D-30); Tabla 18/T18 P[201] | D-30 §4.7 / D-03 viabilidad (solo remisión; sin entregable posterior específico de §3.2.5) | Remisión |
| Cap. 2 (fuente §3.2.6) trazabilidad de la fuente | §3.2.6 P[203] de este barrido (P[202] en D-13/D-30); Tabla 19/T19 P[204] | Este Anexo C; D-13 §6.1 (mapa fuente → documento) | Remisión |
| Cap. 2 (fuente §3.2.8) funciones y responsabilidades | §3.2.8 P[209]–P[210] de este barrido (epígrafe P[209], texto P[210]; en la numeración D-13/D-30, un número menor) | Plan de carriles y titulares del curso (plan de acción) y D-22…D-25 como remisión (sin entregable posterior específico de §3.2.8) | Remisión |
| Cap. 3, §3.1 arquitectura | §§4.1–4.4 P[214]–P[225]; Tablas T21 (P[218]) y T22 (P[222]); Figura 1 P[216]–P[217] | D-30 (`D-30-arquitectura-monorepo.md`, figuras SVG vigentes y PNG histórico); D-36 (3 repos/main/HEADs) | Remisión + síntesis; figura enlazada |
| Cap. 3, §3.2 sprints y avance | No consta en la fuente (posterior) | D-21, D-22…D-25, D-27, D-28 | Remisión + cifras |
| Cap. 3, §3.3 pruebas (ejecución) | §4.5 P[226]–P[228]; Tabla T23 (matriz propuesta) | D-39 (plan), D-40 (3.ª pasada 2026-12-15 0/7 auth PostgreSQL, DEC-184), D-54 (unitario aislado constancia) | Remisión + contraste |
| Cap. 3, §3.3 seguridad / CI / despliegue | §§4.5–4.7 P[226]–P[232] (cautelas literales) | D-42 (5 controles, 12 riesgos RS-01…RS-12), D-41 (CI propuesto no instalado 3 repos), D-38/Dockerfile, D-03 (supuesto) | Remisión + síntesis |
| Cap. 3, §3.4 aplicación / manual / instalación | No constan en la fuente (posteriores) | D-36 (3 repos main HEADs), D-37 (capturas versión previa), D-38 (instalación 3 repos) | Remisión |
| Cap. 3, §3.5 SR-1…SR-5 | §4.8 P[233]–P[238] | D-13 §3.2 (notas de estado); D-30 §B | Transcripción literal |
| Cierre (C1–C3 / R1–R3) | No consta en la fuente (secciones finales 0/0) | D-13 §§2–3.1 (DEC-091) | Redacción nueva (del curso) |
| Referencias | Bibliografía de la fuente: 0 entradas (solo índice P[39]) | D-13 §5 (9 entradas) | Redacción nueva (del curso) |
| Anexo A. Glosario | Glosario de la fuente: 0 términos (solo índice P[38]) | D-13 §4.2 (8 ampliaciones) | Redacción nueva (del curso) |
| Anexo B. Índice de anexos | Anexo complementario P[239]–P[276] | D-30, D-35, D-28, D-40, D-31/D-34 | Remisión |
| Anexo D. Método | — | `_fuentes/D-10-extraccion-estructura-informe.md` | Redacción nueva |
| Cap. 2, §2.5 asistente / skill / evidencia (actualización D-70) | No consta en la fuente (posterior a D-10) | D-50, D-51, D-52, D-53, D-54 (rutas en §2.5; estado 2026-12-15: 8 ops chat, rate limit 20/min y 300/día→429, E-03 vigente, 0 capturas bot/0 video, 16 casos no ejecutados) | Remisión (actualización D-70) |
| Cap. 3, §3.4 video de respaldo y datos demo (actualización D-70) | No consta en la fuente (posterior a D-10) | D-62 (guion sin video), D-63 (relato + SQL no ejecutado, semillas sin cambios) | Remisión (actualización D-70) |
| Figuras 1–7 (actualización D-70; 2026-12-15) | Figura 1 de la fuente (caption P[217]) | Figura 1 SVG vigente desde D-30 (D-30-arquitectura-repos-finales.svg, enlazada, no incrustada); Figura 2 PNG histórico del monorepo desde D-30; Figuras 3–7 desde D-37 (P-06, P-07, P-04, P-03, P-05 saneada; capturas históricas 2026-12-10) | Remisión (actualización D-70) |

### Anexo D. Método de elaboración de D-10

> **Redacción nueva del curso 02423.**

1. **Barrido directo (variante A).** La estructura se reconfirmó en esta corrida barriendo el DOCX fuente con Python stdlib (`zipfile` + `xml.etree.ElementTree` sobre `word/document.xml`): SHA-256 `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68`, 6.382.814 bytes, **276 párrafos y 23 tablas**, headings en orden, captions y encabezados de tabla, y anexo P[239]–P[276]. El volcado auditable es `_fuentes/D-10-extraccion-estructura-informe.md`; el script temporal se eliminó antes del commit. Los títulos exactos de Caps. 2–3 y §§2.2–2.5/3.1–3.2.8 que la planificación no tenía constatados en una sola extracción quedaron así verificados en la fuente (no declarados pendientes).
2. **Piezas ya depositadas.** Las transcripciones literales se tomaron de las extracciones ya versionadas (D-11 capítulo 1; D-12 objetivos/justificación/beneficiarios; D-13 §§A–G cierre y §4.8; D-30 §B capítulo 4; D-39 plan de pruebas; D-21 backlog/cronograma del curso; D-05 riesgos), cotejadas contra el barrido de esta corrida. Donde la numeración `P[]` depositada difiere en uno de la de este barrido, el Anexo C declara la equivalencia.
3. **Regla de no duplicación.** Por remisión exacta (carpeta/archivo) se incorpora el detalle de D-20…D-42 sin copiar sus cuerpos; solo se integran legibles el cierre nuclear de D-13 (C1–C3, R1–R3 y referencias), el glosario en forma condensada y las cinco viñetas de §4.8 como conjunto distinto (DEC-094).
4. **Formato.** Se deposita en Markdown (slug reducido) porque el JSON no fija extensión y los narrativos del repo —D-11, D-12, D-13, D-26, D-30, D-37, D-38— ya están en ese formato auditable; el editable/PDF final con paginación corresponde a D-70 (DEC-092). Las figuras se enlazan a su carpeta dueña sin duplicar binarios (DEC-095).
5. **Actualización 2026-12-15 (auditoría de repositorios finales).** Se leyeron en solo lectura los tres repositorios finales en los HEADs congelados (`docs/repos-finales.md` §1–§3) y los entregables actualizados de la cola (D-13, D-20, D-26, D-27, D-30–D-42, D-50–D-54, D-62, D-63, D-01). Se actualizaron las afirmaciones de estado actual de D-10 (arquitectura, datos, API, pruebas, seguridad, CI, despliegue, asistente, conclusiones y anexos) conservando la extracción histórica §§A–H de `_fuentes` como procedencia. No se ejecutaron pruebas, smoke, build ni la aplicación; no se crearon binarios, capturas ni manifiestos. Detalle de contraste en `_fuentes/D-10-extraccion-estructura-informe.md` §I.

#### Actualización D-70

> **Redacción nueva del curso 02423 (actualización D-70).** La fuente canónica de este consolidado es este Markdown (`D-70-informe-consolidado-fuente.md`), construido desde el texto de D-10 actualizado (399 líneas) sin re-extraer el DOCX Grupo 10 (DEC-131). La cadena de generación binaria realmente ejecutada en la actualización 2026-12-15 —python-docx 1.2.0 para el DOCX y reportlab 5.1.0 para el PDF desde la misma fuente—, con sondas literales, verificación por reapertura y `pypdf`, tamaños y SHA-256, consta en `_fuentes/D-70-manifiesto-fuentes-inventario.md` §9; la cadena histórica (depósito 2026-12-10 y continuación reportlab DEC-136) se conserva en el mismo manifiesto. Los SVG de D-30 se enlazan y no se incrustan en el DOCX/PDF por ausencia de rasterizador SVG en el entorno de generación. Las referencias se conservan en las 9 exactas de D-13 §5, sin entradas nuevas por las secciones incorporadas.

---

*Actualización 2026-12-15: estado actual contrastado por lectura con los tres repositorios finales (`Fron-Servitec`, `Servitec-admin-front`, `Servitec-api`; `docs/repos-finales.md`); la extracción de la fuente Grupo 10 y el monorepo legado se conservan como procedencia histórica en `_fuentes`.*

*Fin del informe consolidado D-70 (base D-10). Las secciones finales anunciadas por el índice de la fuente (conclusiones, recomendaciones, glosario y bibliografía) se han integrado en este documento desde D-13 con rótulo de redacción nueva del curso 02423, porque en el cuerpo de la fuente constan 0/0/0/0 (barrido directo en `_fuentes`).*
