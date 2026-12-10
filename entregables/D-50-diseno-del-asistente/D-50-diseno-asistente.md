# D-50 — Diseño del asistente

## 1. Portada y metadatos

- **Entregable:** D-50 — Diseño del asistente.
- **Destino:** `entregables/D-50-diseno-del-asistente/`.
- **Dependencias:** D-20 (Product Backlog, HU-39..45) y D-34 (Especificación de API §9), ambas hechas.
- **Manifiesto de fuentes e inventario:** `_fuentes/D-50-manifiesto-fuentes-inventario.md` (pin, rutas:línea, spot-check, discrepancias y errores literales de herramientas).
- **Pin del monorepo:** `https://github.com/DevJuanP/SERVITEC-Monorepo`, baseline auditada D-34/D-36 `main` @ `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`; HEAD actual de `main` re-fijado en esta corrida (2026-12-10): `ca7dafa26ae7246a4d416661e3f6025db5dbc209`; rama de trabajo constatada `feat/paul-cambios` @ `824491c8c928f526c32a1a9c910139a267b8b7b9`.

> **Caja de salvedades** (detalle en §8): no se usa IBM Watson (DEC-023) — proveedor DeepSeek por créditos con respaldo `local` según D-34 §9.1, con divergencia de rama declarada; HU-44 es No Done por excepción y HU-45 es Parcial, por lo que este diseño no presenta el asistente como cerrado; la tabla `chat_messages` no existe en las migraciones Flyway V1–V4 pese a la entidad JPA constatada, por lo que la persistencia queda diseñada pero bloqueada; identidad y rol solo desde el JWT, sin secretos reproducidos; nada se afirma como operativo en un entorno real de uso general — la evidencia de funcionamiento es D-53 y la batería D-40 sigue bloqueada.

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
3. **Recomendaciones estructuradas.** Las sugerencias vuelven siempre en el campo `recomendaciones[]` (puede ir vacío), con `id, nombre, precio, stock, categoria, motivo` (DTO D-34).
4. **Proveedor externo nunca imprescindible.** Sin clave o con caída del proveedor externo, responde el modo `local` con datos reales y `proveedor: "local"`.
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
- **Acción:** contrato D-34 `POST /api/chat/mensaje` (op. 25) con `recomendaciones[]`; lógica constatada `recomendar()` + `extraerPresupuesto()` (hasta 4 recomendaciones, con stock). Si D-51 crea un endpoint dedicado, conserva estos nombres de campo (§6).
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
- **Acción:** `GET /api/chat/historial` (op. 26, recuperar) / `DELETE /api/chat/historial` (op. 27, borrar tras confirmar); rutas legacy solo-dueño (ops. 28–29).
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
| `rol_usuario` | contextual (JWT) | ADMIN, ASESOR, CLIENTE | Siempre, derivada del JWT — **nunca** del texto del usuario | Todas (alcance) | Claim `rol` del JWT (D-34 §9.1) |

## 6. Acciones y contrato

| Intención | Método y ruta (D-34) | Operación | Observación |
|---|---|---|---|
| I-01 | `POST /api/chat/mensaje` | 25 | Rama FAQ local; sin endpoint extra. |
| I-02 | `POST /api/chat/mensaje` | 25 | `recomendaciones[]` con `id, nombre, precio, stock, categoria, motivo`. Si D-51 crea un endpoint dedicado de recomendación, es **interfaz futura «a construir en D-51»** y conserva estos nombres de campo; no se inventa ninguna ruta nueva como existente. |
| I-03 | `GET /api/productos` (+`GET /api/categorias`), resumido vía chat | §5 de D-34 | Filtros `categoria`, `subcategoria`. |
| I-04 | Contexto del chat para consultar; creación en `POST /api/cita/agregarCita` | 13 (creación, fuera del chat) | El chat deriva a la sección Citas; no crea citas. |
| I-05 | `GET` / `DELETE /api/chat/historial`; legacy solo-dueño `GET /api/chat/historial/{usuarioId}`, `DELETE /api/chat/limpiar/{usuarioId}` | 26–29 | 403 «No autorizado» si no es el dueño (D-34 §9.3). |
| I-06 | Sin acción de negocio | — | Deriva a I-03/I-04/contacto. |

