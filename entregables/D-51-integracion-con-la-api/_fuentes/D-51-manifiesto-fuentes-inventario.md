# D-51 — Manifiesto de fuentes e inventario

> **Actualización 2026-12-15.** Fuente actual: los tres repositorios finales (pines de `docs/repos-finales.md` §1). Las secciones 1–7 se conservan íntegras como procedencia histórica del depósito 2026-12-10 sobre el monorepo legado y no describen el estado actual.

Inventario auditable del documento `D-51-integracion-api.md`: pins, método de lectura, ruta:línea por afirmación, conteos de grep, errores literales de herramientas y regeneración. Sin código copiado del monorepo: solo rutas, nombres de método/clase, firmas mínimas, contratos de D-34 y literales cortos de UI constatados. Sin valores de `.env`, sin claves y sin secreto JWT (de `application.yml` solo se tomaron nombres de variables/propiedades del chat; la línea del secreto JWT por defecto de N1 **no** se copió a ningún archivo).

## 1. Pins del monorepo (fijados el 2026-12-10, sin checkout)

Repo: `https://github.com/DevJuanP/SERVITEC-Monorepo` (URL en `../SERVITEC-Monorepo/.git/config:9`, leída en disco).

| Pin | Valor completo | Cómo se constató en esta corrida |
|---|---|---|
| **N1 — NORMATIVO** (remoto) | `main` = `feat/paul-cambios` = `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` (2026-12-10T05:05:25Z) | GitHub API `GET /repos/DevJuanP/SERVITEC-Monorepo/commits?sha=main&per_page=1` → SHA anterior y mensaje «refactor(chat): deja DeepSeek como unico proveedor y elimina Gemini/Watson»; contenido por URL cruda `https://raw.githubusercontent.com/DevJuanP/SERVITEC-Monorepo/33a17d8fdd0e31fd5b47170ec436b8665210bcb3/<ruta>` (controlador, servicio, DTOs, entidad, ambos front, ambos `api.js`, `application.yml` solo-nombres, `SecurityConfig`, `ApiIntegrationTest.java`) y listados API de `db/migrations/` y de `apps/api/src/test/java/com/servitec/` en ese SHA. |
| L1 — working tree local (divergente) | `.git/HEAD` → `feat/paul-cambios` = `824491c8c928f526c32a1a9c910139a267b8b7b9` | Lectura en disco de `../SERVITEC-Monorepo/.git/HEAD:1` y `.git/refs/heads/feat/paul-cambios:1`; archivos leídos con ruta:línea por la herramienta de lectura/grep (sin modificar el repo). |
| L2 — `main` local (obsoleto) | `.git/refs/heads/main` = `ca7dafa26ae7246a4d416661e3f6025db5dbc209` | Lectura en disco de `.git/refs/heads/main:1`; divergencia (sin backend de chat) según la evidencia de planificación citada en la spec §5.4 (árbol del SHA vía API y `git show main:…/ChatController.java` → `fatal: path … exists on disk, but not in 'main'`). En esta corrida no se hizo checkout/fetch/pull en el monorepo. |

Si el remoto avanza más allá de `33a17d8…`, N1 se mantiene como pin fijo del documento y la deriva se registra aquí (no se persigue un blanco móvil): **al cierre de esta corrida no se constató deriva nueva** frente al pin (la API devolvió el mismo SHA para `main`).

## 2. Método de lectura y errores literales de herramientas

Rama de trabajo: confirmada leyendo `.git/HEAD` de ServitecPI → `refs/heads/entregable/D-51-integracion-con-la-api`; `git status --porcelain` simple al abrir = limpio (sin salida).

Comandos intentados y **denegados** en esta corrida (no se afirma su ejecución; se aplicó la variante alternativa de la spec, patrón DEC-100):

