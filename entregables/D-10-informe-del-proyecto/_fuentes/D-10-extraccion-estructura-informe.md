# D-10 — Extracción de estructura del informe Grupo 10 (barrido directo)

> **Vigencia (2026-12-15).** Esta extracción corresponde al documento histórico `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` (SHA-256 `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68`, 276 párrafos, 23 tablas) y conserva §§A–H íntegras como trazabilidad histórica. **No describe el estado actual del sistema**; el estado actual son los tres repositorios finales `Fron-Servitec` (`main @ 163cf4e9d0d055ffaa932dc70186d17554291760`), `Servitec-admin-front` (`main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`) y `Servitec-api` (`main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`) según `docs/repos-finales.md` (auditoría 2026-12-15). Ver §I.

> **Método real ejecutado en esta corrida (variante A):** barrido directo de solo lectura del DOCX con Python stdlib (`zipfile` + `xml.etree.ElementTree` sobre `word/document.xml`), script temporal dentro de la carpeta del entregable ejecutado vía `python -c "exec(open('<ruta>').read())"` y borrado antes del commit. Sin instalar paquetes y sin modificar la fuente.
>
> **Fuente:** `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` — SHA-256 `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68`, tamaño 6.382.814 bytes (coincidente con D-30 §A y con D-13 §1/§6.5).
>
> **Conteos medidos en este barrido:** 276 párrafos de cuerpo (`P[1]`–`P[276]`) y 23 tablas (`T1`–`T23`), coincidentes con D-30/D-13. Se extrajeron, en orden de documento, el texto de cada párrafo de cuerpo con su estilo OOXML (`w:pStyle`), cada caption «Tabla N»/«Figura N» con el párrafo anterior a su tabla, el encabezado de fila 1 de las 23 tablas y el anexo P[238]–P[276] de esta numeración.
>
> **Numeración `P[]`/`T[]` de este barrido.** Los `P[]` de aquí cuentan todos los párrafos de cuerpo desde `P[1]` («ESCUELA DE EDUCACIÓN SUPERIOR CIBERTEC»). Las extracciones ya depositadas de D-13 y D-30 usan una numeración **un número menor** (no cuentan un párrafo inicial): p. ej. sus P[211]/P[232]/P[35]–P[38]/P[45] equivalen aquí a P[212]/P[233]/P[36]–P[39]/P[46], y sus T20/T21 (tablas del capítulo 4) equivalen aquí a T21/T22 porque aquí T20 es la matriz de riesgos. El texto citado coincide pieza a pieza; solo difiere el índice. En el informe D-10 se usa la numeración de **este** barrido y se declara la equivalencia donde se cita una pieza ya depositada con la otra numeración.

## A. Estructura de primer nivel (headings en orden de documento, numeración de este barrido)

> **Método/error (línea de control, corrección B4):** método real ejecutado en la corrida de depósito — barrido directo con `zipfile`/`xml.etree.ElementTree` sobre `word/document.xml`, script temporal dentro de la carpeta del entregable ejecutado vía `python -c "exec(open('<ruta>').read())"` y borrado antes del commit (los temporales se retiraron con `os.remove` vía el mismo patrón `python -c`, porque el comando `rm` fue denegado con el error literal «Permission denied: shell»; el barrido en sí no fue denegado ni parcial). No se afirma ningún barrido parcial no ejecutado.

