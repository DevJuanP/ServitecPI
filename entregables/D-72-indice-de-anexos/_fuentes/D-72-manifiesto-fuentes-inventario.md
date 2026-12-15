# D-72 — Manifiesto de fuentes e inventario de verificación

Manifiesto de verificación del documento `entregables/D-72-indice-de-anexos/D-72-indice-anexos.md`. Registra sondas, globs con literales, hashes de no-interferencia de D-70/D-71, barridos y conteos.

> **Actualización 2026-12-15.** Las §§1–8 se conservan como procedencia histórica del depósito 2026-12-10; la verificación vigente y los hashes recalculados constan en §9. Fecha de auditoría: 2026-12-15; pines `docs/repos-finales.md` §1: `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760`, `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`, `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`.

## 1. Compuerta de rama y denegaciones

- `.git/HEAD` leído: `ref: refs/heads/entregable/D-72-indice-de-anexos`. Compuerta superada.
- Literal de denegación constatado en esta corrida: un intento de shell con redirección hacia temporal, para volcar el PDF por blob, devolvió `Permission denied: shell`. Contingencia aplicada en ese orden: comando simple alternativo con `python -c` (lectura del blob vía `git cat-file -p` desde Python), que sí devolvió el hash. No se afirma como ejecutado lo denegado y no se reintentó en bucle. Esta denegación constatada habilita DEC-161.
- Resto de comandos de esta corrida: simples, de uno en uno, sin encadenar.

## 2. Relecturas de control

- Ficha generada D-72 (`D-72-indice-de-anexos.md`, 52 líneas; estado parcial línea 5; depende de D-70 línea 37; sin dependientes línea 41).
- `data-entregables.json` líneas 650-664: D-72 `parcial`, `contenido` = «Glosario, diagramas y especificaciones con numeración correlativa.», `donde` previo = «Quince evidencias listadas en el informe.», `falta` previo = «Renumerar todo de forma correlativa y añadir remisiones.», `dependeDe: [D-70]`, `destino: entregables/D-72-indice-de-anexos/`.
- Anexo B de D-10 (líneas 304-316) y de D-70 (líneas 352-365, nota obligada línea 365).
- Extracción D-10 §E (línea 92: 15 evidencias con sus `P[]` de inicio), §C-D y línea 9 (equivalencia −1).
- D-13 §4.1-4.2 (líneas 91-106: 0 términos en la fuente; 8 términos del curso).
- Manifiesto D-70 §§3 y 5; manifiesto D-71 §2 (líneas 20-23) y §4 (línea 69 del zip).
- `AGENTS.md` completo (líneas 7-25: carpeta por entregable, JSON primero, regeneración).

## 3. Globs de verificación ejecutados (uno por comando, con literal)