| Comando intentado | Resultado literal | Variante aplicada |
|---|---|---|
| `git ls-remote origin main feat/paul-cambios` (en ServitecPI y con `workdir` en `../SERVITEC-Monorepo`) | `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}` | Re-fijación de N1 por GitHub API (`commits?sha=main`) y de L1/L2 por lectura directa de `.git/HEAD` y `.git/refs/heads/*` en disco. |
| `git show 33a17d8fdd0e31fd5b47170ec436b8665210bcb3:apps/api/src/main/java/com/servitec/controller/ChatController.java` (con `-C ../SERVITEC-Monorepo` y con `workdir` en el monorepo) | `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}` | Lectura de cada archivo de N1 por su URL cruda en el SHA fijado (`raw.githubusercontent.com/DevJuanP/SERVITEC-Monorepo/33a17d8…/<ruta>`), registrando URL + resultado por archivo en §3. |

Comandos simples que **sí** se ejecutaron: `git status --porcelain` (limpio al abrir), `git diff --stat` (sin salida al abrir). La contingencia de shell denegada se anexa como **DEC-106** con el literal real de esta corrida.

Nota de método sobre líneas en N1: la lectura por URL cruda no numera líneas. Para no trasladar líneas de L1 como si fueran de N1, las afirmaciones de N1 se citan por **ruta + método/componente** (verificable abriendo la URL cruda del pin), y las líneas exactas se dan solo donde el pin leído las numera (L1 en disco; ServitecPI en disco). Donde el contenido de N1 es idéntico en estructura al de L1 (controlador, DTOs, front), se declara así y la línea citada sigue rotulada con su pin.

## 3. Inventario por pieza (ruta:línea / ruta:método, con pin)

### ServitecPI (en disco, líneas re-verificadas en esta corrida)
- Encargo D-51: `data-entregables.json:478-492` (`contenido`, `donde` = «No existe integración.», `falta`, `dependeDe` = [D-50, D-34], `destino`).
- Contrato D-34: `entregables/D-34-especificacion-de-api/D-34-especificacion-api-rest.md:117-121` (ops. 25–29) y `:354-390` (§9.1 request/response/`proveedor deepseek|local`/401·403, §9.2 historial propio, §9.3 legacy solo-dueño 403 «No autorizado»); schemas re-verificados en `D-34-openapi.yaml:1198-1210` (`ChatResponse`/`Recomendacion`) y `:1216-1224` (`ChatMessage`), con `POST /api/chat/mensaje` en `:625`.
- Diseño D-50: `entregables/D-50-diseno-del-asistente/D-50-diseno-asistente.md` §6 (`:162-172`, contrato e interfaz futura sin inventar ruta), §8 (`:187-198`, E-01..E-08; E-03 en `:193` «hoy el código recomienda igual… corregirlo es alcance D-51»), §9.1 (`:202-212`), §9.2 (`:214-218`), §10 (`:220-226` salvedades).
- Bloqueo de batería: `entregables/D-40-reporte-de-ejecucion/D-40-reporte-ejecucion.md` (0/7 por `missing table [chat_messages]`, DEC-070..077), citado vía D-50 §10.3.
- Seguridad: `entregables/D-42-documento-de-seguridad/D-42-documento-seguridad.md` RS-01/RS-02/RS-08 (residuales abiertos; sin valores).

