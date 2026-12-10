# D-51 — Integración con la API

- **Entregable:** D-51 (bloque 4, AT3) — «Extensión que consulta el sistema, con autenticación y mapeo de respuesta» (`data-entregables.json:478-492`).
- **Destino:** `entregables/D-51-integracion-con-la-api/`
- **Dependencias:** D-50 (diseño del asistente) y D-34 (especificación de API), ambas `hecho`.
- **Pin normativo del código (monorepo):** N1 remoto `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` (`main` = `feat/paul-cambios`, 2026-12-10T05:05:25Z, «refactor(chat): deja DeepSeek como unico proveedor y elimina Gemini/Watson»), https://github.com/DevJuanP/SERVITEC-Monorepo — leído sin checkout por URL cruda/GitHub API en ese SHA. Divergencias locales declaradas: L1 `824491c8c928f526c32a1a9c910139a267b8b7b9` (working tree `feat/paul-cambios`, multi-proveedor) y L2 `ca7dafa26ae7246a4d416661e3f6025db5dbc209` (`main` local, sin backend de chat). Inventario auditable, método y ruta:línea en [`_fuentes/D-51-manifiesto-fuentes-inventario.md`](_fuentes/D-51-manifiesto-fuentes-inventario.md).

> **Caja de salvedades (detalle en §7).** No se usa IBM Watson (DEC-023): proveedor normativo DeepSeek por créditos + `local` (D-34 §9.1, pin N1); la divergencia multi-proveedor de L1 se declara, no se adopta. HU-44 es No Done y HU-45 es Parcial (DEC-037/DEC-041): la integración documentada no presenta el asistente como cerrado ni la recomendación dentro de presupuesto como garantizada. La tabla `chat_messages` no existe en Flyway V1–V4 de ningún pin pese a la entidad JPA, y D-40 quedó 0/7 por `missing table [chat_messages]` (DEC-070..077): que exista código de chat en N1 no equivale a persistencia ni batería verificadas. Seguridad (D-42): sin reproducir secretos ni valores (solo nombres); residuales abiertos RS-01 (secreto JWT por defecto, sin su valor), RS-02 (sin rate-limit/MFA), RS-08 (sin auditoría); identidad y rol solo desde el JWT. Prohibido afirmar «integración funcionando» en vivo/producción o tests verdes del chat: no hay corrida ni captura en esta corrida — eso es D-53. Este circuito deposita documentos en ServitecPI; el código vive en `../SERVITEC-Monorepo` y ningún commit mezcla ambos repos. Datos demo `@servitec.pe` visibles por diseño, sin difuminar.

## 1. Resolución de la tensión `falta` / `donde`

| Lo que dice el JSON (D-51) | Lo constatado por pin | Veredicto |
|---|---|---|
| `donde` = «No existe integración.» | En L2 (`ca7dafa…`, `main` local obsoleto) no hay backend de chat: controladores sin `ChatController` y front con bot viejo por palabras clave sobre datos estáticos, sin llamada a `/api/chat`. En N1 (`33a17d8…`) el front público conectado y el admin ya llaman a `POST /api/chat/mensaje` (ver §3). | «No existe integración» es cierto **en L2**; en N1 la integración front↔API **ya existe en el monorepo** (no creada por D-51). |
| `falta` = «Construir el endpoint de recomendación y conectarlo a la extensión.» | En N1 el controlador completo expone solo las cinco rutas del chat (§3, §8); **no existe ruta dedicada de recomendación**: la recomendación se resuelve dentro de `POST /api/chat/mensaje` vía `pideRecomendacion()` + `recomendar()` (§9). El front público ya está conectado a esa ruta. | No hay endpoint dedicado que construir *para conectar*: la conexión ya existe en N1. Lo que queda es trabajo de código del monorepo (E-03, migración, convergencia de clones, alineación del admin, tests), remitido en §11. **Este circuito (D-51) no construye código** y no atribuye esa construcción a sí mismo. |

## 2. Mapa extensión ↔ API

Componentes que llaman al chat en N1 (verificado por lectura completa y grep `/api/chat`: front público = 3 llamadas en `chatBot.jsx`; admin = 1 llamada en `Chatbot.jsx`; ningún otro componente de `apps/front/src` ni de `apps/admin/src` llama al chat en el pin leído — conteos en el manifiesto):

