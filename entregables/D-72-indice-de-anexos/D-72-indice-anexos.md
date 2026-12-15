# D-72 — Índice de anexos

| Campo | Valor |
| --- | --- |
| **Entregable** | D-72 — Índice de anexos |
| **Depende de** | D-70 — Informe consolidado (`hecho`) |
| **Carácter** | Documento índice definitorio autónomo en Markdown, depositado en esta carpeta |
| **Manifiesto de verificación** | `_fuentes/D-72-manifiesto-fuentes-inventario.md` |

> **Actualización 2026-12-15 (auditoría de solo lectura de los tres repositorios finales).** Este índice se ha contrastado con los tres repositorios finales congelados (`docs/repos-finales.md` §1: `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760`, `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`, `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`) y con los entregables actualizados de la cola (D-30, D-31, D-32, D-33, D-34, D-35, D-37, D-40, D-50–D-54, D-62, D-63) y con D-70 actualizado (DEC-218/219: fuente MD de 457 líneas, 7 figuras —Figura 1 SVG vigente de D-30 enlazado, Figura 2 PNG histórico del monorepo y Figuras 3–7 capturas históricas 2026-12-10 de D-37—, 10 tablas). La numeración correlativa formal Anexo 1–18, la sub-enumeración `P[]`/`T[]` y la procedencia histórica (Grupo 10, monorepo legado) se conservan intactas; esta actualización es documental y no ejecutó pruebas, smoke, build ni la aplicación. El zip de D-71 sigue siendo el depósito histórico 2026-12-10; su regeneración corresponde a la fila 29 de la cola (`docs/repos-finales.md` §5).

> **Nota de supersesión.** Este índice aplica la numeración correlativa formal y las remisiones definitivas anunciadas en la nota obligada del Anexo B preliminar de D-10/D-70, cuyo texto literal es: «Índice preliminar de D-10. La numeración correlativa formal y las remisiones definitivas corresponden a D-72 tras D-70; no renumerar aquí como si fuera D-72.» Los binarios y la fuente MD de D-70 y el zip de D-71 quedan intactos y conservan internamente el Anexo B preliminar, por lo que una lectura conjunta debe entender el Anexo B de D-70 como índice preliminar histórico y este documento como su capa definitoria vigente.

## 1. Cómo usar este índice con los binarios intactos

Coexisten tres sistemas de cita que no deben confundirse, más la trazabilidad `P[]`/`T[]`:

- **Anexo N correlativo de D-72 (esta tabla definitiva, 1-18):** sistema arábigo único de este índice. Cada número se usa una sola vez, ordenado por categoría: glosario → diagramas → especificaciones → evidencias y capturas → documentación nueva.
- **Figura 1-7 del cuerpo de D-70:** numeración de figuras del informe consolidado. Se remite en tabla aparte (§4) sin renumerarla. Las Figuras 1 y 2 del cuerpo corresponden al artefacto de la fila 2 (D-30): la Figura 1 es el SVG vigente `D-30-arquitectura-repos-finales.svg` enlazado (no incrustado en DOCX/PDF) y la Figura 2 es el PNG histórico `D-30-arquitectura-monorepo.png` incrustado; mismos dueños y dos binarios distintos, sin duplicar número correlativo.
- **Letras A-D estructurales de D-70:** anexos internos del consolidado (A Glosario, B Índice preliminar, C Trazabilidad, D Método). Se tratan en tabla aparte (§3), sin número correlativo, para no mezclar sistemas.
- **`P[]`/`T[]` de trazabilidad:** numeración de barrido de la fuente Grupo 10 (barrido D-10, equivalencia −1 frente a D-13/D-30 declarada en la extracción D-10 y en el Anexo C de D-70). No se renumera ni se convierte.

Procedencia en la tabla definitiva: **F** = transcripción/barrido de la fuente Grupo 10 (con `P[]`/`T[]` declarada) · **C** = redacción nueva del curso 02423 · **R** = remisión a entregable dueño. Estado en el paquete D-71: **INC-D70** = incrustado en los binarios D-70 dentro de `01-Informe/` del zip · **REM** = remitido por ruta en el repo, fuera del zip · **EXT** = solo en la fuente externa.