### Monorepo N1 `33a17d8…` (lectura cruda/API en esta corrida; sin checkout)
- `apps/api/src/main/java/com/servitec/controller/ChatController.java` (crudo completo): clase con `@RequestMapping("/api/chat")` y **solo cinco rutas**: `POST /mensaje` (identidad desde `@AuthenticationPrincipal Jwt`: `usuarioId` del claim `sub`, rol del claim `rol`, nunca del cuerpo; respuesta `{respuesta, recomendaciones, proveedor, usuarioId}`), `GET /historial`, `DELETE /historial`, legacy `GET /historial/{usuarioId}` y `DELETE /limpiar/{usuarioId}` con 403 `{"error":"No autorizado"}` si no es el dueño. **Sin ruta dedicada de recomendación.** (Estructura idéntica a L1 `ChatController.java:20,31-49,52-67,73-90,92-106`, líneas de L1, pin rotulado.)
- `apps/api/src/main/java/com/servitec/service/ChatService.java` (crudo completo): `responderMensaje(...)` (mensaje vacío → literal E-01 con `proveedor="local"` y lista vacía); `generarRespuesta(...)` (consulta exacta → `local`; con clave → `consultarDeepSeek` con `proveedor="deepseek"`; sin clave/fallo → `respuestaLocal` con `proveedor="local"`); `promptSistema(...)` (solo datos reales, solo recomendaciones calculadas, viñetas «• …»); `pideRecomendacion(...)`, `recomendar(...)` (máx. 4 con stock; bloque de presupuesto: solo reemplaza la base si `dentro` no está vacío — **E-03 no aplicado**, mismo patrón que L1 `ChatService.java:607-617`), `extraerPresupuesto(...)` (patrones «presupuesto|hasta|menos de|máximo…» + monto, o monto + «soles|S/»), `respuestaLocal(...)` (literal E-01 y fallback local). `MAX_RECOMENDACIONES = 4` declarado en la clase (en L1, `:64`).
- `apps/api/src/main/java/com/servitec/dto/chat/RespuestaChatDto.java` (crudo): record `(respuesta, recomendaciones, proveedor)` con comentario `deepseek|local`. `…/dto/chat/RecomendacionDto.java` (crudo): record `(id, nombre, precio, stock, categoria, motivo)`.
- `apps/api/src/main/java/com/servitec/model/ChatMessage.java` (crudo): entidad JPA sobre la tabla `chat_messages` (en L1, `ChatMessage.java:12`).
- `apps/api/src/main/java/com/servitec/config/SecurityConfig.java` (crudo N1): matcher `/api/chat/**` con roles ADMIN/ASESOR/CLIENTE. (En L1: `SecurityConfig.java:71`, mismo matcher.)
- `apps/front/src/componentes/bot/chatBot.jsx` (crudo N1): componente conectado (cabecera «DeepSeek + datos reales»): sin sesión → bloqueo a login; `GET /historial` al abrir; `POST /mensaje` con `{mensaje}`; consumo de `respuesta`/`recomendaciones[]` con fallback «No obtuve respuesta del asistente.»; literales 401/403/conexión del §6 del documento; `DELETE /historial`; tarjetas campo a campo con bajo stock `stock <= 3` y ocultamiento de viñetas `• `. (Mismo mapeo que L1:36,58,134,140-143,148-153,176,258-292; en N1 la cabecera dice «DeepSeek» en vez de «Gemini».)
- `apps/front/src/servicios/api.js` y `apps/admin/src/servicios/api.js` (crudos N1, ambos leídos): cliente único con `VITE_API_URL` como base e interceptor que inyecta `Authorization: Bearer <token>` desde `localStorage["token"]`. El del admin añade interceptor de respuesta (401 limpia sesión/redirige; 403 toast).
- `apps/admin/src/components/Chatbot.jsx` (crudo N1): envía `usuarioId` (desde `localStorage`, con respaldo) **además** de `mensaje` — el controlador lo ignora; consume solo `data.respuesta` (sin tarjetas); ante cualquier error responde con su generador local `generarRespuesta` sin distinguir 401; historial en `localStorage`. (En L1: `Chatbot.jsx:147-154` envío, `:155-169` consumo/fallback.)
- `apps/api/src/main/resources/application.yml` (crudo N1, **solo nombres**): propiedades `app.deepseek.api-key`/`model`/`url` respaldadas por las variables `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`; se constata el nombre `ddl-auto: update` solo como nombre (sin reinterpretar la persistencia, §7 del documento). **La línea del secreto JWT por defecto y cualquier otro valor no se copiaron a ningún archivo.**
- `db/migrations/` (listado API en N1): V1, V2, V3, V4, R__01, R__02, R__03, R__04, README — sin archivo de `chat_messages`. `apps/api/src/test/java/com/servitec/` (listado API en N1): `ApiIntegrationTest.java`, `BootstrapContextTest.java`, `P07DatabaseFailureTest.java` — sin test de chat por nombre; contenido de `ApiIntegrationTest.java` leído en crudo en esta corrida sin rutas `/api/chat` constatadas.

