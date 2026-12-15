# D-13 — Conclusiones y aparato crítico

> **Método de lectura.** Fuente auditada: `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` (informe del Grupo 10), reencuadrada al curso 02423; este entregable depende de D-40 (hecho). Todo texto en bloque bajo el rótulo «Texto de la fuente» es transcripción literal del informe, con ubicación exacta `P[]`/`T[]`, y corresponde solo al conjunto §4.8 conservado en la §3.2. Las conclusiones y recomendaciones de las §§2–3.1 son **redacción nueva del curso 02423 (2026-12-10)**, rotuladas como tales en cada bloque: no son texto del informe Grupo 10 ni se le atribuyen. El formato de citas y referencias sigue la 7.ª edición del Publication Manual de la American Psychological Association (American Psychological Association, 2020).

> **Actualización 2026-12-15 (auditoría de repositorios finales).** El estado actual del sistema se contrastó por lectura con los tres repositorios finales: `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760`, `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544` y `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (auditoría 2026-12-15; `docs/repos-finales.md` §1–§3). La extracción literal del DOCX (`_fuentes/`, SHA-256 `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68`), las cinco viñetas de §4.8, el glosario operativo y las 9 referencias APA se conservan sin cambios; lo actualizado es el estado del sistema (32 operaciones REST; chat con escalamiento, feedback, analytics solo ADMIN, rate limit 20/min y 300/día → 429 e historial persistente; `V5__chat_feedback.sql`; `chat_messages` creada por Hibernate; suite de 17 métodos en 4 clases no ejecutada; intento D-40 bloqueado 0/7; CI ausente en los tres repos). El monorepo legado y las pasadas 2026-12-10 quedan solo como procedencia histórica declarada.

## §1. Alcance y método

La extracción literal ejecutada (volcado completo en `_fuentes/D-13-extraccion-conclusiones-glosario-bibliografia.md`, §§A–G; SHA-256 `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68`, 6.382.814 bytes, 276 párrafos de cuerpo y 23 tablas, coincidente con D-30 §A) demuestra que **el cuerpo del DOCX no contiene las secciones finales anunciadas**: 0 conclusiones finales, 0 recomendaciones finales, 0 términos de glosario y 0 entradas de bibliografía actual. Solo constan como entradas del índice de contenido —«CONCLUSIONES» (P[35]), «RECOMENDACIONES» (P[36]), «GLOSARIO» (P[37]), «BIBLIOGRAFÍA» (P[38])— y como promesa de la introducción («Finalmente, se incluyen conclusiones, recomendaciones, glosario, bibliografía y anexos de soporte.», P[45]); las notas al pie y endnotes están vacías y ninguna de las 23 tablas es una de esas piezas (barrido completo en `_fuentes` §G).

**Decisión (DEC-091):** ante esa ausencia, este entregable se completa con tres conclusiones (§2) y tres recomendaciones (§3.1) de **redacción nueva del curso 02423 (2026-12-10)**, derivadas exclusivamente de la evidencia ya depositada en los entregables cerrados citados en cada bloque, sin atribuirlas al informe Grupo 10 ni presentarlas como transcripción. Las cinco viñetas de §4.8 del capítulo 4 (P[232]–P[237]) se conservan verbatim en la §3.2 como «Recomendaciones del capítulo 4 de la fuente (conjunto distinto)», separadas de las tres del curso. El glosario de la fuente tiene 0 términos (§4.1 lo declara); el glosario operativo aplicable es el de la §4.2. La bibliografía actual relevada fue 0 entradas, por lo que la lista de la §5 es rehecha por el curso (§6.4).

## §2. Conclusiones del curso 02423 (redacción nueva)

> **Redacción nueva del curso 02423 (2026-12-10) — no es texto del informe Grupo 10.** La fuente no contiene conclusiones finales (solo el índice P[35]); cada conclusión siguiente se deriva únicamente de los entregables citados como evidencia.

### C1. Avance técnico integrado, sin cierre verificado en sentido Done

El sistema quedó integrado y documentado de extremo a extremo —45 historias y 111 puntos comprometidos (D-21), con 106 puntos de código sin excepción y 109 incluyendo HU-44 con observación según D-27; en la reauditoría de D-20 (2026-12-15) son 44 HU hechas en código (42 exactas y 2 con observación: HU-18* sin endpoint dedicado y HU-44 con E-03 vigente: si ningún producto cabe en el presupuesto, `ChatService.recomendar()` recomienda igual fuera de presupuesto) y HU-45 parcial—, pero el Done estricto bajo la Definition of Done de D-26 es 0 puntos: HD2 carece de resultados de verificación por historia porque la suite real de 17 métodos en 4 clases de `Servitec-api` no se ejecutó y la batería P01–P07 está bloqueada (D-40, 3.ª pasada 2026-12-15: 0/7, smoke fallido por autenticación PostgreSQL; por lectura, el perfil `test` usa `ddl-auto: validate` y Flyway V1–V5 no crea `chat_messages`, que crea Hibernate con `ddl-auto: update` en ejecución principal), y HD6 no queda sustituido por la inspección documental; HU-44 es No Done y HU-45 Parcial (D-27). La API final tiene 32 operaciones en 6 controladores y el chat incorpora escalamiento, feedback, analytics solo ADMIN, rate limit en memoria de 20/min y 300/día (429) e historial persistente en `chat_messages`, con DeepSeek como proveedor y respaldo local (D-34, D-39); son funciones nuevas fuera del backlog registradas por D-20. Un Incremento solo cuenta como Done si cumple la Definition of Done (Schwaber & Sutherland, 2020), por lo que el avance de código no se afirma como incremento entregado. *Evidencia: D-20 (reauditoría 2026-12-15: 44 hechas/1 parcial, E-03 vigente), D-27 (cifras y excepciones), D-39 (suite 17 métodos/4 clases y matriz), D-40 (0/7 bloqueado), D-26 (HD1–HD6), D-28 (registro documental condensado).*

### C2. Planificación y trazabilidad documental completas; ejecución verificada, no

La cadena backlog → release → sprints (D-20, D-21 y D-22…D-25), el tablero con los cuatro lotes en Review y sus Goals, y los informes de avance (D-27) dejan la planificación y su evidencia documental completas, con un ritmo de código auditado de 26,50 puntos por sprint frente a la referencia supuesta de 27,75 —no una velocidad observada de entregas Done, que es 0—; las ceremonias constan como registro documental condensado en D-28, sin sesiones afirmadas. La Sprint Review inspecciona el trabajo y sus resultados frente al Goal (Schwaber & Sutherland, 2020), y esa inspección quedó registrada documentalmente, no celebrada. *Evidencia: D-20/D-21/D-27 (trazabilidad y ritmo), D-28 (actas condensadas, sin tarjetas Terminado).*

### C3. Riesgos residuales abiertos: el prototipo no está terminado ni es conforme

Quedan abiertos los riesgos de seguridad con controles constatados solo por lectura y brechas residuales —secreto JWT por defecto (RS-01), ausencia de MFA y de auditoría completa, y riesgos nuevos RS-09…RS-12 de D-42 (datos enviados a DeepSeek, PII en `chat_messages`, abuso/coste y `.env` de fronts con claves `VITE_*` sin secretos constatados)—; el chat tiene rate limit en memoria de 20 mensajes/minuto y 300/día por usuario con respuesta 429, pero solo cubre `POST /api/chat/mensaje`, no el login ni otras rutas, y se reinicia con la API (D-42; `ChatRateLimitService.java`); un pipeline de CI propuesto en D-41 pero no instalado en ninguno de los tres repositorios finales (sin `.github/workflows`); y la batería sin ejecutar (D-40, 0/7; suite de 17 métodos en 4 clases no corrida); la propia fuente declara que no se adjuntaron comprobantes de despliegue a producción ni de procesamiento real de pagos (P[229]). Tomar ISO/IEC 27001:2022 solo como marco de gestión del riesgo, sin afirmar conformidad del prototipo (International Organization for Standardization, 2022), el sistema no está terminado en sentido Definition of Done ni apto para declarar conformidad o despliegue a producción sin cerrar esas brechas. *Evidencia: D-42 (cinco controles y matriz de 12 riesgos con residuales abiertos), D-41 (plan y YAML propuestos, sin corrida ni instalación), D-40 (0/7), D-39 (suite sin ejecutar), D-30/P[229].*

## §3. Recomendaciones del curso 02423 (redacción nueva)

> **Redacción nueva del curso 02423 (2026-12-10) — no es texto del informe Grupo 10.** La fuente no contiene recomendaciones finales (solo el índice P[36]); las tres siguientes se derivan de C1–C3 y cada acción lleva responsable por rol y remisión al entregable que la sustenta.

### R1. Cerrar la brecha de esquema en `Servitec-api` y ejecutar la batería antes de reclasificar ningún Done

Incorporar la tabla `chat_messages` al esquema Flyway de `Servitec-api` (`db/migrations`) para que el perfil `test` con `ddl-auto: validate` valide en `servitec_test`, resolver el acceso de autenticación PostgreSQL que bloqueó la 3.ª pasada de D-40 (2026-12-15) y ejecutar la batería D-39 (P01–P07) y la suite real de 17 métodos en 4 clases registrando evidencia por caso, distribuyendo los casos por niveles en la pirámide de pruebas (Vocke, 2018; Cohn, 2010), antes de reclasificar cualquier historia como Done (D-26, HD2). Es trabajo del equipo en `Servitec-api` y en el entorno de prueba, fuera de esta corrida documental; aquí no se crea migración ni se ejecutan pruebas. *Responsable: Juan (backend/datos), con Sebastian A. como ejecutor del reporte D-40 y supervisión de Sebastian F. (Scrum/QA). Deriva de C1 y C3; evidencia: D-40, D-39, D-26, D-20.*

### R2. Retirar el secreto JWT por defecto y endurecer autenticación, chat y auditoría

Eliminar el secreto JWT por defecto (RS-01) y emitirlo por entorno con rotación, añadir rate-limit o bloqueo tras intentos fallidos de login (el rate limit actual de 20/min y 300/día con 429 es en memoria, solo cubre `POST /api/chat/mensaje` y no el login), registrar logins y denegaciones, revisar periódicamente los derechos por rol y tratar los riesgos del chat (datos enviados a DeepSeek, PII en `chat_messages`, abuso/coste), en el marco de un sistema de gestión de seguridad de la información sin afirmar conformidad (International Organization for Standardization, 2022). *Responsable: Juan (backend/datos). Deriva de C3; evidencia: D-42 (controles C-01…C-05 y riesgos RS-01…RS-12).*

### R3. Instalar el pipeline CI propuesto y ejecutar su primera corrida en los tres repositorios

Instalar en los tres repositorios finales el workflow propuesto en D-41 (`D-41-servitec-ci.yml`, un único YAML con un job por repositorio activado por `github.repository`: `backend-test`, `front-build` y `admin-build`) y ejecutar su primera corrida resolviendo la roja esperada de la compuerta G1 (backend con Java 17 real contra el esquema corregido por R1; perfil `test` con `validate` y `chat_messages` fuera de Flyway), antes de activar la protección de la rama `main`. *Responsable: Juan (CI), con Sebastian F. (Scrum). Deriva de C3; evidencia: D-41 (plan y YAML propuestos no instalados; ningún repo tiene `.github/workflows`), D-40, D-39.*

### 3.2. Recomendaciones del capítulo 4 de la fuente (§4.8, conjunto distinto): las 5 viñetas verbatim

> **Texto de la fuente** (conjunto distinto del capítulo 4; epígrafe P[232] «4.8. Recomendaciones para el cierre del proyecto»). No son las recomendaciones R1–R3 del curso ni las finales anunciadas en el índice P[36]: se conservan separadas, con el texto ya depositado y sin cambios (volcado en `_fuentes` §C.2).

#### SR-1. Matriz de trazabilidad (P[233])

> **Texto de la fuente** (P[233], bajo el epígrafe «4.8. Recomendaciones para el cierre del proyecto», P[232]):
>
> • Agregar una matriz de trazabilidad entre cada objetivo SMART, requisito, prueba y evidencia.

> **Nota de estado actual (curso 02423):** recomendación vigente y no ejecutada en los términos pedidos. La trazabilidad SMART→prueba→evidencia sigue abierta porque las metas de los objetivos son metas con plazo en la semana 7 (D-12) y no resultados medidos en esta corrida, y porque la Definition of Done exige resultados de verificación por historia precisamente ausentes (D-26, HD2), con Done estricto en 0 (D-27). El Incremento solo existe si cumple la Definition of Done, y la Sprint Review lo inspecciona (Schwaber & Sutherland, 2020); en el curso, D-27 mantiene 0 pts entregados y D-28 registra la inspección solo documentalmente, sin Review celebrada afirmada.

#### SR-2. Adjuntar resultados de pruebas (P[234])

> **Texto de la fuente** (P[234]):
>
> • Adjuntar capturas de ejecución y resultados de las pruebas automáticas, API y persistencia PostgreSQL.

> **Nota de estado actual (curso 02423, actualizada 2026-12-15):** no se adjunta resultado alguno porque la batería P01–P07 está bloqueada con 0/7 casos ejecutados con evidencia: en la 3.ª pasada de D-40 (2026-12-15, contra `Servitec-api main @ 8366a31d…`) el smoke de contexto falló por autenticación PostgreSQL antes de alcanzar Flyway/Hibernate; por lectura del repo final, el perfil `test` usa `ddl-auto: validate` y Flyway V1–V5 no crea `chat_messages` (V5 solo hace `ALTER TABLE IF EXISTS`; la tabla la crea Hibernate con `ddl-auto: update` en ejecución principal), por lo que en una BD de prueba limpia el validate fallaría por «missing table [chat_messages]» (histórico 2026-12-10 del monorepo legado). S1/S2/S4 «No cumple», S3 «No constatado»; la suite real de 17 métodos en 4 clases no fue ejecutada y no hay veredictos aprobados afirmables (D-40, D-39). Esta viñeta conserva su texto íntegro: la nota la rotula, no la reescribe. Como criterio de diseño de la batería pendiente, sus casos deberían distribuirse por niveles —unidad, integración y sistema— en la pirámide de pruebas atribuida a Cohn (Vocke, 2018; Cohn, 2010).

#### SR-3. Pagos, reparto y facturación como fases posteriores (P[235])

> **Texto de la fuente** (P[235]):
>
> • Mantener pagos, reparto y facturación electrónica como fases posteriores hasta contar con integraciones verificables.

> **Nota de estado actual (curso 02423):** coherente con la propia fuente: P[229] declara «No se adjuntaron comprobantes de despliegue a producción ni de procesamiento real de pagos» y el alcance excluye pasarelas de pago, logística con GPS, facturación electrónica y despliegue en producción en esta fase (P[128]–P[131]). No consta despliegue a producción ni procesamiento real de pagos que afirmar; las secciones públicas de delivery y pago son vistas informativas (T[21]).

#### SR-4. Instalación reproducible y control de accesos (P[236])

> **Texto de la fuente** (P[236]):
>
> • Documentar instalación reproducible, versiones del stack, estructura SQL, endpoints y control de accesos.

> **Nota de estado actual (curso 02423, actualizada 2026-12-15):** la parte de instalación reproducible se remite a D-38 y no la contradice evidencia citada aquí. La parte de control de accesos se lee con la cautela de la seguridad: la fuente misma advierte que «el funcionamiento efectivo de seguridad y conectividad debe corroborarse con pruebas» (P[217]), D-42 constata controles solo por lectura de código, con brechas residuales abiertas (secreto JWT por defecto, rate limit de chat en memoria que no cubre login, sin MFA ni auditoría completa, y riesgos RS-09…RS-12 de DeepSeek, PII en `chat_messages`, abuso/coste y `.env` de fronts) y sin corroboración por ejecución al estar bloqueada la batería de D-40, y este documento no afirma conformidad con ISO/IEC 27001 ni seguridad general (International Organization for Standardization, 2022).

#### SR-5. Mediciones antes de declarar metas SMART (P[237])

> **Texto de la fuente** (P[237]):
>
> • Completar mediciones de eficiencia, usabilidad y rendimiento antes de declarar el cumplimiento de metas SMART.

> **Nota de estado actual (curso 02423):** ninguna meta SMART consta medida en esta corrida. En D-12, los objetivos son metas temporales a la semana 7 —reducción ≥30 % con 10 solicitudes cronometradas (OBJ 1), ≥6 casos con 100 % de críticos aprobados (OBJ 2), ≤3 s y usabilidad ≥4/5 con mínimo 5 usuarios (OBJ 3)— y no resultados ejecutados: no consta la medición de OBJ 1 ni la de OBJ 3 como corrida realizada. Además, las heurísticas de usabilidad describen principios de interfaz y no equivalen a la medición ≥4/5 de OBJ 3 (Nielsen, 1994).

**Párrafo de distinción obligatorio.** El conjunto de cinco viñetas de §4.8 (P[233]–P[237]) es un conjunto **distinto** del capítulo 4 y no son ni las tres recomendaciones del curso (§3.1) ni las tres finales que el índice anuncia en P[36]: no se mezclan con unas finales inexistentes salvo que una extracción posterior demuestre que son las mismas, cosa que el volcado de `_fuentes` §C descarta para esta versión del DOCX. Tratarlas como «las recomendaciones» del informe sin esta salvedad afirmaría una estructura que la fuente no contiene.

## §4. Glosario

### 4.1. Términos de la fuente

> **Sin glosario en la fuente:** 0 términos definidos (solo la entrada de índice P[37]; ver `_fuentes` §D). No hay tabla Término|Definición que transcribir ni definición literal que conservar o corregir: los términos que el cuerpo usa sin definir —en particular «Done» e «Incremento», cuyo sentido cambió frente al uso corriente al exigir resultados por historia en D-26/D-27— se tratan en el glosario operativo del curso de §4.2, rotulado como tal. Esta declaración se conserva sin borrar: §4.2 no proviene de la fuente.

### 4.2. Ampliaciones del curso (no constan en el glosario de la fuente)

Al no existir glosario en la fuente, las ocho ampliaciones siguientes **son el glosario operativo aplicable de este entregable** (redacción nueva del curso 02423); solo se incluyen los términos que las conclusiones, recomendaciones, notas y trazabilidad necesitan, y cada definición lleva su cita APA:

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

| Pieza | Ubicación exacta en el DOCX / procedencia | Sección de este documento |
| --- | --- | --- |
| Conclusiones finales de la fuente (0) | Solo índice P[35] y mención P[45]; sin sección en el cuerpo | §1 (conteo-compuerta) y §2 (declaración) |
| C1–C3, conclusiones del curso (3) | Redacción nueva del curso 02423 (2026-12-10; estado actualizado 2026-12-15 contra los tres repositorios finales), derivada de D-27/D-40/D-28/D-26, D-20/D-21/D-27, D-39 y D-42/D-41/D-40 | §2 |
| Recomendaciones finales de la fuente (0) | Solo índice P[36] y mención P[45] | §1 (conteo-compuerta) y §3 (declaración) |
| R1–R3, recomendaciones del curso (3) | Redacción nueva del curso 02423 (2026-12-10; estado actualizado 2026-12-15 contra los tres repositorios finales), derivada de C1–C3 (D-40/D-39/D-20/D-26, D-42, D-41) | §3.1 |
| SR-1…SR-5 (§4.8, conjunto distinto) | Epígrafe P[232]; viñetas P[233]–P[237] | §3.2, subsecciones SR-1 a SR-5 |
| Términos de glosario de la fuente (0) | Solo índice P[37] | §4.1 (declaración de ausencia) |
| Glosario operativo del curso (8 términos) | No consta en la fuente (redacción del curso) | §4.2 |
| Bibliografía actual de la fuente (0 entradas) | Solo índice P[38]; lista completa relevada en `_fuentes` §E | §5 (lista rehecha) y §6.4 |
| Cautelas de la propia fuente citadas en notas | P[198], P[217], P[229] | §3.2 (notas SR-2, SR-3, SR-4) y §6.3 |
| Alcance que excluye pagos/producción | P[128]–P[131] | §3.2 (nota SR-3) |
| Metas SMART (no resultados) | §2.1, P[94]–P[119]; verificación T[5] | §3.2 (notas SR-1, SR-5) y §6.3 |

Toda afirmación atribuida a la fuente tiene fila en esta tabla; lo que figura como redacción nueva del curso no se atribuye a la fuente y declara su procedencia en la fila correspondiente.

### 6.2. Correspondencia cita ↔ referencia

| Referencia (autor, año) | Citada en (prosa de esta sección exacta) |
| --- | --- |
| American Psychological Association (2020) | Encabezado «Método de lectura» y §6.5 |
| Cohn, M. (2010) | §3.1 R1; §3.2, nota de estado de SR-2; §4.2 «Pirámide de pruebas» |
| Fielding, R. T., & Taylor, R. N. (2002) | §4.2 «REST» |
| International Organization for Standardization (2022) | §2 C3; §3.1 R2; §3.2, nota de SR-4; §4.2 «Sistema de gestión de seguridad de la información» |
| Jones, M., Bradley, J., & Sakimura, N. (2015) | §4.2 «JSON Web Token (JWT)» |
| Nielsen, J. (1994) | §4.2 «Usabilidad (heurísticas)»; §3.2, nota de SR-5 |
| Provos, N., & Mazières, D. (1999) | §4.2 «BCrypt» |
| Schwaber, K., & Sutherland, J. (2020) | §2 C1 y C2; §3.2, nota de SR-1; §4.2 «Definición de Done (DoD)» y «Scrum / Sprint Review» |
| Vocke, H. (2018) | §3.1 R1; §3.2, nota de SR-2; §4.2 «Pirámide de pruebas» |

Cada referencia de la §5 tiene fila y cada cita académica del documento aparece en la prosa de la sección indicada (esta tabla es el índice, no la única aparición). Ninguna referencia técnica de librería entra en la lista: no se conservó ninguna (§6.4).

### 6.3. Notas de estado y discrepancias (resumen)

| Pieza | Tipo de afirmación | Evidencia que la contrasta | Tratamiento aplicado |
| --- | --- | --- | --- |
| C1 (curso) | T3 Done / T1 Pruebas | D-27 Done estricto 0, código sin excepción 106/111 (109 incl. HU-44); D-20 reauditoría 2026-12-15: 44 hechas en código/1 parcial, HU-44 con E-03 vigente y HU-45 parcial; D-39 suite real de 17 métodos/4 clases no ejecutada; D-40 3.ª pasada 2026-12-15 bloqueada 0/7 (error de autenticación PostgreSQL; por lectura, perfil test validate frente a chat_messages creada por Hibernate y fuera de Flyway V1–V5); D-26 HD2/HD6; D-28 inspección documental; Schwaber & Sutherland (2020) | Conclusión del curso rotulada; ningún Done afirmado |
| C2 (curso) | T3/T4 Ritmo y ceremonias | D-27 ritmo de código 26,50 vs. referencia supuesta 27,75 (no velocidad observada); D-28 registro documental condensado sin sesiones ni Terminado; Schwaber & Sutherland (2020) | Conclusión del curso rotulada; planificación evidenciada ≠ ejecución verificada |
| C3 (curso) | T5 Seguridad / T1 / despliegue | D-42 12 riesgos RS-01…RS-12: secreto JWT por defecto (RS-01) y RS-09…RS-12 (DeepSeek, PII en chat_messages, abuso/coste, .env de fronts); rate limit de chat en memoria 20/min y 300/día → 429 solo POST /api/chat/mensaje (no cubre login); sin MFA ni auditoría completa; D-41 CI no instalado en los tres repos (sin .github/workflows); D-40 0/7; P[229] sin comprobantes de producción; ISO/IEC 27001:2022 (International Organization for Standardization, 2022) sin conformidad | Conclusión del curso rotulada; prohibidas «cumple ISO/IEC 27001» y «terminado» |
| SR-1 (P[233]) | T2 Metas / T3 Done | D-12 (metas semana 7, no medidas); D-26 HD2/HD6; D-27 Done estricto 0; D-28 inspección documental sin Review afirmada; Scrum Guide (Schwaber & Sutherland, 2020) | Nota de estado en SR-1; texto fuente intacto |
| SR-2 (P[234]) | T1 Pruebas | D-40 batería bloqueada 0/7 (3.ª pasada 2026-12-15: smoke E2/E6 con fallo de autenticación PostgreSQL; por lectura, perfil test validate y chat_messages creada por Hibernate, fuera de Flyway V1–V5; S1/S2/S4 No cumple, S3 No constatado); suite real de 17 métodos/4 clases no ejecutada; pirámide de Cohn vía Vocke (2018) y Cohn (2010) como criterio de diseño | Nota obligatoria en SR-2; ningún aprobado afirmado |
| SR-3 (P[235]) | T6 Pagos/producción | P[229] y P[235] de la propia fuente; alcance P[128]–P[131]; T[21] | Nota en SR-3; sin despliegue ni pago real afirmados |
| SR-4 (P[236]) | T5 Seguridad / control de accesos | P[217] de la propia fuente; D-42 controles constatados por lectura, con brechas residuales abiertas (incluidos RS-09…RS-12) y sin corroboración; batería D-40 bloqueada 0/7; ISO/IEC 27001:2022 (International Organization for Standardization, 2022) citado sin afirmar conformidad | Nota acotada en SR-4; prohibidas «cumple ISO/IEC 27001» y «es seguro» |
| SR-5 (P[237]) | T2 Metas medidas | D-12 OBJ 1/2/3 como metas (≥30 %/10 solicitudes; ≥6 casos 100 % críticos; ≤3 s y ≥4/5, mín. 5 usuarios): ninguna con medición ejecutada en la corrida; heurísticas de Nielsen (1994) no equivalen a la medición ≥4/5 | Nota en SR-5 rotulada «meta/afirmación de la fuente, no resultado evidenciado por el curso» |
| (sin piezas fuente) | T4 Ceremonias / T7 Asistente | D-28 actas como registro documental condensado 2026-12-10, sin sesiones afirmadas ni tarjetas Terminado; D-20/D-37 HU-44/HU-45 | El estado se recoge en C1/C2/C3; chat con DeepSeek + respaldo local, escalamiento, feedback, analytics solo ADMIN, rate limit e historial persistente (D-34/D-39/D-42). |

Regla de oro aplicada: el texto de la fuente nunca se reescribe en silencio; las conclusiones y recomendaciones nuevas se rotulan como redacción del curso y las correcciones de estado viven en las notas rotuladas.

### 6.4. Bibliografía actual de la fuente: qué se conservó y qué se retiró

La lista actual relevada y clasificada vive en `_fuentes` §E: **0 entradas** (sin epígrafe, sin tabla de referencias y con `referencias` sin una sola coincidencia en el cuerpo). Por tanto se conservó **0** y se retiró **0** (no había referencias de librerías que retirar; la falta «no solo documentación de librerías» se satisface construyendo la lista de la §5 desde cero con fuentes académicas/de estándar verificadas). Los dos documentos técnicos condicionales de la spec (PostgreSQL Documentation y Spring Security Reference) **no entraron** porque no se cumplía la condición (a) de su triple requisito —aparecer en la bibliografía actual transcrita, que fue 0— y así se declara en `_fuentes` §F; añadirlos habría introducido entradas sin cita en la fuente ni necesidad de glosario que los cubra mejor que la lista cerrada. La lista de la §5 queda en 9 referencias núcleo, 0 técnicas conservadas.

### 6.5. Método real y contingencias

Extracción efectivamente ejecutada en la corrida anterior de este entregable (commiteada y vigente): `python -c` con script temporal en la carpeta del entregable usando `zipfile` + `xml.etree.ElementTree` sobre `word/document.xml` (patrón D-30; normalización solo de espacios, patrón D-12), con respaldo de barrido de todas las partes XML del DOCX; los temporales se eliminaron antes del commit y el volcado completo quedó en `_fuentes`, sin tocar en esta corrección. Control: SHA-256 `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68` y 6.382.814 bytes, coincidentes con D-30 §A; 276 párrafos de cuerpo y 23 tablas; footnotes/endnotes vacíos. **Conteo-compuerta confirmado: 0 conclusiones finales, 0 recomendaciones finales, 0 términos de glosario y 0 entradas bibliográficas en el cuerpo**, frente al contenido del JSON («Tres conclusiones, tres recomendaciones, glosario y bibliografía APA 7»). La primera entrega quedó en variante B con DEC-090; por DEC-091 del orquestador esta corrección completa el contenido con 3+3 piezas de redacción nueva del curso 02423 (2026-12-10) derivadas solo de evidencia depositada, conservando §4.8 verbatim como conjunto distinto y la extracción literal intacta; DEC-087…DEC-090 no se reescriben (DEC-090 queda superseded por DEC-091). La lista de la §5 sigue el formato de la 7.ª edición del Publication Manual citado en el encabezado (American Psychological Association, 2020), con correspondencia cita↔referencia verificada en la §6.2 y sin DOI añadido a Fielding y Taylor (2002), cuyo DOI no pudo consignarse a partir de las páginas verificadas.

### 6.6. Registro de actualización (2026-12-15)

- **Fuente actual (solo lectura):** `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760` (84 archivos tracked, 1 commit), `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544` (58 archivos tracked, 1 commit) y `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (109 archivos tracked, 1 commit); auditoría 2026-12-15, `docs/repos-finales.md` §1–§3.
- **Cambios aplicados:** C1, C3, R1–R3, las notas de estado de SR-2 y SR-4, las filas C1/C3/SR-2/SR-4 y la fila de conclusiones/recomendaciones de §6.1, conforme a D-20/D-34/D-39/D-40/D-41/D-42 actualizados.
- **Sin cambios:** extracción literal del DOCX y sus conteos `P[]`/`T[]` (`_fuentes/` §§A–G, SHA-256 `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68`, 6.382.814 bytes, 276 párrafos y 23 tablas), §3.2 (SR-1…SR-5), §4 (glosario), §5 (9 referencias APA) y §6.2/§6.4/§6.5.
- **Límites de la verificación:** auditoría por lectura de los repositorios finales; no se ejecutaron pruebas, smoke ni API viva en esta actualización; `tools/chat-eval` (7 casos) apunta por defecto a `https://servitec-api-9ak9.onrender.com`, URL no verificada; los `.env` de los fronts solo se constataron según `docs/repos-finales.md` §2.1–§2.2 (claves `VITE_*` sin secretos). D-13 no tiene manifiesto ni tabla de hashes propios.
- **Procedencia histórica:** el monorepo legado `SERVITEC-Monorepo` (`main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`), la extracción del 2026-12-10 y las pasadas 2026-12-10 de D-40 se conservan solo como procedencia declarada; no describen el estado actual.
