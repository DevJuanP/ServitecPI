# D-53 — Manifiesto de fuentes e inventario

- **Entregable:** D-53 — Evidencia de funcionamiento · Bloque 4 · AT3
- **Destino:** `entregables/D-53-evidencia-de-funcionamiento/`
- **Dependencia:** D-51 (`hecho`)
- **Pin normativo N1 (remoto, sin checkout):** `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`
- **Fecha:** 2026-12-10
- **Método:** inventario con herramientas de lectura (un glob/grep por llamada, sin shell compuesto), lectura puntual de la línea `ddl-auto` y de las líneas del seed citadas; sin levantar servicios, sin checkout/fetch/tests en el monorepo y sin copiar código ni imágenes.

> **Procedencia histórica; actualización 2026-12-15 en §§7–11.** Las §§1–6 corresponden a la corrida del 2026-12-10 sobre el monorepo legado (`33a17d8…`/`824491c…`) y se conservan como procedencia histórica; no describen el estado actual. La actualización por auditoría de los tres repositorios finales está en §§7–11 y prevalece sobre las afirmaciones de estado actual de §§1–6.

## 1. Inventario constatado

### 1.1 Videos — 0 en todo el repo

| Patrón glob | Resultado |
|---|---|
| `**/*.mp4` | 0 archivos |
| `**/*.webm` | 0 archivos |
| `**/*.mov` | 0 archivos |
| `**/*.avi` | 0 archivos |
| `**/*.mkv` | 0 archivos |
| `**/*.gif` | 0 archivos |

No hay video alguno que reutilizar ni remitir; no se produjo ninguno en esta corrida.

### 1.2 Evidencias existentes — ninguna es del chat/bot

Glob `entregables/**/_evidencias/**`: **42 archivos** (conteo de la corrida).

| Carpeta | Conteo | Qué es | ¿Chat/bot? |
|---|---|---|---|
| `D-35-prototipos-de-interfaz/_evidencias/` | 10 PNG (P-01..P-10) | Login admin, dashboard admin, catálogo/inventario admin, agenda de citas, usuarios/roles, portal combos, formulario de cita, ubicación, delivery, modelo de negocio | No — ninguna muestra el chat |
| `D-37-manual-de-usuario/_evidencias/` | 10 PNG con prefijo `D-37-` | Reutilización de las mismas pantallas de D-35 | No — el asistente figura «Sin captura (HU-39..45)» (D-37 §4.6) |
| `D-28-evidencia-de-ceremonias/_evidencias/` | 10 PNG (`D-28-01…10`) | Tablero Trello y checklists de ceremonias | No |
| `D-34-especificacion-de-api/_evidencias/` | 3 PNG (`D-34-swagger-ui-01…03.png`) | Swagger UI | No |
| `D-30-documento-de-arquitectura/_evidencias/` | 1 PNG | Infografía de arquitectura | No |
| `D-40-reporte-de-ejecucion/_evidencias/` | 8 `.txt` (`D-40-01…07,09`) | Intentos bloqueados y smoke | No |

Glob `assets/servitec/*`: **11 PNG** (01 arquitectura de D-30 + 02–11 origen de D-35); ninguno de chat.

Grep `chat|bot|asistente` en `entregables/D-35-prototipos-de-interfaz/`: **2 coincidencias**, ambas por la subcadena «bot» dentro de «botón» (D-35 `:18` «el texto del botón» y `:134` «botón de compra»); ninguna menciona una pantalla de chat ni del asistente.

### 1.3 Persistencia del chat

- Grep `chat_messages` en `../SERVITEC-Monorepo/db`: **0 coincidencias** (tabla ausente en Flyway V1–V4).
- `../SERVITEC-Monorepo/apps/api/src/main/resources/application.yml:18` (working tree local): la propiedad `ddl-auto` vale `update` en el perfil principal. **No se interpreta como persistencia verificada**: levantar con `update` crearía la tabla por Hibernate enmascarando el hueco Flyway (salvedad D-51 §7; D-40 quedó 0/7 con `ddl-auto: validate` en test).

### 1.4 Datos del seed verificados línea a línea

Fuente: `entregables/D-33-scripts-de-base-de-datos/R__03_seed_catalogo.sql`.

