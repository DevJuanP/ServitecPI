# D-51 — Integración con la API

- **Entregable:** D-51 (bloque 4, AT3) — «Extensión que consulta el sistema, con autenticación y mapeo de respuesta» (`data-entregables.json:478-492`).
- **Destino:** `entregables/D-51-integracion-con-la-api/`
- **Dependencias:** D-50 (diseño del asistente) y D-34 (especificación de API), ambas `hecho`.
- **Fuente actual (auditoría 2026-12-15):** `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760` (`../repos-finales/Fron-Servitec`), `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544` (`../repos-finales/Servitec-admin-front`), `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (`../repos-finales/Servitec-api`); `docs/repos-finales.md` §1–§3.
- **Procedencia histórica (no describe el estado actual):** monorepo legado `DevJuanP/SERVITEC-Monorepo`, remoto `main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, HEAD local `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9` y `main` local `ca7dafa26ae7246a4d416661e3f6025db5dbc209`. Inventario auditable, método y ruta:línea en [`_fuentes/D-51-manifiesto-fuentes-inventario.md`](_fuentes/D-51-manifiesto-fuentes-inventario.md).

> **Actualización 2026-12-15 (auditoría de repos finales).** El estado actual del sistema son **tres repositorios independientes** (pines arriba; `docs/repos-finales.md` §1–§3), no el monorepo legado. El chat de `Servitec-api` tiene **8 operaciones** (D-34 ops. 25–32): `POST /api/chat/mensaje` (op. 25) devuelve **cinco campos** (`respuesta`, `recomendaciones`, `proveedor`, `mensajeId`, `usuarioId`); `POST /api/chat/escalar` (op. 26) notifica a admin y asesores; `POST /api/chat/feedback` (op. 27) valida dueño y rol `model`; `GET /api/chat/analytics` (op. 28) es solo ADMIN; `GET`/`DELETE /api/chat/historial` (ops. 29–30) y dos rutas legacy solo dueño (ops. 31–32). Hay **rate limit en memoria de 20 mensajes/minuto y 300/día** por usuario → **429**, aplicado solo en `POST /api/chat/mensaje`. La persistencia `chat_messages` la crea **Hibernate** (`ddl-auto: update`; 8 campos e índice `idx_chat_messages_usuario`), mientras `V5__chat_feedback.sql` solo hace `ALTER TABLE IF EXISTS`; el perfil `test` usa `validate` y D-40 quedó 0/7 bloqueado por autenticación PostgreSQL (DEC-184), sin persistencia verificada en corrida. **DeepSeek** es el único proveedor externo, con respaldo local sin clave o ante fallo; **no hay Watson ni Gemini** en los repos finales (solo un comentario obsoleto «Gemini» en `Servitec-admin-front/src/components/Chatbot.jsx:150`). **E-03 sigue vigente** en `ChatService.recomendar()`. Esta auditoría es de **solo lectura**: no se ejecutaron pruebas ni smoke, no se levantó servicio alguno y no se afirma integración viva ni despliegue. El monorepo legado y la lectura 2026-12-10 se conservan solo como procedencia histórica.

> **Caja de salvedades (detalle en §13).** No se usa IBM Watson (DEC-023): en los repos finales el proveedor externo es DeepSeek + respaldo `local`; no existen Watson ni Gemini (solo el comentario obsoleto `Servitec-admin-front/src/components/Chatbot.jsx:150`); la divergencia multi-proveedor pertenece al monorepo legado L1 (procedencia histórica). La tabla `chat_messages` no la crea ninguna migración Flyway V1–V5: la crea Hibernate con `ddl-auto: update` (8 campos, índice) y V5 solo hace `ALTER TABLE IF EXISTS`; el perfil `test` usa `validate`, D-40 3.ª pasada (2026-12-15) quedó 0/7 por autenticación PostgreSQL (DEC-184) y la persistencia efectiva no está verificada en corrida. D-20 reauditado (2026-12-15): 44 HU hechas en código (HU-44 hecha con observación E-03) y HU-45 parcial. Seguridad (D-42): sin reproducir secretos ni valores (solo nombres); 12 riesgos RS-01…RS-12 abiertos, entre ellos RS-01 (fallback de secreto JWT, sin su valor), RS-02 (sin rate-limit/MFA en el login ni en `/api/auth/login`; el rate limit del chat solo cubre `POST /api/chat/mensaje`), RS-08 (sin auditoría) y RS-09…RS-12; identidad y rol solo desde el JWT. Prohibido afirmar «integración funcionando» en vivo/producción o tests verdes: no hay corrida ni captura en esta actualización — eso es D-53. Este circuito deposita documentos en ServitecPI; el código vive en `../repos-finales/Fron-Servitec`, `../repos-finales/Servitec-admin-front` y `../repos-finales/Servitec-api` y ningún commit mezcla ambos repos. Datos demo `@servitec.pe` visibles por diseño, sin difuminar.

## 1. Resolución de la tensión `falta` / `donde` (lectura 2026-12-10, procedencia histórica)

> Nota de vigencia: la tabla siguiente conserva la lectura 2026-12-10 sobre el monorepo legado como **procedencia histórica** (pines N1/L1/L2, cinco rutas). Tras la actualización 2026-12-15, el `donde` vigente en `data-entregables.json` describe los tres repositorios finales (ver §14).

