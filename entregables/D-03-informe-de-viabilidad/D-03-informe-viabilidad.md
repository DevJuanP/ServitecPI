# D-03 — Informe de viabilidad

> Fuente: servitec - docs/SERVITEC_Informe_Final_Grupo10.docx, §1.4 y §4.7.
> Transcripción literal en _fuentes/D-03-extraccion-capitulo-1-4-y-4-7.md.
> Presupuesto y retorno: supuestos declarados del caso, sin cotizaciones en la fuente.

| Campo | Valor |
|---|---|
| Entregable | D-03 — Informe de viabilidad |
| Curso | Proyecto Integrador 02423 |
| Proyecto | SERVITEC — prototipo web de citas, catálogo y asesorías técnicas |
| Horizonte | Prototipo hasta la semana 7; coste recurrente post-proyecto como escenario separado |
| Fecha | 2026-12-10 |

## Resumen ejecutivo y veredicto

| Dimensión | Veredicto | Condición |
|---|---|---|
| Técnica | Viable como prototipo | Corroborar seguridad (P[217]) y ejecutar pruebas (P[227]); sin despliegue a producción evidenciado (P[229]) |
| Operativa | Viable | Adopción/capacitación presupuestada (§4.1 partida 3); beneficios cualitativos de Tabla 4 sin medición |
| Económica | Condicionada | Presupuesto es supuesto sin cotizaciones (P[231]); el retorno monetario no está probado (§4.3) |

Veredicto conjunto: **viable condicionado como prototipo académico**; no procede afirmar rentabilidad comercial ni paso a producción con la evidencia actual.

## 1. Alcance, base documental y supuestos declarados

- **Incluye:** el prototipo hasta la semana 7 (objetivo general, §2.1.1 vía D-12): registro de usuarios, catálogo por categorías y administración de citas, verificado con escenarios documentados.
- **Excluye:** despliegue definitivo en producción con dominio/certificados definitivos, pasarelas de pago, logística/reparto y facturación electrónica (alcance D-01 y P[229]/P[235]).

| Supuesto declarado | Detalle |
|---|---|
| Moneda | Soles (S/) |
| Cotizaciones / ventas históricas | No constan en la fuente (P[231]); ningún importe es precio de mercado verificado |
| Horas de personal | Valorización imputada académica, no sueldos pagados ni tarifas verificadas |
| Infraestructura, hosting, dominio, BD | Importes globales supuestos del caso |
| Contingencia 10% | Exigida por el `contenido` del JSON; no es un cálculo de riesgos |
| Coste recurrente (§4.2) | Escenario separado; no se suma al total del proyecto |
| Beneficios monetizados (§4.3) | Escenarios declarados, no observaciones |

## 2. Viabilidad técnica

### 2.1 Texto literal de la fuente (§1.4)

De acuerdo al diagnóstico situacional y al análisis SEPTE realizados, la necesidad de ejecutar el presente proyecto se justifica en los siguientes términos:

- Justificación técnica y operativa: el proyecto se justifica por la necesidad de migrar de un esquema de atención manual y propenso a errores hacia una arquitectura moderna basada en el patrón Modelo–Vista–Controlador y una base de datos relacional. La implementación del stack conformado por React con Vite en el frontend, Spring Boot (Java, MVC) en el backend y PostgreSQL como motor de datos erradicará los retrasos de registro en las citas y unificará la disponibilidad del catálogo, garantizando la integridad referencial mediante un esquema normalizado y automatizando los flujos internos, de modo que el personal técnico dedique su tiempo a la resolución de problemas complejos.
- Justificación estratégica y de entorno: desde la perspectiva de negocio, Servitec responde a las tendencias de transformación digital y consumo sostenible. Ofrecer asesoramiento experto estructurado antes de la transacción comercial no solo genera una ventaja competitiva frente a minoristas genéricos, sino que posiciona a la marca como referente de honestidad y eficiencia, maximizando la retención de clientes y asegurando el cumplimiento de los estándares de seguridad y transparencia que exige el mercado digital contemporáneo.

La Tabla 4 resume los aportes o impactos que la solución genera sobre los distintos actores identificados, en cumplimiento del criterio de justificación exigido por el curso.

| Actor | Aporte del proyecto | Impacto esperado |
|---|---|---|
| Clientes finales | Información técnica confiable y agendamiento en línea | Decisiones de compra más eficientes y menor tiempo de espera |
| Servitec (organización) | Centralización de citas, catálogo e inventario | Reducción de errores operativos y mejor trazabilidad |
| Asesores técnicos | Agenda ordenada y datos del cliente disponibles | Mejor organización de la atención y del tiempo de trabajo |
| Entorno local / PYMES | Acceso a orientación tecnológica especializada | Extensión de la vida útil de los equipos y menor gasto |