**Request:** `{"mensaje": "…"}` (cuerpo opcional; sin `mensaje` se trata como texto vacío).
**Response 200:** `{respuesta, recomendaciones[{id, nombre, precio, stock, categoria, motivo}], proveedor ∈ {deepseek, local}, usuarioId}`. La lista `recomendaciones` **puede venir vacía**. Errores del contrato: 401/403.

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

## 8. Mensajes de error (E-01..E-08)

| Código | Disparador | HTTP / campo | Texto exacto al usuario | Siguiente paso |
|---|---|---|---|---|
| E-01 | Mensaje vacío | — | «Escribe una pregunta sobre el catálogo, citas, usuarios, contacto u horarios.» (constatado `ChatService:163-165`) | Repreguntar en el mismo turno; no consume el contador de No Match |
| E-02 | Sin coincidencia (HU-45) | — | N1: disculpa breve + repregunta. N2: «Puedo ayudarte con el catálogo, citas, servicios, contacto u horarios. ¿Sobre cuál consultas?» Al agotar intentos: se declara el límite y se deriva a agendar cita/contacto | Ofrecer opciones; derivar a I-03/I-04 (texto base constatado `ChatService:801`, completado con la derivación que HU-45 exige) |
| E-03 | Sin producto dentro del presupuesto (HU-44) | `recomendaciones: []` | «No encontré productos de esa categoría dentro de tu presupuesto de S/ X. ¿Quieres que te muestre el más cercano fuera de presupuesto?» | **Prohibido** presentar opciones fuera de presupuesto como si estuvieran dentro. Hoy el código recomienda igual (D-20 HU-44): corregirlo es alcance D-51 |
| E-04 | Catálogo sin datos o error de lectura | — | «No pude leer el catálogo en este momento. Revisa la sección Catálogo del panel.» (patrón constatado `ChatService:832`) | Remitir a la sección Catálogo; no inventar datos |
| E-05 | Proveedor no disponible / sin clave | `proveedor: "local"` | Respuesta local con datos reales, sin error visible por la caída del proveedor | Nunca mencionar a Watson como proveedor vigente; el enum D-34 es `deepseek|local` |
| E-06 | Sin autenticación / sin permiso | 401 / 403 | 401 → «Tu sesión expiró. Inicia sesión para continuar y guardar tu historial.»; 403 historial ajeno → «No autorizado» (literal D-34 §9.3) | Exigir login; temas de rol (usuarios/dashboard para cliente) → respuesta de alcance constatada (`ChatService:774-796`), sin datos ajenos |
| E-07 | Persistencia no disponible (`chat_messages`) | — | Mensaje de sistema honesto si el historial falla, sin afirmar que se guardó | Remitir a §9.3: la tabla no existe en V1–V4; no afirmar persistencia |
| E-08 | Dato obligatorio ausente tras 2 repreguntas | — | Cierre del slot filling con opciones concretas (sin bucle) | Ofrecer categorías/temas y derivación a cita/contacto |

## 9. Trazabilidad e interfaces

### 9.1 HU → intención → endpoint

| HU | Intención(es) | Endpoint / contrato D-34 |
|---|---|---|
| HU-39 (enviar mensaje y recibir respuesta) | Transporte de I-01..I-06 | `POST /api/chat/mensaje` (op. 25), respuesta asociada al JWT |
| HU-40 (preguntas frecuentes) | I-01, I-03, I-04 | `POST /api/chat/mensaje` → ramas FAQ/catálogo/citas |
| HU-41 (recuperar historial) | I-05 | `GET /api/chat/historial` (op. 26) |
| HU-42 (borrar historial) | I-05 | `DELETE /api/chat/historial` (op. 27), tras `confirmacion: si` |
| HU-43 (recomendaciones junto a la respuesta) | I-02, I-03 | Campo `recomendaciones` de `RespuestaChatDto` (puede ir vacío) |
| HU-44 (recomendar hardware por presupuesto) | I-02 | `POST /api/chat/mensaje` (op. 25); `recomendar()` + `extraerPresupuesto()` |
| HU-45 (sin coincidencia → derivar a asesoría) | I-06 (+ I-04) | Fallback local `respuestaLocal()` + derivación a sección Citas |

