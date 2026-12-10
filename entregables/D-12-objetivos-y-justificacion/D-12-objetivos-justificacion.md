# D-12 — Objetivos y justificación

> **Fuente:** `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx`, informe final del Grupo 10 (SERVITEC, EFSRT V) — «2.1.- Objetivos (metodología SMART)» con sus subepígrafes 2.1.1–2.1.5, «1.4.- Justificación del Proyecto» y «2.6.- Beneficiarios Directos e Indirectos».
> **Transcripción literal:** `_fuentes/D-12-extraccion-objetivos-justificacion.md` (método A por epígrafes, respaldo B por tabla, sin discrepancia de texto ni de conteo).
> **Contenido literal:** salvo la remisión de beneficiarios desde §2.6, la reordenación de columnas de la matriz y los recortes declarados en §6, ningún texto de este documento es nuevo. Donde la fuente no dice nada, la celda dice «No consta en la fuente».

## 1. Objetivo general

> Diseñar y desarrollar, hasta la semana 7 del período académico, un prototipo web funcional de Servitec con React con Vite, Spring Boot (Java) y PostgreSQL que permita registrar usuarios, consultar un catálogo por categorías y administrar citas, verificando su funcionamiento mediante al menos seis escenarios funcionales documentados.

Epígrafe de origen: «2.1.1.- Objetivo general».

## 2. Objetivos específicos SMART

Antes de los objetivos, la fuente precisa qué son (§2.1): «Están constituidos por la situación o el estado deseado que se pretende alcanzar con la realización del proyecto, formulados bajo la metodología SMART:».

- **OE1.** OBJ 1. Reducir en al menos 30% el tiempo de registro y asignación de citas respecto del procedimiento manual, medido en un ensayo controlado con 10 solicitudes durante las semanas 5 a 7.
- **OE2.** OBJ 2. Ejecutar, al finalizar la semana 7, al menos seis casos de prueba de las funciones prioritarias (autenticación, listado de catálogo, creación, consulta y cancelación de citas, y rechazo de horario ocupado), con una meta de aprobación del 100% de los casos críticos, registrando fecha, entradas, resultados y evidencia.
- **OE3.** OBJ 3. Alcanzar, hasta la semana 7, un tiempo de respuesta promedio menor o igual a 3 segundos en las consultas básicas del prototipo y un nivel de usabilidad aceptable (promedio mayor o igual a 4 en escala de 1 a 5) en una lista de comprobación aplicada a un mínimo de 5 usuarios de prueba.

### Descomposición SMART

| Objetivo específico (literal) | Indicador (literal) | Fórmula (literal) | Meta / plazo (literal o «No consta en la fuente») |
|---|---|---|---|
| OBJ 1. Reducir en al menos 30% el tiempo de registro y asignación de citas respecto del procedimiento manual, medido en un ensayo controlado con 10 solicitudes durante las semanas 5 a 7. | «Indicador: Reducción (%)» | «[(Tmanual – Tprototipo) / Tmanual] × 100» | «meta mayor o igual a 30%»; «durante las semanas 5 a 7»; «se documenta y cierra dentro de la semana 7 del período académico» |
| OBJ 2. Ejecutar, al finalizar la semana 7, al menos seis casos de prueba de las funciones prioritarias (autenticación, listado de catálogo, creación, consulta y cancelación de citas, y rechazo de horario ocupado), con una meta de aprobación del 100% de los casos críticos, registrando fecha, entradas, resultados y evidencia. | «Medible: se cuantifica como (pruebas aprobadas / pruebas ejecutadas) × 100, sobre un mínimo de seis casos.» | «(pruebas aprobadas / pruebas ejecutadas) × 100» | «una meta de aprobación del 100% de los casos críticos»; «al finalizar la semana 7» |
| OBJ 3. Alcanzar, hasta la semana 7, un tiempo de respuesta promedio menor o igual a 3 segundos en las consultas básicas del prototipo y un nivel de usabilidad aceptable (promedio mayor o igual a 4 en escala de 1 a 5) en una lista de comprobación aplicada a un mínimo de 5 usuarios de prueba. | «Medible: tiempo promedio en segundos sobre 20 ejecuciones (registrando el percentil 95) y promedio de puntuación de usabilidad.» | «tiempo promedio en segundos sobre 20 ejecuciones (registrando el percentil 95) y promedio de puntuación de usabilidad» | «un tiempo de respuesta promedio menor o igual a 3 segundos»; «promedio mayor o igual a 4 en escala de 1 a 5»; «hasta la semana 7» |