| Lo que dice el JSON (D-51) | Lo constatado por pin | Veredicto |
|---|---|---|
| `donde` = «No existe integración.» | En L2 (`ca7dafa…`, `main` local obsoleto) no hay backend de chat: controladores sin `ChatController` y front con bot viejo por palabras clave sobre datos estáticos, sin llamada a `/api/chat`. En N1 (`33a17d8…`) el front público conectado y el admin ya llaman a `POST /api/chat/mensaje` (ver §3). | «No existe integración» es cierto **en L2**; en N1 la integración front↔API **ya existe en el monorepo** (no creada por D-51). |
| `falta` = «Construir el endpoint de recomendación y conectarlo a la extensión.» | En N1 el controlador completo expone solo las cinco rutas del chat (§3, §8); **no existe ruta dedicada de recomendación**: la recomendación se resuelve dentro de `POST /api/chat/mensaje` vía `pideRecomendacion()` + `recomendar()` (§9). El front público ya está conectado a esa ruta. | No hay endpoint dedicado que construir *para conectar*: la conexión ya existe en N1. Lo que queda es trabajo de código del monorepo (E-03, migración, convergencia de clones, alineación del admin, tests), remitido en §11. **Este circuito (D-51) no construye código** y no atribuye esa construcción a sí mismo. |

## 2. Mapa extensión ↔ API

Componentes que llaman al chat en los repos finales (grep `/api/chat` en cada `src` y en los tests de `Servitec-api`):

- **Front público** `../repos-finales/Fron-Servitec/src`: **4 coincidencias**, todas en `src/componentes/bot/chatBot.jsx:58,136,180,195`; ningún otro componente de `src` llama a `/api/chat`. Montaje: `src/App.jsx:2,10` (`import Servi from './componentes/bot/chatBot.jsx'` y `<Servi />`).
- **Admin** `../repos-finales/Servitec-admin-front/src`: **1 coincidencia**, en `src/components/Chatbot.jsx:151`; ningún otro componente de `src` llama a `/api/chat`. Montaje: `src/pages/dashboard/Dashboard.jsx:7,612`.
- **Tests** `Servitec-api/src/test`: **0 coincidencias** de `/api/chat`.

| Componente (repo final) | Método + ruta | Para qué |
|---|---|---|
| Front público `src/componentes/bot/chatBot.jsx:136` | `POST /api/chat/mensaje` (op. 25) | Envía `{mensaje: limpio}`; consume `respuesta` (fallback literal «No obtuve respuesta del asistente.», :143), `recomendaciones` (:145-147) y `mensajeId` (:141). No usa `proveedor` ni `usuarioId` de la respuesta. |
| Front público `chatBot.jsx:58` | `GET /api/chat/historial` (op. 29) | Carga el historial al abrir el chat y cuando cambia la clave `token` de `localStorage` (:86-101); mapea `id→mensajeId`, `rol→role` (`user` o `bot`, :23-24,:64-71), `contenido→text`, `feedback`; fija `recomendaciones: []` (:59-73). Solo trata el error 401 al cargar (:75-79). |
| Front público `chatBot.jsx:180` | `DELETE /api/chat/historial` (op. 30) | Limpia el historial propio; la vista se limpia aunque el backend falle (:177-186). |
| Front público `chatBot.jsx:195` | `POST /api/chat/feedback` (op. 27) | Envía `{mensajeId, valor}` (1 o -1, sin `comentario`); actualización optimista y reversión silenciosa a `null` si falla (:189-201). |
| Admin `src/components/Chatbot.jsx:151-154` | `POST /api/chat/mensaje` (op. 25) | Envía `{usuarioId, mensaje}`; el backend ignora `usuarioId` (identidad por JWT). Consume **solo** `data.respuesta` (sin tarjetas ni `mensajeId`) con fallback local `generarRespuesta(limpio)` si viene vacía (:155-158); fallback local ante cualquier error (:164-169). |

Rutas del servidor (controlador completo `ChatController.java`, `@RequestMapping("/api/chat")` en :24) — **8 operaciones** (D-34 ops. 25–32): `POST /mensaje` (:44), `POST /escalar` (:71), `POST /feedback` (:80), `GET /analytics` (:94, solo ADMIN), `GET /historial` (:103), `DELETE /historial` (:109), y las legacy `GET /historial/{usuarioId}` (:124) y `DELETE /limpiar/{usuarioId}` (:133). **No existe ruta dedicada de recomendación** (se resuelve dentro de `POST /mensaje`). Ningún front llama a `/api/chat/escalar` ni a `/api/chat/analytics` (grep 0 en ambos `src`); el escalamiento también se dispara desde `POST /api/chat/mensaje` cuando el texto pide asesor (`ChatService.java:197-208`).

## 3. Autenticación

- El JWT viaja como `Authorization: Bearer <token>`, inyectado por el interceptor de `axios` de cada front: `Fron-Servitec/src/servicios/api.js:7-18` y `Servitec-admin-front/src/servicios/api.js:11-45` usan `baseURL = import.meta.env.VITE_API_URL ?? "http://localhost:8080"`, `timeout: 10000`, y añaden la cabecera `Bearer` con el token de `localStorage.getItem("token")`. El front público comprueba sesión antes de enviar (`haySesion`, `chatBot.jsx:36`): sin token no envía y muestra el bloqueo «Inicia sesión para conversar y guardar tu historial.» con enlace a `/login` (:363-373, estado `requiereLogin`).
- El controlador deriva la identidad **solo del JWT** (`ChatController.java:49-51,143-157`): `usuarioId` del claim `sub` (si falta o está vacío, `IllegalStateException("Token sin usuario")`) y rol del claim `rol` en minúsculas (defecto `cliente`); **nunca del cuerpo**.
- Roles del contrato: ADMIN, ASESOR, CLIENTE. `SecurityConfig.java:71-72`: `GET /api/chat/analytics` exige `hasRole("ADMIN")` y `/api/chat/**` exige `hasAnyRole("ADMIN","ASESOR","CLIENTE")`. Entrada sin autenticación → 401 «No autenticado» y acceso denegado → 403 «Acceso denegado» (:99-109). En las rutas legacy, dueño distinto → 403 `{"error":"No autorizado"}` (`ChatController.java:127-129,136-138`).
- **Discrepancia declarada:** el admin envía `usuarioId` en el cuerpo (`Chatbot.jsx:147-154`, valor `Number(localStorage.getItem("usuarioId")) || 1`) y el controlador lo ignora (solo lee `mensaje`): la autoridad es el JWT aunque ese campo viaje. Además el comentario `Chatbot.jsx:150` menciona «Gemini», obsoleto: el backend no usa Gemini.
- El admin tiene interceptor de respuesta propio (`Servitec-admin-front/src/servicios/api.js:29-41`): ante 401 limpia `token`, `rolUsuario`, `nombreUsuario`, muestra toast «Sesión expirada. Inicie sesión nuevamente.» y redirige a `/login`; ante 403 muestra toast «No tiene permisos para realizar esta acción». No trata 429. Sin embargo, su componente de chat, ante **cualquier** error (401/403/429 incluidos), responde con `generarRespuesta(limpio)` local sin mostrar el error (`Chatbot.jsx:164-169`).