| Componente (N1) | Método + ruta | Para qué |
|---|---|---|
| Front público `apps/front/src/componentes/bot/chatBot.jsx` | `POST /api/chat/mensaje` (op. 25 D-34) | Enviar `mensaje` y recibir `respuesta` + `recomendaciones[]` (tarjetas) |
| Front público `chatBot.jsx` | `GET /api/chat/historial` (op. 26) | Cargar el historial propio al abrir el chat |
| Front público `chatBot.jsx` | `DELETE /api/chat/historial` (op. 27) | Limpiar el historial propio (la vista se limpia aunque el backend falle) |
| Admin `apps/admin/src/components/Chatbot.jsx` | `POST /api/chat/mensaje` (op. 25) | Enviar el mensaje; consume **solo** `respuesta` (sin tarjetas); además envía `usuarioId` en el cuerpo, que el controlador ignora (§4) |

Rutas del servidor que sirven ese mapa (controlador completo de N1, una sola clase `@RequestMapping("/api/chat")`): `POST /mensaje`, `GET /historial`, `DELETE /historial`, y las heredadas `GET /historial/{usuarioId}` y `DELETE /limpiar/{usuarioId}`. No hay ninguna ruta de recomendación dedicada.

## 3. Autenticación

- El JWT viaja como `Authorization: Bearer <token>`, inyectado por el interceptor de `axios` del cliente HTTP de cada front (`apps/front/src/servicios/api.js` y `apps/admin/src/servicios/api.js` en N1: lee la clave `token` de `localStorage` y, si existe, añade la cabecera `Bearer`). El front público además comprueba sesión antes de enviar (`haySesion`): sin token no envía y muestra el bloqueo «Inicia sesión para conversar…» con enlace a `/login` (estado `requiereLogin`).
- El controlador deriva la identidad **solo del JWT**: `usuarioId` del claim `sub` y rol del claim `rol` — **nunca del cuerpo** (D-34 §9.1; en L1 `ChatController.java:92-106`, idéntico en la lectura cruda de N1). Si el token no trae sujeto utilizable, el controlador no prosigue (error interno de token sin usuario, no un campo del cuerpo).
- Roles del contrato (D-34 op. 25): ADMIN, ASESOR, CLIENTE. En N1, `SecurityConfig` exige uno de esos roles para `/api/chat/**` (lectura cruda de N1; en L1 `SecurityConfig.java:71`, mismo matcher).
- **Discrepancia declarada:** el admin envía `usuarioId` en el cuerpo (`Chatbot.jsx` en L1:147-154, mismo envío en N1) y el controlador lo ignora (solo lee `mensaje`): la autoridad es el JWT aunque ese campo viaje. Enviarlo como si mandara es una brecha de alineación del componente admin (§11), no una vía de identidad.
- El admin tiene además un interceptor de respuesta propio (N1): ante 401 limpia la sesión/redirige a login y ante 403 muestra toast; pero su componente de chat, ante **cualquier** error, responde con su generador local sin mostrar el error (§6).

## 4. Request / response exactos (ejemplo ilustrativo anónimo)

Contrato consumido (D-34 §9.1, ops. 25–29; schemas `ChatResponse`/`Recomendacion` en `D-34-openapi.yaml:1198-1210`, historial en `:1216-1224`):

- **Request** `POST /api/chat/mensaje`: cuerpo opcional `{"mensaje": "…"}`; sin `mensaje` se trata como texto vacío.
- **Response 200:** `{respuesta, recomendaciones[{id, nombre, precio, stock, categoria, motivo}], proveedor ∈ {deepseek, local}, usuarioId}`. `recomendaciones` puede venir vacía (D-34 §9.1; D-50 §6). `proveedor` refleja el proveedor efectivo: `deepseek` con clave configurada, `local` sin clave o ante fallo (respaldo silencioso, E-05).
- **Errores del contrato:** 401 (sin autenticación válida) y 403 (sin permiso; en rutas legacy, dueño distinto → `{"error": "No autorizado"}`, D-34 §9.3).