### Monorepo L1 `824491c…` (disco, solo contraste rotulado)
`ChatController.java:20,31-49,52-67,73-90,92-106`; `ChatService.java:64` (`MAX_RECOMENDACIONES = 4`), `:85-101` (`@Value` multi-proveedor), `:125` (`WatsonService`), `:160-205`, `:208-242` (watson/gemini/deepseek/local), `:253`, `:428`, `:589-662` (`recomendar`; presupuesto `:605-617`), `:717-731`; `RespuestaChatDto.java:9`, `RecomendacionDto.java:9-15`; `ChatMessage.java:12`; front `chatBot.jsx:36,58,134,140-143,148-153,176,258-292`, `servicios/api.js:8,12-18`; admin `Chatbot.jsx:147-154,155-169`; `SecurityConfig.java:71`.

### Monorepo L2 `ca7dafa…` (solo divergencia declarada)
Sin backend de chat (controladores/servicios/modelos sin las piezas del chat) y front viejo sin llamada a `/api/chat`, según la evidencia de planificación de la spec §5.4. No se re-etiqueta nada de L1/N1 como L2.

## 4. Greps de verificación (uno por lectura, con conteo)

| Búsqueda | Alcance | Resultado (conteo) |
|---|---|---|
| `chat_messages` | `db/` del working tree L1 | **0** coincidencias |
| `/api/chat` | `apps/api/src/test` (L1) | **0** coincidencias |
| `/api/chat` | `apps/front/src` (L1): `chatBot.jsx:58,134,176` | **3** coincidencias, un solo archivo (`GET historial`, `POST mensaje`, `DELETE historial`) |
| `/api/chat` | `apps/admin/src` (L1): `Chatbot.jsx:151` | **1** coincidencia, un solo archivo (`POST mensaje`) |
| `/api/chat` | `SecurityConfig.java` (L1 `:71`; N1 crudo, matcher equivalente) | **1** matcher por cada pin (`/api/chat/**` por rol) |
| Ruta dedicada de recomendación | Controlador completo de N1 (crudo) | **0**: solo las 5 rutas del §2 del documento; la recomendación va dentro de `POST /mensaje` |

Contenido adicional leído para suplir lo que un listado por nombre no prueba: contenido completo de `ApiIntegrationTest.java` en N1 (sin `/api/chat` constatado) y de `SecurityConfig.java` en N1. El grep de contenido `chat_messages` dentro de cada SQL de N1 queda **no constatado** más allá del listado de archivos (V1–V4 + R__01..04) y del grep 0 en `db/` de L1; el documento afirma la ausencia de migración de chat por listado + grep, rotulada por pin.

## 5. Barrido de secretos (antes de cerrar el JSON)

Tras redactar ambos archivos se buscó en ellos cualquier valor de `.env`, clave de API, secreto JWT (incluido por pegado accidental) y números de contacto copiados del código: **ningún valor presente** — solo nombres de variables/propiedades (§9 del documento) y los datos demo `@servitec.pe` visibles por diseño, que no se difuminan. En particular, **no** se incluyó la línea ni el valor del secreto JWT por defecto del `application.yml` de N1, ni ningún número de teléfono/WhatsApp constatado en el código del monorepo.

## 6. Constatado vs. no constatado

