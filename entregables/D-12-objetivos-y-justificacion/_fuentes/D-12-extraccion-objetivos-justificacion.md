# D-12 — Transcripción literal de objetivos, justificación y beneficiarios

**Fuente:** `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` — informe final del Grupo 10 (SERVITEC, EFSRT V). Es la única fuente de este entregable: no se usó el monorepo, Trello ni `assets/servitec/`.

**Ubicación en el documento (epígrafes exactos hallados):**

- Objetivos: «2.1.- Objetivos (metodología SMART)», con los subepígrafes «2.1.1.- Objetivo general», «2.1.2.- Objetivo específico 1 — Eficiencia en el registro de citas (SMART)», «2.1.3.- Objetivo específico 2 — Calidad funcional (SMART)», «2.1.4.- Objetivo específico 3 — Usabilidad y rendimiento (SMART)» y «2.1.5.- Matriz de verificación SMART» (Capítulo 2).
- Justificación: «1.4.- Justificación del Proyecto» (Capítulo 1). El epígrafe «1.4.- Justificación del Proyecto» aparece además en el índice del documento; la extracción toma la ocurrencia del cuerpo (párrafo 080), no la del índice (párrafo 024).
- Beneficiarios: «2.6.- Beneficiarios Directos e Indirectos», con «2.6.1.- Beneficiarios directos» y «2.6.2.- Beneficiarios indirectos» (Capítulo 2).

**Método A (principal, por epígrafes):** recorrido del cuerpo del documento en orden de lectura (`doc.element.body`, con contadores de índice para mapear a `doc.paragraphs` y `doc.tables`); búsqueda de los párrafos cuyo texto contiene «objetivo general», «objetivos» y «justificación»; captura de los párrafos y tablas hasta el siguiente epígrafe del mismo nivel. Los epígrafes de los capítulos 1 a 3 están formateados como párrafos `Normal` en negrita, no con estilos `Título`; el recorrido se hizo por texto, no por estilo.

**Método B (respaldo, por tabla):** búsqueda de las tablas cuyo título o encabezado menciona objetivos, indicadores o fórmulas. Resultado: «Tabla 6. Verificación de los criterios SMART por objetivo» (§2.1.5), tabla de 7 filas × 4 columnas con encabezado «Criterio | OBJ 1 (eficiencia) | OBJ 2 (calidad funcional) | OBJ 3 (usabilidad y rendimiento)». No existe en el documento ninguna tabla cuyo encabezado contenga «Indicador» o «Fórmula».

**Cruce A/B:** coinciden en el número de objetivos específicos (3: OBJ 1, OBJ 2, OBJ 3) y en los valores de meta y plazo de cada uno (reducción ≥30% con 10 solicitudes y medición hasta la semana 7 · ≥6 pruebas con 100% de casos críticos y cierre en la semana 7 · ≤3 s promedio y ≥4/5 de usabilidad, evaluados en la semana 7). Sin discrepancia de texto ni de conteo. El objetivo general no figura en la Tabla 6, que solo clasifica los tres específicos; se transcribe desde §2.1.1.

**Fecha de extracción:** 2026-12-10.

**Normalización aplicada:** únicamente espacios — saltos de línea convertidos en un espacio, espacios múltiples (incluidos no separables) colapsados y `strip` en los extremos. No se alteraron palabras, orden, valores ni puntuación. Los epígrafes y las viñetas del original se conservan con su numeración y su texto.

## Bloque A — §2.1 Objetivos (metodología SMART)

### 2.1.- Objetivos (metodología SMART) — P[092]

Están constituidos por la situación o el estado deseado que se pretende alcanzar con la realización del proyecto, formulados bajo la metodología SMART:

### 2.1.1.- Objetivo general — P[094]

Diseñar y desarrollar, hasta la semana 7 del período académico, un prototipo web funcional de Servitec con React con Vite, Spring Boot (Java) y PostgreSQL que permita registrar usuarios, consultar un catálogo por categorías y administrar citas, verificando su funcionamiento mediante al menos seis escenarios funcionales documentados.

### 2.1.2.- Objetivo específico 1 — Eficiencia en el registro de citas (SMART) — P[096]

OBJ 1. Reducir en al menos 30% el tiempo de registro y asignación de citas respecto del procedimiento manual, medido en un ensayo controlado con 10 solicitudes durante las semanas 5 a 7.