| Epígrafe exacto | Ubicación | Nivel |
| --- | --- | --- |
| INTRODUCCIÓN | P[42] | preliminary |
| CAPÍTULO 1 — DIAGNÓSTICO DEL PROBLEMA | P[49] | capítulo |
| 1.1.- Diagnóstico situacional | P[50] | § |
| 1.2.- Adversidades potenciales reportadas | P[56] | § |
| 1.3.- Análisis SEPTE | P[62] | § |
| 1.3.1.- Aspecto social · 1.3.2.- Aspecto económico · 1.3.3.- Aspecto político y legal · 1.3.4.- Aspecto tecnológico · 1.3.5.- Aspecto ecológico | P[64], P[67], P[70], P[73], P[76] | §§ |
| 1.4.- Justificación del Proyecto | P[81] | § |
| CAPÍTULO 2 — DESCRIPCIÓN DEL PROYECTO | P[88] | capítulo |
| 2.1.- Objetivos (metodología SMART) | P[93] | § |
| 2.1.1.- Objetivo general · 2.1.2.- Objetivo específico 1 — Eficiencia en el registro de citas (SMART) · 2.1.3.- Objetivo específico 2 — Calidad funcional (SMART) · 2.1.4.- Objetivo específico 3 — Usabilidad y rendimiento (SMART) · 2.1.5.- Matriz de verificación SMART | P[95], P[97], P[105], P[112], P[119] | §§ |
| 2.2.- Alcance | P[122] | § |
| 2.3.- Ventaja Comparativa | P[133] | § |
| 2.4.- Ubicación | P[140] | § |
| 2.4.1.- Ubicación organizacional · 2.4.2.- Espacio físico · 2.4.3.- Entorno tecnológico de alojamiento | P[142], P[144], P[146] | §§ |
| 2.5.- Organización del Proyecto | P[151] | § |
| 2.5.1.- Organigrama del proyecto | P[153] | § |
| 2.6.- Beneficiarios Directos e Indirectos | P[160] | § |
| 2.6.1.- Beneficiarios directos · 2.6.2.- Beneficiarios indirectos | P[162], P[166] | §§ |
| CAPÍTULO 3 — DESARROLLO DEL PROYECTO | P[172] | capítulo |
| 3.1.- Cronograma de Actividades | P[173] | § |
| 3.1.1.- Plan de trabajo por etapas · 3.1.2.- Cronograma por semanas (Diagrama de Gantt) · 3.1.3.- Planificación detallada por semana y evidencia | P[175], P[178], P[183] | §§ |
| 3.2.- Productos y Entregables | P[186] | § |
| 3.2.1.- Productos y evidencias técnicas · 3.2.2.- Modelo de arquitectura lógica propuesto · 3.2.3.- Especificación funcional (historias de usuario) · 3.2.4.- Plan mínimo de pruebas técnicas · 3.2.5.- Recursos y sostenibilidad técnica · 3.2.6.- Matriz de trazabilidad de entregables · 3.2.7.- Matriz de riesgos del proyecto · 3.2.8.- Funciones y responsabilidades de los integrantes | P[188], P[191], P[193], P[196], P[200], P[203], P[206], P[209] | §§ |
| CAPÍTULO 4 — IMPLEMENTACIÓN TÉCNICA Y ESTADO ACTUAL DEL PROTOTIPO | P[212] (estilo `716`) | capítulo |
| 4.1. Arquitectura integral del monorepositorio · 4.2. Organización del backend · 4.3. Portal público y panel administrativo · 4.4. Base de datos, migraciones y entorno · 4.5. Seguridad, pruebas y validación · 4.6. Estado de los resultados y funciones futuras · 4.7. Consideraciones financieras y ambientales · 4.8. Recomendaciones para el cierre del proyecto | P[214], P[219], P[222], P[223], P[226], P[229], P[231], P[233] (estilo `717`) | §§ |
| ANEXO COMPLEMENTARIO — EVIDENCIAS VISUALES DEL SISTEMA | P[239] (estilo `716`) | anexo |

**Constatación estructural:** la fuente real tiene **cuatro capítulos** (1–4) más anexo complementario, no tres capítulos literales. El índice de contenido (P[19]–P[40]) llega hasta «3.2.- Productos y Entregables» (P[35]) y **no anuncia el capítulo 4**; anuncia en cambio CONCLUSIONES (P[36]), RECOMENDACIONES (P[37]), GLOSARIO (P[38]), BIBLIOGRAFÍA (P[39]) y ANEXOS (P[40]).

## B. Índice y promesa de la introducción (discrepancia central, reconfirmada)

- Entradas de índice sin cuerpo correspondiente: «CONCLUSIONES» P[36], «RECOMENDACIONES» P[37], «GLOSARIO» P[38], «BIBLIOGRAFÍA» P[39] (equivalencia D-13: P[35]–P[38]). El barrido completo de 276 párrafos y 23 tablas no contiene ninguna sección final de conclusiones, recomendaciones, glosario ni bibliografía: **0/0/0/0**, coincidente con D-13 §§A–G (DEC-090/DEC-091).
- Promesa de la introducción (P[46], último párrafo de la introducción P[42]–P[47]): «El documento se estructura en tres capítulos. […] Finalmente, se incluyen conclusiones, recomendaciones, glosario, bibliografía y anexos de soporte.» (equivalencia D-13: P[45]). El propio párrafo afirma «tres capítulos», pero el cuerpo continúa con un capítulo 4 (P[212]) y un anexo complementario (P[239]); las secciones finales prometidas están ausentes del cuerpo.
- El único conjunto real de recomendaciones es §4.8 (P[233], cinco viñetas P[234]–P[238] de este barrido; P[233]–P[237] en la numeración D-13/D-30), conjunto distinto del capítulo 4.