## 3. Matriz de verificación

Cuatro filas (objetivo general + tres específicos). Las columnas se reordenaron a partir del material literal de §2.1 y de la Tabla 6 (ver §6); no se añadieron hipótesis ni variables.

| Nivel | Objetivo (íntegro, literal) | Indicador | Fórmula | Fuente / instrumento de verificación (solo si consta literal) | Trazabilidad |
|---|---|---|---|---|---|
| General | Diseñar y desarrollar, hasta la semana 7 del período académico, un prototipo web funcional de Servitec con React con Vite, Spring Boot (Java) y PostgreSQL que permita registrar usuarios, consultar un catálogo por categorías y administrar citas, verificando su funcionamiento mediante al menos seis escenarios funcionales documentados. | «al menos seis escenarios funcionales documentados» | No consta en la fuente | No consta en la fuente | `_fuentes/` · Bloque A §2.1.1 (P[095]); la Tabla 6 no incluye el objetivo general |
| Específico 1 | OBJ 1. Reducir en al menos 30% el tiempo de registro y asignación de citas respecto del procedimiento manual, medido en un ensayo controlado con 10 solicitudes durante las semanas 5 a 7. | «Reducción (%)» | «[(Tmanual – Tprototipo) / Tmanual] × 100» | «Planilla de cronometraje y fórmula» (Tabla 6, fila «Evidencia», columna OBJ 1) | `_fuentes/` · Bloque A §2.1.2 (P[097]–P[103]) + Tabla 6 · OBJ 1 |
| Específico 2 | OBJ 2. Ejecutar, al finalizar la semana 7, al menos seis casos de prueba de las funciones prioritarias (autenticación, listado de catálogo, creación, consulta y cancelación de citas, y rechazo de horario ocupado), con una meta de aprobación del 100% de los casos críticos, registrando fecha, entradas, resultados y evidencia. | «se cuantifica como (pruebas aprobadas / pruebas ejecutadas) × 100, sobre un mínimo de seis casos» | «(pruebas aprobadas / pruebas ejecutadas) × 100» | «Plan de pruebas, capturas y logs» (Tabla 6, fila «Evidencia», columna OBJ 2) | `_fuentes/` · Bloque A §2.1.3 (P[105]–P[110]) + Tabla 6 · OBJ 2 |
| Específico 3 | OBJ 3. Alcanzar, hasta la semana 7, un tiempo de respuesta promedio menor o igual a 3 segundos en las consultas básicas del prototipo y un nivel de usabilidad aceptable (promedio mayor o igual a 4 en escala de 1 a 5) en una lista de comprobación aplicada a un mínimo de 5 usuarios de prueba. | «tiempo promedio en segundos sobre 20 ejecuciones (registrando el percentil 95) y promedio de puntuación de usabilidad» | «tiempo promedio en segundos sobre 20 ejecuciones (registrando el percentil 95) y promedio de puntuación de usabilidad» | «Registro p95 y acta de usabilidad» (Tabla 6, fila «Evidencia», columna OBJ 3) | `_fuentes/` · Bloque A §2.1.4 (P[112]–P[117]) + Tabla 6 · OBJ 3 |

## 4. Justificación

Reproducción literal de «1.4.- Justificación del Proyecto» (Capítulo 1) con sus propios subepígrafes y su tabla; no se reorganizó en categorías externas a la fuente.