| Producto | Precio (S/) | Stock | Línea |
|---|---|---|---|
| Alienware m16 R2 | 1800 | 5 | `:25` |
| Acer Aspire 5 | 700 | 12 | `:32` |
| Lenovo Legion Pro 7i Gen 9 | 2299 | 7 | `:28` (fuera del presupuesto del turno 1) |
| Razer Blade 16 | 3500 | 3 | `:27` (fuera del presupuesto del turno 1) |

## 2. Variantes consideradas

| Variante | Veredicto | Motivo |
|---|---|---|
| (a) Capturas reales nuevas del bot | Descartada | Sin instancia corriendo verificable, sin navegador/control de captura en este circuito, persistencia `chat_messages` bloqueante y claves/pin fuera de este circuito |
| (b) Remisión por ruta, sin copia, a las capturas existentes | Aplicada | Ninguna es del bot; copiarlas sugeriría evidencia que no son y duplicaría binarios (precedente DEC-095/D-10) |
| (c) Guion/transcripción rotulada como recreación derivada | Aplicada | Una conversación multi-turno con aserción por turno, denominadores literales de D-50 §4 y datos del seed D-33; nunca «conversación observada» |
| (d) Reporte de bloqueo con procedimiento exacto de grabación | Aplicada | Patrón D-40: alcance honesto depositado como `hecho` con el procedimiento fuera de este circuito |

## 3. Constatado vs. no constatado

**Constatado:** 0 videos (6 patrones glob); 0 capturas de chat en todo `_evidencias/` (42 archivos revisados por nombre y por la naturaleza declarada en D-35/D-37); `chat_messages` ausente en `../SERVITEC-Monorepo/db` (grep = 0); datos del seed en `R__03:25,32`; carpeta destino con solo la ficha generada preexistente al inicio de la corrida.

**No constatado (y no afirmado):** ninguna corrida en vivo del bot, ninguna respuesta real observada, ningún video, ninguna captura del chat, ningún test verde del chat, ninguna persistencia del historial.

## 4. Barrido de secretos y datos personales