- `entregables/D-30-documento-de-arquitectura/**/*` = 4 archivos: `D-30-arquitectura-monorepo.md`, `_evidencias/D-30-arquitectura-monorepo.png`, `_fuentes/D-30-extraccion-capitulo-4.md` y la ficha `D-30-documento-de-arquitectura.md`. Consta.
- `entregables/D-31-modelo-de-datos/**/*` = 3 archivos: `D-31-modelo-datos.drawio`, `D-31-modelo-datos.md` y la ficha `D-31-modelo-de-datos.md`. Consta.
- `entregables/D-32-diccionario-de-datos/**/*` = 3 archivos: `D-32-diccionario-de-datos.xlsx`, `D-32-diccionario-datos.md` y la ficha `D-32-diccionario-de-datos.md`. Consta.
- `entregables/D-33-scripts-de-base-de-datos/**/*` = 10 archivos: manifiesto `D-33-manifiesto-scripts-sql.md`, ficha y 8 SQL (`V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql`). Consta.
- `entregables/D-34-especificacion-de-api/**/*` = 6 archivos: `D-34-openapi.yaml`, `D-34-especificacion-api-rest.md`, `_evidencias/D-34-swagger-ui-01.png`, `-02.png`, `-03.png` y la ficha. Consta.
- `entregables/D-35-prototipos-de-interfaz/_evidencias/*` = 10 PNG (`D-35-02` a `D-35-11` según lista de la fila 8 del documento). Consta, conteo 10.
- `entregables/D-28-evidencia-de-ceremonias/**/*` = acta `D-28-actas-review-retrospectiva.md`, ficha, verificación en `_fuentes/` y 10 PNG en `_evidencias/` (`D-28-01-tablero-completo.png` a `D-28-10-hu44-excepcion-sprint4.png`). Consta, conteo PNG 10.
- `entregables/D-40-reporte-de-ejecucion/**/*` = reporte, ficha, manifiesto en `_fuentes/` y 8 txt en `_evidencias/` (01 a 07 y 09-smoke; no existe 08 en el glob). Consta, conteo txt 8.
- `entregables/D-37-manual-de-usuario/_evidencias/D-37-04-usuarios-roles.png` = existe (copia saneada). Consta.
- Documentos D-50/D-51/D-52/D-53/D-54/D-62/D-63 citados en la tabla definitiva: todos existen por comprobación ruta a ruta (`D-50-diseno-asistente.md`, `D-51-integracion-api.md`, `D-52-skill-asistente.json`, `D-53-evidencia-funcionamiento.md`, `D-54-guion-pruebas-bot.md`, `D-62-guion-video-respaldo.md`, `D-63-relato-demo.md`, `D-63-carga-demo.sql`). Consta ninguno «no constatado en esta corrida».
- Fuente externa `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` = existe. `assets/servitec/01-arquitectura-monorepo.png` = existe. Consta.

Ninguna ruta de la tabla definitiva quedó marcada «no constatado en esta corrida».

## 4. Hashes pre-cierre de no-interferencia (D-70/D-71 intactos)

Recomputados antes de escribir nada (la fuente MD cuadró, por lo que no hubo bloqueo):

| Pieza | Esperado | Recomputado pre-cierre | Resultado |
| --- | --- | --- | --- |
| MD fuente D-70 `D-70-informe-consolidado-fuente.md` | `001222f7fa418b593db59d48ebad2ca60c8b6a655d67e1d1657da5831635acb0` (64422 B) | `001222f7fa418b593db59d48ebad2ca60c8b6a655d67e1d1657da5831635acb0` (64422 B) | Cuadra |
| DOCX D-70 | `dc485858b342e634024c037acff7c3a1660d3ad0c88b8133f873e6ded26f0b22` (3215592 B) | `dc485858b342e634024c037acff7c3a1660d3ad0c88b8133f873e6ded26f0b22` (3215592 B) | Cuadra |
| PDF D-70 por blob de HEAD | `9b2fc957c7a3cfa4ff69e85aa7fb463c9420f140afd4465e2ae4ad2d170cc7fc` (3288962 B) | `9b2fc957c7a3cfa4ff69e85aa7fb463c9420f140afd4465e2ae4ad2d170cc7fc` (3288962 B) | Cuadra el blob de HEAD (nota CRLF de D-71 §2; en disco el PDF difiere por conversión CRLF) |
| Zip D-71 | `94d83da1a57d95091491705ab14ee1536e148dd7ca242d3e5e29659239f33143` (9574680 B) | `94d83da1a57d95091491705ab14ee1536e148dd7ca242d3e5e29659239f33143` (9574680 B) | Cuadra |

## 5. Conteos verificados en el documento principal

- Tabla definitiva: 18 filas, N.º 1-18 sin duplicados ni huecos, en el orden por categorías fijado (glosario → diagramas → especificaciones → evidencias y capturas → documentación nueva).
- Sub-enumeración de la fila 7: Evidencia 1-15 ↔ `P[]` de inicio completa contra la extracción D-10 §E (P[242], P[244], P[246], P[248], P[251], P[253], P[256], P[258], P[261], P[263], P[266], P[268], P[271], P[273], P[276]). Solo número ↔ `P[]` constatado; cero descripciones de imágenes; límite de pies no transcritos declarado.
- Tabla aparte de anexos estructurales A-D (4 filas, sin correlativos) y tabla aparte de Figuras 1-6 (6 filas, sin renumerar). Coincidencia Figura 1 ↔ fila 2 advertida.