### 2.2 Análisis técnico mínimo

| Criterio | Evidencia en la fuente | Limitación / verificación |
|---|---|---|
| Stack MVC React+Vite / Spring Boot / PostgreSQL e integridad referencial | Viñeta técnica de §1.4; P[214] (tres aplicaciones) | Arquitectura descrita; no auditada en esta pasada |
| Entorno de pruebas y trabajo paralelo por capas | D-11 §1.3.4 | Ensayo individual de componentes, no prueba integral ejecutada |
| Seguridad JWT | P[217]: «estructura preparada para JWT y roles» | El funcionamiento efectivo «debe corroborarse con pruebas» |
| Pruebas | P[227]: archivos de prueba identificados | Sin reportes de ejecución no se afirma aprobación; OBJ2/OBJ3 son criterios, no resultados |
| Producción / pagos | P[229] | Sin comprobantes de despliegue a producción ni de pagos reales |

## 3. Viabilidad operativa y estratégica

El proceso actual (mensajería y hojas de cálculo dispersas, catálogo manual, sin trazabilidad) pasa a un módulo centralizado con catálogo estructurado e historial, según la Tabla 1 de D-11 (§§1.1–1.2), citada sin re-inventarla. Los impactos por actor son los cualitativos de la Tabla 4 (§2.1): menor tiempo de espera, reducción de errores y mejor trazabilidad. La viñeta estratégica afirma ventaja competitiva y retención de clientes: se etiqueta como **afirmación de la fuente**, no como resultado medido. Beneficiarios directos e indirectos: ver §2.6 del informe vía D-12 (remisión, sin re-transcripción). La adopción se apoya en la partida 3 de capacitación (§4.1). La protección de datos personales (Ley N.° 29733, D-11 §1.3.3) se remite en una línea; sin veredicto legal, porque el `contenido` solo pide viabilidad técnica, económica y operativa.

## 4. Viabilidad económica

### 4.1 Presupuesto desglosado del prototipo (supuesto declarado)

| # | Partida | Categoría | Unidad / supuesto | Cant. | Unit. S/ | Subtotal S/ |
|---|---|---|---|---|---|---|
| 1 | Desarrollo front/admin, API, BD e IA | Desarrollo | Hora imputada | 240 | 25 | 6 000 |
| 2 | Gestión, QA y documentación | Desarrollo | Hora imputada | 80 | 20 | 1 600 |
| 3 | Capacitación y adopción (asesores/admin) | Desarrollo/soporte | Hora imputada | 20 | 20 | 400 |
| 4 | Soporte y mantenimiento durante el ciclo | Soporte/mantenimiento | Hora imputada | 40 | 20 | 800 |
| 5 | Infraestructura nube, entorno de pruebas | Infraestructura | Mes | 2 | 150 | 300 |
| 6 | Hosting del entorno de pruebas | Hosting | Mes | 2 | 100 | 200 |
| 7 | Dominio para pruebas | Dominio | Global | 1 | 150 | 150 |
| 8 | Base de datos, respaldo y herramientas | Bases de datos/respaldo | Global | 1 | 300 | 300 |
| 9 | Seguridad: revisión de configuración y pruebas | Seguridad | Global | 1 | 400 | 400 |
| 10 | Consumo energético, desplazamientos y residuos electrónicos | Costes ambientales (P[231]) | Global | 1 | 300 | 300 |

- A. Capital humano imputado (partidas 1–4): S/ 8 800 — no es desembolso de caja.
- B. Desembolsos directos supuestos (partidas 5–10): S/ 1 650.
- Subtotal base (A+B): S/ 10 450.
- Contingencia 10%: S/ 1 045.
- **TOTAL COSTO ECONÓMICO ESTIMADO DEL PROTOTIPO: S/ 11 495.**

Ningún importe de esta tabla procede de una cotización: la fuente no aporta cotizaciones ni ventas históricas (P[231]). El total es un costo económico estimado del caso académico (horas imputadas + desembolsos supuestos), no un presupuesto de caja ni una oferta de proveedor.

### 4.2 Coste recurrente estimado post-proyecto (escenario separado, no incluido)

Encabezado: **No incluido en el total de §4.1.**