- Solo se nombran variables/propiedades (`DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `VITE_API_URL`, propiedad `ddl-auto`); **ningún valor** de secreto, clave ni configuración aparece en el manifiesto ni en el documento principal.
- La contraseña demo **no** se transcribe en texto en ninguno de los dos archivos.
- Solo se admite el dominio demo genérico `@servitec.pe` en la forma ya usada por el repo; ningún correo personal real aparece en texto.
- La captura P-05 de D-35 (con correo personal real) **no** se copia ni se incrusta; su saneamiento sigue remitido a D-63.
- Sin imágenes incrustadas en ninguno de los dos archivos; sin PNG copiado; sin carpeta `_evidencias/` creada.

## 5. Errores literales de herramientas / regeneración

- Inventario ejecutado con herramientas de lectura en esta corrida; sin errores que impedir el inventario.
- **DEC-116: ausente — sin denegaciones en esta corrida.** Ningún comando simple fue denegado; por tanto no se anexa DEC-116.

## 6. Regeneración

- `python build.py` → `Generado: index.html` (ejecutado, sin denegación).
- `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (35 completados, 2 iniciados, 7 pendientes)` (ejecutado después, sin denegación).
- La regeneración sí se ejecutó en esta corrida; no se editó a mano ninguna ficha ni `index.html`.
- Corrección ordenada por el revisor (sin DEC nueva): actualizada la cláusula del `donde` de D-53 en `data-entregables.json` al literal «sin capturas del bot ni video obtenidos en esta corrida» y regenerado en orden sobre el JSON final — `python build.py` → `Generado: index.html`; `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (35 completados, 2 iniciados, 7 pendientes)`. Sin denegaciones en esta corrección; DEC-116 sigue ausente.

## 7. Auditoría de los repositorios finales (2026-12-15)

- **Rama:** `entregable/D-53-evidencia-de-funcionamiento`.
- **Fuente actual:** `docs/repos-finales.md` §1–§6 y lectura de solo lectura de los tres repositorios finales en `../repos-finales/` (sin modificar los clones, sin checkout, sin copiar código).
- **Pines congelados:** `Fron-Servitec main @ 163cf4e9d0d055ffaa932dc70186d17554291760`; `Servitec-admin-front main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`; `Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`. El monorepo legado (`main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`) queda solo como procedencia histórica.
- **Método:** lectura puntual de archivos/líneas con herramientas de lectura y validaciones/regeneración por comandos simples (`python -c`, `python build.py`, `python entregables/generar-entregables.py`); sin levantar API ni front, sin tocar PostgreSQL y sin ejecutar `chat-eval.mjs` ni la suite.

**Fuentes por pieza (ruta:línea):**

| Pieza | Fuente |
|---|---|
| Pines/estructura 3 repos | `docs/repos-finales.md:7-15,37-38`; `../repos-finales/Servitec-api/Dockerfile:1-28` |
| Chat 8 ops 25–32, 5 campos, identidad JWT | `Servitec-api/.../controller/ChatController.java:23-24,44-64,71-77,80-91,94-100,103-118,124-141,143-157` |
| Rate limit 20/min y 300/día → 429 solo op25 | `service/ChatRateLimitService.java:16-71` (`:52-53,66-67`); `ChatController.java:53`; `application.yml:25-28`; front público sin rama 429 `chatBot.jsx:150-157` |
| Feedback dueño/rol `model` | `ChatController.java:80-91`; `ChatService.java:145-163`; `chatBot.jsx:189-201,313-347` |
| Escalamiento | `ChatController.java:71-77`; `ChatEscalationService.java:25,35-61`; `ChatService.java:197-208,969-976`; frontera: sin consumidor en fronts |
| Analytics solo ADMIN | `ChatController.java:94-100`; `ChatAnalyticsService.java:28-55`; `SecurityConfig.java:71,99-109`; frontera: sin consumidor en fronts |
| Historial/`chat_messages` | `ChatController.java:103-118,124-141`; `ChatService.java:133-163,165-171,189-195,233-239`; `ChatMessage.java:11-40`; `V5__chat_feedback.sql:1-8`; `application.yml:16-18,20-22`; `application-test.yml:8,12`; `docs/repos-finales.md:49-51` |
| E-03 / HU-44 / HU-45 | `ChatService.java:590-663` (`:607-618`); `D-20-product-backlog.md:23` y `D-20-borrador-historias.md:14-15,26-28,90-91` (DEC-180); `D-50-diseno-asistente.md:238`; `D-51-integracion-api.md:143,200` |
| DeepSeek + local, sin Watson/Gemini | `application.yml:29-34`; `ChatService.java:96-103,242-259`; único comentario obsoleto «Gemini» `Servitec-admin-front/src/components/Chatbot.jsx:150` |
| Front público | `Fron-Servitec/src/componentes/bot/chatBot.jsx:13-14,36,49-83,117-168,177-201,203-212,277-347,363-373`; `src/servicios/api.js:7-18`; `package.json:6-10,27` |
| Admin | `Servitec-admin-front/src/components/Chatbot.jsx:86-110,147-169,182-188,150`; `src/servicios/api.js:11-45`; `package.json:6-11` |
| `tools/chat-eval` | `Servitec-api/tools/chat-eval/chat-eval.mjs:1-13,15,70-114,118-151`; `README.md:1-55` (URL Render no verificada; no ejecutado) |
| Tests 17/4 | `docs/repos-finales.md:52`; `src/test/java/com/servitec/**` (no ejecutados en esta auditoría) |
| D-40 3.ª pasada | `D-40-reporte-ejecucion.md:9,35,67,73-76,131`; DEC-184 |
| CORS/CSP | `SecurityConfig.java:45-53,71-72,99-109`; `CorsConfig.java:15-24`; `application.yml:38-39`; `application-test.yml:18-19`; grep `Content-Security-Policy`/`contentSecurityPolicy` sin coincidencias en los repos finales |

**Hechos clave de la auditoría:** 32 operaciones REST en 6 controladores (Chat 8: 25–32); `POST /api/chat/mensaje` devuelve cinco campos (`respuesta`, `recomendaciones`, `proveedor`, `mensajeId`, `usuarioId`); rate limit en memoria de 20/minuto y 300/día por usuario (ventana 60 s, zona Lima) → 429 solo en op. 25, se reinicia si la API se reinicia; feedback dueño/rol `model` (mensajeId obligatorio, valor 1/-1, 404 «Mensaje no encontrado», comentario ≤300); escalamiento notifica a admin/asesores (404 «Usuario no encontrado», motivo ≤200, detalle ≤300); analytics solo ADMIN (`403` «Acceso denegado», 8 métricas con top 10 preguntas); `chat_messages` creada por Hibernate (`ddl-auto: update`, 8 campos, índice `idx_chat_messages_usuario`), `V5__chat_feedback.sql:1-8` solo `ALTER TABLE IF EXISTS`, ninguna migración V1–V5 crea la tabla, 10 tablas/57 campos runtime, perfil `test` `validate`; D-40 3.ª pasada 2026-12-15 0/7 bloqueada por autenticación PostgreSQL (DEC-184); DeepSeek + respaldo local, sin Watson ni Gemini; E-03 vigente (`ChatService.java:607-618`); D-20 reauditado (HU-44 hecha en código con observación; HU-45 parcial, DEC-180); `tools/chat-eval` 7 casos con URL de Render por defecto no verificada y no ejecutado; suite 17 métodos/4 clases no ejecutada; CORS por `CORS_ALLOWED_ORIGINS` (`localhost:5173,localhost:5174` por defecto); sin CSP; Dockerfile Java 21 (pom `java.version` 17); ningún repo con workflows `.github/workflows`.

## 8. Inventario actualizado (2026-12-15)

- **Videos:** 0 archivos en `**/*.{mp4,webm,mov,avi,mkv,gif}` (glob 2026-12-15 sin resultados). No se produjo video nuevo en esta actualización.
- **`entregables/**/_evidencias/**`: 45 archivos**, desglose: D-35 10 PNG; D-37 10 PNG; D-28 10 PNG; D-34 3 PNG; D-30 3 archivos (2 SVG nuevos + 1 PNG histórico del monorepo); D-40 9 `.txt` (8 previos + `D-40-10-corrida-servitec-api-2026-12-15.txt`). **Ninguno es del chat.**
- **`assets/servitec/`: 13 archivos** (2 SVG nuevos + 11 PNG históricos); ninguno del chat.
- **D-53:** sin carpeta `_evidencias/` (no creada). **D-50/D-51/D-52/D-54:** sin `_evidencias/`.
- **Capturas D-35:** P-01..P-10 remitidas por ruta sin copiar ni incrustar; ninguna muestra el chat; D-35 no se actualizó en esta corrida (fila 22 de la cola).

## 9. Barrido de secretos y datos personales (2026-12-15)

- No se abrieron ni transcribieron `.env` ni `.env.example` de los fronts; solo constan por `docs/repos-finales.md` §2.1–§2.2 las claves `VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT` (front público) y `VITE_API_URL`, `VITE_PORT` (admin), sin secretos.
- No se leyeron ni transcribieron valores de `JWT_SECRET`, `DEEPSEEK_API_KEY`, tokens, hashes BCrypt ni la contraseña demo en texto; solo se nombran variables (`DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `CHAT_RATE_LIMIT_PER_MINUTE`, `CHAT_RATE_LIMIT_PER_DAY`, `CORS_ALLOWED_ORIGINS`, `VITE_API_URL`, `JWT_SECRET` sin valor) y `application.yml:36` no se leyó ni transcribió.
- `chat-eval.mjs:17-26` define credenciales demo por defecto con correos `@servitec.pe`; la contraseña **no** se transcribe en este manifiesto ni en el documento principal.
- La captura P-05 de D-35 (con correo personal real) **no** se copia ni se incrusta; su saneamiento sigue remitido a D-63.
- `@servitec.pe` se mantiene visible sin difuminar (datos demo por diseño).
- Sin imágenes incrustadas, sin PNG/SVG copiado, sin código copiado de los repos finales y sin `_evidencias/` creada en D-53.

## 10. Ejecución, validación, hashes y regeneración (2026-12-15)

- **No ejecutado:** sin capturas ni video nuevos; no se levantó la API ni el front; no se tocó PostgreSQL (`servitec`/`servitec_test`); sin smoke de la API; `tools/chat-eval` **no ejecutado** (URL de Render por defecto no verificada viva; requiere API viva y `DEEPSEEK_API_KEY`; consume tokens, `README.md:9,49`); suite de 17 métodos/4 clases **no ejecutada**. El unitario aislado `ChatRateLimitServiceTest` (3 métodos) registrado en D-54 (DEC-201) es constancia de D-54, no corrida de D-53 ni de la suite 17/4, y no prueba el funcionamiento del bot.
- **Comprobación acotada sin red/créditos:** `node --version` → `v24.22.1` (RC 0); `node --check ../repos-finales/Servitec-api/tools/chat-eval/chat-eval.mjs` vía `python -c` + subprocess → `RC 0` con `STDOUT: ''` y `STDERR: ''`. Es solo verificación de sintaxis del script; no se ejecutó `chat-eval.mjs` ni se hicieron peticiones a Render ni autenticaciones.
- **Validación:** `python -c "import json; d=json.load(open('data-entregables.json', encoding='utf-8')); print('json ok', len(d))"` → `json ok 44`; `python -c "import ast; ast.parse(open('entregables/generar-entregables.py', encoding='utf-8').read()); print('syntax ok')"` → `syntax ok`. JSON actualizado solo en `donde` de D-53 (mantiene `estado: hecho`, `falta: ""`, `dependeDe` y `destino`); `generar-entregables.py` actualizado solo en `NOTAS["D-53"]`.
- **SHA-256 del documento principal** `D-53-evidencia-funcionamiento.md` tras la edición final: `dcbad6ddfbdd3329908b9d2c9c00ecd7ce770ae1d640cc973af659510f77bf8b`. Este manifiesto no se auto-hashea.
- **Regeneración (en orden, sin editar a mano):** `python build.py` → `Generado: index.html`; `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (44 completados, 0 iniciados, 0 pendientes)`.
- **Denegaciones de shell (DEC-203):** tras el commit de cierre, el comando simple `git rev-parse HEAD` devolvió literalmente `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}`. Contingencia aplicada con comando simple alternativo: `git log -1 --format=%H` → `57476028ad15ab8ec83df245f7fc408ef8cd7f91` (el commit de cierre original fue `5747602`; los demás pasos de validación, hash, regeneración y comprobación Node se ejecutaron sin denegación). Se anexa DEC-203.

## 11. Salvedades de la actualización (2026-12-15)

1. **E-03 / HU-44 / HU-45:** E-03 vigente (`ChatService.java:607-618`); HU-44 hecha en código con observación y HU-45 parcial (D-20 reauditado 2026-12-15, DEC-180); DEC-037/041 solo procedencia histórica.
2. **`chat_messages` / D-40:** creada por Hibernate (`ddl-auto: update`), `V5` solo `ALTER TABLE IF EXISTS`, perfil `test` `validate`, 10 tablas/57 campos runtime; D-40 3.ª pasada 0/7 por autenticación PostgreSQL (DEC-184); persistencia no verificada por corrida.
3. **Sin capturas ni ejecución:** 0 capturas del chat y 0 videos; conversación = guion/recreación no observada; procedimiento pendiente fuera de este circuito; sin funcionamiento vivo, despliegue ni tests verdes.
4. **Sin secretos ni código copiado:** solo nombres de variables; sin `.env` abiertos; sin valores de `JWT_SECRET`/`DEEPSEEK_API_KEY`/tokens/BCrypt/contraseña demo; sin imágenes ni código copiado; `@servitec.pe` sin difuminar.
5. **Sin Watson ni Gemini:** DeepSeek + respaldo local como estado actual; único comentario obsoleto en `Servitec-admin-front/src/components/Chatbot.jsx:150`.
6. **Alcance:** solo D-53, `data-entregables.json` (solo `donde` de D-53), `entregables/generar-entregables.py` (solo `NOTAS["D-53"]`), regenerados (ficha D-53, `entregables/README.md`, `index.html`) y DEC-202; sin tocar `../repos-finales/` ni otros D-xx (D-35/D-37 quedan para su fila de la cola).