## 4. Request / response exactos (ejemplo ilustrativo anónimo)

Contrato consumido (D-34 ops. 25–32: MD:48,99-104,135-142 y §9.1–§9.6 en MD:376-510; OpenAPI YAML:633-668,669-699,700-734,735-761,762-794,1331-1350,1356-1378):

- **Request** `POST /api/chat/mensaje`: cuerpo opcional `{"mensaje": "…"}`; sin `mensaje` se trata como texto vacío (`ChatController.java:44-51`).
- **Response 200:** `{respuesta, recomendaciones[{id, nombre, precio, stock, categoria, motivo}], proveedor ∈ {deepseek, local}, mensajeId, usuarioId}` (`ChatController.java:56-61`; `RespuestaChatDto.java:9-10` añade `mensajeId` al mapa). `mensajeId` es el id del mensaje `model` persistido, o `null` si la entrada vacía no se persiste (`ChatService.java:183-187,233-239`). `recomendaciones` puede venir vacía. `proveedor` es el efectivo: `deepseek` con clave configurada y respuesta no vacía; `local` sin clave o ante fallo (`ChatService.java:217-230,242-259`). `categoria` se compone como `Categoría / Subcategoría` (`:734-736`).
- **Errores del contrato:** forma `{"error": "…"}` (`GlobalExceptionHandler.java:22-25,54-55`). 400 en feedback: «mensajeId es obligatorio», «El feedback debe ser 1 o -1», «Solo se puede valorar una respuesta del asistente» (`ChatService.java:146-163`); 401 «No autenticado» (`SecurityConfig.java:99-103`); 403 «Acceso denegado» (analytics no ADMIN; `ChatController.java:96-98`) o, en rutas legacy, `{"error":"No autorizado"}`; 404 «Mensaje no encontrado» (feedback de mensaje ajeno/inexistente) y «Usuario no encontrado» (escalamiento; `ChatEscalationService.java:35-37`); 429 con literales de `ChatRateLimitService.java:52-53` («Has enviado demasiados mensajes. Espera un minuto y vuelve a intentarlo.») y `:66-67` («Alcanzaste el límite diario de mensajes del asistente. Inténtalo mañana.»).
- **Rate limit** (`ChatRateLimitService.java:24-71`): límites por usuario en memoria (`ConcurrentHashMap`), ventana deslizante de 60 s y contador diario en zona Lima (`ZoneOffset.ofHours(-5)`); defaults `@Value` 20/minuto y 300/día (`:35-40`, sobrescritos en `application.yml:25-28`). Se reinicia si la API se reinicia y no es multinstancia (`:19-22`). Se invoca **solo** en `POST /api/chat/mensaje` (`ChatController.java:53`) y antes de responder: por eso un mensaje vacío también cuenta; no aplica a `/feedback`, `/escalar`, `/historial` ni `/analytics`.

> **Ejemplo ilustrativo anónimo — no es una captura ni una respuesta real.** Valores ficticios genéricos, solo para mostrar la forma del contrato:

```json
// Request (cuerpo opcional)
{ "mensaje": "Quiero una recomendación de ejemplo, presupuesto de ejemplo" }

// Response 200 (forma ilustrativa; mensajeId 0 es ficticio y también puede ser null)
{
  "respuesta": "Texto ilustrativo de la burbuja del bot.",
  "recomendaciones": [
    { "id": 999, "nombre": "Artículo de ejemplo A", "precio": 649.00,
      "stock": 8, "categoria": "Categoría de ejemplo / Subcategoría de ejemplo", "motivo": "Motivo de ejemplo." }
  ],
  "proveedor": "local",
  "mensajeId": 0,
  "usuarioId": 0
}

// Error 403 legacy (dueño distinto), forma del contrato D-34 §9.3
{ "error": "No autorizado" }

// Error 429 por rate limit (literal del backend; ilustrativo)
{ "error": "Has enviado demasiados mensajes. Espera un minuto y vuelve a intentarlo." }
```

El `usuarioId` de la respuesta es el del claim `sub` del JWT (§3), no un dato del cuerpo.

## 5. Mapeo de respuesta → UI (front público, repos finales)

Constatado en `Fron-Servitec/src/componentes/bot/chatBot.jsx` (archivo completo leído en esta auditoría):

