# D-13 — Conclusiones y aparato crítico

> **Método de lectura.** Fuente única de los textos transcritos: `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` (informe del Grupo 10), reencuadrada al curso 02423; este entregable depende de D-40 (hecho). Todo texto entre comillas o en bloque bajo el rótulo «Texto de la fuente» es transcripción literal del informe auditado, con su ubicación exacta `P[]`/`T[]`. Las «Notas de estado actual» y la §6 son redacción nueva del curso y no modifican la fuente. El formato de citas y referencias sigue la 7.ª edición del Publication Manual de la American Psychological Association (American Psychological Association, 2020).

## §1. Alcance y método

Este documento debería transcribir las conclusiones, las recomendaciones, el glosario y la bibliografía actuales del informe Grupo 10, y añadir notas de estado actual, ampliaciones de glosario del curso y una bibliografía rehecha en APA 7. La extracción literal ejecutada (volcado completo en `_fuentes/D-13-extraccion-conclusiones-glosario-bibliografia.md`, §§A–G) demuestra, sin embargo, que **el cuerpo del DOCX no contiene ninguna de las cuatro piezas finales**: solo constan como entradas del índice de contenido —«CONCLUSIONES» (P[35]), «RECOMENDACIONES» (P[36]), «GLOSARIO» (P[37]), «BIBLIOGRAFÍA» (P[38])— y como promesa de la introducción («Finalmente, se incluyen conclusiones, recomendaciones, glosario, bibliografía y anexos de soporte.», P[45]). Tras el capítulo 3 (§3.2.8, P[208]–P[209]) el documento pasa al capítulo 4 (P[211]) y después al anexo de evidencias visuales (P[238]–P[275]), sin intercalar sección final alguna; las 23 tablas y las notas al pie/endnotes vacías fueron revisadas igual (§G del volcado).

**Resultado del conteo-compuerta (real): 0 conclusiones finales, 0 recomendaciones finales, 0 términos de glosario de la fuente, 0 entradas en la bibliografía actual de la fuente.** El único conjunto de recomendaciones redactado está en el capítulo 4 (§4.8, P[232]–P[237], cinco viñetas): se transcribe en la §3 rotulado como conjunto distinto del capítulo 4, sin presentarlo como las recomendaciones finales. Como el conteo real no es 3+3, este documento se deposita **en variante B** (ver §6.5 y DEC-090): no se inventa ninguna conclusión ni recomendación para cuadrar el contenido del JSON, y el entregable permanece parcial a la espera de una decisión sobre el desvío.

## §2. Conclusiones de la fuente

> **Sin secciones de conclusiones en la fuente:** la extracción halló 0 conclusiones finales (solo la entrada de índice P[35] y la mención de P[45]; ver §1 y `_fuentes` §B). En consecuencia no hay bloques «Texto de la fuente» que cotejar en esta sección y no se redacta ninguna conclusión nueva en su nombre: hacerlo sustituiría la autoría auditada por redacción del curso sin marcar el cambio. Las afirmaciones de resultado de la fuente que sí constan en el cuerpo (metas SMART de §2.1, P[94]–P[119]; estado de validación de P[198]) se tratan en las notas de estado de la §3 y en la §6.3, sin convertirlas en conclusiones.

## §3. Recomendaciones de la fuente

> **Sin sección final de recomendaciones en la fuente:** 0 recomendaciones finales (solo la entrada de índice P[36] y la mención de P[45]; ver `_fuentes` §C.1). El único conjunto redactado es §4.8 del capítulo 4; se transcribe a continuación con su epígrafe y ubicación exactos, precedido en cada caso del rótulo de fuente y seguido de su nota de estado cuando el tipo de afirmación lo exige.

### SR-1. Matriz de trazabilidad (P[233])

> **Texto de la fuente** (P[233], bajo el epígrafe «4.8. Recomendaciones para el cierre del proyecto», P[232]):
>
> • Agregar una matriz de trazabilidad entre cada objetivo SMART, requisito, prueba y evidencia.