- **Constatado:** contrato D-34 y diseño D-50; pins y método (incluidas las denegaciones literales de §2); las 5 rutas de N1 y la ausencia de ruta dedicada; `recomendar()`/E-03, `extraerPresupuesto()`, proveedor `deepseek|local` en N1; DTOs y entidad; front público conectado con su mapeo y literales; admin con `usuarioId` ignorado y sin tarjetas; interceptores Bearer de ambos `api.js` en N1; matcher de `SecurityConfig` en N1 y L1; nombres de configuración del chat en N1; listados de migraciones/tests de N1 y contenido de `ApiIntegrationTest.java` de N1; greps con conteo del §4.
- **No constatado (declarado, no rellenado):** líneas exactas de `ChatService.java` en N1 (la URL cruda no numera; se cita por método — no se trasladaron las líneas de L1); grep de contenido `chat_messages` dentro de cada SQL individual de N1 (solo listado de archivos + grep 0 en `db/` de L1); funcionamiento en vivo, persistencia efectiva y batería del chat (sin corrida en esta corrida; D-40 = 0/7; la evidencia de funcionamiento es D-53).

## 7. Regeneración de salidas

- `python build.py` → `Generado: index.html` (exit 0).
- `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (33 completados, 2 iniciados, 9 pendientes)` (exit 0).

El `estado`/`falta`/`donde` de D-51 en `data-entregables.json` se actualizaron solo con el archivo final ya depositado, y las salidas se regeneraron en ese orden, sin editar a mano `index.html` ni la ficha `D-51-integracion-con-la-api.md`.

## 8. Auditoría 2026-12-15 — fuentes por pieza (repos finales)

Pines leídos en `.git/refs/heads/main` de cada clon (solo lectura) y en `docs/repos-finales.md` §1:

| Repo final | Ruta local | Rama | HEAD |
|---|---|---|---|
| `Fron-Servitec` | `../repos-finales/Fron-Servitec` | `main` | `163cf4e9d0d055ffaa932dc70186d17554291760` |
| `Servitec-admin-front` | `../repos-finales/Servitec-admin-front` | `main` | `da7b5c28b94abc8a0e9afc4c48490ad95babf544` |
| `Servitec-api` | `../repos-finales/Servitec-api` | `main` | `8366a31d1f2f7a724b063dafbe0a296d41fbe152` |

Inventario por pieza (ruta:línea en los repos finales):

- **Front público (`Fron-Servitec`):**
  - `src/componentes/bot/chatBot.jsx`: :23-24 normalización de rol (`user`/`bot`); :36 `haySesion`; :49-83 carga de historial (`GET /api/chat/historial` :58, mapeo `id→mensajeId` :65-66, `rol→role` :67, `contenido→text` :68, `feedback` :69, `recomendaciones: []` :70; solo trata 401 :75-79); :86-101 recarga al abrir y al cambiar `token` en `localStorage`; :117-168 envío (`POST /api/chat/mensaje` :136 con `{mensaje: limpio}`; `mensajeId` :141; fallback :143; `recomendaciones` :145-147; errores 401/403/genérico :150-157; `requiereLogin` :158-160); :177-201 limpieza (`DELETE /api/chat/historial` :180) y feedback (`POST /api/chat/feedback` :195 con `{mensajeId, valor}`; reversión silenciosa :196-199); :203-212 ocultamiento de viñetas; :258-261 «Cargando tu conversación…»; :277-311 tarjetas; :313-347 feedback 👍/👎, `aria-label`/`title` «Respuesta útil»/«Respuesta no útil», texto «Gracias por tu opinión» (:341-345); :363-373 bloqueo de login.
  - `src/servicios/api.js:7-18`: `baseURL = VITE_API_URL ?? http://localhost:8080`, timeout 10000, interceptor `Bearer` desde `localStorage.getItem("token")`.
  - `src/App.jsx:2,10`: montaje del chatbot.
  - `package.json:6-9,27`: `lint: eslint .`; `@playwright/test` sin script `test`.