| Campo de respuesta | Uso en la interfaz |
|---|---|
| `respuesta` | Texto de la burbuja del bot. Si viene vacía, fallback constatado: «No obtuve respuesta del asistente.» (:143). |
| `mensajeId` | Recibido en :141 y guardado en el mensaje del bot; habilita los botones de feedback solo si `msg.role === "bot" && msg.mensajeId` (:313-347). En el historial, `id` se mapea a `mensajeId` (:65-66,:69), por lo que los mensajes cargados del backend también muestran feedback. |
| `recomendaciones[]` → tarjeta por producto | `nombre` (título) y `precio` formateado PEN (es-PE, moneda PEN) (:26-34,:285-289), `categoria` (:292-293), `stock` como «X en stock» con clase de bajo stock si `stock <= 3` (:295-303), y `motivo` solo si existe (:305-307). Render en :277-311. |
| Viñetas del texto que empiezan con `• ` | Se **ocultan** cuando hay recomendaciones (:203-212), porque el producto ya va en tarjeta. |
| Lista `recomendaciones` vacía | Sin tarjetas: solo el texto de la burbuja. Es un estado válido del contrato, no un error. |
| `proveedor`, `usuarioId` | **No se renderizan** en el front público. |

- **Feedback:** botones 👍/👎 con `aria-label`/`title` «Respuesta útil» y «Respuesta no útil» (:323-324,:336-337); al pulsar, `POST /api/chat/feedback` con `{mensajeId, valor}` (:195), actualización optimista y reversión silenciosa a `null` si falla (:196-199); texto «Gracias por tu opinión» cuando hay feedback (:341-345).
- **429 en el front público:** `chatBot.jsx` **no tiene rama 429**; el manejo de errores de :150-157 solo distingue 401 y 403, y cualquier otro estado (incluido 429) cae en «No pude conectar con el asistente. Inténtalo de nuevo.» (:157). No muestra el literal del backend ni un estado de límite (brecha §10 f).
- **Admin (brecha declarada):** `Servitec-admin-front/src/components/Chatbot.jsx` consume solo `respuesta` (:155-158), con `generarRespuesta(limpio)` local si viene vacía o ante cualquier fallo (:164-169); no mapea `recomendaciones[]` ni `mensajeId`; no usa feedback, escalamiento, analytics ni historial del backend. Su historial local está en `localStorage` bajo `servitec_chatbot_historial`, cargado/guardado con `slice(-50)` (:86-110), y limpiar solo reinicia el estado local (:182-188).

## 6. Autenticación y errores → estados de UI (cruce con E-01..E-08 de D-50)

Estados de interfaz separados y no colapsables: sin sesión (bloqueo a login), cargando historial, escribiendo, vacío/sin recomendaciones y error de conexión son estados distintos. Tabla disparador / literal constatado / código D-50 — todo texto citado lleva fuente; lo no constatado se rotula «diseño objetivo D-50» y **no** se inventan textos de UI:

| Disparador | Literal constatado en código (repos finales) | Código D-50 |
|---|---|---|
| Sin sesión (sin token en `localStorage`) | Bloqueo «Inicia sesión para conversar y guardar tu historial.» con enlace a `/login` (`chatBot.jsx:363-373`, `requiereLogin`) | E-06 (exigir login) |
| Cargando historial | «Cargando tu conversación…» (`chatBot.jsx:259-261`) | — (estado de carga, sin código E propio) |
| Escribiendo respuesta | Burbuja de puntos suspensivos (`chatBot.jsx:351-360`, sin texto) | — |
| 401 al enviar | «Tu sesión expiró. Inicia sesión para continuar y guardar tu historial.» y `requiereLogin=true` (`chatBot.jsx:153-160`) | E-06 |
| 403 al enviar | «No tienes permisos para usar el asistente.» (`chatBot.jsx:155-156`) | E-06 |
| Falla de conexión (sin respuesta HTTP) | «No pude conectar con el asistente. Inténtalo de nuevo.» (`chatBot.jsx:157`) | — |
| **429 al enviar** | El front público no distingue 429: cae en el mensaje genérico «No pude conectar con el asistente. Inténtalo de nuevo.» (`chatBot.jsx:150-157`); no muestra el literal del backend ni un estado de límite (brecha §10 f) | — |
| Error al cargar historial distinto de 401 | Sin mensaje en el catch: solo se trata 401 (`chatBot.jsx:75-79`); otros estados se silencian y queda el estado inicial | — |
| Mensaje vacío (sin `mensaje`) | «Escribe una pregunta sobre el catálogo, citas, usuarios, contacto u horarios.» (`ChatService.java:183-187`, `recomendaciones=[]`, `proveedor="local"`, `mensajeId=null`) | E-01 |
| Proveedor sin clave o caído | Responde `local` con datos reales, sin error visible por la caída (`ChatService.java:250-258`) | E-05 |
| Sin producto dentro del presupuesto | **Código actual:** si ningún producto cabe, recomienda fuera de presupuesto igual (§8) — el texto E-03 de D-50 («No encontré productos de esa categoría dentro de tu presupuesto de S/ X…») es **diseño objetivo, no constatado** en el código | E-03 (**vigente**, ver §8) |
| Falla el `POST /api/chat/feedback` | Sin mensaje de error: el estado optimista se revierte silenciosamente a `null` (`chatBot.jsx:196-199`) | — |
| **Admin:** ante **cualquier** error (401/403/429 incluidos) | Responde con `generarRespuesta(limpio)` local sin mostrar el error (`Chatbot.jsx:164-169`); el interceptor de `servicios/api.js:29-41` sí trata 401 y 403 en otras vistas (toast/redirección), pero el componente de chat lo enmascara; el comentario `:150` menciona «Gemini» (obsoleto) | E-06 incumplido en ese componente (brecha §10 d) |
| Persistencia de historial no disponible | Sin mensaje propio constatado en el front para este caso (el front limpia la vista aunque falle el borrado) — mensaje honesto = diseño objetivo | E-07 |