### 1.4.- Justificación del Proyecto

De acuerdo al diagnóstico situacional y al análisis SEPTE realizados, la necesidad de ejecutar el presente proyecto se justifica en los siguientes términos:

- Justificación técnica y operativa: el proyecto se justifica por la necesidad de migrar de un esquema de atención manual y propenso a errores hacia una arquitectura moderna basada en el patrón Modelo–Vista–Controlador y una base de datos relacional. La implementación del stack conformado por React con Vite en el frontend, Spring Boot (Java, MVC) en el backend y PostgreSQL como motor de datos erradicará los retrasos de registro en las citas y unificará la disponibilidad del catálogo, garantizando la integridad referencial mediante un esquema normalizado y automatizando los flujos internos, de modo que el personal técnico dedique su tiempo a la resolución de problemas complejos.
- Justificación estratégica y de entorno: desde la perspectiva de negocio, Servitec responde a las tendencias de transformación digital y consumo sostenible. Ofrecer asesoramiento experto estructurado antes de la transacción comercial no solo genera una ventaja competitiva frente a minoristas genéricos, sino que posiciona a la marca como referente de honestidad y eficiencia, maximizando la retención de clientes y asegurando el cumplimiento de los estándares de seguridad y transparencia que exige el mercado digital contemporáneo.

La Tabla 4 resume los aportes o impactos que la solución genera sobre los distintos actores identificados, en cumplimiento del criterio de justificación exigido por el curso.

**Tabla 4. Aporte e impacto del proyecto por actor** (literal)

| Actor | Aporte del proyecto | Impacto esperado |
|---|---|---|
| Clientes finales | Información técnica confiable y agendamiento en línea | Decisiones de compra más eficientes y menor tiempo de espera |
| Servitec (organización) | Centralización de citas, catálogo e inventario | Reducción de errores operativos y mejor trazabilidad |
| Asesores técnicos | Agenda ordenada y datos del cliente disponibles | Mejor organización de la atención y del tiempo de trabajo |
| Entorno local / PYMES | Acceso a orientación tecnológica especializada | Extensión de la vida útil de los equipos y menor gasto |

## 5. Beneficiarios directos e indirectos

No constan dentro de §1.4: proceden de «2.6.- Beneficiarios Directos e Indirectos» (§2.6, fuera de la justificación del capítulo 1) y se incluyen con esa remisión explícita.

### 2.6.- Beneficiarios Directos e Indirectos

Los beneficiarios del proyecto son las personas que obtendrán algún tipo de beneficio con su implementación, clasificados en directos e indirectos.

#### 2.6.1.- Beneficiarios directos

- Clientes que buscan componentes: personas y pequeñas empresas que podrán consultar información de hardware y solicitar asesorías desde la web.
- Asesores o técnicos de Servitec: podrán administrar sus citas y disponer de información centralizada de las solicitudes.
- Administradores y personal operativo: podrán mantener el catálogo y supervisar la atención a partir de procesos definidos.

#### 2.6.2.- Beneficiarios indirectos

- Proveedores de hardware: obtendrán mayor previsibilidad de la demanda e intercambio comercial derivado del catálogo.
- Equipo desarrollador del proyecto: adquirirá documentación técnica y experiencia en construcción y mantenimiento de plataformas.
- Entorno local y pequeñas empresas: accederán a orientación tecnológica y extenderán potencialmente la vida útil de sus equipos.

**Tabla 11. Beneficiarios y beneficio esperado** (literal)

| Tipo | Beneficiario | Beneficio esperado |
|---|---|---|
| Directo | Clientes que buscan componentes | Información de hardware y asesoría desde la web |
| Directo | Asesores o técnicos | Agenda ordenada e información centralizada |
| Directo | Administradores y personal operativo | Mantenimiento del catálogo y supervisión de la atención |
| Indirecto | Proveedores de hardware | Mayor previsibilidad de la demanda |
| Indirecto | Equipo desarrollador | Documentación técnica y experiencia |
| Indirecto | Entorno local y PYMES | Orientación tecnológica y mayor vida útil de equipos |