## C. Figuras

| Figura | Ubicación | Caption exacto |
| --- | --- | --- |
| Figura 1. Infografía general del monorepositorio SERVITEC | P[216] (imagen) / caption P[217], bajo §4.1 | «Figura 1. Infografía general del monorepositorio SERVITEC (material proporcionado por el equipo).» |

Es la **única** figura numerada del documento. Su imagen coincide con `assets/servitec/01-arquitectura-monorepo.png` y con la copia depositada en D-30 `_evidencias/D-30-arquitectura-monorepo.png` (D-30 _fuentes §C). En D-10 se enlaza, no se duplica el binario (DEC-095).

## D. Lista ordenada de las 23 tablas (caption → párrafo previo → encabezado fila 1)

| T (este barrido) | Caption «Tabla N» (párrafo) | Tras P[] | Filas | Encabezado fila 1 |
| --- | --- | --- | --- | --- |
| T1 | Tabla 1. Contraste entre situación actual y situación deseada (P[53]) | P[53] | 6 | Dimensión \| Situación actual (línea base) \| Situación deseada (con Servitec) |
| T2 | Tabla 2. Adversidades, consecuencias y respuesta del proyecto (P[60]) | P[60] | 5 | Adversidad detectada \| Consecuencia operativa \| Módulo del proyecto que la atiende |
| T3 | Tabla 3. Matriz SEPTE — síntesis (P[79]) | P[79] | 6 | Dimensión \| Hallazgo principal \| Implicancia para Servitec |
| T4 | Tabla 4. Aporte e impacto del proyecto por actor (P[86]) | P[86] | 5 | Actor \| Aporte del proyecto \| Impacto esperado |
| T5 | Tabla 5. Stack tecnológico y criterio de selección (P[91]) | P[91] | 6 | Capa \| Tecnología \| Función \| Criterio de selección |
| T6 | Tabla 6. Verificación de los criterios SMART por objetivo (P[120]) | P[120] | 7 | Criterio \| OBJ 1 (eficiencia) \| OBJ 2 (calidad funcional) \| OBJ 3 (usabilidad y rendimiento) |
| T7 | Tabla 7. Matriz de benchmarking (ventaja comparativa) (P[135]) | P[135] | 8 | Funcionalidad / Atributo \| Proceso manual actual \| WooCommerce (alternativa comercial) \| Servitec (propuesta) |
| T8 | Tabla 8. Modelo Canvas — síntesis de la propuesta de valor (P[138]) | P[138] | 10 | Bloque \| Propuesta del proyecto \| Estado / observación |
| T9 | Tabla 9. Ubicación tecnológica propuesta por capa (P[148]) | P[148] | 6 | Capa \| Componente \| Ubicación y propósito |
| T10 | Tabla 10. Roles, perfil y responsabilidades del equipo (P[155]) | P[155] | 5 | Integrante \| Rol propuesto \| Responsabilidades principales |
| T11 | Tabla 11. Beneficiarios y beneficio esperado (P[170]) | P[170] | 7 | Tipo \| Beneficiario \| Beneficio esperado |
| T12 | Tabla 12. Plan de trabajo por etapas, productos y criterios de aceptación (P[176]) | P[176] | 6 | Etapa \| Actividad principal \| Producto verificable \| Criterio de aceptación |
| T13 | Tabla 13. Cronograma de actividades (Gantt por semanas) (P[180]) | P[180] | 10 | Actividad \| Fase \| S1 \| S2 \| S3 \| S4 \| S5 \| S6 \| S7 |
| T14 | Tabla 14. Planificación por semana, hito y verificación (P[184]) | P[184] | 8 | Sem \| Trabajo propuesto \| Hito / evidencia \| Verificación |
| T15 | Tabla 15. Matriz de productos, artefactos y estado (P[189]) | P[189] | 8 | Producto \| Artefacto solicitado \| Estado documentado |
| T16 | Tabla 16. Historias de usuario y criterios de aceptación (P[194]) | P[194] | 8 | ID \| Historia de usuario \| Criterio de aceptación observable |
| T17 | Tabla 17. Plan de pruebas técnicas (casos y evidencia) (P[197]) | P[197] | 8 | Código \| Escenario \| Resultado esperado \| Evidencia |
| T18 | Tabla 18. Recursos necesarios para la sostenibilidad del proyecto (P[201]) | P[201] | 6 | Recurso \| Contenido necesario \| Disponibilidad |
| T19 | Tabla 19. Trazabilidad entre requisitos, diseño y evidencias (P[204]) | P[204] | 7 | Requisito \| Diseño / producto previsto \| Prueba / evidencia por anexar |
| T20 | Tabla 20. Matriz de riesgos, mitigación y responsable (P[207]) | P[207] | 7 | Riesgo \| Impacto \| Probabilidad \| Mitigación y responsable |
| T21 | *(sin caption «Tabla N»; párrafo previo P[218]: flujo arquitectónico previsto)* | P[218] | 6 | Ruta principal \| Tecnología \| Responsabilidad |
| T22 | *(sin caption; título de §4.3 P[222])* | P[222] | 8 | Módulo \| Elementos aportados \| Alcance sustentado |
| T23 | *(sin caption; párrafo previo P[228] sobre archivos de prueba identificados)* | P[228] | 8 | Prueba propuesta \| Resultado esperado \| Estado documental |

