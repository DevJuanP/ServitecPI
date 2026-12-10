# D-03 — Transcripción literal §1.4 y §4.7

## (1) Metadatos

| Campo | Valor |
|---|---|
| Archivo fuente | `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` |
| SHA-256 | `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68` |
| Tamaño | 6382814 bytes |
| Conteo total | 276 párrafos y 23 tablas |
| Fecha | 2026-12-10 |
| Método registrado en la corrida | Extracciones literales ya depositadas y reconfirmadas por lectura: D-12 Bloque B (líneas 76–96) para §1.4 y D-30 §B.2 (línea 83) para §4.7 P[230]–P[231]; SHA-256, tamaño y conteos tomados de D-30 §A. Normalización solo de espacios, como D-12. |

> **Desviación de ejecución declarada (ver DEC-006):** en esta corrida el permiso de shell fue denegado por la sesión del ejecutor, por lo que no fue posible re-ejecutar en vivo la extracción PYTHON/ZIPFILE del DOCX ni el barrido directo de las 23 tablas en esta pasada. La reconfirmación se hizo contra las extracciones literales depositadas D-12 y D-30 (mismo SHA-256 registrado) y un barrido por búsqueda textual sobre esas extracciones. No se depositó ningún script. El orquestador debe re-correr el barrido directo antes del merge si lo exige el revisor.

> **Restauración D-02 (paso 1 de la spec):** la rama es `entregable/D-03-informe-de-viabilidad` (`.git/HEAD`). El DOCX de D-02 no está presente en el árbol (`entregables/D-02-acta-de-constitucion/` solo contiene su ficha `.md`); su restauración desde HEAD requiere shell, denegada en esta corrida (ver DEC-006). No se tocó nada de D-02.

## (2) Bloque A — §1.4 Justificación del Proyecto (literal, vía D-12 Bloque B)

### 1.4.- Justificación del Proyecto — P[080]

De acuerdo al diagnóstico situacional y al análisis SEPTE realizados, la necesidad de ejecutar el presente proyecto se justifica en los siguientes términos:

- Justificación técnica y operativa: el proyecto se justifica por la necesidad de migrar de un esquema de atención manual y propenso a errores hacia una arquitectura moderna basada en el patrón Modelo–Vista–Controlador y una base de datos relacional. La implementación del stack conformado por React con Vite en el frontend, Spring Boot (Java, MVC) en el backend y PostgreSQL como motor de datos erradicará los retrasos de registro en las citas y unificará la disponibilidad del catálogo, garantizando la integridad referencial mediante un esquema normalizado y automatizando los flujos internos, de modo que el personal técnico dedique su tiempo a la resolución de problemas complejos.
- Justificación estratégica y de entorno: desde la perspectiva de negocio, Servitec responde a las tendencias de transformación digital y consumo sostenible. Ofrecer asesoramiento experto estructurado antes de la transacción comercial no solo genera una ventaja competitiva frente a minoristas genéricos, sino que posiciona a la marca como referente de honestidad y eficiencia, maximizando la retención de clientes y asegurando el cumplimiento de los estándares de seguridad y transparencia que exige el mercado digital contemporáneo.

La Tabla 4 resume los aportes o impactos que la solución genera sobre los distintos actores identificados, en cumplimiento del criterio de justificación exigido por el curso.

Tabla 4. Aporte e impacto del proyecto por actor — T03 (5 filas × 3 columnas)

| Actor | Aporte del proyecto | Impacto esperado |
|---|---|---|
| Clientes finales | Información técnica confiable y agendamiento en línea | Decisiones de compra más eficientes y menor tiempo de espera |
| Servitec (organización) | Centralización de citas, catálogo e inventario | Reducción de errores operativos y mejor trazabilidad |
| Asesores técnicos | Agenda ordenada y datos del cliente disponibles | Mejor organización de la atención y del tiempo de trabajo |
| Entorno local / PYMES | Acceso a orientación tecnológica especializada | Extensión de la vida útil de los equipos y menor gasto |

La última celda de esta tabla cierra con un salto de página del original (sin texto adicional); no se transcribe porque no es contenido (nota de D-12).

## (3) Bloque B — §4.7 (literal, vía D-30 §B.2)

**[P230]** 4.7. Consideraciones financieras y ambientales

**[P231]** La viabilidad futura requiere presupuestar desarrollo, infraestructura, hosting, dominio, bases de datos, soporte, respaldo, seguridad, mantenimiento y eventuales integraciones con pagos y reparto. Como no se aportaron cotizaciones ni ventas históricas, no se presentan VPN, TIR o rentabilidad como cifras reales. Se recomienda considerar consumo energético, obsolescencia de equipos, embalajes, desplazamientos y gestión de residuos electrónicos; ignorar estos costos compromete la evaluación de sostenibilidad.

Cautelas de Cap. 4 citadas en el informe (vía D-30 §B.2):

- **[P217]** …La autorización utiliza una estructura preparada para JWT y roles; el funcionamiento efectivo de seguridad y conectividad debe corroborarse con pruebas.
- **[P227]** …sin reportes de ejecución no debe afirmarse que todos los escenarios aprobaron.
- **[P229]** …No se adjuntaron comprobantes de despliegue a producción ni de procesamiento real de pagos.

## (4) Barrido B — términos y resultado

Términos buscados: presupuesto, costo, contingencia, retorno, VPN, TIR, S/, soles.

- En D-30 §B.2 (Cap. 4 literal): única aparición de «presupuestar»/«VPN»/«TIR» es P[231], que prohíbe presentarlos como cifras reales por falta de cotizaciones y ventas históricas. Sin «S/», «soles» ni contingencia.
- En D-12 Bloque B (§1.4 completo): ninguna aparición de los términos monetarios buscados; la Tabla 4 es cualitativa.
- No se encontró en las piezas transcritas ninguna tabla de presupuesto ni importe monetario — resultado coherente con §3 de la spec. Barrido directo sobre las 23 tablas del DOCX: **pendiente de re-ejecución con shell** (ver desviación en (1) y DEC-006); no se maquilla como ejecutado en esta pasada.

## (5) Conteo de cierre

- §1.4: 1 epígrafe (P[080]), 3 párrafos, Tabla 4 = T03 (5×3).
- §4.7: epígrafe P[230] + párrafo P[231].
- Ausencias declaradas: tabla de presupuesto, precios/cotizaciones, VPN/TIR calculados y registro de horas — «No consta en la fuente» (salvo la cautela de P[231], que consta expresamente).