La columna Estado en el paquete D-71 conserva la codificación INC-D70/REM del zip existente (depósito 2026-12-10, con los binarios históricos de D-70); el D-71 actualizado con el D-70 vigente se regenera en la fila 29 de la cola.

Regla de primera mención: sección de D-70 donde la pieza se invoca sustantivamente por primera vez en el cuerpo (Introducción en adelante); la Nota de alcance, el Índice manual y el propio Anexo B preliminar no cuentan (son aparato de remisión), salvo que se indique «solo allí».

## 2. Tabla definitiva — Anexos 1 a 18

| N.º | Anexo / contenido | Primera mención en D-70 | Ubicación / remisión exacta | Procedencia/tipo | Estado en el paquete D-71 |
| --- | --- | --- | --- | --- | --- |
| 1 | Glosario operativo del curso (8 términos) | Anexo A (antecedente: Nota de alcance, fila Anexos) | Incrustado en `entregables/D-70-informe-consolidado/D-70-informe-consolidado-fuente.md` Anexo A; completo en `entregables/D-13-conclusiones-y-aparato-critico/D-13-conclusiones-aparato-critico.md` §4.2 | C (fuente: 0 términos, P[38] barrido D-10) | INC-D70 + REM a D-13 |
| 2 | Arquitectura de los tres repositorios finales y figuras (D-30) | §2.5 «Arquitectura (D-30)» (desarrollo en §3.1; Figuras 1–2) | `entregables/D-30-documento-de-arquitectura/D-30-arquitectura-monorepo.md` (nombre histórico conservado) y `_evidencias/D-30-arquitectura-repos-finales.svg`, `_evidencias/D-30-despliegue-docker-render.svg` (vigentes) y `_evidencias/D-30-arquitectura-monorepo.png` (histórica); extracción `_fuentes/D-30-extraccion-capitulo-4.md` y manifiesto `_fuentes/D-30-manifiesto-repos-finales.md` | F (Figura 1 fuente, caption P[217]) + C/R (actualizado 2026-12-15 contra los repos finales; PNG del monorepo solo procedencia histórica) | INC-D70 como Figura 1 (SVG enlazado, no incrustado) y Figura 2 (PNG histórico) del cuerpo + REM |
| 3 | Modelo de datos: diagrama entidad-relación (D-31) | §2.5 «Datos (D-31, D-32, D-33)» | `entregables/D-31-modelo-de-datos/D-31-modelo-datos.drawio` y `D-31-modelo-datos.md` | C/R (derivado del DDL de D-33 V1–V5 y de la entidad ChatMessage; 10 tablas/57 campos en runtime; chat_messages creada por Hibernate, no por Flyway) | REM |
| 4 | Diccionario de datos físico (D-32) | §2.5 «Datos» | `entregables/D-32-diccionario-de-datos/D-32-diccionario-de-datos.xlsx` y `D-32-diccionario-datos.md` (10 tablas/57 campos en runtime) | C/R (10 tablas/57 campos en runtime) | REM |
| 5 | Scripts SQL de esquema y semillas (D-33): 9 archivos V1-V5 + R__01-R__04 | §2.5 «Datos» | `entregables/D-33-scripts-de-base-de-datos/D-33-manifiesto-scripts-sql.md` y los 9 `.sql` allí listados: `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `V5__chat_feedback.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql` (V5 solo ALTER TABLE IF EXISTS chat_messages; chat_messages no la crea Flyway (la crea Hibernate con ddl-auto=update); semillas R__01–R__04 byte-idénticas sin cambios) | R (actualizado 2026-12-15 contra Servitec-api/db/migrations/) | REM |
| 6 | Especificación de API OpenAPI (D-34): YAML + documento + 3 capturas Swagger | §2.5 «API (D-34)» | `entregables/D-34-especificacion-de-api/D-34-openapi.yaml`, `D-34-especificacion-api-rest.md`, `_evidencias/D-34-swagger-ui-01.png` a `-03.png` | C/R (auditado contra los repos finales 2026-12-15; 32 operaciones en 6 controladores (Chat 8); las 3 capturas Swagger de _evidencias/ son de la versión anterior de 29 operaciones y no se regeneraron) | REM (Swagger solo remitido, sin figura nueva) |
| 7 | Evidencias visuales del sistema de la fuente Grupo 10: Evidencia 1-15 (bloque único, sub-enumerado) | Solo Nota de alcance + Anexo B/C (sin sección propia en el cuerpo) | `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx`, «ANEXO COMPLEMENTARIO — EVIDENCIAS VISUALES DEL SISTEMA» P[239], intro P[240], Evidencias con `P[]` de inicio P[242], P[244], P[246], P[248], P[251], P[253], P[256], P[258], P[261], P[263], P[266], P[268], P[271], P[273], P[276] (barrido D-10; equivalencia −1 declarada, sin convertir) | F | EXT (no copiado; no está en el zip) |
| 8 | Capturas de interfaz/prototipos P01-P10 (D-35): 10 PNG | §2.5 «Prototipos (D-35)» | `entregables/D-35-prototipos-de-interfaz/_evidencias/` (10 PNG: `D-35-02-dashboard-admin.png`, `D-35-03-catalogo-inventario.png`, `D-35-04-usuarios-roles.png`, `D-35-05-agenda-citas.png`, `D-35-06-login-admin.png`, `D-35-07-catalogo-combos.png`, `D-35-08-formulario-cita.png`, `D-35-09-ubicacion-local.png`, `D-35-10-delivery.png`, `D-35-11-modelo-negocio.png`) + manifiesto `_fuentes/D-35-manifiesto-capturas.md` (capturas del depósito histórico 2026-12-10, versión previa no recapturada contra los HEADs finales (D-35 actualizado)); el sufijo numérico del archivo (02-11) no es el código P01-P10, el mapeo vive en el manifiesto de D-35 | R | REM (5 de ellas incrustadas en D-70 actualizado como Figuras 3–7 vía copias D-37; ver fila 9 y §4) |
| 9 | Copia saneada de usuarios/roles P-05 (D-37) — **única** que D-70 usa de usuarios | §3.4, Figura 7 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-04-usuarios-roles.png` (solo esta ruta; jamás el original D-35, que contiene correo personal real) | C (saneamiento del curso) | INC-D70 como Figura 7 (captura histórica 2026-12-10; pie declara versión previa no recapturada y datos demo @servitec.pe sin difuminar) |
| 10 | Capturas de ceremonias y tablero Trello (D-28): 10 PNG + actas | §3.2 (tablero y ceremonias D-28) | `entregables/D-28-evidencia-de-ceremonias/D-28-actas-review-retrospectiva.md` y `_evidencias/` (10 PNG `D-28-01-tablero-completo.png` a `D-28-10-hu44-excepcion-sprint4.png`) | C/R (registro documental condensado; sin sesiones afirmadas) | REM |
| 11 | Evidencias del intento de ejecución de la batería (D-40): 9 txt | §3.3 «Pruebas» | `entregables/D-40-reporte-de-ejecucion/D-40-reporte-ejecucion.md`, `_evidencias/` (01 a 07, 09-smoke y 10-corrida-servitec-api-2026-12-15; sin 08), `_fuentes/D-40-manifiesto-ejecucion.md` | C/R (3.ª pasada 2026-12-15 bloqueada 0/7 por autenticación PostgreSQL; histórico 2026-12-10 missing table [chat_messages]) | REM |
| 12 | Diseño del asistente (D-50) | §2.5 actualización D-70 «Asistente: diseño e integración» | `entregables/D-50-diseno-del-asistente/D-50-diseno-asistente.md` y manifiesto `_fuentes/D-50-manifiesto-fuentes-inventario.md` | C/R (actualizado 2026-12-15: 8 ops chat, rate limit 20/min y 300/día→429, feedback, escalamiento, analytics ADMIN, DeepSeek + respaldo local, E-03 vigente) | REM |
| 13 | Integración del asistente con la API (D-51) | §2.5 actualización D-70 | `entregables/D-51-integracion-con-la-api/D-51-integracion-api.md` y manifiesto `_fuentes/D-51-manifiesto-fuentes-inventario.md` | C/R (mapa real front/admin y 8 ops chat) | REM |
| 14 | JSON de configuración del skill (D-52) | §2.5 actualización D-70 «Skill, evidencia y guiones» | `entregables/D-52-json-del-skill/D-52-skill-asistente.json` + manifiesto `_fuentes/D-52-manifiesto-fuentes-inventario.md` | C (construido desde D-50/D-34/D-51, no exportado de consola; actualizado 2026-12-15 con proveedor/modelo/URL actuales) | REM |
| 15 | Evidencia de funcionamiento del asistente (D-53): documento índice, **sin** capturas del bot ni video (0/0 al 2026-12-15) | §2.5 actualización D-70 | `entregables/D-53-evidencia-de-funcionamiento/D-53-evidencia-funcionamiento.md` y manifiesto `_fuentes/D-53-manifiesto-fuentes-inventario.md` | C/R (tools/chat-eval 7 casos no ejecutado con URL de Render no verificada) | REM |
| 16 | Guión y pruebas del bot (D-54): 16 casos G-01 a G-16 (10 diálogos G-01..G-10 + 6 casos nuevos G-11..G-16), no ejecutados en vivo; constancia de unitario aislado ChatRateLimitServiceTest | §2.5 actualización D-70 | `entregables/D-54-guion-y-pruebas-del-bot/D-54-guion-pruebas-bot.md` y manifiesto `_fuentes/D-54-manifiesto-fuentes-inventario.md` | C/R | REM |
| 17 | Guión del video de respaldo (D-62): guion plano a plano de 13 planos + título/cierre, **sin video** depositado al 2026-12-15 | §3.4 actualización D-70 «Video de respaldo» | `entregables/D-62-video-de-respaldo/D-62-guion-video-respaldo.md` y manifiesto `_fuentes/D-62-manifiesto-fuentes-inventario.md` | C/R | REM |
| 18 | Datos de demostración (D-63): relato + SQL no ejecutado en esta corrida; semillas R__01–R__04 sin cambios | §3.4 actualización D-70 «Datos de demostración» | `entregables/D-63-datos-de-demostracion/D-63-relato-demo.md`, `D-63-carga-demo.sql` y manifiesto `_fuentes/D-63-manifiesto-fuentes-inventario.md` | C/R | REM |