Los códigos E-02 (sin coincidencia), E-04 (catálogo sin datos) y E-08 (dato obligatorio ausente) son diseño objetivo de D-50 §8: en el código constatado existen ramas locales de respuesta (p. ej. el fallback «Solo tengo datos de SERVITEC…» de `respuestaLocal()`), pero sus textos y flujos completos no se afirman aquí como implementados literalmente.

## 7. Historial

- **Rutas propias** (alcance = dueño del JWT): `GET /api/chat/historial` (op. 29, `ChatController.java:103-106`) y `DELETE /api/chat/historial` (op. 30, `:109-118`; responde `{"mensaje":"Historial limpiado correctamente","usuarioId"}`). El front público las usa (§2).
- **Rutas heredadas de compatibilidad:** `GET /api/chat/historial/{usuarioId}` (op. 31, `:124-131`) y `DELETE /api/chat/limpiar/{usuarioId}` (op. 32, `:133-141`): solo se autorizan si el `usuarioId` de la ruta coincide con el dueño del token; si no, 403 `{"error":"No autorizado"}`.
- El admin **no** llama al historial del backend: guarda su conversación en `localStorage` bajo `servitec_chatbot_historial` (`Chatbot.jsx:86-110`) y limpiar solo reinicia el estado local (:182-188).
- **Persistencia:** la entidad `ChatMessage` (`ChatMessage.java:11-41`) mapea la tabla `chat_messages` con **8 campos** (`id`, `usuarioId`, `rol`, `contenido`, `creadoEn`, `feedback`, `feedbackComentario`, `feedbackEn`) e índice `idx_chat_messages_usuario (usuario_id, creado_en)` (:12-14). `db/migrations/V5__chat_feedback.sql:1-8` existe pero **solo** ejecuta `ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS feedback ... / feedback_comentario ... / feedback_en ...`; **ninguna migración Flyway V1–V5 crea la tabla** (el propio comentario de V5 :2-4 lo declara). En ejecución principal `application.yml:18` trae `ddl-auto: update`, por lo que Hibernate crea/mantiene la tabla (10 tablas y 57 campos en runtime según `docs/repos-finales.md` §2.3). En el perfil `test`, `application-test.yml:8` usa `ddl-auto: validate` y `:12` Flyway `filesystem:db/migrations`: por lectura, una BD de test migrada solo por Flyway fallaría el `validate` por faltar `chat_messages`.
- **D-40 3.ª pasada (2026-12-15, DEC-184):** 0/7 casos con evidencia, bloqueada por autenticación PostgreSQL contra `servitec_test` (sin alcanzar Flyway ni Hibernate `validate`); el bloqueo histórico 2026-12-10 fue `missing table [chat_messages]`. Conclusión honesta: **el contrato de historial es verificable por lectura; la persistencia efectiva no quedó verificada en una corrida**. I-05 de D-50 queda «diseñado, persistencia no verificada».

## 8. Endpoint de recomendación — estado real en los repos finales

No existe ruta dedicada de recomendación: el controlador completo expone las **ocho operaciones** del §2. La recomendación se resuelve así, dentro de `POST /api/chat/mensaje` (`ChatService.java`):

1. `pideRecomendacion(texto)` decide si la consulta pide recomendación (verbos de recomendar/comprar, categoría/hardware mencionado sin ser conteo, «presupuesto», etc.).
2. `recomendar(texto)` (:590-663) elige **máx. 4** productos con stock (`MAX_RECOMENDACIONES = 4`, :69), filtra por interés de categoría/subcategoría, aplica presupuesto (:606-618), ordena (precio ascendente si pide barato; descendente si hay presupuesto o pide potente/gamer; si no, stock y precio) y diversifica por categoría antes de completar. Cada resultado es un `RecomendacionDto` `(id, nombre, precio, stock, categoria, motivo)`.
3. `extraerPresupuesto(texto)` (:717-732) extrae el monto: patrones «presupuesto|hasta|menos de|máximo…» + monto, o monto seguido de «soles|S/».
4. `categoriaProducto(p)` (:734-736) devuelve `Categoría / Subcategoría`.

Si en el futuro se creara un endpoint dedicado, debe conservar los nombres de campo de D-50 §6 (interfaz futura, no ruta existente): `id, nombre, precio, stock, categoria, motivo`.

**E-03 vigente (constatado en `ChatService.java:606-618`):** el bloque de presupuesto de `recomendar()` solo reemplaza la base cuando hay productos dentro del presupuesto: `if (!dentro.isEmpty()) { base = dentro; }` (:615-617); si ninguno cabe, la lista no se reemplaza y se recomiendan productos **fuera** de presupuesto igual. Queda prohibido presentar eso como «dentro de presupuesto» (D-50 E-03). D-20 reauditado constata HU-44 hecha con observación por este filo. Corregirlo es trabajo de código del carril D-51 (§10 a), no algo que este documento haya construido.

**Proveedor (repos finales):** `generarRespuesta()` (`ChatService.java:242-259`) resuelve consulta exacta/FAQ/saludo locales (:210-225,242-247) → `local`; con clave configurada → DeepSeek con `proveedor="deepseek"`; sin clave o ante fallo/vacío → `respuestaLocal` con `proveedor="local"` (:250-258). Los `@Value` de `ChatService.java:96-103` tienen defaults que `application.yml:29-34` sobrescribe (modelo y URL incluidos). `promptSistema()` (:261 y siguientes) ordena usar solo datos reales y solo las recomendaciones calculadas, en viñetas «• …». **No hay Watson ni Gemini** en `Servitec-api/src` ni en `Fron-Servitec/src` (grep `watson|gemini` = 0); el único match es el comentario obsoleto `Servitec-admin-front/src/components/Chatbot.jsx:150`.