> **Nota de estado actual (curso 02423):** recomendación vigente y no ejecutada en los términos pedidos. La trazabilidad SMART→prueba→evidencia sigue abierta porque las metas de los objetivos son metas con plazo en la semana 7 (D-12) y no resultados medidos en esta corrida, y porque la Definition of Done exige resultados de verificación por historia precisamente ausentes (D-26, HD2), con Done estricto en 0 (D-27). El Incremento solo existe si cumple la Definition of Done, y la Sprint Review lo inspecciona (Schwaber & Sutherland, 2020); en el curso, D-27 mantiene 0 pts entregados y D-28 registra la inspección solo documentalmente, sin Review celebrada afirmada.

### SR-2. Adjuntar resultados de pruebas (P[234])

> **Texto de la fuente** (P[234]):
>
> • Adjuntar capturas de ejecución y resultados de las pruebas automáticas, API y persistencia PostgreSQL.

> **Nota de estado actual (curso 02423):** no se adjunta resultado alguno porque la batería P01–P07 está bloqueada con 0/7 casos ejecutados con evidencia: el smoke de contexto falla por «Schema validation: missing table [chat_messages]» (Flyway v4; S1/S2/S4 «No cumple», S3 «No constatado») y no hay veredictos aprobados afirmables (D-40). Esta viñeta conserva su texto íntegro: la nota la rotula, no la reescribe. Como criterio de diseño de la batería pendiente, sus casos deberían distribuirse por niveles —unidad, integración y sistema— en la pirámide de pruebas atribuida a Cohn (Vocke, 2018; Cohn, 2010).

### SR-3. Pagos, reparto y facturación como fases posteriores (P[235])

> **Texto de la fuente** (P[235]):
>
> • Mantener pagos, reparto y facturación electrónica como fases posteriores hasta contar con integraciones verificables.

> **Nota de estado actual (curso 02423):** coherente con la propia fuente: P[229] declara «No se adjuntaron comprobantes de despliegue a producción ni de procesamiento real de pagos» y el alcance excluye pasarelas de pago, logística con GPS, facturación electrónica y despliegue en producción en esta fase (P[128]–P[131]). No consta despliegue a producción ni procesamiento real de pagos que afirmar; las secciones públicas de delivery y pago son vistas informativas (T[21]).

### SR-4. Instalación reproducible y control de accesos (P[236])

> **Texto de la fuente** (P[236]):
>
> • Documentar instalación reproducible, versiones del stack, estructura SQL, endpoints y control de accesos.

> **Nota de estado actual (curso 02423):** la parte de instalación reproducible se remite a D-38 y no la contradice evidencia citada aquí. La parte de control de accesos se lee con la cautela de la seguridad: la fuente misma advierte que «el funcionamiento efectivo de seguridad y conectividad debe corroborarse con pruebas» (P[217]), D-42 constata controles solo por lectura de código, con brechas y sin corroboración por ejecución al estar bloqueada la batería de D-40, y este documento no afirma conformidad con ISO/IEC 27001 ni seguridad general (International Organization for Standardization, 2022).

### SR-5. Mediciones antes de declarar metas SMART (P[237])

> **Texto de la fuente** (P[237]):
>
> • Completar mediciones de eficiencia, usabilidad y rendimiento antes de declarar el cumplimiento de metas SMART.

> **Nota de estado actual (curso 02423):** ninguna meta SMART consta medida en esta corrida. En D-12, los objetivos son metas temporales a la semana 7 —reducción ≥30 % con 10 solicitudes cronometradas (OBJ 1), ≥6 casos con 100 % de críticos aprobados (OBJ 2), ≤3 s y usabilidad ≥4/5 con mínimo 5 usuarios (OBJ 3)— y no resultados ejecutados: no consta la medición de OBJ 1 ni la de OBJ 3 como corrida realizada. Además, las heurísticas de usabilidad describen principios de interfaz y no equivalen a la medición ≥4/5 de OBJ 3 (Nielsen, 1994).

**Párrafo de distinción obligatorio.** El conjunto de cinco viñetas de §4.8 (P[233]–P[237]) es un conjunto **distinto** del capítulo 4 y no son las tres recomendaciones finales que el índice anuncia en P[36]: no se mezclan con unas finales inexistentes salvo que una extracción posterior demuestre que son las mismas, cosa que el volcado de `_fuentes` §C descarta para esta versión del DOCX. Tratarlas como «las recomendaciones» del informe sin esta salvedad afirmaría una estructura que la fuente no contiene.

