# D-50 — Diseño del asistente

## 1. Portada y metadatos

- **Entregable:** D-50 — Diseño del asistente.
- **Destino:** `entregables/D-50-diseno-del-asistente/`.
- **Dependencias:** D-20 (Product Backlog, HU-39..45) y D-34 (Especificación de API §9), ambas hechas.
- **Manifiesto de fuentes e inventario:** `_fuentes/D-50-manifiesto-fuentes-inventario.md` (pin, rutas:línea, spot-check, discrepancias y errores literales de herramientas).
- **Fuente actual (auditoría 2026-12-15):** `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760` (`../repos-finales/Fron-Servitec`), `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544` (`../repos-finales/Servitec-admin-front`), `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (`../repos-finales/Servitec-api`); `docs/repos-finales.md` §1–§3.
- **Procedencia histórica (no describe el estado actual):** monorepo legado `https://github.com/DevJuanP/SERVITEC-Monorepo`, `main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3` (baseline D-34/D-36), HEAD local re-fijado 2026-12-10 `ca7dafa26ae7246a4d416661e3f6025db5dbc209`, rama `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`.

> **Actualización 2026-12-15 (auditoría de repos finales).** La fuente actual son los tres repositorios finales arriba congelados. El chat tiene 8 operaciones (25–32: mensaje, escalar, feedback, analytics solo ADMIN, historial GET/DELETE y dos rutas legacy solo dueño); `POST /api/chat/mensaje` responde cinco campos (`respuesta`, `recomendaciones`, `proveedor`, `mensajeId`, `usuarioId`); rate limit en memoria de 20 mensajes/minuto y 300/día por usuario → `429` solo en la operación 25; feedback del dueño y rol `model`; escalamiento que notifica a admin/asesores; analytics solo ADMIN; persistencia `chat_messages` creada por Hibernate (`ddl-auto: update`) con `V5__chat_feedback.sql` solo `ALTER TABLE IF EXISTS`; DeepSeek único proveedor externo con respaldo `local` (sin Watson ni Gemini en los repos finales); E-03 vigente en `recomendar()`. No se ejecutaron pruebas. La lectura del 2026-12-10 sobre el monorepo legado queda solo como procedencia histórica.

> **Caja de salvedades** (detalle en §10): no se usa IBM Watson (DEC-023) — en los repos finales el único proveedor externo es DeepSeek por créditos con respaldo `local`, sin Watson ni Gemini en código; reauditoría D-20 (2026-12-15): HU-44 hecha en código con observación (E-03 vigente: si ningún producto cabe, se recomienda igual fuera de presupuesto) y HU-45 parcial, por lo que este diseño no presenta el asistente como cerrado; `chat_messages` la crea Hibernate (`ddl-auto: update`; 8 campos, índice `idx_chat_messages_usuario`) y `V5__chat_feedback.sql` solo añade columnas `IF EXISTS` (10 tablas y 57 campos en runtime), pero ninguna migración Flyway V1–V5 crea la tabla y en una BD de prueba limpia el perfil `test` (`validate`) falla por `missing table [chat_messages]` (por lectura); D-40 3.ª pasada 2026-12-15 bloqueada 0/7 por autenticación PostgreSQL (DEC-184); identidad y rol solo desde el JWT, sin secretos reproducidos; rate limit de chat en memoria 20/min y 300/día → 429, analytics solo ADMIN; nada se afirma como operativo en un entorno real — la evidencia de funcionamiento es D-53, la suite de 17 métodos/4 clases no se ejecutó y D-40 sigue bloqueada.

## 2. Equivalencia con la rúbrica (D-50 ↔ D-52)

| Referencia de la rúbrica / enunciado | Traducción al curso (este repo) |
|---|---|
| «Watson / skill» de la herramienta conversacional | **No Watson** (DEC-023; `AGENTS.md`). Proveedor efectivo: DeepSeek por créditos, con respaldo `local` sin clave (D-34 §9.1). |
| Diseño del asistente (intenciones, entidades, flujo, errores) | **D-50 = este diseño documental** (`D-50-diseno-asistente.md`): la especificación canónica y auditable. |
| JSON exportado del skill | **D-52 = JSON de configuración exportado** del proveedor elegido. D-50 no crea ese JSON ni inventa el schema de la herramienta. |
| Integración bot ↔ sistema | **D-51** consume el contrato `POST /api/chat/mensaje` de D-34 sin renombrar campos. |
| Pruebas del bot | **D-54** reutiliza estos enunciados y el mensaje E-02 para sus diez diálogos, sin que D-50 los escriba. |

**Mapa a D-52** (interfaz de exportación, sin crear el archivo): intención I-01..I-06 → `intenciones[]`; entidades de §5 → `entidades[]`; acción de cada intención → endpoint D-34 indicado en §6; mensajes E-01..E-08 → `mensajes_error[]`.

## 3. Principios de diseño