| Partida | Categoría | Unidad / supuesto | Cant. | Unit. S/ | Subtotal S/ |
|---|---|---|---|---|---|
| Hosting producción | Hosting | Mes | 12 | 180 | 2 160 |
| Dominio anual | Dominio | Global | 1 | 150 | 150 |
| BD gestionada y respaldo | Bases de datos/respaldo | Mes | 12 | 120 | 1 440 |
| Soporte/mantenimiento | Soporte/mantenimiento | Hora imputada | 120 | 25 | 3 000 |
| Seguridad/monitoreo | Seguridad | Mes | 12 | 100 | 1 200 |

Total anual supuesto: **S/ 7 950.**

No costeado: integraciones con pagos y reparto (P[231] las prevé como eventuales; sin cotización no se inventa importe).

### 4.3 Análisis de retorno

Fórmulas (supuestos declarados):

- Beneficio anual monetizado B = horas administrativas evitadas × S/ 15/h (supuesto)
- ROI escenario (1 año, bruto) = (B − 11 495) / 11 495 × 100
- Punto de equilibrio = 11 495 / 15 = 766,3 horas/año

B es **bruto**: no descuenta el coste recurrente de §4.2, luego el escenario es optimista respecto a la operación.

| Escenario | Horas/año | B (S/) | ROI 1 año | Recuperación bruta |
|---|---|---|---|---|
| Bajo | 200 | 3 000 | −73,9 % | 3,8 años |
| Central | 500 | 7 500 | −34,8 % | 1,5 años |
| Alto | 800 | 12 000 | +4,4 % | 1,0 años |

Retorno no monetario (metas SMART de la fuente, **no** resultados obtenidos):

| Meta | Enunciado | Estado |
|---|---|---|
| OBJ1 | Reducción ≥30 % del tiempo de registro (ensayo de 10 solicitudes, sem. 5–7) | Meta por medir |
| OBJ2 | ≥6 pruebas ejecutadas, 100 % de casos críticos aprobados | Meta por ejecutar/reportar |
| OBJ3 | ≤3 s promedio y usabilidad ≥4/5 | Meta por medir |

Más los impactos cualitativos de la Tabla 4. Prohibido: cualquier VPN, TIR o «rentabilidad real», y cualquier afirmación de ahorro o ingreso observado. Cautelas: D-11 §1.3.2 («sin registro operativo, no corresponde afirmar ahorros monetarios ni incrementos de ingresos») y P[231] («no se presentan VPN, TIR o rentabilidad como cifras reales»).

## 5. Riesgos, limitaciones y condiciones

- Sin cotizaciones ni registro operativo (P[231], D-11 §1.3.2): el presupuesto y el retorno son supuestos.
- Seguridad y pruebas por corroborar (P[217]/P[227]).
- Sin producción ni pagos evidenciados (P[229]).
- Adopción no medida: la capacitación está presupuestada (§4.1, partida 3), su efecto no.
- La matriz de riesgos completa vive en D-05; aquí solo se remite, sin duplicar su matriz.

## 6. Conclusión y decisión

**Decisión: viable condicionado como prototipo académico; no viable afirmar rentabilidad comercial ni paso a producción.**

Condiciones para revisar la decisión:

1. Obtener cotizaciones reales de hosting, dominio y base de datos.
2. Cronometrar el ensayo OBJ1 (10 solicitudes) y registrar errores/duplicados.
3. Ejecutar y reportar ≥6 casos de prueba (OBJ2).
4. Medir ≤3 s de respuesta promedio (OBJ3).

## 7. Notas de trazabilidad

| Pieza | Origen |
|---|---|
| §2.1 (texto §1.4 + Tabla 4) | Literal del DOCX §1.4 P[080] y T03, vía D-12 Bloque B |
| Categorías de coste | P[231] §4.7, vía D-30 §B.2 |
| Importes, tarifas y totales (§§4.1–4.2) | Supuestos declarados de la spec de D-03 (§§6.4–6.5); rotulados en cada tabla |
| Contingencia 10% | Regla del `contenido` del JSON (S/ 1 045 sobre S/ 10 450) |
| Retorno por escenarios (§4.3) | Construcción nueva: única variable horas × S/ 15/h; sin VPN/TIR |
| Metas OBJ1–OBJ3 | Tabla 6 / §2.1 vía D-12, presentadas como metas, no resultados |

Ausencias declaradas — «No consta en la fuente»: tabla de presupuesto, precios/cotizaciones, VPN/TIR calculados, registro operativo de horas. Conteo de §1.4: 1 epígrafe, 3 párrafos, Tabla 4 (5×3). Método: A por epígraves + B barrido de tablas/palabras clave sin resultado monetario (ver resultado y desviación de ejecución en `_fuentes/D-03-extraccion-capitulo-1-4-y-4-7.md`).