### Sub-enumeración de la fila 7 — Evidencia 1-15 ↔ `P[]` de inicio (barrido D-10)

Límite declarado: pies no transcritos en las extracciones depositadas; no se describe ninguna imagen. Solo consta el número de evidencia y su `P[]` de inicio, según la extracción D-10 §E.

| Evidencia | `P[]` de inicio constatado |
| --- | --- |
| 1 | P[242] |
| 2 | P[244] |
| 3 | P[246] |
| 4 | P[248] |
| 5 | P[251] |
| 6 | P[253] |
| 7 | P[256] |
| 8 | P[258] |
| 9 | P[261] |
| 10 | P[263] |
| 11 | P[266] |
| 12 | P[268] |
| 13 | P[271] |
| 14 | P[273] |
| 15 | P[276] |

Encabezado del bloque fuente: P[239] «ANEXO COMPLEMENTARIO — EVIDENCIAS VISUALES DEL SISTEMA»; introductorio P[240] constatado en la extracción D-10 §E. Equivalencia −1 frente a D-13/D-30 enunciada en bloque, sin convertir cifras.

## 3. Tabla aparte — Anexos estructurales de D-70 (letras intactas, sin correlativos)

| Letra | Anexo estructural de D-70 | Ubicación en la fuente MD de D-70 | Relación con este índice |
| --- | --- | --- | --- |
| A | Glosario operativo | Líneas 364–377 | Remite fila 1 |
| B | Índice preliminar anexos | Líneas 379–392 (nota obligada en 392) | Superseded por D-72; conservado intacto binarios |
| C | Mapa trazabilidad | Líneas 394–437 (filas propias D-70 435–437) | Sistema P[]/T[] intacto |
| D | Método elaboración D-10 + subsección «Actualización D-70» | Líneas 439–451 (subsección 449–451) | Sin correlativo |