1. **Solo datos reales.** Toda respuesta sobre productos, precios, stock, citas, contacto y horarios sale del catálogo/citas reales del sistema o de textos fijos declarados. Está prohibido inventar productos, precios o stock.
2. **Identidad siempre desde el JWT.** Usuario y rol nunca vienen del cuerpo del mensaje ni del texto libre; determinan el alcance (historial propio, temas de rol).
3. **Recomendaciones estructuradas.** Las sugerencias vuelven siempre en el campo `recomendaciones[]` (puede ir vacío), con `id, nombre, precio, stock, categoria, motivo` (DTO D-34; valor de `categoria` = `Categoría / Subcategoría`, `ChatService.java:734-736`; DTO `RecomendacionDto.java:9-15`).
4. **Proveedor externo nunca imprescindible.** Sin clave o con caída del proveedor externo, responde el modo `local` con datos reales y `proveedor: "local"`. Modelo y URL efectivos por `application.yml:29-34`: `DEEPSEEK_MODEL` defecto `deepseek-ai/deepseek-v4.1-flash-1017`, `DEEPSEEK_URL` defecto `https://api-cdn.deploy.com/api/v1/chat/completions`; `ChatService.java:96-103` solo aporta defaults de código sobrescritos; sin Watson ni Gemini en los repos finales.
5. **Sin coincidencia ≠ respuesta vacía ni invención.** Se repregunta, se ofrecen opciones y al agotar intentos se declara el límite y se deriva (I-06 / E-02).
6. **Confirmación de lo entendido.** Cuando hay parámetros, la respuesta repite el criterio aplicado («Para gaming, hasta S/ 1500: …»).

## 4. Las seis intenciones (lista cerrada)

Convención: la entidad va anotada entre llaves junto a un valor de ejemplo del seed D-33 o un monto genérico de presupuesto. Ningún enunciado se repite entre intenciones.

### I-01 `saludar_consultar_faq_servitec` — HU-40 (+ HU-39 transporte)

- **Entidades:** `tema_faq` enum {servicios, horarios, contacto, garantia, envio, devolucion, pago, cotizacion, como_agendar}.
- **Acción:** `POST /api/chat/mensaje` (op. 25) → rama FAQ local (0 tokens); sin endpoint extra.
- **Respuesta tipo:** respuesta fija breve del tema; si el tema no consta, no inventa: pasa a I-06.

Enunciados (8):

1. Hola, ¿qué tal? Quiero saber qué servicios ofrece Servitec {tema_faq:servicios}
2. ¿Cuál es el horario de atención de la tienda? {tema_faq:horarios}
3. ¿Cómo contacto a Servitec? Teléfono o correo {tema_faq:contacto}
4. ¿Los productos tienen garantía? {tema_faq:garantia}
5. ¿Hacen envíos a provincias? {tema_faq:envio}
6. ¿Cuál es la política de devoluciones? {tema_faq:devolucion}
7. ¿Qué medios de pago aceptan? {tema_faq:pago}
8. Por cierto, ¿cómo agendo una cita? {tema_faq:como_agendar}

### I-02 `recomendar_hardware_por_presupuesto` ★ intención núcleo — HU-44 + HU-43

- **Entidades:** `categoria_hardware` enum {laptops, pc, componentes} (+sinónimos: laptop/portátil → laptops; computadora/pc de escritorio → pc); `subcategoria_hardware` enum del seed (§5); `presupuesto_pen` número > 0 en soles, **obligatoria** (si falta, slot filling la pide, §7); `uso` enum {gaming, oficina, profesional, general}.
- **Acción:** contrato D-34 `POST /api/chat/mensaje` (op. 25) con `recomendaciones[]`; lógica constatada `recomendar()` + `extraerPresupuesto()` (hasta 4 recomendaciones, con stock). El repo final no tiene endpoint dedicado de recomendación: viajan en `POST /api/chat/mensaje` (op. 25) (§6).
- **Respuesta tipo:** confirmación del criterio + una viñeta por producto «• Nombre — S/ precio · categoría · stock · motivo» y tarjetas; solo productos reales, **dentro** del presupuesto (ver E-03 si ninguno cabe).

Enunciados (12):

1. Quiero una laptop para jugar, mi presupuesto es {presupuesto_pen:1500} soles {categoria_hardware:laptops} {uso:gaming}
2. Recomiéndame una PC de escritorio para oficina hasta {presupuesto_pen:1200} soles {categoria_hardware:pc} {uso:oficina}
3. Busco un componente para armar mi equipo, tengo {presupuesto_pen:800} soles {categoria_hardware:componentes}
4. ¿Qué laptops profesionales hay por menos de {presupuesto_pen:2000} soles? {categoria_hardware:laptops} {uso:profesional}
5. Necesito una computadora para trabajar, mi presupuesto es {presupuesto_pen:1600} soles {uso:profesional}
6. Portátil para gaming hasta {presupuesto_pen:1800} soles, por favor {categoria_hardware:laptops} {uso:gaming}
7. Tengo {presupuesto_pen:700} soles, ¿qué laptop me recomiendas? {categoria_hardware:laptops}
8. Mi presupuesto es de {presupuesto_pen:750} soles para un monitor gamer {categoria_hardware:componentes} {subcategoria_hardware:monitores}
9. Hasta {presupuesto_pen:1350} soles, ¿qué combo gamer me alcanza? {subcategoria_hardware:combos}
10. ¿Qué hardware me alcanza con {presupuesto_pen:950} soles?
11. Quiero armar una PC gamer con {presupuesto_pen:1650} soles de presupuesto {categoria_hardware:pc} {uso:gaming}
12. Recomienda una {categoria_hardware:pc} de uso {uso:general} por {presupuesto_pen:2000} soles