## 6. Notas de trazabilidad

**Conteos.** 1 objetivo general (§1), 3 objetivos específicos (§2, en el orden del cuerpo: eficiencia en el registro de citas · calidad funcional · usabilidad y rendimiento), 4 filas en la matriz de verificación (§3: general + tres específicos), 3 párrafos de justificación (`§1.4`: párrafo introductorio, viñeta técnica y operativa, viñeta estratégica y de entorno) más la Tabla 4, y 3 + 3 beneficiarios (directos e indirectos) más la Tabla 11.

**Método de extracción.** Método A por epígrafes: los epígrafes «2.1.- Objetivos (metodología SMART)», «2.1.1.- Objetivo general», «2.1.2.- Objetivo específico 1 — Eficiencia en el registro de citas (SMART)», «2.1.3.- Objetivo específico 2 — Calidad funcional (SMART)», «2.1.4.- Objetivo específico 3 — Usabilidad y rendimiento (SMART)», «2.1.5.- Matriz de verificación SMART», «1.4.- Justificación del Proyecto» y «2.6.- Beneficiarios Directos e Indirectos» existen en el cuerpo del `.docx` y se capturaron hasta el siguiente epígrafe del mismo nivel. Método B de respaldo: «Tabla 6. Verificación de los criterios SMART por objetivo» (§2.1.5), con tres columnas OBJ 1–3 que confirman el número de específicos y sus metas, plazos y evidencias. Ambos métodos coinciden; no hubo discrepancia que impidiera continuar. No existe ninguna tabla con encabezado «Indicador» o «Fórmula».

**Literal frente a derivado.** Es literal todo el contenido de §1, §2 (objetivos y viñetas «Específico», «Medible», «Alcanzable», «Relevante» y «Temporal»; párrafo «Indicador»), §3 (objetivos, indicadores, fórmulas, metas y evidencias), §4, §5 y las tres tablas transcritas. Únicos elementos derivados: (a) el reordenamiento de las celdas de la Tabla 6 —que en el original es una matriz de criterios por objetivo— hacia la columna de fuente e instrumento de verificación de §3; (b) la remisión declarada de los beneficiarios desde §2.6; y (c) los recortes de fórmula de OE2 y OE3 que se explican abajo. No se corrigieron verbos, no se completaron fórmulas y no se añadieron metas.

**Indicador y fórmula en la fuente.** OE1 declara el indicador de forma explícita («Indicador: Reducción (%) = [(Tmanual – Tprototipo) / Tmanual] × 100»). OE2 y OE3 no llevan la etiqueta «Indicador»: definen la medida en la viñeta «Medible» de su propio apartado, y de esa viñeta se aísla el texto de la fórmula en §2 y §3; la celda del indicador conserva la viñeta completa para no perder literalidad, por lo que en esos dos casos indicador y fórmula comparten texto. OE3 no presenta ecuación explícita: la fuente describe el cálculo como «tiempo promedio en segundos sobre 20 ejecuciones (registrando el percentil 95) y promedio de puntuación de usabilidad» y esa descripción se transcribe sin convertirla en ecuación.

**Ausencias declaradas («No consta en la fuente»).** El objetivo general no tiene fórmula ni instrumento de verificación literales, y la Tabla 6 no lo incluye (solo clasifica OBJ 1–3); ambas celdas lo dicen. Ningún otro dato del entregable quedó ausente.

**Normalización.** Solo espacios: saltos de línea del original convertidos en un espacio, espacios múltiples colapsados y `strip`. Se conservaron palabras, orden, cifras, unidades, signos y puntuación. Las viñetas del original se representan como listas de Markdown y los subepígrafes conservan su numeración.
