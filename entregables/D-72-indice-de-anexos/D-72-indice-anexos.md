# D-72 — Índice de anexos

| Campo | Valor |
| --- | --- |
| **Entregable** | D-72 — Índice de anexos |
| **Depende de** | D-70 — Informe consolidado (`hecho`) |
| **Carácter** | Documento índice definitorio autónomo en Markdown, depositado en esta carpeta |
| **Manifiesto de verificación** | `_fuentes/D-72-manifiesto-fuentes-inventario.md` |

> **Nota de supersesión.** Este índice aplica la numeración correlativa formal y las remisiones definitivas anunciadas en la nota obligada del Anexo B preliminar de D-10/D-70, cuyo texto literal es: «Índice preliminar de D-10. La numeración correlativa formal y las remisiones definitivas corresponden a D-72 tras D-70; no renumerar aquí como si fuera D-72.» Los binarios y la fuente MD de D-70 y el zip de D-71 quedan intactos y conservan internamente el Anexo B preliminar, por lo que una lectura conjunta debe entender el Anexo B de D-70 como índice preliminar histórico y este documento como su capa definitoria vigente.

## 1. Cómo usar este índice con los binarios intactos

Coexisten tres sistemas de cita que no deben confundirse, más la trazabilidad `P[]`/`T[]`:

- **Anexo N correlativo de D-72 (esta tabla definitiva, 1-18):** sistema arábigo único de este índice. Cada número se usa una sola vez, ordenado por categoría: glosario → diagramas → especificaciones → evidencias y capturas → documentación nueva.
- **Figura 1-6 del cuerpo de D-70:** numeración de figuras del informe consolidado. Se remite en tabla aparte (§4) sin renumerarla. La Figura 1 del cuerpo coincide con el artefacto de la fila 2 (mismo PNG, dos sistemas de cita; no duplica número correlativo).
- **Letras A-D estructurales de D-70:** anexos internos del consolidado (A Glosario, B Índice preliminar, C Trazabilidad, D Método). Se tratan en tabla aparte (§3), sin número correlativo, para no mezclar sistemas.
- **`P[]`/`T[]` de trazabilidad:** numeración de barrido de la fuente Grupo 10 (barrido D-10, equivalencia −1 frente a D-13/D-30 declarada en la extracción D-10 y en el Anexo C de D-70). No se renumera ni se convierte.

Procedencia en la tabla definitiva: **F** = transcripción/barrido de la fuente Grupo 10 (con `P[]`/`T[]` declarada) · **C** = redacción nueva del curso 02423 · **R** = remisión a entregable dueño. Estado en el paquete D-71: **INC-D70** = incrustado en los binarios D-70 dentro de `01-Informe/` del zip · **REM** = remitido por ruta en el repo, fuera del zip · **EXT** = solo en la fuente externa.

Regla de primera mención: sección de D-70 donde la pieza se invoca sustantivamente por primera vez en el cuerpo (Introducción en adelante); la Nota de alcance, el Índice manual y el propio Anexo B preliminar no cuentan (son aparato de remisión), salvo que se indique «solo allí».

## 2. Tabla definitiva — Anexos 1 a 18