## 4. Tabla aparte — Figuras y tablas del cuerpo de D-70 (remitidas, sin renumerar)

| Figura del cuerpo | Sección en D-70 | Origen exacto | Código |
| --- | --- | --- | --- |
| Figura 1 | §3.1 | `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-repos-finales.svg` (enlazada no incrustada DOCX/PDF) | Vigente 2026-12-15; coincide fila 2 |
| Figura 2 | §3.1 | `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-monorepo.png` (histórica) | P[216]–P[217] caption P[217]; procedencia histórica; coincide fila 2 |
| Figura 3 | §3.4 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-07-catalogo-combos.png` | P-06 |
| Figura 4 | §3.4 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-08-formulario-cita.png` | P-07 |
| Figura 5 | §3.4 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-05-agenda-citas.png` | P-04 |
| Figura 6 | §3.4 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-03-catalogo-inventario.png` | P-03 |
| Figura 7 | §3.4 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-04-usuarios-roles.png` (saneada) | P-05; coincide fila 9 |

Tablas del cuerpo: la fuente MD de D-70 contiene 10 tablas pipe (manifiesto D-70 §9.4: 9 del depósito previo + tabla vigente de §3.1) y las 23 tablas de la fuente Grupo 10 se enumeran T1-T23 en la extracción D-10 §D. D-72 no crea numeración nueva de tablas.

Advertencia cruzada: Las Figuras 1 y 2 del cuerpo coinciden con el artefacto de la fila 2 (SVG vigente y PNG histórico de D-30, dos sistemas de cita; no duplican número correlativo).

## 5. Alcance, exclusiones y salvedades

**Alcance cerrado.** Este índice expande fielmente el Anexo B preliminar (filas 1-7 en D-10, 1-8 en D-70) hasta las filas definitivas 1-18: la preliminar 6 se desdobla en D-30/D-31/D-32/D-33/D-34, la preliminar 8 en siete documentos (D-50, D-51, D-52, D-53, D-54, D-62, D-63) y la copia saneada D-37 se separa como fila 9. Quedan fuera como filas correlativas los demás entregables citados en el cuerpo (p. ej. D-39 plan de pruebas, D-41 CI, D-42 seguridad, D-36/D-38): el Anexo B preliminar nunca los incluyó como anexos. El manual D-37 completo no es fila: solo su copia saneada (fila 9), porque es la única pieza D-37 incrustada en D-70.

**Salvedades de estado que afectan a filas** (sin reabrirlas): D-40 con 3.ª pasada 2026-12-15 bloqueada 0/7 por autenticación PostgreSQL y 9 txt (fila 11); D-53 sin capturas del bot ni video y tools/chat-eval 7 casos no ejecutado con URL Render no verificada (fila 15); D-62 es guion de 13 planos sin video depositado (fila 17); D-63 con SQL no ejecutado y semillas sin cambios (fila 18); reauditoría D-20 2026-12-15: 44 HU hechas en código (HU-44 con observación E-03 vigente) y HU-45 parcial, con D-27 manteniendo 111/106/109/0 y excepción histórica; fila 16 con 16 casos G-01..G-16 no ejecutados. Ninguna fila afirma contenidos de imágenes o archivos más allá de ruta, conteo y lo que su manifiesto dueño ya declara; en especial, no se describe ninguna de las 15 evidencias fuente (fila 7).

**Verificación.** Globs con literales y conteos, hashes pre/post de D-70/D-71, barridos y conteos de filas constan en `_fuentes/D-72-manifiesto-fuentes-inventario.md` (§§1–8 históricos del depósito 2026-12-10 y §9 de la actualización 2026-12-15).