> **Ejemplo ilustrativo anónimo — no es una captura ni una respuesta real.** Valores ficticios genéricos, solo para mostrar la forma del contrato:

```json
// Request (cuerpo opcional)
{ "mensaje": "Quiero una recomendación de ejemplo, presupuesto de ejemplo" }

// Response 200 (forma ilustrativa)
{
  "respuesta": "Texto ilustrativo de la burbuja del bot.",
  "recomendaciones": [
    { "id": 999, "nombre": "Artículo de ejemplo A", "precio": 649.00,
      "stock": 8, "categoria": "Categoría de ejemplo", "motivo": "Motivo de ejemplo." }
  ],
  "proveedor": "local",
  "usuarioId": 0
}

// Error 403 legacy (dueño distinto), forma del contrato D-34 §9.3
{ "error": "No autorizado" }
```

El `usuarioId` de la respuesta es el del claim `sub` del JWT (§3), no un dato del cuerpo.

## 5. Mapeo de respuesta → UI (front público, N1)

Constatado en `chatBot.jsx` de N1 (mismo mapeo que L1:140-143 y :258-292; el ejecutor verificó el archivo completo en crudo):

| Campo de respuesta | Uso en la interfaz |
|---|---|
| `respuesta` | Texto de la burbuja del bot. Si viene vacía, fallback constatado: «No obtuve respuesta del asistente.» |
| `recomendaciones[]` → tarjeta por producto | `nombre` (título), `precio` formateado PEN (es-PE, moneda PEN), `categoria`, `stock` como «X en stock» con clase de bajo stock si `stock <= 3`, y `motivo` solo si existe. |
| Viñetas del texto que empiezan con `• ` | Se **ocultan** cuando hay recomendaciones, porque el producto ya va en tarjeta (evita duplicar el mismo producto en texto y tarjeta). |
| Lista `recomendaciones` vacía | Sin tarjetas: solo el texto de la burbuja. Es un estado válido del contrato, no un error. |
| `proveedor`, `usuarioId` | **No se renderizan** en el front público (constatado: solo se consumen `respuesta` y `recomendaciones`). |

**Admin (brecha declarada):** consume solo `respuesta` (con fallback a su generador local si viene vacía o si la llamada falla); no mapea `recomendaciones[]` a tarjetas. El historial del admin se guarda en `localStorage` (clave propia del panel) y no usa las rutas de historial del backend (§7).

## 6. Autenticación y errores → estados de UI (cruce con E-01..E-08 de D-50)

Estados de interfaz separados y no colapsables: sin sesión (bloqueo a login), cargando historial, escribiendo, vacío/sin recomendaciones y error de conexión son estados distintos (criterio de la investigación web de la spec). Tabla disparador / literal constatado / código D-50 — todo texto citado lleva fuente; lo no constatado se rotula «diseño objetivo D-50» y **no** se inventan textos de UI:

| Disparador | Literal constatado en código | Código D-50 |
|---|---|---|
| Sin sesión (sin token en `localStorage`) | Bloqueo «Inicia sesión para conversar y guardar tu historial.» con enlace a `/login` (front público, `requiereLogin`) | E-06 (exigir login) |
| Cargando historial | «Cargando tu conversación…» (front público) | — (estado de carga, sin código E propio) |
| Escribiendo respuesta | Burbuja de puntos suspensivos (front público, sin texto) | — |
| 401 al enviar | «Tu sesión expiró. Inicia sesión para continuar y guardar tu historial.» (front público; coincide literal con D-50 §8 E-06) | E-06 |
| 403 al enviar | «No tienes permisos para usar el asistente.» (front público) | E-06 |
| Falla de conexión (sin respuesta HTTP) | «No pude conectar con el asistente. Inténtalo de nuevo.» (front público) — es el mensaje de transporte; **no** se le inventa un código E nuevo | — |
| Mensaje vacío (sin `mensaje`) | «Escribe una pregunta sobre el catálogo, citas, usuarios, contacto u horarios.» (`ChatService`, respuesta local con lista vacía y `proveedor=local`) | E-01 |
| Proveedor sin clave o caído | Responde `local` con datos reales, sin error visible por la caída | E-05 |
| Sin producto dentro del presupuesto | **Código actual:** si ningún producto cabe, recomienda fuera de presupuesto igual (§9) — el texto E-03 de D-50 («No encontré productos de esa categoría dentro de tu presupuesto de S/ X…») es **diseño objetivo, no constatado** en el código | E-03 (**no aplicado**, ver §9) |
| **Admin:** ante **cualquier** error (también 401) | Responde con su generador local, sin mostrar el error — divergencia declarada frente a E-06 (el interceptor del admin sí trata el 401 en otros usos, pero el componente de chat lo enmascara) | E-06 incumplido en ese componente (brecha §11) |
| Persistencia de historial no disponible | Sin mensaje propio constatado en el front para este caso (el front limpia la vista aunque falle el borrado) — mensaje honesto = diseño objetivo | E-07 |