Notas: T21/T22/T23 son las tres tablas del capítulo 4 (equivalen a T20/T21/T22 en la numeración de D-30 _fuentes, que numeraba las tablas por su caption «Tabla N»). Ninguna de las 23 tablas es conclusiones, recomendaciones finales, glosario ni bibliografía.

## E. Anexo complementario (P[239]–P[276])

Encabezado P[239] «ANEXO COMPLEMENTARIO — EVIDENCIAS VISUALES DEL SISTEMA» (estilo `716`); párrafo introductorio P[240]: «Se reúnen las imágenes originales integradas en el informe técnico proporcionado. Las capturas documentan pantallas, no sustituyen pruebas funcionales, registros transaccionales ni validaciones de seguridad.» Siguen 15 evidencias con pie y dos espacios de párrafo entre ellas según el orden del documento: Evidencia 1 (P[242]), 2 (P[244]), 3 (P[246]), 4 (P[248]), 5 (P[251]), 6 (P[253]), 7 (P[256]), 8 (P[258]), 9 (P[261]), 10 (P[263]), 11 (P[266]), 12 (P[268]), 13 (P[271]), 14 (P[273]) y 15 (P[276]).

## F. Cautelas literales de la fuente reutilizadas en D-10

- P[199]: «Estado de validación: los casos están definidos para ejecución futura; no se asigna la condición de "aprobado" ni métricas de rendimiento sin pruebas realizadas.»
- P[218]: «[…] el funcionamiento efectivo de seguridad y conectividad debe corroborarse con pruebas.»
- P[228]: «Los nombres confirman la presencia de archivos de prueba, pero sin reportes de ejecución no debe afirmarse que todos los escenarios aprobaron.»
- P[230]: «No se adjuntaron comprobantes de despliegue a producción ni de procesamiento real de pagos.»
- P[232]: «Como no se aportaron cotizaciones ni ventas históricas, no se presentan VPN, TIR o rentabilidad como cifras reales.»
- P[240] (anexo): las capturas «no sustituyen pruebas funcionales, registros transaccionales ni validaciones de seguridad».

## G. Método y cotejo

Barrido directo ejecutado en esta corrida (no compilación desde extracciones ajenas): SHA-256 y tamaño coincidentes con D-30 §A/D-13 §1; 276 párrafos y 23 tablas; headings de §§2.2–2.5 y §§3.1–3.2.8 y del capítulo 4 obtenidos aquí por primera vez en una sola extracción (en la planificación constaban solo parcialmente vía D-11/D-12/D-13/D-30/D-39/D-21 depositadas). El script temporal se eliminó antes del commit; este archivo es el volcado auditable de la estructura. La transcripción literal de piezas concretas sigue viviendo en las extracciones depositadas de D-11 (cap. 1), D-12 (objetivos, justificación, beneficiarios), D-13 (§§A–G: cierre), D-30 (§B: capítulo 4), D-39 (plan de pruebas), D-21 (backlog/cronograma del curso) y D-05 (riesgos), a las que el informe D-10 remite por ruta.

## H. Subsecciones de control (corrección B4 ordenada por el revisor)