### 8.1 Escalamiento (op. 26)

`POST /api/chat/escalar` (`ChatController.java:71-77`): cuerpo opcional `{motivo}`; identidad por JWT. `ChatEscalationService.escalar` (`:35-61`) busca el usuario (404 «Usuario no encontrado»), notifica a todos los usuarios con rol `admin` y `asesor` mediante `NotificacionService.crear` con tipo `chat`, recorta el motivo a 200 caracteres y el detalle a 300 (:25,:45-48), y responde `{mensaje, notificados, usuarioId, correoContacto}`. También se dispara desde `POST /api/chat/mensaje` cuando el texto pide asesor (`ChatService.java:197-208`). Ningún front llama a `/api/chat/escalar` (grep 0 en ambos `src`).

### 8.2 Feedback (op. 27)

`POST /api/chat/feedback` (`ChatController.java:80-91`): lee `mensajeId`, `valor` y `comentario`. `ChatService.registrarFeedback` (:146-163): `mensajeId` nulo → 400 «mensajeId es obligatorio»; `valor` distinto de 1 o -1 → 400 «El feedback debe ser 1 o -1»; busca el mensaje del propio usuario (`findByIdAndUsuarioId`, 404 «Mensaje no encontrado»); si el rol no es `model` → 400 «Solo se puede valorar una respuesta del asistente»; guarda `feedback`, `feedbackComentario` (recortado a 300 o `null`) y `feedbackEn`; responde 200 `{"mensaje":"Gracias por tu opinión"}` (:90). El front público lo usa (`chatBot.jsx:195`, sin `comentario`); el admin no.

### 8.3 Analytics (op. 28)

`GET /api/chat/analytics` (`ChatController.java:94-100`): solo `admin`; si no, 403 «Acceso denegado». `ChatAnalyticsService.resumen()` (:28-55) devuelve `totalMensajes`, `mensajesUsuario` (`user`), `mensajesBot` (`model`), `usuarios`, `feedbackPositivo` (1), `feedbackNegativo` (-1), `ultimos7Dias` (7 días por día) y `topPreguntas` (hasta 10). Ningún front lo consume (grep 0 en ambos `src`).

## 9. Configuración (solo nombres, jamás valores)

| Nombre (propiedad / variable) | Efecto declarado | Fuente |
|---|---|---|
| `app.deepseek.api-key` ← `DEEPSEEK_API_KEY` | Con clave → `proveedor=deepseek`; sin clave → `local` (D-34 §9.1) | `Servitec-api/src/main/resources/application.yml:25-34` |
| `app.deepseek.model` ← `DEEPSEEK_MODEL` (defecto `deepseek-ai/deepseek-v4.1-flash-1017`) | Modelo de chat usado en la llamada al proveedor | `application.yml:33` |
| `app.deepseek.url` ← `DEEPSEEK_URL` (defecto `https://api-cdn.deploy.com/api/v1/chat/completions`) | Endpoint del proveedor de chat | `application.yml:34` |
| `app.chat.rate-limit-per-minute` ← `CHAT_RATE_LIMIT_PER_MINUTE` (defecto 20) | Límite por minuto por usuario (ventana 60 s) | `application.yml:25-28`; `ChatRateLimitService.java:35-40` |
| `app.chat.rate-limit-per-day` ← `CHAT_RATE_LIMIT_PER_DAY` (defecto 300) | Límite diario por usuario (zona Lima UTC-5) | `application.yml:25-28`; `ChatRateLimitService.java:28,35-40` |
| `VITE_API_URL` | URL base del cliente HTTP del front (público y admin); `baseURL` con default `http://localhost:8080` y `timeout: 10000` | `Fron-Servitec/src/servicios/api.js:7-18`; `Servitec-admin-front/src/servicios/api.js:11-45`; `docs/repos-finales.md` §2.1–§2.3 |

Los `.env` y `.env.example` de ambos fronts están versionados solo con claves `VITE_*` sin secretos (`docs/repos-finales.md` §2.1–§2.3); no se abrieron ni se transcribieron valores. **Ningún valor** de `.env`, clave de API ni secreto JWT aparece en este documento ni en el manifiesto; de `application.yml:36` solo se nombra `JWT_SECRET` como residual abierto RS-01 (sin valor).

**Procedencia histórica:** en el monorepo legado L1 (2026-12-10) existían además `CHAT_PROVIDER` y variables `GEMINI_*`/`WATSON_*`; no existen en los repos finales.

## 10. Brechas y trabajo de código remitido

Nada de esto se atribuye como hecho por D-51; cada brecha lleva su carril y la evidencia que la cerraría:

| # | Brecha | Carril / repo | Evidencia que la cerraría |
|---|---|---|---|
| a | **E-03 vigente**: `recomendar()` no respeta el presupuesto cuando ningún producto cabe (`Servitec-api` `ChatService.java:606-618`, §8) | `Servitec-api` — Yaxon (titular del asistente) con apoyo de Juan backend (`plan-de-accion.md`) | Commit en `Servitec-api` + corrida D-53 con un caso sin producto dentro de presupuesto que devuelva la conducta E-03 |
| b | **Provisión/`chat_messages` en pruebas**: V5 solo hace `ALTER TABLE IF EXISTS`; la tabla la crea Hibernate con `ddl-auto: update`; el perfil `test` usa `validate`, así que una BD limpia migrada solo por Flyway falla por `missing table`; D-40 3.ª pasada 2026-12-15 quedó 0/7 por autenticación PostgreSQL (DEC-184) | `Servitec-api` / entorno de pruebas — carril backend, con su propia DEC | Resolver provisión de `servitec_test`, migración equivalente o acceso PostgreSQL; corrida que cree/valide la tabla y batería sin bloqueo |
| c | **Convergencia de clones**: cerrada/no aplica como acción | Antecedente histórico: monorepo legado L1/L2; los repos finales son tres repositorios independientes en `main` | No presentar la divergencia L1/L2 como estado actual; el monorepo legado queda solo como procedencia histórica |
| d | **Alineación del admin**: envía `usuarioId` ignorado (`Chatbot.jsx:147-154`), comentario obsoleto «Gemini» (`:150`), no mapea `recomendaciones[]` ni `mensajeId`, oculta 401/403/429 con respuesta local (:164-169), no usa feedback, historial del backend, escalamiento ni analytics; guarda historial en `localStorage` `servitec_chatbot_historial` (:86-110) | `Servitec-admin-front` — front/admin | Componente admin alineado al contrato (o alcance declarado) + captura D-53 |
| e | **Tests del chat**: existe `ChatRateLimitServiceTest` con 3 métodos en la suite real (17 métodos / 4 clases); `ApiIntegrationTest` (12 métodos) no tiene rutas `/api/chat` (grep 0 en `Servitec-api/src/test`); la suite no fue ejecutada en la auditoría y D-40 quedó 0/7 | `Servitec-api` — backend/tests | Test(s) de integración de los endpoints de chat + corrida registrada |
| f | **Cobertura UI de funciones nuevas**: el front público no maneja 429 (cae en error genérico de conexión) ni envía `comentario` de feedback; ningún front consume `/escalar` ni `/analytics`; el admin no usa feedback ni recomendaciones | `Fron-Servitec` / `Servitec-admin-front` | Cambio en front/admin + captura D-53 (cuando se verifique funcionamiento) |

## 11. Verificación realizada / no realizada

| Contrastado por lectura (auditoría 2026-12-15) | No ejecutado (declarado) |
|---|---|
| Pines de los tres repos finales (`docs/repos-finales.md` §1 y `.git/refs/heads/main` leídos); `chatBot.jsx` completo y `api.js` del front público; `Chatbot.jsx` y `api.js` del admin; `ChatController.java`; partes citadas de `ChatService.java`; `ChatRateLimitService.java`; `ChatEscalationService.java`; `ChatAnalyticsService.java`; `RespuestaChatDto.java`; `RecomendacionDto.java`; `ChatMessage.java`; `SecurityConfig.java`; `GlobalExceptionHandler.java`; `application.yml` (solo nombres/defaults hasta :34, sin leer ni transcribir :36); `application-test.yml` (:8,:12); `V5__chat_feedback.sql`; listado y conteo de tests y grep `/api/chat` en tests; `tools/chat-eval/README.md` (ruta y URL por defecto, no verificada); D-34/D-20/D-39/D-40/D-42/D-50 actualizados en disco. | **Sin levantar servicios, sin correr tests ni smoke** en la auditoría; sin afirmación de funcionamiento en vivo o en producción; sin persistencia afirmada en corrida (D-40 3.ª pasada 0/7, DEC-184); la evidencia de funcionamiento con capturas/video es **D-53**. |

## 12. Trazabilidad corta

HU-39..45 → intención D-50 (§9.1: HU-39 transporte, HU-40 FAQ, HU-41/HU-42 historial, HU-43 recomendaciones junto a la respuesta, HU-44 presupuesto, HU-45 sin coincidencia/escalamiento) → operaciones D-34 (25–32) → constatado en ruta/componente de los repos finales: HU-39/HU-40 → `POST /api/chat/mensaje` (op. 25; `chatBot.jsx` público y `Chatbot.jsx` admin); HU-41/HU-42 → `GET`/`DELETE /api/chat/historial` (ops. 29–30, solo front público; persistencia no verificada en corrida, §7) — el admin usa `localStorage`; HU-43 → campo `recomendaciones[]` → tarjetas (solo front público); HU-44 → `recomendar()` + `extraerPresupuesto()` con E-03 **vigente** (§8; D-20 lo constata hecha con observación); HU-45 → fallback local del servicio y escalamiento explícito (`POST /api/chat/escalar`, op. 26) y por texto (`ChatService.java:197-208`); D-20 lo constata **parcial**. Funciones nuevas fuera del backlog D-20: feedback (op. 27), analytics (op. 28, solo ADMIN) y escalamiento (op. 26). D-51 no redefine intenciones (eso es D-50) ni escribe los diez diálogos (D-54).

## 13. Salvedades obligatorias

1. **No Watson** (DEC-023, `AGENTS.md`): en los repos finales el proveedor externo es DeepSeek + respaldo `local`; no existen Watson ni Gemini (solo el comentario obsoleto `Servitec-admin-front/src/components/Chatbot.jsx:150`); la divergencia multi-proveedor pertenece al monorepo legado L1 como procedencia histórica.
2. **D-20 reauditado (2026-12-15):** 44 HU hechas en código (HU-44 hecha con observación E-03) y HU-45 parcial; se conservan DEC-037/DEC-041 como procedencia histórica si se citan, sin presentar el asistente como cerrado.
3. **`chat_messages` y D-40:** la tabla la crea Hibernate (`ddl-auto: update`; 8 campos e índice); `V5__chat_feedback.sql` solo hace `ALTER TABLE IF EXISTS`; ninguna migración Flyway V1–V5 crea la tabla; el perfil `test` usa `validate`; 10 tablas y 57 campos en runtime; D-40 3.ª pasada (2026-12-15) 0/7 por autenticación PostgreSQL (DEC-184); la persistencia efectiva no está verificada en corrida.
4. **Seguridad D-42:** sin reproducir secretos ni valores (solo nombres); 12 riesgos RS-01…RS-12 abiertos: RS-01 (fallback de secreto JWT, sin su valor), RS-02 (sin rate-limit/MFA en el login; el rate limit del chat no cubre `/api/auth/login`), RS-08 (sin auditoría), RS-09…RS-12 (datos a DeepSeek, PII en `chat_messages`, abuso/coste, `.env` de fronts). El rate limit del chat es en memoria (20/min y 300/día) y solo aplica a `POST /api/chat/mensaje`. Identidad y rol solo desde el JWT.
5. **Prohibido afirmar «integración funcionando» en vivo/producción o tests verdes**: no hay corrida ni captura que lo sostenga; D-40 quedó 0/7; la evidencia de funcionamiento con capturas/video es D-53.
6. **Alcance por repo:** el código vive en `../repos-finales/Fron-Servitec`, `../repos-finales/Servitec-admin-front` y `../repos-finales/Servitec-api` (solo lectura, sin copiar código); este circuito deposita documentos en ServitecPI (`entregables/D-51-integracion-con-la-api/`) y ningún commit mezcla ambos repos. El monorepo legado queda solo como procedencia histórica.
7. **Datos demo:** `@servitec.pe` visibles sin difuminar por diseño (`AGENTS.md`); no aplica difuminado alguno en este entregable documental.