Los códigos E-02 (sin coincidencia), E-04 (catálogo sin datos) y E-08 (dato obligatorio ausente) son diseño objetivo de D-50 §8: en el código constatado existen ramas locales de respuesta (p. ej. el fallback «Solo tengo datos de SERVITEC…» de `respuestaLocal()`), pero sus textos y flujos completos no se afirman aquí como implementados literalmente.

## 7. Historial

- **Rutas propias** (alcance = dueño del JWT): `GET /api/chat/historial` (op. 26) y `DELETE /api/chat/historial` (op. 27). El front público las usa (§2).
- **Rutas heredadas de compatibilidad:** `GET /api/chat/historial/{usuarioId}` y `DELETE /api/chat/limpiar/{usuarioId}` (ops. 28–29): solo se autorizan si el `usuarioId` de la ruta coincide con el dueño del token; si no, 403 `{"error": "No autorizado"}` (D-34 §9.3; controlador completo en N1, L1:73-90).
- El admin **no** llama al historial del backend: guarda su conversación en `localStorage`.
- **Salvedad inseparable:** la entidad `ChatMessage` mapea la tabla `chat_messages` (en L1 `model/ChatMessage.java:12`; la misma entidad existe en N1 leída en crudo), pero esa tabla **no existe** en Flyway V1–V4 de ningún pin (listado `db/migrations/` de N1 = V1, V2, V3, V4, R__01..R__04, README; grep `chat_messages` en `db/` de L1 = 0), y D-40 quedó 0/7 por `missing table [chat_messages]` (DEC-070..077). El `application.yml` de N1 trae además `ddl-auto: update`, diferencia que D-51 declara **sin reinterpretar**: manda el resultado de D-40. Conclusión honesta: **el contrato de historial existe; la persistencia en esas corridas no quedó verificada**. I-05 de D-50 queda «diseñado, bloqueado en persistencia».

## 8. Endpoint de recomendación — estado real en N1

No existe ruta dedicada de recomendación en N1: el controlador completo expone únicamente las cinco rutas del §2. La recomendación se resuelve así, dentro de `POST /api/chat/mensaje`:

1. `pideRecomendacion(texto)` decide si la consulta pide recomendación (verbos de recomendar/comprar, categoría/hardware mencionado sin ser conteo, «presupuesto», etc.).
2. `recomendar(texto)` elige **máx. 4** productos con stock (`MAX_RECOMENDACIONES = 4`), filtra por interés de categoría/subcategoría, ordena (precio ascendente si pide barato; descendente si hay presupuesto o pide potente/gamer; si no, stock y precio) y diversifica por categoría antes de completar. Cada resultado es un `RecomendacionDto` `(id, nombre, precio, stock, categoria, motivo)`.
3. `extraerPresupuesto(texto)` extrae el monto: patrones «presupuesto|hasta|menos de|máximo…» + monto, o monto seguido de «soles|S/».

Si en el futuro se creara un endpoint dedicado, debe conservar los nombres de campo de D-50 §6 (interfaz futura, no ruta existente): `id, nombre, precio, stock, categoria, motivo`.