## 6. Barridos obligatorios sobre ambos archivos nuevos

Método: búsqueda literal sobre `D-72-indice-anexos.md` y este manifiesto. Resultado: sin coincidencias afirmativas en ninguno de los patrones siguientes.

- Correo personal real del original D-35: no reproducido; la fila 9 remite solo a la ruta saneada D-37, sin incrustar el original.
- Patrón de credenciales con asignación (dos puntos o igual): sin coincidencias; no se transcribe ninguna credencial ni secreto.
- Nombre de variable de secreto de firma de tokens: sin coincidencias.
- Afirmaciones sin negar de bot en funcionamiento, video ya producido, pruebas dadas por superadas, CI ya instalado o despliegue afirmado en producción: sin coincidencias afirmativas; las únicas menciones llevan su negación o salvedad de la fuente (p. ej. «sin capturas del bot ni video», «sin video depositado», «diálogos … no ejecutados en vivo», «bloqueo 0/7»).
- Datos demo visibles por diseño: este índice no incrusta credencial alguna; nada que difuminar ni que citar.

## 7. Regeneración y cierre JSON

- `data-entregables.json` entrada D-72: `estado: parcial → hecho`, `falta: ""`, `donde` con el alcance real del Paso 6 de la spec. `contenido`, `dependeDe` y `destino` intactos; ninguna otra entrada tocada.
- Salidas regeneradas en orden estricto, sin editar fichas ni `index.html` a mano. Literales:
  - `python build.py` → `Generado: index.html`
  - `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (44 completados, 0 iniciados, 0 pendientes)`

## 8. Hashes post-cierre de no-interferencia

- MD fuente D-70: `001222f7fa418b593db59d48ebad2ca60c8b6a655d67e1d1657da5831635acb0` — coincide con §4.
- DOCX D-70: `dc485858b342e634024c037acff7c3a1660d3ad0c88b8133f873e6ded26f0b22` — coincide con §4.
- PDF D-70 por blob de HEAD: `9b2fc957c7a3cfa4ff69e85aa7fb463c9420f140afd4465e2ae4ad2d170cc7fc` (3288962 B) — coincide con §4.
- Zip D-71: `94d83da1a57d95091491705ab14ee1536e148dd7ca242d3e5e29659239f33143` — coincide con §4. Pre-cierre y post-cierre idénticos.
- `git status` / `git diff --name-only`: carpeta D-72 (2 archivos nuevos), `data-entregables.json`, `index.html`, ficha D-72 y `entregables/README.md` regenerados, `docs/decisiones.md`, y una única línea generada por propagación en la ficha de D-70 (`D-70-informe-consolidado.md`: el estado de su dependiente D-72 pasa de parcial a hecho al regenerar). Cero cambios en la fuente MD, DOCX, PDF o zip de D-70/D-71 (hashes intactos arriba) y cero cambios en la carpeta `entregables/D-71-*/`. La única línea bajo `D-70-*/` es esa ficha generada por propagación, no editada a mano ni parte de la cadena de hashes.

## 9. Actualización 2026-12-15 (repos finales y D-70 actualizado)

### 9.1 Pines y método

- Pines congelados según `docs/repos-finales.md` §1: `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760`; `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`; `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`.
- Rama de este repo leída en `.git/HEAD`: `ref: refs/heads/entregable/D-72-indice-de-anexos` (vía `python -c`, ver §9.2).
- Auditoría documental de solo lectura: sin pruebas, smoke, build de la aplicación, SQL, migraciones ni arranque de servicios; sin `.env`, secretos, tokens, BCrypt ni contraseña demo leídos o transcritos; sin tocar `../repos-finales/`.
- Fecha de auditoría: 2026-12-15.

### 9.2 Denegación de shell

- En esta ejecución el shell devolvió literalmente `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}` en los comandos simples `cat .git/HEAD`, `git rev-parse --abbrev-ref HEAD` y `git rev-parse HEAD`; `git status --short --branch` y `git commit` sí respondieron, y `git status` mostró la rama `entregable/D-72-indice-de-anexos`.
- Contingencia aplicada en ese orden, sin bucles: comando simple alternativo y `python -c` uno por vez (lectura de `.git/HEAD` con `python -c` → `ref: refs/heads/entregable/D-72-indice-de-anexos`; globs, mediciones, hashes, validaciones y regeneración con `python -c` o comandos simples). No se afirma como ejecutado lo denegado y no se inventan salidas, validaciones ni hashes. Esta denegación literal habilita DEC-221.