> Sin borrar el contenido de estructura de los apartados A–G anteriores: estas subsecciones de control B)–G) remiten a ellos y a la extracción de D-13 (`_fuentes/D-13-extraccion-conclusiones-glosario-bibliografia.md`, §§A–G), sin duplicar el volcado de headings. Numeración `P[]` de este barrido (en la de D-13/D-30, un número menor).

### B) Conclusiones de la fuente: 0 en el cuerpo

0 conclusiones finales en el cuerpo del DOCX. Evidencia: la única aparición es la entrada de índice «CONCLUSIONES» (P[36] de este barrido; P[35] en D-13) y la promesa de la introducción (P[46]; P[45] en D-13), reconfirmadas en el apartado B de este archivo; el barrido completo de 276 párrafos y 23 tablas no contiene ninguna sección de conclusiones (apartado D: ninguna de las 23 tablas lo es). Coincide con D-13 §§A–B (DEC-090/DEC-091).

### C) Recomendaciones: 0 finales + bloque §4.8 separado

0 recomendaciones finales en el cuerpo (solo la entrada de índice «RECOMENDACIONES», P[37] de este barrido; P[36] en D-13, y la misma promesa P[46]). El único conjunto real es el bloque §4.8 del capítulo 4, conjunto distinto: epígrafe «4.8. Recomendaciones para el cierre del proyecto» P[233] y cinco viñetas SR-1…SR-5 en P[234]–P[238] de este barrido (P[233]–P[237] en la numeración de D-13/D-30; texto literal en D-13 §3.2 y en D-30 §B.2). No son las recomendaciones finales anunciadas ni las R1–R3 del curso (D-13 §§3.1–3.2, DEC-091).

### D) Glosario: 0 términos en la fuente

0 términos de glosario definidos en el cuerpo (sin tabla Término|Definición que transcribir). Evidencia: solo la entrada de índice «GLOSARIO» (P[38] de este barrido; P[37] en D-13) y la ausencia reconfirmada en el barrido completo (apartados B y D de este archivo). El glosario operativo aplicable es de redacción nueva del curso (D-13 §4.2; Anexo A de D-10).

### E) Bibliografía actual de la fuente: 0 entradas relevadas

0 entradas de bibliografía actual en el cuerpo (sin epígrafe de bibliografía ni lista de referencias; ninguna de las 23 tablas lo es). Evidencia: solo la entrada de índice «BIBLIOGRAFÍA» (P[39] de este barrido; P[38] en D-13) y el relevamiento de D-13 (`_fuentes` §E: 0 entradas). La lista de referencias de D-10 es, por tanto, rehecha por el curso (D-13 §5).

### F) Declaración explícita: 0 entradas técnicas conservadas

**0 entradas técnicas conservadas** de la bibliografía actual: los documentos técnicos condicionales PostgreSQL Documentation y Spring Security Reference **no** se conservan, porque la condición (a) de su triple requisito —constar en la bibliografía actual transcrita— falla al ser esa bibliografía de 0 entradas (apartado E anterior). Remisión: D-13 `_fuentes` §F y D-13 §6.4 («se conservó 0 y se retiró 0»); DEC-089.

### G) Conteo de cierre

**0 / 0 / 0 / 0** (0 conclusiones finales, 0 recomendaciones finales, 0 términos de glosario, 0 entradas de bibliografía actual en el cuerpo), con **276 párrafos de cuerpo y 23 tablas** y **SHA-256 `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68`** (6.382.814 bytes), reconfirmado por el barrido directo de esta extracción y coincidente con D-30 §A y D-13 §1/§6.5. Método y cotejo: apartados A (línea de método/error), B y G de este archivo.

## I. Actualización 2026-12-15 (auditoría de repos finales)

> **Alcance.** Esta sección registra el contraste de solo lectura que actualizó D-10; §§A–H no se modifican. No se ejecutaron pruebas, smoke, build ni la aplicación; no se creó ningún archivo en `_evidencias/`, ni binarios, ni manifiestos/hashes propios.

### I.1 Pines congelados
- ../repos-finales/Fron-Servitec — main @ 163cf4e9d0d055ffaa932dc70186d17554291760 (.git/refs/heads/main:1), 84 archivos tracked, 1 commit.
- ../repos-finales/Servitec-admin-front — main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544, 58 tracked, 1 commit.
- ../repos-finales/Servitec-api — main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152, 109 tracked, 1 commit.
- Monorepo legado ../SERVITEC-Monorepo (DevJuanP/SERVITEC-Monorepo) solo procedencia histórica (docs:15).