**E-03 no aplicado (constatado en N1 y en L1):** el bloque de presupuesto de `recomendar()` solo reemplaza la base cuando hay productos dentro del presupuesto (`if (!dentro.isEmpty()) { base = dentro; }`); si ninguno cabe, la lista no se reemplaza y se recomiendan productos **fuera** de presupuesto igual. Queda prohibido presentar eso como «dentro de presupuesto» (D-50 E-03). Corregirlo es trabajo de código del carril D-51 en el monorepo (§11), no algo que este documento haya construido.

**Proveedor en N1:** `generarRespuesta()` resuelve consulta exacta → `local`; con clave → `consultarDeepSeek` con `proveedor="deepseek"`; sin clave o ante fallo → `respuestaLocal` con `proveedor="local"`. El `promptSistema()` ordena usar solo datos reales y solo las recomendaciones calculadas, en viñetas «• …». (En L1 ese mismo método conserva además las rutas `watson`/`gemini`: divergencia declarada, no normativa.)

## 9. Configuración (solo nombres, jamás valores)

| Nombre (propiedad / variable) | Efecto declarado | Pin |
|---|---|---|
| `app.deepseek.api-key` ← `DEEPSEEK_API_KEY` | Con clave → `proveedor=deepseek`; sin clave → `local` (D-34 §9.1) | N1 |
| `app.deepseek.model` ← `DEEPSEEK_MODEL` | Modelo de chat usado en la llamada al proveedor | N1 |
| `app.deepseek.url` ← `DEEPSEEK_URL` | Endpoint del proveedor de chat | N1 |
| `VITE_API_URL` | URL base del cliente HTTP del front (público y admin, `servicios/api.js`) | N1 |

Divergencia L1 a declarar: allí además existen `CHAT_PROVIDER` y variables `GEMINI_*` / `WATSON_*` (solo nombres), coherentes con su rama multi-proveedor. **Ningún valor** de `.env`, ninguna clave de API y ningún secreto JWT (RS-01 de D-42) aparecen en este documento ni en el manifiesto: del `application.yml` de N1 solo se tomaron los nombres de propiedad/variable del chat.

## 10. Brechas y trabajo de código remitido

Nada de esto se atribuye como hecho por D-51; cada brecha lleva su carril y la evidencia que la cerraría:

| # | Brecha | Carril / repo | Evidencia que la cerraría |
|---|---|---|---|
| a | **E-03**: `recomendar()` no respeta el presupuesto cuando ningún producto cabe (§8) | Monorepo — Yaxon (titular del asistente) con apoyo de Juan backend (`plan-de-accion.md`) | Commit en el monorepo + corrida D-53 con un caso sin producto dentro de presupuesto que devuelva la conducta E-03 |
| b | **Migración `chat_messages`** (V5) y re-corrida tipo D-40 antes de afirmar persistencia (§7) | Monorepo — carril backend, con su propia DEC (DEC-098 ya remitió la migración fuera de circuitos documentales) | Flyway V5 aplicada y batería tipo D-40 sin `missing table` |
| c | **Convergencia de clones**: L1/L2 locales están detrás del remoto N1 `33a17d8…` | Monorepo (los clones de cada integrante), sin tocar este repo | Clones locales alineados a `33a17d8…` (o posterior registrado) y working trees sin la divergencia multi-proveedor |
| d | **Alineación del admin**: dejar de enviar `usuarioId` como si mandara, mapear `recomendaciones[]` o declarar el alcance, y no ocultar el 401 con respuesta local silenciosa (§§3, 5, 6) | Monorepo — front/admin | Componente admin alineado al contrato (o alcance declarado) + captura D-53 |
| e | **Tests del chat**: sin test de chat por nombre en ningún pin (listado N1: `ApiIntegrationTest`, `BootstrapContextTest`, `P07DatabaseFailureTest`; grep `/api/chat` en `apps/api/src/test` de L1 = 0 y contenido de `ApiIntegrationTest.java` de N1 sin rutas `/api/chat` en la lectura del ejecutor) | Monorepo — backend/tests | Test(s) del chat en la batería + corrida registrada |

## 11. Verificación realizada / no realizada