## §4. Glosario

### 4.1. Términos de la fuente

> **Sin glosario en la fuente:** 0 términos definidos (solo la entrada de índice P[37]; ver `_fuentes` §D). No hay tabla Término|Definición que transcribir ni definición literal que conservar o corregir: los términos que el cuerpo usa sin definir —en particular «Done» e «Incremento», cuyo sentido cambió frente al uso corriente al exigir resultados por historia en D-26/D-27— se tratan en las ampliaciones del curso de §4.2, rotuladas como tales.

### 4.2. Ampliaciones del curso (no constan en el glosario de la fuente)

Solo se incluyen los términos que las notas de estado y la trazabilidad necesitan; cada definición lleva su cita APA:

- **Definición de Done (DoD).** Conjunto de criterios de calidad que un Incremento debe cumplir para considerarse terminado; sin su cumplimiento, el incremento no está Done (Schwaber & Sutherland, 2020).
- **Scrum / Sprint Review.** Marco de trabajo en el que la Sprint Review inspecciona el resultado del sprint y adapta el Product Backlog (Schwaber & Sutherland, 2020).
- **JSON Web Token (JWT).** Formato de token firmado, compacto y autocontenido, para transmitir afirmaciones entre partes como método de autenticación (Jones, Bradley & Sakimura, 2015).
- **BCrypt.** Esquema de contraseñas con coste adaptable, diseñado para seguir siendo seguro a medida que crece la capacidad de cálculo (Provos & Mazières, 1999).
- **REST.** Estilo arquitectónico de sistemas hipermedia en red, fundado en restricciones como cliente–servidor, sin estado y recursos identificados (Fielding & Taylor, 2002).
- **Usabilidad (heurísticas).** Calidad de uso evaluable frente a principios generales de interfaz —las diez heurísticas de Nielsen—, distinta de una medición empírica con usuarios (Nielsen, 1994).
- **Pirámide de pruebas.** Distribución de la batería en muchos casos unitarios rápidos en la base y pocos de extremo a extremo en la cima; propuesta atribuida a Cohn (Vocke, 2018; Cohn, 2010).
- **Sistema de gestión de seguridad de la información.** Sistema de gestión que establece, implementa, mantiene y mejora continuamente la seguridad de la información en una organización; definirlo no afirma la conformidad de ningún prototipo (International Organization for Standardization, 2022).

## §5. Referencias

En Markdown no se representa la sangría colgante de 0,5″ ni la página propia de la lista; se conservan orden alfabético, autor–año–título–fuente y cursivas, y la paginación/sangría se aplican al consolidar en D-70. La lista es única y alfabética (las nueve entradas son académicas o de estándar; los documentos técnicos rotulados, si los hubiera, irían en la misma lista ordenada y se identificarían en la §6.2, sin sublistas): como la bibliografía actual de la fuente está vacía (`_fuentes` §E), ninguna entrada de documentación de librería se conserva, y la lista completa es la cerrada siguiente, rehecha por el curso.

American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.)

Cohn, M. (2010). *Succeeding with agile: Software development using Scrum*. Addison-Wesley.

Fielding, R. T., & Taylor, R. N. (2002). Principled design of the modern Web architecture. *ACM Transactions on Internet Technology*, *2*(2), 115–150.

International Organization for Standardization. (2022). *ISO/IEC 27001:2022: Information security, cybersecurity and privacy protection — Information security management systems — Requirements* (Edition 3). https://www.iso.org/standard/27001

Jones, M., Bradley, J., & Sakimura, N. (2015). *JSON Web Token (JWT)* (RFC 7519). https://doi.org/10.17487/RFC7519

Nielsen, J. (1994). *10 usability heuristics for user interface design*. Nielsen Norman Group. https://www.nngroup.com/articles/ten-usability-heuristics/

Provos, N., & Mazières, D. (1999). A future-adaptable password scheme. In *Proceedings of the 1999 USENIX Annual Technical Conference* (pp. 81–92). USENIX Association. https://www.usenix.org/legacy/event/usenix99/provos/provos_html

Schwaber, K., & Sutherland, J. (2020). *The Scrum Guide*. https://scrumguides.org/scrum-guide.html

Vocke, H. (2018). The practical test pyramid. https://martinfowler.com/articles/practical-test-pyramid.html