| N.º | Anexo / contenido | Primera mención en D-70 | Ubicación / remisión exacta | Procedencia/tipo | Estado en el paquete D-71 |
| --- | --- | --- | --- | --- | --- |
| 1 | Glosario operativo del curso (8 términos) | Anexo A (antecedente: Nota de alcance, fila Anexos) | Incrustado en `entregables/D-70-informe-consolidado/D-70-informe-consolidado-fuente.md` Anexo A; completo en `entregables/D-13-conclusiones-y-aparato-critico/D-13-conclusiones-aparato-critico.md` §4.2 | C (fuente: 0 términos, P[38] barrido D-10) | INC-D70 + REM a D-13 |
| 2 | Arquitectura del monorepositorio e infografía (D-30) | §2.5 «Arquitectura (D-30)» (desarrollo en §3.1) | `entregables/D-30-documento-de-arquitectura/D-30-arquitectura-monorepo.md` y `_evidencias/D-30-arquitectura-monorepo.png`; extracción `_fuentes/D-30-extraccion-capitulo-4.md` | F (Figura 1 fuente, caption P[217]) + C/R | INC-D70 como Figura 1 del cuerpo + REM |
| 3 | Modelo de datos: diagrama entidad-relación (D-31) | §2.5 «Datos (D-31, D-32, D-33)» | `entregables/D-31-modelo-de-datos/D-31-modelo-datos.drawio` y `D-31-modelo-datos.md` | C/R (derivado del DDL de D-33) | REM |
| 4 | Diccionario de datos físico (D-32) | §2.5 «Datos» | `entregables/D-32-diccionario-de-datos/D-32-diccionario-de-datos.xlsx` y `D-32-diccionario-datos.md` | C/R | REM |
| 5 | Scripts SQL de esquema y semillas (D-33): 8 archivos V1-V4 + R__01-R__04 | §2.5 «Datos» | `entregables/D-33-scripts-de-base-de-datos/D-33-manifiesto-scripts-sql.md` y los 8 `.sql` allí listados: `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql` | R | REM |
| 6 | Especificación de API OpenAPI (D-34): YAML + documento + 3 capturas Swagger | §2.5 «API (D-34)» | `entregables/D-34-especificacion-de-api/D-34-openapi.yaml`, `D-34-especificacion-api-rest.md`, `_evidencias/D-34-swagger-ui-01.png` a `-03.png` | C/R (auditado contra monorepo) | REM (Swagger solo remitido, sin figura nueva) |
| 7 | Evidencias visuales del sistema de la fuente Grupo 10: Evidencia 1-15 (bloque único, sub-enumerado) | Solo Nota de alcance + Anexo C (sin sección propia en el cuerpo) | `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx`, «ANEXO COMPLEMENTARIO — EVIDENCIAS VISUALES DEL SISTEMA» P[239], intro P[240], Evidencias con `P[]` de inicio P[242], P[244], P[246], P[248], P[251], P[253], P[256], P[258], P[261], P[263], P[266], P[268], P[271], P[273], P[276] (barrido D-10; equivalencia −1 declarada, sin convertir) | F | EXT (no copiado; no está en el zip) |
| 8 | Capturas de interfaz/prototipos P01-P10 (D-35): 10 PNG | §2.5 «Prototipos (D-35)» | `entregables/D-35-prototipos-de-interfaz/_evidencias/` (10 PNG: `D-35-02-dashboard-admin.png`, `D-35-03-catalogo-inventario.png`, `D-35-04-usuarios-roles.png`, `D-35-05-agenda-citas.png`, `D-35-06-login-admin.png`, `D-35-07-catalogo-combos.png`, `D-35-08-formulario-cita.png`, `D-35-09-ubicacion-local.png`, `D-35-10-delivery.png`, `D-35-11-modelo-negocio.png`) + manifiesto `_fuentes/D-35-manifiesto-capturas.md`; el sufijo numérico del archivo (02-11) no es el código P01-P10, el mapeo vive en el manifiesto de D-35 | R | REM (5 de ellas incrustadas en D-70 como Figuras 2-6 vía copias D-37; ver fila 9 y §4) |
| 9 | Copia saneada de usuarios/roles P-05 (D-37) — **única** que D-70 usa de usuarios | §3.4, Figura 6 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-04-usuarios-roles.png` (solo esta ruta; jamás el original D-35, que contiene correo personal real) | C (saneamiento del curso) | INC-D70 como Figura 6 |
| 10 | Capturas de ceremonias y tablero Trello (D-28): 10 PNG + actas | §3.2 (tablero y ceremonias D-28) | `entregables/D-28-evidencia-de-ceremonias/D-28-actas-review-retrospectiva.md` y `_evidencias/` (10 PNG `D-28-01-tablero-completo.png` a `D-28-10-hu44-excepcion-sprint4.png`) | C/R (registro documental condensado; sin sesiones afirmadas) | REM |
| 11 | Evidencias del intento de ejecución de la batería (D-40): 8 txt | §3.3 «Pruebas» | `entregables/D-40-reporte-de-ejecucion/D-40-reporte-ejecucion.md`, `_evidencias/` (01 a 07 y 09-smoke; sin 08), `_fuentes/D-40-manifiesto-ejecucion.md` | C/R (bloqueo 0/7) | REM |
| 12 | Diseño del asistente (D-50) | §2.5 actualización D-70 «Asistente: diseño e integración» | `entregables/D-50-diseno-del-asistente/D-50-diseno-asistente.md` | C/R | REM |
| 13 | Integración del asistente con la API (D-51) | §2.5 actualización D-70 | `entregables/D-51-integracion-con-la-api/D-51-integracion-api.md` | C/R | REM |
| 14 | JSON de configuración del skill (D-52) | §2.5 actualización D-70 «Skill, evidencia y guiones» | `entregables/D-52-json-del-skill/D-52-skill-asistente.json` + su manifiesto en `_fuentes/` | C (construido desde D-50/D-34/D-51, no exportado de consola) | REM |
| 15 | Evidencia de funcionamiento del asistente (D-53): documento índice, **sin** capturas del bot ni video | §2.5 actualización D-70 | `entregables/D-53-evidencia-de-funcionamiento/D-53-evidencia-funcionamiento.md` | C/R | REM |
| 16 | Guión y pruebas del bot (D-54): diálogos G-01 a G-10, no ejecutados en vivo | §2.5 actualización D-70 | `entregables/D-54-guion-y-pruebas-del-bot/D-54-guion-pruebas-bot.md` | C/R | REM |
| 17 | Guión del video de respaldo (D-62): guion plano a plano, **sin video** depositado | §3.4 actualización D-70 «Video de respaldo» | `entregables/D-62-video-de-respaldo/D-62-guion-video-respaldo.md` | C/R | REM |
| 18 | Datos de demostración (D-63): relato + SQL no ejecutado en su corrida | §3.4 actualización D-70 «Datos de demostración» | `entregables/D-63-datos-de-demostracion/D-63-relato-demo.md` y `D-63-carga-demo.sql` | C/R | REM |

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
| A | Glosario operativo | Líneas 337-350 | Remite a la fila 1 |
| B | Índice preliminar de anexos | Líneas 352-365 | **Superseded por este documento D-72**; conservado intacto dentro de los binarios |
| C | Mapa de trazabilidad | Líneas 367-410 (con filas propias D-70 en 408-410) | Sistema `P[]`/`T[]` intacto |
| D | Método de elaboración de D-10 + subsección «Actualización D-70» | Líneas 412-423 | Sin correlativo |

## 4. Tabla aparte — Figuras y tablas del cuerpo de D-70 (remitidas, sin renumerar)

| Figura del cuerpo | Sección en D-70 | Origen exacto | Código |
| --- | --- | --- | --- |
| Figura 1 | §3.1 | `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-monorepo.png` (fuente caption P[217]) | Coincide con la fila 2 |
| Figura 2 | §3.4 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-07-catalogo-combos.png` | P-06 |
| Figura 3 | §3.4 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-08-formulario-cita.png` | P-07 |
| Figura 4 | §3.4 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-05-agenda-citas.png` | P-04 |
| Figura 5 | §3.4 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-03-catalogo-inventario.png` | P-03 |
| Figura 6 | §3.4 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-04-usuarios-roles.png` (saneada) | P-05; coincide con la fila 9 |