Inventario de fuentes, pines, ruta:línea por afirmación, conteos de grep y errores literales de herramientas: [`_fuentes/D-51-manifiesto-fuentes-inventario.md`](_fuentes/D-51-manifiesto-fuentes-inventario.md). Sin bloques de código copiados de los repositorios finales o del monorepo legado: solo rutas, nombres de método/clase, firmas mínimas, contratos ya documentados en D-34 y literales cortos de UI/errores constatados.

## 14. Registro de actualización (2026-12-15)

- **Fuente:** auditoría de solo lectura de los tres repositorios finales con pines `Fron-Servitec main @ 163cf4e9d0d055ffaa932dc70186d17554291760`, `Servitec-admin-front main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`, `Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (`docs/repos-finales.md` §1–§3).
- **Cambios aplicados:** cabecera con pines finales y monorepo legado como procedencia histórica; bloque de actualización; §1 conservada como lectura histórica 2026-12-10; §2 mapa real (`chatBot.jsx:58,136,180,195`; `Chatbot.jsx:151`; montaje `App.jsx:2,10`/`Dashboard.jsx:7,612`; 8 operaciones 25–32); §3 auth por JWT, `SecurityConfig:71-72` e interceptores; §4 respuesta de cinco campos con `mensajeId`, errores 400/401/403/404/429 y rate limit 20/min–300/día solo en `/mensaje`; §5/§6 mapeo de `mensajeId`, feedback y brecha 429 del front, alineación admin; §7 persistencia Hibernate/V5/test/D-40; §8 E-03 vigente, DeepSeek+local y subsecciones 8.1 escalamiento, 8.2 feedback, 8.3 analytics; §9 solo nombres/defaults sin valores; §10 brechas actualizadas (E-03, provisión `chat_messages`, convergencia cerrada histórica, admin, tests 17/4, cobertura UI); §11 verificación por lectura sin ejecución; §12 trazabilidad reauditada; §13 siete salvedades actualizadas.
- **Fuentes por pieza (ruta:línea):** `Fron-Servitec/src/componentes/bot/chatBot.jsx:23-24,36,49-83,86-101,117-168,177-201,203-212,258-261,277-311,313-347,363-373`; `Fron-Servitec/src/servicios/api.js:7-18`; `Fron-Servitec/src/App.jsx:2,10`; `Fron-Servitec/package.json:6-9,27`; `Servitec-admin-front/src/components/Chatbot.jsx:11-15,17-30,86-110,135-173,150,182-188`; `Servitec-admin-front/src/servicios/api.js:11-45`; `Servitec-admin-front/src/pages/dashboard/Dashboard.jsx:7,612`; `Servitec-admin-front/package.json:9,23`; `Servitec-api/.../controller/ChatController.java:24,44-64,71-77,80-91,94-100,103-118,124-141,143-157`; `service/ChatService.java:63-69,96-103,133-163,165-171,181-240,242-259,261 y siguientes,590-663,714-736`; `service/ChatRateLimitService.java:16-71`; `service/ChatEscalationService.java:25-61`; `service/ChatAnalyticsService.java:28-55`; `dto/chat/RespuestaChatDto.java:9-10`; `dto/chat/RecomendacionDto.java`; `model/ChatMessage.java:11-41`; `config/SecurityConfig.java:71-72,99-109`; `exception/GlobalExceptionHandler.java:22-25,54-55`; `db/migrations/V5__chat_feedback.sql:1-8`; `src/main/resources/application.yml:18,22,25-34` (solo nombres/defaults; `:36` no se leyó ni transcribió su valor); `src/test/resources/application-test.yml:8,12`; tests `ApiIntegrationTest` (12), `BootstrapContextTest` (1), `P07DatabaseFailureTest` (1), `service/ChatRateLimitServiceTest` (3); `tools/chat-eval/README.md` (URL Render no verificada); D-34 (MD:48,99-104,135-142,376-510; YAML:633-794,1331-1378); D-20/D-39/D-40/D-42/D-50 actualizados.
- **Conservado como procedencia histórica:** §1 (lectura 2026-12-10), extracciones del informe Grupo 10 y `_fuentes/`, diseño D-50 (§6/§8), salvedades de evidencia no capturada y menciones al monorepo legado.
- **No ejecutado:** sin pruebas ni smoke en esta auditoría; D-40 3.ª pasada 0/7 (DEC-184); sin capturas ni video (D-53). Manifiesto: [`_fuentes/D-51-manifiesto-fuentes-inventario.md`](_fuentes/D-51-manifiesto-fuentes-inventario.md) §§8–9.