## §6. Trazabilidad y verificación

### 6.1. Mapa fuente → documento

| Pieza | Ubicación exacta en el DOCX | Sección de este documento |
| --- | --- | --- |
| Conclusiones finales (0 en la fuente) | Solo índice P[35] y mención P[45]; sin sección en el cuerpo | §2 (declaración de ausencia) |
| Recomendaciones finales (0 en la fuente) | Solo índice P[36] y mención P[45] | §3 (encabezado y párrafo final de distinción) |
| SR-1…SR-5 (§4.8, conjunto distinto) | Epígrafe P[232]; viñetas P[233]–P[237] | §3, subsecciones SR-1 a SR-5 |
| Términos de glosario de la fuente (0) | Solo índice P[37] | §4.1 (declaración de ausencia) |
| Ampliaciones de glosario del curso (8 términos) | No constan en la fuente (redacción del curso) | §4.2 |
| Bibliografía actual de la fuente (0 entradas) | Solo índice P[38]; lista completa relevada en `_fuentes` §E | §5 (lista rehecha) y §6.4 |
| Cautelas de la propia fuente citadas en notas | P[198], P[217], P[229] | §3 (notas SR-2, SR-3, SR-4) y §6.3 |
| Alcance que excluye pagos/producción | P[128]–P[131] | §3 (nota SR-3) |
| Metas SMART (no resultados) | §2.1, P[94]–P[119]; verificación T[5] | §3 (notas SR-1, SR-5) y §6.3 |

Toda afirmación atribuida a la fuente tiene fila en esta tabla; lo que no tiene fila es redacción del curso y se presenta rotulado como nota de estado, ampliación o referencia rehecha.

### 6.2. Correspondencia cita ↔ referencia

| Referencia (autor, año) | Citada en (prosa de esta sección exacta) |
| --- | --- |
| American Psychological Association (2020) | Encabezado «Método de lectura» y §6.5 |
| Cohn, M. (2010) | §3, nota de estado de SR-2; §4.2 «Pirámide de pruebas» |
| Fielding, R. T., & Taylor, R. N. (2002) | §4.2 «REST» |
| International Organization for Standardization (2022) | §4.2 «Sistema de gestión de seguridad de la información»; §3, nota de SR-4 |
| Jones, M., Bradley, J., & Sakimura, N. (2015) | §4.2 «JSON Web Token (JWT)» |
| Nielsen, J. (1994) | §4.2 «Usabilidad (heurísticas)»; §3, nota de SR-5 |
| Provos, N., & Mazières, D. (1999) | §4.2 «BCrypt» |
| Schwaber, K., & Sutherland, J. (2020) | §4.2 «Definición de Done (DoD)» y «Scrum / Sprint Review»; §3, nota de SR-1 |
| Vocke, H. (2018) | §4.2 «Pirámide de pruebas»; §3, nota de SR-2 |

Cada referencia de la §5 tiene fila y cada cita académica del documento aparece en la prosa de la sección indicada (esta tabla es el índice, no la única aparición). Ninguna referencia técnica de librería entra en la lista: no se conservó ninguna (§6.4).

### 6.3. Notas de estado y discrepancias (resumen)