Tablas del cuerpo: la fuente MD de D-70 contiene 9 tablas pipe (manifiesto D-70 §3) y las 23 tablas de la fuente Grupo 10 se enumeran T1-T23 en la extracción D-10 §D. D-72 no crea numeración nueva de tablas.

Advertencia cruzada: la Figura 1 del cuerpo coincide con el artefacto de la fila 2 (mismo PNG, dos sistemas de cita; no duplica número correlativo).

## 5. Alcance, exclusiones y salvedades

**Alcance cerrado.** Este índice expande fielmente el Anexo B preliminar (filas 1-7 en D-10, 1-8 en D-70) hasta las filas definitivas 1-18: la preliminar 6 se desdobla en D-30/D-31/D-32/D-33/D-34, la preliminar 8 en siete documentos (D-50, D-51, D-52, D-53, D-54, D-62, D-63) y la copia saneada D-37 se separa como fila 9. Quedan fuera como filas correlativas los demás entregables citados en el cuerpo (p. ej. D-39 plan de pruebas, D-41 CI, D-42 seguridad, D-36/D-38): el Anexo B preliminar nunca los incluyó como anexos. El manual D-37 completo no es fila: solo su copia saneada (fila 9), porque es la única pieza D-37 incrustada en D-70.

**Salvedades de estado que afectan a filas** (sin reabrirlas): D-40 con bloqueo 0/7 (fila 11); D-53 sin capturas del bot ni video (fila 15); D-62 es guion plano a plano sin video depositado (fila 17); D-63 con SQL no ejecutado en su corrida (fila 18); HU-44/HU-45 solo en la medida ya declarada por D-27/D-70. Ninguna fila afirma contenidos de imágenes o archivos más allá de ruta, conteo y lo que su manifiesto dueño ya declara; en especial, no se describe ninguna de las 15 evidencias fuente (fila 7).

**Verificación.** Globs con literales y conteos, hashes pre/post de D-70/D-71, barridos y conteos de filas constan en `_fuentes/D-72-manifiesto-fuentes-inventario.md`.