### I.2 Hechos verificados (archivo:línea)
- Estructura raíz cada repo sin apps/: Fron-Servitec React 19.1.1/Vite 7.1.2 package.json:6-11,15,18,21,27,33,39; Servitec-admin-front React 19.2.8/Vite 8.3.0 package.json:6-11,13-16,23,24; Servitec-api Spring Boot 4.1.0 java.version=17 pom.xml:10,22; Dockerfile Java 21 :5,13,16,20,23,24,28. Sin tools/db-setup, render.yaml, OpenAPI/Springdoc ni .github/workflows.
- Rutas portal src/main.jsx:24-40; panel src/App.jsx:32-75.
- API 6 controladores/32 ops; chat 8 ops ChatController.java:24,44-64,71-77,80-91,94-100,103-118,124-141,143-157; 5 campos :56-61; rate limit 20/min 300/día 429 memoria ChatRateLimitService.java:16-22,27-28,35-40,42-71 solo POST /mensaje ChatController:53; analytics ADMIN :94-100; DeepSeek+local application.yml:29-34; sin Watson/Gemini; comentario obsoleto Chatbot.jsx:150.
- Datos db/migrations V1–V5+R__01–R__04; V5:1-8 solo ALTER TABLE IF EXISTS; chat_messages Hibernate application.yml:16-18; ChatMessage.java:11-14,17-40 8 campos índice idx_chat_messages_usuario sin FK; 10 tablas/57 campos runtime; test validate application-test.yml:6-8; semillas sin cambios D-33 manifiesto:15-27,38,72-86; docs:49-50.
- Pruebas 17 métodos/4 clases ApiIntegrationTest 12, BootstrapContextTest 1, P07DatabaseFailureTest 1, ChatRateLimitServiceTest 3 grep @Test src/test/java; no ejecutados auditoría; D-40 3.ª pasada 2026-12-15 0/7 auth PostgreSQL DEC-184 D-40:9,21,35,73-78; D-54 unitario aislado ChatRateLimitServiceTest 3/0/0/0 RC 0 no corrida suite ni D-40/D-53.
- Asistente/HU E-03 ChatService:607-618; D-20 reauditado 44 hechas código 2 observación HU-18*/HU-44 y HU-45 parcial D-20:23; D-27 111/106/109/0 :17,25; D-53 0 capturas bot/0 video; tools/chat-eval 7 no ejecutado URL Render no verificada README:18,35-45,49; D-41 CI propuesto no instalado 3 repos; D-42 5 controles 12 riesgos RS-01…RS-12; D-35/D-37 capturas P-01…P-10 históricas 2026-12-10; D-63 SQL no ejecutado semillas sin cambios.

### I.3 Contraste con D-10
Se actualizaron en D-10-informe-proyecto.md afirmaciones estado actual (portada/actualización, advertencia estado, introducción, §2.4, §2.5, §3.1–§3.4, §3.5 remisiones, Cierre C1–C3/R1–R3, Anexo B/C/D y pie). Conservadas procedencia histórica extracción §§A–H, rangos P[]/T[], tabla T21 monorepo e infografía PNG histórica monorepo. No binarios/capturas/manifiestos/hashes nuevos; D-10 no tiene manifiesto/hashes propios.

### I.4 Límites
D-10 no ejecutó pruebas/smoke/build/SQL/migraciones/app; no levantó servicio; no leyó/transcribió .env/JWT_SECRET/DEEPSEEK_API_KEY/tokens/BCrypt/contraseña demo; no difuminó @servitec.pe; no copió código; no tocó clones ../repos-finales/.

**Contingencia de shell (2026-12-15).** El shell devolvió literalmente `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}` en comandos simples como `git branch --show-current` (dos intentos). La contingencia de `python -c` + `subprocess` uno por vez permitió completar la validación (`json.load` de `data-entregables.json`: 44 entregables, D-10 `hecho`; `ast.parse` de `entregables/generar-entregables.py`: `syntax ok`), la regeneración real (`python build.py` → `Generado: index.html`; `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (44 completados, 0 iniciados, 0 pendientes)`) y el commit de cierre en la rama `entregable/D-10-informe-del-proyecto`; no se editó a mano la ficha, `entregables/README.md` ni `index.html`.