### I-03 `consultar_catalogo_disponibilidad` — HU-40 / HU-43

- **Entidades:** `categoria_hardware` / `subcategoria_hardware` (opcionales); `termino_busqueda` texto libre (nombre real del seed); `disponibilidad` enum {con_stock, cualquiera}.
- **Acción:** `GET /api/productos` (filtros `categoria`, `subcategoria`) y `GET /api/categorias` (D-34 §5), resumido vía el chat.
- **Respuesta tipo:** conteo/categorías o lista acotada con precio y stock por producto; nunca un precio ni stock global inventado.

Enunciados (8):

1. ¿Tienen en stock la {termino_busqueda:Alienware m16 R2}?
2. ¿Cuántas laptops gaming tienen disponibles? {categoria_hardware:laptops} {subcategoria_hardware:gaming} {disponibilidad:con_stock}
3. Muéstrame el catálogo de {categoria_hardware:componentes}
4. ¿Qué precio tiene la {termino_busqueda:Acer Aspire 5}?
5. Busco monitores con stock {subcategoria_hardware:monitores} {disponibilidad:con_stock}
6. ¿Está disponible el {termino_busqueda:Monitor Gamer 24" Full HD 144Hz}?
7. Revisa la disponibilidad de PCs de oficina {subcategoria_hardware:oficinas}
8. ¿Qué productos hay en la subcategoría {subcategoria_hardware:otras}?

### I-04 `consultar_citas_y_derivar_a_agenda` — HU-40 (cómo agendar) + HU-45 (derivación)

- **Entidades:** `tipo_cita` enum {Presencial, Virtual}; `fecha_cita` opcional (el chat no crea la cita).
- **Acción:** resumen de citas propias del autenticado (cliente) o del rol staff (asesor/admin) vía el contexto del chat; la **creación** queda en la sección Citas (`POST /api/cita/agregarCita`, op. 13 de D-34): el chat solo deriva.
- **Respuesta tipo:** «Tienes N cita(s)…» o «No tienes citas registradas. Puedes agendar una desde la sección Citas», con tipo y fecha si aplica.

Enunciados (8):

1. ¿Cómo agendo una cita {tipo_cita:Presencial}?
2. Quiero agendar una cita {tipo_cita:Virtual}, ¿dónde la registro?
3. ¿Tengo citas registradas?
4. ¿Cuántas citas tengo programadas?
5. Muéstrame mis citas próximas {tipo_cita:Presencial}
6. Necesito una asesoría {tipo_cita:Virtual}, ¿dónde la agendo?
7. ¿Qué tipo de cita me conviene agendar, {tipo_cita:Presencial} o {tipo_cita:Virtual}?
8. No encuentro cómo agendar, derívame a la agenda de citas

### I-05 `gestionar_historial_conversacion` — HU-41 + HU-42

- **Entidades:** `confirmacion` enum {si, no}, solo para borrar.
- **Acción:** `GET /api/chat/historial` (op. 29, recuperar) / `DELETE /api/chat/historial` (op. 30, borrar tras confirmar); rutas legacy solo-dueño `GET /api/chat/historial/{usuarioId}` (op. 31) y `DELETE /api/chat/limpiar/{usuarioId}` (op. 32).
- **Respuesta tipo:** historial propio ordenado, o aviso «sin mensajes» / confirmación «Historial limpiado correctamente» (literal D-34).

Enunciados (8):

1. Muéstrame mi historial de chat
2. Quiero ver mis mensajes anteriores
3. Recupera nuestra conversación anterior
4. Borra mi historial {confirmacion:si}
5. Limpia el chat y empieza de cero {confirmacion:si}
6. Sí, borra todo mi historial {confirmacion:si}
7. No, no borres todavía {confirmacion:no}
8. ¿Qué hablamos antes en esta conversación?

### I-06 `fallback_sin_coincidencia` — HU-45 (+ HU-40 «no inventa»)

- **Entidades:** ninguna (contexto del turno + contador de intentos por conversación).
- **Acción:** sin acción de negocio; deriva a I-03 / I-04 / contacto.
- **Respuesta tipo:** Nivel 1, repregunta corta; Nivel 2, opciones («catálogo, citas, servicios, contacto u horarios»); al agotar intentos, cierre declarando el límite y derivando a agendar cita o contacto (texto E-02).

Enunciados (8):

1. ¿Cuál es el precio del dólar hoy?
2. Cuéntame un chiste
3. ¿Qué tiempo hará mañana en Lima?
4. Escríbeme una redacción sobre la independencia
5. ¿Quién ganó el partido de ayer?
6. Traduce al inglés: «no tengo stock»
7. Dame una cotización para comprar un departamento
8. Habla de un tema fuera del catálogo, por ejemplo astrología

## 5. Tabla global de entidades

| Entidad | Tipo | Valores permitidos / sinónimos | Obligatoria | Intención | Origen |
|---|---|---|---|---|---|
| `tema_faq` | enum | servicios, horarios, contacto, garantia, envio, devolucion, pago, cotizacion, como_agendar | Sí en I-01; al menos uno por turno | I-01 | Textos FAQ constatados en `ChatService.respuestaLocal()` |
| `categoria_hardware` | enum | laptops, pc, componentes; laptop/portátil → laptops; computadora/pc de escritorio → pc | Opcional (solicitable en slot filling) | I-02, I-03 | Seed D-33 `categorias` (ids 1–3) |
| `subcategoria_hardware` | enum | gaming, otras, combos, profesional, oficinas, monitores, cases, mb, ram, cpus, memorias, otros | Opcional | I-02, I-03 | Seed D-33 `subcategorias` (ids 101–112) |
| `presupuesto_pen` | número > 0 | Monto en soles; extracción constatada: patrón «presupuesto\|hasta\|menos de\|max…» + monto de 2–6 dígitos, o monto seguido de «soles\|S/» (`extraerPresupuesto()`) | **Sí en I-02** | I-02 | HU-44 / D-20 |
| `uso` | enum | gaming, oficina, profesional, general | Opcional | I-02 | Diseño D-50 (sinónimos de subcategoría) |
| `termino_busqueda` | texto libre | Nombre real de producto del seed (p. ej. «Alienware m16 R2», «Acer Aspire 5», «Monitor Gamer 24" Full HD 144Hz») | Opcional | I-03 | Seed D-33 `productos` |
| `disponibilidad` | enum | con_stock, cualquiera | Opcional | I-03 | Semántica de `stock` del DTO |
| `tipo_cita` | enum | Presencial, Virtual | Opcional (para derivar) | I-04 | Seed D-33 `tipos_cita` |
| `fecha_cita` | fecha | Texto libre de fecha; el chat no crea la cita | Opcional | I-04 | D-34 op. 13 (sección Citas) |
| `confirmacion` | enum | si, no | Sí para ejecutar el borrado en I-05 | I-05 | Diseño D-50 (HU-42) |
| `rol_usuario` | contextual (JWT) | ADMIN, ASESOR, CLIENTE | Siempre, derivada del JWT — **nunca** del texto del usuario (valor normalizado a minúsculas; si falta/está vacío, `cliente` — `ChatController.java:151-157`; `SecurityConfig.java:71-72` exige rol conocido y ADMIN para analytics) | Todas (alcance) | Claim `rol` del JWT (D-34 §9.1) |

## 6. Acciones y contrato

| Intención | Método y ruta (D-34) | Operación | Observación |
|---|---|---|---|
| I-01 | `POST /api/chat/mensaje` | 25 | Rama FAQ local; sin endpoint extra. |
| I-02 | `POST /api/chat/mensaje` | 25 | `recomendaciones[]` con `id, nombre, precio, stock, categoria, motivo`. El repo final no tiene endpoint dedicado de recomendación: viajan en `POST /api/chat/mensaje` (op. 25). |
| I-03 | `GET /api/productos` (+`GET /api/categorias`), resumido vía chat | §5 de D-34 | Filtros `categoria`, `subcategoria`; ambos `GET` son públicos (`SecurityConfig.java:56`). |
| I-04 | Contexto del chat para consultar; creación en `POST /api/cita/agregarCita` | 13 (creación, fuera del chat) | El chat deriva a la sección Citas; no crea citas. |
| I-05 | `GET` / `DELETE /api/chat/historial`; legacy solo-dueño `GET /api/chat/historial/{usuarioId}`, `DELETE /api/chat/limpiar/{usuarioId}` | 29–32 | 403 «No autorizado» si no es el dueño (D-34 §9.6). |
| I-06 | Sin acción de negocio | — | Deriva a I-03/I-04/contacto. |

Nota: Operaciones del módulo (8): 25 `POST /api/chat/mensaje`, 26 `POST /api/chat/escalar`, 27 `POST /api/chat/feedback`, 28 `GET /api/chat/analytics` (solo ADMIN), 29 `GET /api/chat/historial`, 30 `DELETE /api/chat/historial`, 31–32 legacy de compatibilidad solo dueño (`ChatController.java:44-141`). Rate limit en memoria por usuario: 20 mensajes/minuto y 300/día (Lima −05:00) → `429` (`ChatRateLimitService.java:16-71`; `application.yml:24-28`; `ChatController.java:53`), solo en op. 25. Escalamiento (op. 26): crea una notificación tipo `chat` para cada admin y asesor con nombre, correo, rol y motivo ≤200; salida `mensaje`, `notificados`, `usuarioId`, `correoContacto` (`ChatEscalationService.java:35-61`); también automático si el mensaje pide asesor (`ChatService.java:197-208,969-976`). Feedback (op. 27): `mensajeId` obligatorio, `valor` 1/-1, solo mensajes propios con `rol=model`, comentario ≤300; salida `{"mensaje":"Gracias por tu opinión"}` (`ChatService.java:145-163`; `ChatController.java:80-91`). Analytics (op. 28): solo ADMIN; `totalMensajes`, `mensajesUsuario`, `mensajesBot`, `usuarios`, `feedbackPositivo`, `feedbackNegativo`, `ultimos7Dias`, `topPreguntas` (`ChatAnalyticsService.java:28-55`).

**Request:** `{"mensaje": "…"}` (cuerpo opcional; sin `mensaje` se trata como texto vacío — `ChatController.java:47-51`).
**Response 200:** `{respuesta, recomendaciones[{id, nombre, precio, stock, categoria, motivo}], proveedor ∈ {deepseek, local}, mensajeId, usuarioId}` (cinco campos; `ChatController.java:56-61`; `RespuestaChatDto.java:9-10`). `mensajeId` es el id del mensaje `model` guardado (o `null` si el mensaje está vacío, E-01); `usuarioId` lo añade el controlador desde el JWT. La lista `recomendaciones` **puede venir vacía** (máx. 4, `ChatService.java:69`). Errores del contrato: 400, 401, 403, 404 (feedback/escalar), 429 (rate limit).

## 7. Flujo conversacional por turnos

| Turno | Entrada | Decisión | Salida |
|---|---|---|---|
| 0 | Apertura del chat (autenticado; sin login el chat exige iniciar sesión) | — | Bienvenida anunciando 2–3 capacidades: «Hola, soy el asistente de Servitec. Puedo ayudarte con el catálogo y recomendaciones por presupuesto, tus citas, y servicios, contacto u horarios. ¿Por dónde empezamos?» |
| 1 | Mensaje del usuario | Clasificar en I-01..I-06; si falta un dato obligatorio, abrir slot filling | Si hay match directo: respuesta de la intención. Si falta `presupuesto_pen` (I-02) o `categoria_hardware`: repreguntar solo ese dato («¿Cuál es tu presupuesto en soles y qué categoría buscas: laptop, PC o componente?») |
| 2 | Respuesta al slot filling | Máx. 2 repreguntas por dato; al completar, ejecutar la acción | Confirmación de lo entendido antes de responder: «Para gaming, hasta S/ 1500: …» |
| 3 | Respuesta con datos | Follow-up sí/no («¿Quieres que te muestre otra categoría o agendamos una cita de asesoría?») | Opciones concretas o lista de recomendaciones (puede ir vacía, con E-03 si aplica) |
| 4 | Sin coincidencia / errores | Contador de errores por conversación (No Input / No Match / error de sistema, diferenciados) | Nivel 1: repregunta corta. Nivel 2: opciones («catálogo, citas, servicios, contacto u horarios»). Al agotar (máx. 3 errores seguidos), cierre elegante con derivación (E-02/E-08) |
| Cierre | Fin de la consulta | Resumen de lo tratado | «Resumen: consultaste recomendaciones para gaming hasta S/ 1500. Si necesitas más ayuda, agenda una cita desde la sección Citas.» |

Reglas del flujo: un solo manejo de error por turno; el error de sistema (E-04/E-05/E-07) se explica con transparencia y siguiente paso, y no se confunde con la falta de coincidencia (E-02).

Estado en el repositorio final (2026-12-15): la conversación no mantiene estado de slot filling ni contador de No Match en servidor; el mensaje vacío (E-01) devuelve texto fijo sin guardar (`ChatService.java:181-187`) y el fallback (E-02) devuelve un único texto fijo (`ChatService.java:800`); la derivación a atención humana existe por detección explícita (`ChatService.java:197-208,969-976`) y por `POST /api/chat/escalar` (op. 26); cada turno guarda mensajes `user` y `model` en `chat_messages` (`ChatService.java:189-195,233-237`). Lo demás de esta sección es diseño D-50 y no se afirma implementado.

## 8. Mensajes de error (E-01..E-08)

| Código | Disparador | HTTP / campo | Texto exacto al usuario | Siguiente paso |
|---|---|---|---|---|
| E-01 | Mensaje vacío | — | «Escribe una pregunta sobre el catálogo, citas, usuarios, contacto u horarios.» (literal `ChatService.java:183-187`, texto en `:185`) | Repreguntar en el mismo turno; no consume el contador de No Match; devuelve `recomendaciones: []`, `proveedor: "local"` y `mensajeId: null` sin guardar; el rate limit sí se aplica antes (`ChatController.java:53`) |
| E-02 | Sin coincidencia (HU-45) | — | N1: disculpa breve + repregunta. N2: «Puedo ayudarte con el catálogo, citas, servicios, contacto u horarios. ¿Sobre cuál consultas?» Al agotar intentos: se declara el límite y se deriva a agendar cita/contacto | Ofrecer opciones; derivar a I-03/I-04 (texto base constatado `ChatService.java:800`, completado con la derivación que HU-45 exige; HU-45 parcial: el fallback declara el límite pero la derivación a cita no ocurre en todos los casos — D-20 reauditado 2026-12-15) |
| E-03 | Sin producto dentro del presupuesto (HU-44) | `recomendaciones: []` | «No encontré productos de esa categoría dentro de tu presupuesto de S/ X. ¿Quieres que te muestre el más cercano fuera de presupuesto?» | **Prohibido** presentar opciones fuera de presupuesto como si estuvieran dentro. E-03 vigente en repo final: si ningún producto cabe, `recomendar()` conserva la base y recomienda fuera de presupuesto (`ChatService.java:607-618`); corregirlo es trabajo de código, no D-50 |
| E-04 | Catálogo sin datos o error de lectura | — | «No pude leer el catálogo en este momento. Revisa la sección Catálogo del panel.» (patrón constatado `ChatService.java:831`) | Remitir a la sección Catálogo; no inventar datos |
| E-05 | Proveedor no disponible / sin clave | `proveedor: "local"` | Respuesta local con datos reales, sin error visible por la caída del proveedor | Nunca mencionar a Watson como proveedor vigente; el enum D-34 es `deepseek|local`. Modelo y URL por `application.yml:29-34` (`ChatService.java:250-258,357-395`); sin Watson ni Gemini en los repos finales (grep `Watson|Gemini` solo halla un comentario obsoleto en `Servitec-admin-front/src/components/Chatbot.jsx:150`) |
| E-06 | Sin autenticación / sin permiso | 401 / 403 | 401 → «Tu sesión expiró. Inicia sesión para continuar y guardar tu historial.» (front `chatBot.jsx:153-154`); 403 historial ajeno → «No autorizado» (literal D-34 §9.6) | Exigir login; temas de rol (usuarios/dashboard para cliente) → respuesta de alcance constatada (`ChatService.java:775-796`), sin datos ajenos; seguridad `SecurityConfig.java:71-72,99-116` (401 «No autenticado», 403 «Acceso denegado»), legacy solo dueño con 403 «No autorizado» (`ChatController.java:124-141`, D-34 §9.6) |
| E-07 | Persistencia no disponible (`chat_messages`) | — | Mensaje de sistema honesto si el historial falla, sin afirmar que se guardó | Persistencia en runtime: `chat_messages` la crea Hibernate con `ddl-auto: update` (`application.yml:16-18`; `ChatMessage.java:11-40`, 8 campos, índice `idx_chat_messages_usuario`); `V5__chat_feedback.sql:1-8` solo añade columnas `IF EXISTS`. Flyway V1–V5 no crea la tabla y el perfil `test` usa `ddl-auto: validate` (`application-test.yml:8`), de modo que en una BD de prueba limpia `validate` falla por `missing table [chat_messages]` (por lectura; D-40 3.ª pasada 2026-12-15 bloqueada 0/7 por autenticación PostgreSQL, DEC-184). En el repo final el guardado es directo, sin manejo específico del fallo de persistencia (`ChatService.java:137-139,191-195,233-237`); este texto E-07 es diseño y no se afirma constatado |
| E-08 | Dato obligatorio ausente tras 2 repreguntas | — | Cierre del slot filling con opciones concretas (sin bucle) | Ofrecer categorías/temas y derivación a cita/contacto (diseño no constatado en código final) |

## 9. Trazabilidad e interfaces

### 9.1 HU → intención → endpoint

| HU | Intención(es) | Endpoint / contrato D-34 |
|---|---|---|
| HU-39 (enviar mensaje y recibir respuesta) | Transporte de I-01..I-06 | `POST /api/chat/mensaje` (op. 25), respuesta asociada al JWT |
| HU-40 (preguntas frecuentes) | I-01, I-03, I-04 | `POST /api/chat/mensaje` → ramas FAQ/catálogo/citas |
| HU-41 (recuperar historial) | I-05 | `GET /api/chat/historial` (op. 29) |
| HU-42 (borrar historial) | I-05 | `DELETE /api/chat/historial` (op. 30), tras `confirmacion: si` |
| HU-43 (recomendaciones junto a la respuesta) | I-02, I-03 | Campo `recomendaciones` de `RespuestaChatDto` (`RespuestaChatDto.java:9-10`) y del response del controlador (`ChatController.java:56-61`); puede ir vacío |
| HU-44 (recomendar hardware por presupuesto) | I-02 | `POST /api/chat/mensaje` (op. 25); `recomendar()` + `extraerPresupuesto()` con E-03 vigente (`ChatService.java:607-618`); HU-44 hecha en código con observación (D-20 reauditado 2026-12-15) |
| HU-45 (sin coincidencia → derivar a asesoría) | I-06 (+ I-04) | Fallback local `respuestaLocal()` (`ChatService.java:800`) + derivación a sección Citas; parcial |

**Funciones del chat sin HU en el backlog** (D-20, hoja «Funciones fuera del backlog»; incorporadas después del backlog y no redefinen D-50):

- Escalamiento a atención humana, `POST /api/chat/escalar` (op. 26; `ChatEscalationService.java:35-61`), también automático si el mensaje pide asesor (`ChatService.java:197-208`).
- Feedback de respuestas, `POST /api/chat/feedback` (op. 27; `ChatService.java:145-163`).
- Analytics del chat, `GET /api/chat/analytics` (op. 28), solo ADMIN (`ChatAnalyticsService.java:28-55`).
- Rate limit `429` en `POST /api/chat/mensaje` (op. 25; `ChatRateLimitService.java:16-71`).
- Persistencia `chat_messages` (Hibernate `ddl-auto: update` + `V5__chat_feedback.sql`).

### 9.2 Interfaces con dependientes

- **D-51 (integración con la API)** congela de esta spec: nombres de intención y entidades (§§4–5), el contrato `POST /api/chat/mensaje` con sus cinco campos de respuesta (§6) y las operaciones 25–32, la regla de lista `recomendaciones` posiblemente vacía, y los textos E-01..E-08. El repo final no tiene endpoint dedicado de recomendación. Corregir E-03 (nunca recomendar fuera de presupuesto como si estuviera dentro) es trabajo de código, no de D-50.
- **D-52 (JSON del skill)** consume el mapa a D-52 de §2: exporta intenciones, entidades, acciones y mensajes de error; no redefine el diseño.
- **D-54 (guión y pruebas del bot)** reutiliza los enunciados de §4 y el mensaje E-02 para sus diez diálogos; D-50 no escribe esos diálogos.

## 10. Salvedades obligatorias

1. **Proveedor:** No se usa IBM Watson (DEC-023; `AGENTS.md`). En los repos finales el único proveedor externo es DeepSeek (`application.yml:29-34`: variables `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL` con defecto `deepseek-ai/deepseek-v4.1-flash-1017`, `DEEPSEEK_URL` con defecto `https://api-cdn.deploy.com/api/v1/chat/completions`), con respaldo `local` sin clave o si falla o la respuesta viene vacía (`ChatService.java:250-258,357-395`). Sin Watson ni Gemini en el código de los repos finales (la divergencia Gemini/Watson de la rama `feat/paul-cambios` del monorepo legado es procedencia histórica del 2026-12-10, no estado actual).
2. **HU-44/HU-45:** Reauditoría D-20 (2026-12-15, DEC-180): 44 HU hechas en código (42 exactas; HU-18* y HU-44 con observación) y 1 parcial (HU-45). HU-44 está implementada con E-03 vigente (`ChatService.java:607-618`: si ningún producto cabe en el presupuesto, recomienda igual fuera de presupuesto); HU-45 es parcial (el fallback declara el límite, la derivación a cita no ocurre en todos los casos; sí existe escalamiento explícito por op. 26 y automático en `ChatService.java:197-208`). Las cifras históricas de D-27 (código sin excepción 106/111, Done 0) se conservan como registro y no se recalculan (coherente con DEC-190/DEC-192). Este diseño no presenta el asistente como cerrado ni la recomendación dentro de presupuesto como garantizada en el código.
3. **`chat_messages`:** Persistencia real en runtime: `ChatMessage` (8 campos: `id`, `usuarioId`, `rol`, `contenido`, `creadoEn`, `feedback`, `feedbackComentario`, `feedbackEn`) con índice `idx_chat_messages_usuario (usuario_id, creado_en)` (`ChatMessage.java:11-40`); la tabla la crea Hibernate con `ddl-auto: update` (`application.yml:16-18`); `V5__chat_feedback.sql:1-8` solo hace `ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS feedback, feedback_comentario, feedback_en`; ninguna migración Flyway V1–V5 crea la tabla. Son 10 tablas en runtime (9 de Flyway + `chat_messages`) y 57 campos sumados a los 49 del diccionario previo (D-31/D-32/D-33 actualizados). El perfil `test` usa `ddl-auto: validate` (`application-test.yml:8`); en una BD de prueba limpia el contexto falla por `missing table [chat_messages]` (por lectura); la 3.ª pasada de D-40 (2026-12-15) quedó bloqueada 0/7 por autenticación PostgreSQL (DEC-184). I-05 está implementado en el contrato y en la persistencia por lectura; no se afirma persistencia verificada por ejecución ni pruebas.
4. **Seguridad:** Identidad y rol solo desde el JWT (`ChatController.java:49-51,143-157`), nunca del cuerpo; sin reproducir secretos ni valores de `.env` (solo nombres de variables). Rate limit del chat en memoria: 20/min y 300/día por usuario → 429, solo en `POST /api/chat/mensaje` (no cubre login, ni `/feedback`, ni `/escalar`; se reinicia si la API se reinicia; no apto para varias instancias, `ChatRateLimitService.java:16-23`); analytics solo ADMIN (`SecurityConfig.java:71`; `ChatController.java:94-100`; doble chequeo 403); feedback solo del dueño y sobre rol `model` (`ChatService.java:145-163`); escalamiento notifica a admin y asesores con nombre, correo, rol y motivo ≤200 (`ChatEscalationService.java:43-54`); rutas legacy solo para el dueño (`ChatController.java:124-141`). Residuales abiertos de D-42 (12 riesgos RS-01…RS-12): RS-01 secreto JWT con valor por defecto en configuración (valor no reproducido), RS-02 el rate limit del chat no cubre login, RS-08 sin auditoría de eventos de seguridad, RS-09 datos enviados a DeepSeek (mensaje, historial reciente de 6 mensajes/2000 caracteres, rol/ID y contexto de negocio, `ChatService.java:398-431,462-530`), RS-10 PII en `chat_messages` y en analytics (preguntas literales). El chat no debe revelar el prompt del sistema ni datos fuera del rol (`ChatService.java:261-351`).
5. **Sin afirmación de operación real:** Prohibido afirmar un despliegue productivo, pruebas en verde o funcionamiento vivo. La evidencia de funcionamiento es D-53; D-39/D-40 se actualizaron con la suite de 17 métodos en 4 clases no ejecutada y D-40 3.ª pasada 2026-12-15 bloqueada 0/7; `tools/chat-eval/README.md:18-19,37-55` define 7 casos contra una URL de Render no verificada viva. D-50 prueba diseño/lectura de código, no ejecución.

## 11. Antecedente Grupo 13

El `donde` previo de D-50 cita un «chatbot por palabras clave del informe Grupo 13». La extracción mínima ejecutada en esta corrida (ver manifiesto §4) constata esa mención como antecedente declarado, sin fuente depositada verificada por capítulo/página; D-50 **no** le atribuye intenciones, entidades ni textos. El ancla verificable del diseño es D-20 (HU-39..45) + D-34 (§9).

## 12. Registro de actualización (2026-12-15)

- **Motivo:** alinear el estado actual de D-50 con la implementación de los tres repositorios finales (`docs/repos-finales.md` §1–§5, fila 15 de la cola), sustituyendo la lectura del monorepo legado del 2026-12-10 como fuente vigente.
- **Pines finales:** `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760`, `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`, `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`.
- **Secciones actualizadas:** §1 (pines, bloque de actualización y caja de salvedades), §3 principios 3 y 4 (valor de `categoria` y modelo/URL efectivos), §4 I-02 (sin endpoint dedicado) e I-05 (ops. 29–32), §5 fila `rol_usuario`, §6 tabla de acciones, nota de las 8 operaciones de chat y contrato de cinco campos con errores 400/401/403/404/429, §7 párrafo de estado en el repositorio final, §8 fuentes/estado de E-01…E-08 (E-03 vigente; E-07 con persistencia Hibernate/V5 y perfil `test`), §9.1/§9.2 y §10 salvedades. Se conservan íntegros §2, §3.1-2/5-6, los 52 enunciados literales de §4, la tabla de §5 (salvo la nota de `rol_usuario`), §11 y el manifiesto §§1–7.
- **Funciones nuevas alineadas con el código:** 8 operaciones de chat (ops. 25–32), respuesta de cinco campos con `mensajeId`, rate limit 429, feedback, escalamiento, analytics solo ADMIN, persistencia `chat_messages` por Hibernate con `V5__chat_feedback.sql`, DeepSeek único proveedor externo con respaldo local, E-03 vigente y reauditoría D-20 (HU-44 hecha en código con observación; HU-45 parcial).
- **Relación con entregables actualizados:** D-34 (32 operaciones y §9.1–9.6), D-39/D-40 (suite de 17 métodos/4 clases no ejecutada; D-40 3.ª pasada 2026-12-15 bloqueada 0/7 por autenticación PostgreSQL, DEC-184), D-42 (12 riesgos RS-01…RS-12), D-20 (reauditoría, DEC-180) y D-27 (conteos históricos 106/111/0 conservados, DEC-190/DEC-192).
- **Procedencia histórica:** el monorepo legado `SERVITEC-Monorepo` (`main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, rama `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`) y la divergencia Gemini/Watson de esa rama se declaran únicamente como procedencia histórica; el antecedente Grupo 13 se conserva en §11.
- **No afirmado:** no se ejecutaron pruebas ni smoke; no se afirma API viva, despliegue ni conformidad. No se crean nuevos conteos ni resultados de pruebas en esta actualización.