| Pieza | Tipo de afirmación | Evidencia que la contrasta | Tratamiento aplicado |
| --- | --- | --- | --- |
| SR-1 (P[233]) | T2 Metas / T3 Done | D-12 (metas semana 7, no medidas); D-26 HD2/HD6; D-27 Done estricto 0, código sin excepción 106/111, HU-44 No Done, HU-45 Parcial, ritmo 26,50 vs. 27,75 supuesta; D-28 inspección documental sin Review afirmada; Scrum Guide (Schwaber & Sutherland, 2020) | Nota de estado en SR-1; texto fuente intacto |
| SR-2 (P[234]) | T1 Pruebas | D-40 batería bloqueada 0/7 (smoke E2/E6, `chat_messages`, Flyway v4; S1/S2/S4 No cumple, S3 No constatado); pirámide de Cohn vía Vocke (2018) y Cohn (2010) como criterio de diseño | Nota obligatoria en SR-2; ningún aprobado afirmado |
| SR-3 (P[235]) | T6 Pagos/producción | P[229] y P[235] de la propia fuente; alcance P[128]–P[131]; T[21] | Nota en SR-3; sin despliegue ni pago real afirmados |
| SR-4 (P[236]) | T5 Seguridad / control de accesos | P[217] de la propia fuente; D-42 controles constatados por lectura, con brechas y sin corroboración; batería D-40 bloqueada; ISO/IEC 27001:2022 (International Organization for Standardization, 2022) citado sin afirmar conformidad | Nota acotada en SR-4; prohibidas «cumple ISO/IEC 27001» y «es seguro» |
| SR-5 (P[237]) | T2 Metas medidas | D-12 OBJ 1/2/3 como metas (≥30 %/10 solicitudes; ≥6 casos 100 % críticos; ≤3 s y ≥4/5, mín. 5 usuarios): ninguna con medición ejecutada en la corrida; heurísticas de Nielsen (1994) no equivalen a la medición ≥4/5 | Nota en SR-5 rotulada «meta/afirmación de la fuente, no resultado evidenciado por el curso» |
| (sin piezas) | T4 Ceremonias / T7 Asistente | D-28 actas como registro documental condensado 2026-12-10, sin sesiones afirmadas ni tarjetas Terminado; D-20/D-37 HU-44/HU-45 | Sin nota específica: ninguna pieza de la fuente celebra ceremonias ni garantiza el asistente; el resumen de estado de D-26/D-27/D-28 se aplica en SR-1 |

Las conclusiones y recomendaciones finales no existen en la fuente (§§2–3), luego no llevan nota: la tabla clasifica las cinco piezas reales de §4.8. Regla de oro aplicada: el texto de la fuente nunca se reescribe en silencio; toda corrección de estado vive en las notas rotuladas.

### 6.4. Bibliografía actual de la fuente: qué se conservó y qué se retiró

La lista actual relevada y clasificada vive en `_fuentes` §E: **0 entradas** (sin epígrafe, sin tabla de referencias y con `referencias` sin una sola coincidencia en el cuerpo). Por tanto se conservó **0** y se retiró **0** (no había referencias de librerías que retirar; la falta «no solo documentación de librerías» se satisface construyendo la lista de la §5 desde cero con fuentes académicas/de estándar verificadas). Los dos documentos técnicos condicionales de la spec (PostgreSQL Documentation y Spring Security Reference) **no se conservan** porque falla la primera condición de su triple requisito —no aparecen en la bibliografía actual de la fuente— y así se declara en `_fuentes` §F; añadirlos habría introducido entradas sin cita en la fuente ni necesidad de glosario que los cubra mejor que la lista cerrada.

### 6.5. Método real y contingencias

Extracción efectivamente ejecutada en esta corrida: `python -c` con script temporal en la carpeta del entregable usando `zipfile` + `xml.etree.ElementTree` sobre `word/document.xml` (patrón D-30; normalización solo de espacios, patrón D-12), con respaldo de barrido de todas las partes XML del DOCX; los temporales se eliminaron antes del commit y el volcado completo quedó en `_fuentes`. Control: SHA-256 `22d9a31f…a68` y 6.382.814 bytes, coincidentes con D-30 §A; 276 párrafos de cuerpo y 23 tablas. Sin denegación de shell en esta corrida. **Conteo real hallado: 0 conclusiones finales y 0 recomendaciones finales (no 3+3), 0 términos de glosario y 0 entradas bibliográficas**, frente al contenido del JSON («Tres conclusiones, tres recomendaciones, glosario y bibliografía APA 7»): por ello se aplica la contingencia de conteo (DEC-090) y el JSON queda parcial con el desvío declarado como falta, en lugar de cuadrar el 3+3 con textos inventados. La lista de la §5 sigue el formato de la 7.ª edición del Publication Manual citado en el encabezado (American Psychological Association, 2020), con correspondencia cita↔referencia verificada en la §6.2 y sin DOI añadido a Fielding y Taylor (2002), cuyo DOI no pudo consignarse a partir de las páginas verificadas. Pendiente para el orquestador: decidir si el equipo completa en el informe las secciones finales anunciadas en el índice (P[35]–P[38]) o si la rúbrica acepta §4.8 como cierre; con esa decisión y, en su caso, la nueva extracción, este documento se completaría sin tocar los bloques aquí transcritos.