- **Admin (`Servitec-admin-front`):**
  - `src/components/Chatbot.jsx`: :11-15 mensaje inicial; :17-30 conocimiento local; :86-110 historial en `localStorage` `servitec_chatbot_historial` con `slice(-50)`; :135-173 envío; :147 `usuarioId` con `Number(localStorage.getItem("usuarioId")) || 1`; :150 comentario obsoleto «Gemini»; :151-154 `POST /api/chat/mensaje` con `{usuarioId, mensaje}`; :155-158 solo `respuesta` con fallback `generarRespuesta(limpio)`; :164-169 fallback local ante cualquier error; :182-188 limpiar solo estado local.
  - `src/servicios/api.js:11-45`: misma `baseURL`/timeout/Bearer; interceptor de respuesta 401 (limpia `token`, `rolUsuario`, `nombreUsuario`, toast «Sesión expirada. Inicie sesión nuevamente.», redirige a `/login` :29-38), 403 (toast «No tiene permisos para realizar esta acción» :39-41); sin tratamiento de 429.
  - `src/pages/dashboard/Dashboard.jsx:7,612`: import y montaje `<Chatbot />`.
  - `package.json:9,23`: `lint: oxlint`; sin tests.
- **API (`Servitec-api`):**
  - `src/main/java/com/servitec/controller/ChatController.java`: :24 `@RequestMapping("/api/chat")`; operaciones :44-64 `POST /mensaje` (identidad JWT :49-51; rate limit :53; respuesta de 5 claves :56-61), :71-77 `POST /escalar`, :80-91 `POST /feedback`, :94-100 `GET /analytics` (solo admin), :103-118 `GET`/`DELETE /historial`, :124-141 legacy `GET /historial/{usuarioId}` y `DELETE /limpiar/{usuarioId}`, :143-157 `usuarioId(jwt)` y `rol(jwt)`.
  - `service/ChatService.java`: :63-69 constantes (`MAX_RECOMENDACIONES = 4` :69); :96-103 `@Value` con defaults; :133-163 historial y `registrarFeedback`; :165-171 historial reciente; :181-240 `responderMensaje` (vacío :183-187; atajo de escalamiento :197-208; persistencia y `mensajeId` :233-239); :242-259 `generarRespuesta`; :261 y siguientes `promptSistema`; :590-663 `recomendar` (presupuesto/E-03 :606-618; `if (!dentro.isEmpty()) { base = dentro; }` :615-617); :714-736 `extraerPresupuesto` y `categoriaProducto`.
  - `service/ChatRateLimitService.java:16-71`: memoria (`ConcurrentHashMap`), ventana 60 s, día Lima UTC-5, defaults 20/min y 300/día, literales 429 :52-53 y :66-67.
  - `service/ChatEscalationService.java:25-61`: motivo 200/detalle 300, notificación a admin/asesor tipo `chat`, respuesta `{mensaje, notificados, usuarioId, correoContacto}`, 404 «Usuario no encontrado».
  - `service/ChatAnalyticsService.java:28-55`: `totalMensajes`, `mensajesUsuario`, `mensajesBot`, `usuarios`, `feedbackPositivo`, `feedbackNegativo`, `ultimos7Dias`, `topPreguntas`.
  - `dto/chat/RespuestaChatDto.java:9-10`: record `(respuesta, recomendaciones, proveedor, mensajeId)`; `dto/chat/RecomendacionDto.java`: `(id, nombre, precio, stock, categoria, motivo)`.
  - `model/ChatMessage.java:11-41`: tabla `chat_messages`, 8 campos, índice `idx_chat_messages_usuario (usuario_id, creado_en)`.
  - `config/SecurityConfig.java:71-72,99-109`: analytics ADMIN, `/api/chat/**` ADMIN/ASESOR/CLIENTE; 401 «No autenticado» y 403 «Acceso denegado».
  - `exception/GlobalExceptionHandler.java:22-25,54-55`: forma `{"error": mensaje}`.
  - `db/migrations/V5__chat_feedback.sql:1-8`: solo `ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS feedback ...` (comentario :2-4: la tabla la crea Hibernate).
  - `src/main/resources/application.yml:18,22,25-34`: `ddl-auto: update`, Flyway `filesystem:db/migrations`, límites de chat (defaults 20/300), DeepSeek (variables y defaults de modelo/URL). Solo nombres/defaults; no se leyó ni transcribió `:36` (nombre `JWT_SECRET` como residual RS-01, sin valor).
  - `src/test/resources/application-test.yml:8,12`: `ddl-auto: validate` y Flyway `filesystem:db/migrations`.
  - Tests `src/test/java/com/servitec/`: `ApiIntegrationTest` (12 métodos: p01–p06, p08–p13; sin `/api/chat`), `BootstrapContextTest:11` (1), `P07DatabaseFailureTest:30` (1), `service/ChatRateLimitServiceTest:14,25,34` (3); total 17 métodos en 4 clases. No ejecutados en esta auditoría.
  - `tools/chat-eval/README.md`: script de humo con 7 casos contra API desplegada; URL por defecto `https://servitec-api-9ak9.onrender.com` no verificada.