- Específico: se enfoca exclusivamente en el subproceso de registro y asignación de citas técnicas.
- Medible: se calcula con el indicador de reducción porcentual y una muestra de 10 solicitudes equivalentes, cronometradas de la misma forma en ambos escenarios.
- Alcanzable: el ensayo se ejecuta sobre un prototipo y datos ficticios, con el mismo procedimiento manual y digital, sin depender de un sistema en producción.
- Relevante: ataca directamente la demora y los errores de asignación descritos en el diagnóstico situacional.
- Temporal: la medición se documenta y cierra dentro de la semana 7 del período académico.

Indicador: Reducción (%) = [(Tmanual – Tprototipo) / Tmanual] × 100; meta mayor o igual a 30%. Tmanual y Tprototipo se obtienen por cronometraje del mismo flujo; la referencia previa de 45 minutos no se asumirá válida sin bitácora de medición. A modo de ejemplo de cálculo, 10 minutos en el proceso manual y 7 minutos con el prototipo arrojarían 30% de reducción; esos valores solo explican la fórmula y no representan observaciones realizadas.

### 2.1.3.- Objetivo específico 2 — Calidad funcional (SMART) — P[104]

OBJ 2. Ejecutar, al finalizar la semana 7, al menos seis casos de prueba de las funciones prioritarias (autenticación, listado de catálogo, creación, consulta y cancelación de citas, y rechazo de horario ocupado), con una meta de aprobación del 100% de los casos críticos, registrando fecha, entradas, resultados y evidencia.

- Específico: se circunscribe a los escenarios críticos priorizados en el backlog del proyecto.
- Medible: se cuantifica como (pruebas aprobadas / pruebas ejecutadas) × 100, sobre un mínimo de seis casos.
- Alcanzable: se ejecuta en el prototipo con datos ficticios, utilizando capturas y registros como evidencia.
- Relevante: controla los defectos de las funciones prioritarias antes de la presentación final.
- Temporal: el cierre de pruebas se realiza en la semana 7.

### 2.1.4.- Objetivo específico 3 — Usabilidad y rendimiento (SMART) — P[111]

OBJ 3. Alcanzar, hasta la semana 7, un tiempo de respuesta promedio menor o igual a 3 segundos en las consultas básicas del prototipo y un nivel de usabilidad aceptable (promedio mayor o igual a 4 en escala de 1 a 5) en una lista de comprobación aplicada a un mínimo de 5 usuarios de prueba.

- Específico: mide dos atributos concretos —rendimiento de consultas y usabilidad percibida—.
- Medible: tiempo promedio en segundos sobre 20 ejecuciones (registrando el percentil 95) y promedio de puntuación de usabilidad.
- Alcanzable: se evalúa en un entorno de pruebas controlado y no constituye un acuerdo de nivel de servicio público.
- Relevante: respalda la adopción de la plataforma y la satisfacción del cliente.
- Temporal: evaluación documentada en la semana 7.

### 2.1.5.- Matriz de verificación SMART — P[118]

Tabla 6. Verificación de los criterios SMART por objetivo — T05 (7 filas × 4 columnas, transcripción tal cual)

| Criterio | OBJ 1 (eficiencia) | OBJ 2 (calidad funcional) | OBJ 3 (usabilidad y rendimiento) |
|---|---|---|---|
| Específico | Registro y asignación de citas | Escenarios críticos de la plataforma | Rendimiento de consultas y usabilidad |
| Medible | Reducción ≥30%; 10 solicitudes | ≥6 pruebas; 100% críticas | ≤3 s promedio; ≥4/5 usabilidad |
| Alcanzable | Ensayo controlado; mismo procedimiento | Prototipo con datos ficticios | Entorno de pruebas controlado |
| Relevante | Ataca demora y errores del flujo | Controla defectos prioritarios | Respalda la adopción del cliente |
| Temporal | Medición hasta semana 7 | Cierre de pruebas en semana 7 | Evaluación en semana 7 |
| Evidencia | Planilla de cronometraje y fórmula | Plan de pruebas, capturas y logs | Registro p95 y acta de usabilidad |

## Bloque B — §1.4 Justificación del Proyecto

### 1.4.- Justificación del Proyecto — P[080]

De acuerdo al diagnóstico situacional y al análisis SEPTE realizados, la necesidad de ejecutar el presente proyecto se justifica en los siguientes términos:

- Justificación técnica y operativa: el proyecto se justifica por la necesidad de migrar de un esquema de atención manual y propenso a errores hacia una arquitectura moderna basada en el patrón Modelo–Vista–Controlador y una base de datos relacional. La implementación del stack conformado por React con Vite en el frontend, Spring Boot (Java, MVC) en el backend y PostgreSQL como motor de datos erradicará los retrasos de registro en las citas y unificará la disponibilidad del catálogo, garantizando la integridad referencial mediante un esquema normalizado y automatizando los flujos internos, de modo que el personal técnico dedique su tiempo a la resolución de problemas complejos.
- Justificación estratégica y de entorno: desde la perspectiva de negocio, Servitec responde a las tendencias de transformación digital y consumo sostenible. Ofrecer asesoramiento experto estructurado antes de la transacción comercial no solo genera una ventaja competitiva frente a minoristas genéricos, sino que posiciona a la marca como referente de honestidad y eficiencia, maximizando la retención de clientes y asegurando el cumplimiento de los estándares de seguridad y transparencia que exige el mercado digital contemporáneo.

La Tabla 4 resume los aportes o impactos que la solución genera sobre los distintos actores identificados, en cumplimiento del criterio de justificación exigido por el curso.

Tabla 4. Aporte e impacto del proyecto por actor — T03 (5 filas × 3 columnas, transcripción tal cual)

| Actor | Aporte del proyecto | Impacto esperado |
|---|---|---|
| Clientes finales | Información técnica confiable y agendamiento en línea | Decisiones de compra más eficientes y menor tiempo de espera |
| Servitec (organización) | Centralización de citas, catálogo e inventario | Reducción de errores operativos y mejor trazabilidad |
| Asesores técnicos | Agenda ordenada y datos del cliente disponibles | Mejor organización de la atención y del tiempo de trabajo |
| Entorno local / PYMES | Acceso a orientación tecnológica especializada | Extensión de la vida útil de los equipos y menor gasto |

La última celda de esta tabla cierra con un salto de página del original (sin texto adicional); no se transcribe porque no es contenido.

## Bloque C — §2.6 Beneficiarios Directos e Indirectos

### 2.6.- Beneficiarios Directos e Indirectos — P[159]

Los beneficiarios del proyecto son las personas que obtendrán algún tipo de beneficio con su implementación, clasificados en directos e indirectos.

#### 2.6.1.- Beneficiarios directos — P[161]

- Clientes que buscan componentes: personas y pequeñas empresas que podrán consultar información de hardware y solicitar asesorías desde la web.
- Asesores o técnicos de Servitec: podrán administrar sus citas y disponer de información centralizada de las solicitudes.
- Administradores y personal operativo: podrán mantener el catálogo y supervisar la atención a partir de procesos definidos.

#### 2.6.2.- Beneficiarios indirectos — P[165]

- Proveedores de hardware: obtendrán mayor previsibilidad de la demanda e intercambio comercial derivado del catálogo.
- Equipo desarrollador del proyecto: adquirirá documentación técnica y experiencia en construcción y mantenimiento de plataformas.
- Entorno local y pequeñas empresas: accederán a orientación tecnológica y extenderán potencialmente la vida útil de sus equipos.

Tabla 11. Beneficiarios y beneficio esperado — T10 (7 filas × 3 columnas, transcripción tal cual)

| Tipo | Beneficiario | Beneficio esperado |
|---|---|---|
| Directo | Clientes que buscan componentes | Información de hardware y asesoría desde la web |
| Directo | Asesores o técnicos | Agenda ordenada e información centralizada |
| Directo | Administradores y personal operativo | Mantenimiento del catálogo y supervisión de la atención |
| Indirecto | Proveedores de hardware | Mayor previsibilidad de la demanda |
| Indirecto | Equipo desarrollador | Documentación técnica y experiencia |
| Indirecto | Entorno local y PYMES | Orientación tecnológica y mayor vida útil de equipos |

La última celda de esta tabla cierra con un salto de página del original (sin texto adicional); no se transcribe porque no es contenido.

## Conteo de cierre

- **Objetivo general:** 1 (P[095]).
- **Objetivos específicos:** 3 (OBJ 1 · OBJ 2 · OBJ 3), en el orden del cuerpo.
- **Indicador y fórmula por específico:** presentes en los tres. OBJ 1 lo declara de forma explícita («Indicador: Reducción (%) = [(Tmanual – Tprototipo) / Tmanual] × 100»). OBJ 2 y OBJ 3 lo definen en la viñeta «Medible» de su propio apartado, sin ecuación separada en OBJ 3.
- **Justificación:** 1 epígrafe (§1.4), 3 párrafos y 1 tabla (Tabla 4).
- **Beneficiarios:** 1 epígrafe (§2.6), 3 directos, 3 indirectos y 1 tabla (Tabla 11).
- **Tablas transcritas:** Tabla 6 (7×4), Tabla 4 (5×3), Tabla 11 (7×3). Celdas fusionadas: ninguna en las tres.