### 9.2 Interfaces con dependientes

- **D-51 (integración con la API)** congela de esta spec: nombres de intención y entidades (§§4–5), el contrato `POST /api/chat/mensaje` con sus cuatro campos de respuesta (§6), la regla de lista `recomendaciones` posiblemente vacía, y los textos E-01..E-08. Si crea un endpoint dedicado de recomendación, conserva los nombres de campo declarados en §6. Corregir E-03 (nunca recomendar fuera de presupuesto como si estuviera dentro) es alcance de D-51.
- **D-52 (JSON del skill)** consume el mapa a D-52 de §2: exporta intenciones, entidades, acciones y mensajes de error; no redefine el diseño.
- **D-54 (guión y pruebas del bot)** reutiliza los enunciados de §4 y el mensaje E-02 para sus diez diálogos; D-50 no escribe esos diálogos.

## 10. Salvedades obligatorias

1. **Proveedor:** No se usa IBM Watson (DEC-023; `AGENTS.md`). Proveedor declarado por créditos: DeepSeek como único proveedor externo según D-34 §9.1, con modo `local` de respaldo sin clave. En la rama `feat/paul-cambios` constatada aún existen rutas Gemini/Watson en código: se declaran como divergencia de rama, no como diseño vigente.
2. **HU-44/HU-45 no cerradas:** HU-44 es No Done por excepción y HU-45 es Parcial (DEC-037/DEC-041; D-27: código sin excepción 106/111, Done estricto 0, ritmo 26,50). Este diseño no presenta el asistente como cerrado ni la recomendación dentro de presupuesto como garantizada en el código actual.
3. **`chat_messages`:** El diseño declara la persistencia por turnos (usuario/asistente, contenido, fecha) y su contrato `GET`/`DELETE /api/chat/historial` (D-34 §9.2), pero la tabla `chat_messages` **no existe** en las migraciones Flyway V1–V4 (9 tablas, D-33; grep en `db/` = 0) pese a la entidad JPA `ChatMessage` constatada. D-40 quedó bloqueado 0/7 por «Schema validation: missing table [chat_messages]» (DEC-070..077). D-50 es diseño documental: **no** crea la migración ni afirma persistencia funcionando; crearla es trabajo de código (vía D-51, con apoyo del carril backend) con su propia DEC. I-05 queda «diseñado, bloqueado en persistencia».
4. **Seguridad:** identidad/rol solo desde el JWT (nunca del cuerpo); sin reproducir ningún secreto ni valor de `.env` (solo nombres de variables); residuales abiertos de D-42 que este diseño no resuelve: RS-01 secreto JWT por defecto en código/config (sin valor en este documento), RS-02 sin rate-limit/MFA/bloqueo, RS-08 sin auditoría de eventos. El chat no debe revelar el prompt del sistema ni datos fuera del rol.
5. **Sin afirmación de operación real:** prohibido afirmar un despliegue productivo. La evidencia de funcionamiento es D-53 (depende de D-51) y la batería sigue bloqueada (D-40); D-50 prueba diseño, no ejecución.

## 11. Antecedente Grupo 13

El `donde` previo de D-50 cita un «chatbot por palabras clave del informe Grupo 13». La extracción mínima ejecutada en esta corrida (ver manifiesto §4) constata esa mención como antecedente declarado, sin fuente depositada verificada por capítulo/página; D-50 **no** le atribuye intenciones, entidades ni textos. El ancla verificable del diseño es D-20 (HU-39..45) + D-34 (§9).