- **Docs ServitecPI referenciados:** D-34 (MD:48,99-104,135-142,376-510; YAML:633-794,1331-1378); D-20 reauditado (MD:23; borrador:14-15,26-28,90-91); D-39; D-40 (MD:9,21,27,35,67,73-76,131; 3.ª pasada 2026-12-15 bloqueada 0/7 por autenticación PostgreSQL, DEC-184); D-42 (MD:14,69,83,99-108,120-137; 12 riesgos RS-01…RS-12); D-50 actualizado (DEC-194).

**Greps finales (auditoría 2026-12-15):**

| Búsqueda | Alcance | Resultado |
|---|---|---|
| `/api/chat` | `Fron-Servitec/src` | **4** coincidencias, todas en `src/componentes/bot/chatBot.jsx:58,136,180,195` |
| `/api/chat` | `Servitec-admin-front/src` | **1** coincidencia en `src/components/Chatbot.jsx:151` |
| `/api/chat` | `Servitec-api/src/test` | **0** coincidencias |
| `watson\|gemini` | `Servitec-api/src` | **0** coincidencias |
| `watson\|gemini` | `Fron-Servitec/src` | **0** coincidencias |
| `watson\|gemini` | `Servitec-admin-front/src` | **1** coincidencia: comentario obsoleto `src/components/Chatbot.jsx:150` |
| `/api/chat/escalar` y `/api/chat/analytics` | `Fron-Servitec/src` y `Servitec-admin-front/src` | **0** consumidores front |

**Barrido de secretos:** solo se citan nombres de variables/propiedades y defaults públicos de modelo/URL/límites; no se transcriben valores de `.env` (fronts no abiertos; solo claves `VITE_*` según `docs/repos-finales.md`), `JWT_SECRET` (`application.yml:36` no leído), `DEEPSEEK_API_KEY`, tokens ni hashes BCrypt. Datos demo `@servitec.pe` sin difuminar. Sin código copiado de los repos finales.

## 9. Regeneración de salidas (2026-12-15)

- Validación del JSON: `python -c` con `json.load` → `json ok 44`.
- Validación de sintaxis del generador: `python -c` con `ast.parse` → `syntax ok`.
- `python build.py` → `Generado: index.html` (exit 0).
- `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (44 completados, 0 iniciados, 0 pendientes)` (exit 0).

En esta corrida el shell devolvió literalmente `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}` en comandos simples (`git branch --show-current` y `git -C ../repos-finales/<repo> rev-parse HEAD`); se aplicó la contingencia de comandos simples y `python -c` por separado (los pines se leyeron de `.git/refs/heads/main` con `python -c`), se registra en **DEC-197** y no se afirma ejecutado lo denegado. No hay binarios ni manifiesto de hashes que recalcular en D-51; no se crean `_evidencias/` ni archivos nuevos. Los generados (`index.html`, `entregables/README.md`, ficha `D-51-integracion-con-la-api.md`) se regeneraron con esos comandos, sin edición manual.