| Contrastado por lectura (esta corrida) | No ejecutado (declarado) |
|---|---|
| Pins N1/L1/L2 fijados (refs locales leídas + GitHub API/crudo en N1, sin checkout); controlador completo de N1 (5 rutas, sin ruta de recomendación); `ChatService` de N1 (`recomendar()` y bloque E-03, `extraerPresupuesto()`, `promptSistema()`, proveedor `deepseek|local`); DTOs `RespuestaChatDto`/`RecomendacionDto`; entidad `ChatMessage`; front público conectado (POST/GET/DELETE, mapeo a tarjetas, literales 401/403/conexión); admin (POST con `usuarioId` ignorado, solo `respuesta`, historial en `localStorage`); interceptores Bearer de ambos `api.js` en N1; `SecurityConfig` de N1 (`/api/chat/**` por rol) y de L1; nombres de configuración del chat en N1 (sin valores); listado `db/migrations/` y de tests de N1; greps con conteo (manifiesto §4); contrato D-34 §9 y schemas del YAML re-verificados en disco; diseño D-50 §§6/8/9.2/10. | **Sin levantar servicios, sin correr tests** del monorepo, sin afirmación de funcionamiento en vivo o en producción, sin persistencia afirmada (igual que D-40: 0/7). La evidencia de funcionamiento con capturas/video es **D-53**. |

## 12. Trazabilidad corta

HU-39..45 → intención D-50 (§9.1: HU-39 transporte, HU-40 FAQ, HU-41/HU-42 historial, HU-43 recomendaciones junto a la respuesta, HU-44 presupuesto, HU-45 sin coincidencia) → operación D-34 (25–29) → constatado en ruta/componente de N1: HU-39/HU-40 → `POST /api/chat/mensaje` (`chatBot.jsx` público y `Chatbot.jsx` admin); HU-41/HU-42 → `GET`/`DELETE /api/chat/historial` (solo front público; persistencia bloqueada, §7); HU-43 → campo `recomendaciones[]` → tarjetas (solo front público); HU-44 → `recomendar()` + `extraerPresupuesto()` con E-03 **no aplicado** (§8); HU-45 → fallback local del servicio (diseño objetivo D-50 E-02, sin afirmación literal aquí). D-51 no redefine intenciones (eso es D-50) ni escribe los diez diálogos (D-54).

## 13. Salvedades obligatorias

1. **No Watson** (DEC-023, `AGENTS.md`): proveedor normativo DeepSeek por créditos + `local` (D-34 §9.1, pin N1); la divergencia multi-proveedor de L1 se declara, no se adopta.
2. **HU-44 No Done / HU-45 Parcial** (DEC-037/DEC-041): la integración documentada no presenta el asistente como cerrado ni la recomendación dentro de presupuesto como garantizada.
3. **`chat_messages` ausente y D-40 0/7** (DEC-070..077): que exista código de chat en N1 no equivale a persistencia ni batería verificadas.
4. **Seguridad D-42:** sin reproducir secretos ni valores (solo nombres); residuales abiertos RS-01 (secreto JWT por defecto, sin su valor), RS-02 (sin rate-limit/MFA), RS-08 (sin auditoría). Identidad y rol solo desde el JWT.
5. **Prohibido afirmar «integración funcionando» en vivo/producción**: no hay corrida ni captura que lo sostenga en esta corrida; eso es D-53. Prohibido afirmar tests verdes del chat.
6. **Alcance por repo:** este circuito deposita documentos en ServitecPI (`entregables/D-51-integracion-con-la-api/`); el código vive en `../SERVITEC-Monorepo` y ningún commit mezcla ambos (`AGENTS.md`). Precedentes: D-30..D-42 documentan el monorepo sin copiar código; D-40 solo ejecutó tests en solo lectura (y quedó bloqueado).
7. **Datos demo:** `@servitec.pe` visibles sin difuminar por diseño (`AGENTS.md`); no aplica difuminado alguno en este entregable documental.

Inventario de fuentes, pins, ruta:línea por afirmación, conteos de grep y errores literales de herramientas: [`_fuentes/D-51-manifiesto-fuentes-inventario.md`](_fuentes/D-51-manifiesto-fuentes-inventario.md). Sin bloques de código copiados del monorepo: solo rutas, nombres de método/clase, firmas mínimas, contratos ya documentados en D-34 y literales cortos de UI constatados.