### 9.3 Globs y conteos actuales verificados

- D-72 `entregables/D-72-indice-de-anexos/`: 3 archivos — documento `D-72-indice-anexos.md`, manifiesto `_fuentes/D-72-manifiesto-fuentes-inventario.md` y ficha generada `D-72-indice-de-anexos.md`.
- D-30 `entregables/D-30-documento-de-arquitectura/`: 7 archivos — documento `D-30-arquitectura-monorepo.md` (nombre histórico conservado), ficha `D-30-documento-de-arquitectura.md`, `_evidencias/D-30-arquitectura-repos-finales.svg`, `_evidencias/D-30-despliegue-docker-render.svg` y `_evidencias/D-30-arquitectura-monorepo.png` (histórica), más `_fuentes/D-30-extraccion-capitulo-4.md` y `_fuentes/D-30-manifiesto-repos-finales.md`.
- D-31: 3 archivos (`D-31-modelo-datos.drawio`, `D-31-modelo-datos.md`, ficha). D-32: 3 archivos (`D-32-diccionario-de-datos.xlsx`, `D-32-diccionario-datos.md`, ficha).
- D-33: 11 archivos — manifiesto `D-33-manifiesto-scripts-sql.md`, ficha y 9 SQL (`V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `V5__chat_feedback.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql`).
- D-34: 6 archivos (`D-34-openapi.yaml`, `D-34-especificacion-api-rest.md`, ficha y 3 PNG Swagger en `_evidencias/`). D-35: 13 archivos = documento, ficha, manifiesto `_fuentes/D-35-manifiesto-capturas.md` y 10 PNG en `_evidencias/` (`D-35-02` a `D-35-11`). D-37: 13 archivos = documento, ficha, manifiesto `_fuentes/D-37-manifiesto-capturas.md` y 10 PNG en `_evidencias/` (`D-37-02` a `D-37-11`). D-28: documento de actas, ficha, `_fuentes/D-28-verificacion-trello.md` y 10 PNG en `_evidencias/`. D-40: 12 archivos = reporte, ficha, manifiesto `_fuentes/D-40-manifiesto-ejecucion.md` y 9 txt en `_evidencias/` (`01` a `07`, `09-smoke-contexto.txt` y `10-corrida-servitec-api-2026-12-15.txt`; sin `08`).
- D-50, D-51, D-52, D-53, D-54, D-62 y D-63: cada carpeta contiene su manifiesto `_fuentes/D-5x-manifiesto-fuentes-inventario.md` / `D-62-manifiesto-fuentes-inventario.md` / `D-63-manifiesto-fuentes-inventario.md` (D-63 con 4 archivos: relato, SQL, ficha y manifiesto); D-50–D-54 y D-62 con 3 archivos cada una.
- D-70 fuente `D-70-informe-consolidado-fuente.md`: 457 líneas, 32 encabezados, 10 tablas pipe (separadores `| ---`) y 7 imágenes enlazadas (recomputado por lectura con `python -c` en esta corrida).
- Fuente repos finales verificada: `Servitec-api/db/migrations/` contiene 9 `.sql` + `README.md`; `V5__chat_feedback.sql:1-8` solo ejecuta `ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS feedback, feedback_comentario, feedback_en` (comentario en `:2-4` de que `chat_messages` la crea Hibernate con `ddl-auto=update`, no Flyway); `ChatMessage.java:11-40` con `@Table` e índice `idx_chat_messages_usuario` en `:12-14`, 8 campos y sin FK; `ChatController.java:24,44,71,80,94,103,109,124,133` con 8 operaciones de chat; `docs/repos-finales.md` §1–§3 (32 operaciones en 6 controladores, Chat 8; rate limit 20/min y 300/día→429; 10 tablas/57 campos en runtime; suite de 17 métodos/4 clases no ejecutada; `tools/chat-eval` 7 casos no ejecutado con URL de Render no verificada).

### 9.4 Cambios de referencias en D-72

| Elemento | Antes (depósito 2026-12-10) | Después (actualización 2026-12-15) |
| --- | --- | --- |
| Nota de cabecera | Solo Nota de supersesión | Nueva nota de actualización 2026-12-15 + Nota de supersesión conservada |
| §1 Figuras del cuerpo | «Figura 1-6»; Figura 1 PNG monorepo | «Figura 1-7»; Figuras 1 y 2 = SVG vigente enlazado y PNG histórico de D-30; advertencia D-71 histórico |
| Fila 2 (D-30) | «Arquitectura del monorepositorio e infografía»; solo PNG | «Arquitectura de los tres repositorios finales y figuras»; 2 SVG vigentes + PNG histórico; manifiesto D-30; Figuras 1–2 |
| Fila 5 (D-33) | «8 archivos V1-V4 + R__01-R__04» | «9 archivos V1-V5 + R__01-R__04»; V5__chat_feedback.sql; Hibernate vs Flyway |
| Fila 6 (D-34) | «auditado contra monorepo» | «auditado contra los repos finales 2026-12-15»; 32 ops/6 controladores (Chat 8); Swagger de versión anterior |
| Fila 8 (D-35) | «Figuras 2-6» | «Figuras 3–7 en D-70 actualizado»; capturas históricas 2026-12-10 |
| Fila 9 (D-37) | «Figura 6» | «Figura 7»; captura histórica 2026-12-10 |
| Fila 11 (D-40) | «8 txt»; bloqueo 0/7 | «9 txt» (01–07, 09-smoke y 10-corrida-servitec-api-2026-12-15; sin 08); 3.ª pasada 2026-12-15 0/7 por autenticación PostgreSQL |
| Fila 16 (D-54) | «diálogos G-01 a G-10» | «16 casos G-01 a G-16 (10 diálogos G-01..G-10 + 6 casos G-11..G-16)»; unitario aislado ChatRateLimitServiceTest |
| Filas 3, 4, 12–18 | Referencias sin manifiesto/conteos previos | 10 tablas/57 campos, manifiestos `_fuentes/` de D-50–D-54/D-62/D-63 y salvedades actualizadas |
| §3 Anexos A–D de D-70 | Líneas 337-350, 352-365, 367-410, 412-423 | Líneas 364–377, 379–392 (nota 392), 394–437 (filas propias 435–437) y 439–451 (subsección 449–451) |
| §4 Figuras del cuerpo | 6 figuras | 7 figuras (Figura 1 SVG vigente, Figura 2 PNG histórico, Figuras 3–7 D-37) |
| §4 Tablas del cuerpo | «9 tablas pipe (manifiesto D-70 §3)» | «10 tablas pipe (manifiesto D-70 §9.4)» |
| §5 Salvedades | Bloqueo D-40, D-53, D-62, D-63, HU-44/HU-45 | Salvedades actualizadas 2026-12-15 (D-40 0/7 auth PostgreSQL y 9 txt, D-53 0/0 y chat-eval no ejecutado, D-62 13 planos sin video, D-63 SQL no ejecutado y semillas sin cambios, reauditoría D-20 44 hechas/1 parcial con D-27 111/106/109/0, D-54 16 casos no ejecutados) |
| Anexos 1–18 y `P[]`/`T[]` | Numeración correlativa y Evidencia 1-15 | Conservados sin renumerar |

### 9.5 Hashes de no-interferencia (D-70/D-71)

Recomputados en esta corrida con `python -c` + `hashlib.sha256` sobre disco y sobre el blob de `HEAD` (`git cat-file -p`). Esperados según `_fuentes/D-70-manifiesto-fuentes-inventario.md` §9.4 y el depósito histórico de D-71:

| Pieza | Esperado | Recomputado (disco) | Recomputado (blob HEAD) | Resultado |
| --- | --- | --- | --- | --- |
| MD fuente D-70 `D-70-informe-consolidado-fuente.md` | `19c673f795a5be46cc2ddc7cc1691cd781795ef2831872c78fd0fa80a4d3ba0e` (81 633 B) | `ba1985df131f45c79db4820aef93310bd169051cdacaf78a57d73cdd5c6eb3d6` (82 090 B) | `19c673f795a5be46cc2ddc7cc1691cd781795ef2831872c78fd0fa80a4d3ba0e` (81 633 B) | Cuadra el blob HEAD; el disco difiere por CRLF (`core.autocrlf=true`), declarado sin forzar |
| DOCX D-70 | `14dd1aa9e01e9bc426d5bbba02f52e5dba4fd5647f9b6b07f7746a9d52b7b898` (3 220 729 B) | `14dd1aa9e01e9bc426d5bbba02f52e5dba4fd5647f9b6b07f7746a9d52b7b898` (3 220 729 B) | `14dd1aa9e01e9bc426d5bbba02f52e5dba4fd5647f9b6b07f7746a9d52b7b898` (3 220 729 B) | Cuadra |
| PDF D-70 | `af80138d8d8d12a1a8b584111eee8a30808d37dd444c0a9d79c34f81911af083` (3 294 433 B) | `91aebb6a575fc18e3779723bf91ac9be590a34f07fc248fe6e50908aebd5d9b0` (3 294 999 B) | `af80138d8d8d12a1a8b584111eee8a30808d37dd444c0a9d79c34f81911af083` (3 294 433 B) | Cuadra el blob HEAD; el disco difiere por CRLF, declarado sin forzar |
| Zip D-71 | `94d83da1a57d95091491705ab14ee1536e148dd7ca242d3e5e29659239f33143` (9 574 680 B) | `94d83da1a57d95091491705ab14ee1536e148dd7ca242d3e5e29659239f33143` (9 574 680 B) | `94d83da1a57d95091491705ab14ee1536e148dd7ca242d3e5e29659239f33143` (9 574 680 B) | Cuadra; sin cambios en esta corrida |

### 9.6 D-71 histórico

El zip `entregables/D-71-paquete-de-entrega/D-71-paquete-de-entrega.zip` sigue siendo el depósito histórico 2026-12-10 (9 574 680 B, SHA-256 `94d83da1…33143`); su regeneración con el D-70 vigente corresponde a la fila 29 de la cola (`docs/repos-finales.md` §5). Cero cambios en la carpeta `entregables/D-71-paquete-de-entrega/` en esta corrida. D-72 no afirma que el zip ya contenga el D-70 actualizado.

### 9.7 Barrido de secretos y afirmaciones prohibidas

Barrido regex (insensible a mayúsculas) sobre `D-72-indice-anexos.md` y este manifiesto: correo personal real (dominio gmail) → 0 coincidencias; asignación de contraseña (dos puntos o igual) → 0 coincidencias; afirmaciones de bot en funcionamiento → 0; video ya producido → 0; pruebas dadas por aprobadas → 0; CI ya instalado → 0; despliegue afirmado en producción → 0; nombre de variable de secreto de firma de tokens → 0 coincidencias (no se nombra ni transcribe su valor). Sin valores transcritos. Los datos demo `@servitec.pe` se citan sin difuminar en la fila 9; no se leyó ni transcribió contraseña demo, `.env`, tokens ni hashes BCrypt.

### 9.8 Regeneración y cierre JSON

- `data-entregables.json` entrada D-72: se actualiza solo `donde` con el texto literal de la spec; `estado: hecho`, `falta: ""`, `dependeDe: ["D-70"]`, `destino: entregables/D-72-indice-de-anexos/` intactos; ninguna otra entrada tocada.
- `entregables/generar-entregables.py`: se añade `NOTAS["D-72"]` literal de la spec; validación de sintaxis con `ast.parse` → `syntax ok`; `json.load` de `data-entregables.json` → `44 hecho '' ['D-70'] entregables/D-72-indice-de-anexos/`.
- Salidas regeneradas en orden estricto, sin editar fichas, `entregables/README.md` ni `index.html` a mano. Literales:
  - `python build.py` → `Generado: index.html`
  - `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (44 completados, 0 iniciados, 0 pendientes)`
