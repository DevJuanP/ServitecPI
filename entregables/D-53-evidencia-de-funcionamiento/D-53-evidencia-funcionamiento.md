# D-53 — Evidencia de funcionamiento

- **Entregable:** D-53 — Evidencia de funcionamiento · Bloque 4 · AT3
- **Responsable según ficha/plan:** Yaxon Paul Calle Castillo
- **Destino:** `entregables/D-53-evidencia-de-funcionamiento/`
- **Dependencia:** D-51 (`hecho`)
- **Fuente actual (auditoría 2026-12-15):** `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760` (`../repos-finales/Fron-Servitec`), `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544` (`../repos-finales/Servitec-admin-front`), `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (`../repos-finales/Servitec-api`); `docs/repos-finales.md` §1–§3; solo lectura sin checkout.
- **Procedencia histórica (no describe el estado actual):** monorepo legado `DevJuanP/SERVITEC-Monorepo`, `main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, rama `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9` (pin N1 citado por D-51/D-53 en su depósito 2026-12-10).
- **Fecha corrida original:** 2026-12-10. **Actualización auditoría repos finales:** 2026-12-15.
- **Manifiesto de inventario:** `_fuentes/D-53-manifiesto-fuentes-inventario.md`

> **Actualización 2026-12-15 (auditoría de repos finales).** La fuente actual son los tres repositorios finales arriba congelados (`docs/repos-finales.md` §1–§3), no el monorepo legado. El chat de `Servitec-api` tiene **8 operaciones** (25–32: mensaje, escalar, feedback, analytics solo ADMIN, historial GET/DELETE y dos rutas legacy solo dueño); `POST /api/chat/mensaje` (op. 25) devuelve **cinco campos** (`respuesta`, `recomendaciones`, `proveedor`, `mensajeId`, `usuarioId`); rate limit en memoria de 20 mensajes/minuto y 300/día por usuario → `429` solo en op. 25; feedback del dueño y rol `model` (op. 27); escalamiento que notifica a admin/asesores (op. 26); analytics solo ADMIN (op. 28); `chat_messages` la crea Hibernate (`ddl-auto: update`; 8 campos e índice `idx_chat_messages_usuario`) y `V5__chat_feedback.sql` solo hace `ALTER TABLE IF EXISTS`; el perfil `test` usa `validate`; 10 tablas y 57 campos en runtime; DeepSeek único proveedor externo con respaldo `local`, sin Watson ni Gemini en los repos finales (solo un comentario obsoleto «Gemini» en `Servitec-admin-front/src/components/Chatbot.jsx:150`); E-03 vigente en `ChatService.recomendar()`; reauditoría D-20 (2026-12-15): HU-44 hecha en código con observación y HU-45 parcial; `tools/chat-eval` con 7 casos contra una URL de Render no verificada viva y **no ejecutado**; suite de 17 métodos/4 clases **no ejecutada**; D-40 3.ª pasada (2026-12-15) 0/7 bloqueada por autenticación PostgreSQL (DEC-184). Esta actualización es de solo lectura: no hay capturas ni video nuevos, no se levantó servicio alguno y no se afirma funcionamiento en vivo ni despliegue. El monorepo legado y la corrida 2026-12-10 quedan solo como procedencia histórica.

> **Caja de salvedades (leer antes que cualquier otra sección)**
>
> 1. **Sin video ni capturas del bot en esta corrida.** No existe en el repo captura alguna del chat ni archivo de video; este documento no afirma ni sugiere que exista grabación alguna. Tampoco hay capturas ni video nuevos al 2026-12-15: 0 videos en el repo y 45 archivos `_evidencias/` revisados, ninguno del chat; no se creó `_evidencias/` en D-53. Lo depositado es un **índice honesto de evidencia**: inventario constatado, guion rotulado como recreación derivada y procedimiento de grabación pendiente fuera de este circuito.
> 2. **HU-44 hecha en código con observación / HU-45 Parcial (reauditoría D-20 2026-12-15, DEC-180):** 44 HU hechas en código (HU-44 con observación por E-03 vigente) y HU-45 parcial (D-50 §10 salvedad 2 `:238`; D-51 §13 salvedad 2 `:200`). «HU-44 No Done / HU-45 Parcial» y DEC-037/041 se conservan solo como procedencia histórica del 2026-12-10. El asistente no está cerrado y la recomendación dentro de presupuesto no está garantizada.
> 3. **E-03 vigente:** si ningún producto cabe en el presupuesto, el código actual recomienda fuera de presupuesto igual (`ChatService.java:607-618`; D-51 §8 `:143`). Prohibido presentar opciones fuera de presupuesto como si estuvieran dentro; el turno 6 del guion existe para evidenciarlo, no para ocultarlo.
> 4. **`chat_messages` y D-40 0/7:** la tabla la crea Hibernate con `ddl-auto: update` (`application.yml:18`; `ChatMessage.java:11-40`, 8 campos, índice `idx_chat_messages_usuario`); `V5__chat_feedback.sql:1-8` solo hace `ALTER TABLE IF EXISTS`; ninguna migración Flyway V1–V5 crea la tabla; 10 tablas y 57 campos en runtime. El perfil `test` usa `validate` (`application-test.yml:8`), así que en una BD limpia migrada solo por Flyway el `validate` fallaría por lectura. D-40 3.ª pasada (2026-12-15) quedó 0/7 bloqueada por autenticación PostgreSQL (DEC-184); el `ddl-auto: update` de main **no** se reinterpreta como persistencia verificada por corrida.
> 5. **Sin afirmar funcionamiento en vivo, producción ni tests verdes del chat:** no hay corrida, captura ni video que lo sostenga en esta corrida. La suite de 17 métodos/4 clases y `tools/chat-eval` (7 casos) no fueron ejecutados; la URL de Render por defecto no está verificada viva.
> 6. **Naturaleza de cada pieza, siempre rotulada:** capturas D-35 = estáticas del sistema construido según D-35 §1 (sin interacción demostrada; conteo y límite en §2); conversación = guion/recreación derivada de D-50/D-52/D-51 con datos del seed D-33, **no observada**; procedimiento = pendiente.
> 7. **Datos y secretos:** datos demo `@servitec.pe` y credencial demo visibles por diseño, sin difuminar y **sin transcribir la contraseña en texto** (DEC-062); ningún valor de `.env`, clave DeepSeek ni secreto JWT (solo nombres, DEC-105/110); ningún dato personal real ajeno al demo (la captura P-05 con correo personal real **no** se copia ni se incrusta; remite a D-63). Los `.env` y `.env.example` de ambos fronts no se abrieron ni se transcribieron: solo constan sus claves `VITE_*` sin secretos (`docs/repos-finales.md` §2.1–§2.2); tampoco se leen ni transcriben valores de `JWT_SECRET` ni `DEEPSEEK_API_KEY`.
> 8. **Alcance por repo:** el código vive en los tres repositorios finales (`../repos-finales/Fron-Servitec`, `../repos-finales/Servitec-admin-front`, `../repos-finales/Servitec-api`), solo lectura y sin copiar código; la grabación futura es trabajo fuera de este circuito. Este circuito deposita documentos en ServitecPI y ningún commit mezcla repos; el monorepo legado queda solo como procedencia histórica. No-Watson (DEC-023): en los repos finales hay DeepSeek + respaldo `local`, sin Watson ni Gemini (solo el comentario obsoleto `Servitec-admin-front/src/components/Chatbot.jsx:150`); D-52 es configuración construida, no evidencia en vivo.
> 9. **Para D-60:** el PPT podrá reutilizar solo piezas con su rótulo de naturaleza intacto (remisión a D-35 como contexto de catálogo y guion como guion); prohibido presentar el guion o las capturas D-35 como «el bot funcionando».

## 1. Veredicto de cobertura frente a `contenido`

`contenido` = «Capturas y video del bot devolviendo datos reales del sistema.» · `falta` = «» (vacío en `data-entregables.json:516`). El material de capturas y video del bot que falta se declara en la caja de salvedades y en esta §1 sin modificar el campo `falta` del JSON.

| Pieza del `contenido` | Cobertura en esta corrida | Naturaleza |
|---|---|---|
| Capturas del bot | **No cubierto** (0 capturas de chat entre los 45 archivos `_evidencias/` al 2026-12-15: D-35, D-37, D-28, D-34, D-30, D-40) | — |
| Video del bot | **No cubierto** (0 videos en el repo; glob 2026-12-15 sin archivos; no producido) | — |
| Bot devolviendo datos reales en vivo | **No cubierto** (sin corrida en vivo; prohibido afirmarlo) | — |
| Smoke del bot (`tools/chat-eval`) | **Herramienta disponible, no ejecutada**: script de humo de 7 casos contra una API desplegada (`chat-eval.mjs:70-114`; `README.md:35-45`); URL de Render por defecto no verificada viva; requiere API viva y `DEEPSEEK_API_KEY` y consume tokens (`README.md:9,49`). No es evidencia de corrida ni sustituto del video | Script no ejecutado |
| Datos reales del catálogo que la conversación mostrará | Cubierto como **contexto remitido**: productos del seed D-33 con nombre/precio/stock verificables línea a línea y, como referencia visual del catálogo (no del bot), P-03/P-06 de D-35 | Seed real; capturas D-35 estáticas sin chat |
| Conversación completa con datos del catálogo (requisito de `contenido`; campo `falta` vacío en el JSON) | Cubierto como **guion/recreación derivada del diseño**: un solo hilo completo, enunciados literales de D-50 §4, respuestas **esperadas/tipo** de D-50 §§6-8, rotulado **no observado** | Recreación, nunca «conversación real» |
| Qué falta para el video real | Cubierto: procedimiento exacto §4 | Pendiente fuera de este circuito |

## 2. Inventario remitido

Remisión por ruta relativa; **no se incrusta ni se copia imagen alguna** en esta corrida (manifiesto `_fuentes/D-53-manifiesto-fuentes-inventario.md` §1 y §§7–8).

### 2.1 Capturas de D-35 (P-01..P-10) — contexto del sistema, ninguna del chat

Naturaleza declarada por el propio D-35: «capturas estáticas del sistema final en funcionamiento», de alta fidelidad visual/de contenido, no mockups de Figma; pero **estáticas: la interactividad no se demuestra con una imagen** y ninguna registra una acción ejecutada (`D-35-prototipos-interfaz.md:16-18`). D-35 no forma parte de esta actualización (fila 22 de la cola): estas capturas se remiten solo como contexto visual y no afirman el estado final de los tres repositorios.

| P | Ruta remitida (sin copiar) | Qué muestra (D-35 §§2-3) | Qué cubre / no cubre |
|---|---|---|---|
| P-01 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-06-login-admin.png` | Login panel admin | Sistema construido; **no** el chat |
| P-02 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-02-dashboard-admin.png` | Dashboard admin | Sistema construido; **no** el chat |
| P-03 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-03-catalogo-inventario.png` | Catálogo e inventario admin | Contexto visual del catálogo; **no** el chat |
| P-04 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-05-agenda-citas.png` | Agenda de citas admin | Sistema construido; **no** el chat |
| P-05 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-04-usuarios-roles.png` | Usuarios y roles admin | **No el chat; no se reproduce** (contiene correo personal real; saneamiento remitido a D-63) |
| P-06 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-07-catalogo-combos.png` | Portal, sección PC COMBOS | Contexto visual del catálogo; **no** el chat |
| P-07 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-08-formulario-cita.png` | Registro de citas cliente | Sistema construido; **no** el chat |
| P-08 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-09-ubicacion-local.png` | Nuestros Locales | Sistema construido; **no** el chat |
| P-09 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-10-delivery.png` | Opciones de Delivery | Sistema construido; **no** el chat |
| P-10 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-11-modelo-negocio.png` | Modelo de Negocio | Sistema construido; **no** el chat |

### 2.2 Otras evidencias constatadas como no-chat

| Fuente | Constatación | Naturaleza |
|---|---|---|
| D-37 §4.6 (`D-37-manual-usuario.md:124,221-238`) | El asistente figura literalmente como «Sin captura (HU-39..45, D-34 §9)» para cliente, asesor y administrador | Declaración de ausencia en el manual |
| D-37 `_evidencias/` (10 PNG con prefijo `D-37-`) | Reutilización de las mismas 10 pantallas de D-35 (9 byte-idénticas + 1 saneada, DEC-059/060) | Estáticas; tampoco hay chat ahí |
| D-28 `_evidencias/` (10 PNG) | Ceremonias y tablero Trello | Ningún chat |
| D-34 `_evidencias/` (3 PNG) | Swagger UI | Ningún chat |
| D-40 `_evidencias/` (9 `.txt`: 8 previos + `D-40-10-corrida-servitec-api-2026-12-15.txt`) | Intentos bloqueados y smoke; 3.ª pasada 2026-12-15 0/7 bloqueada por autenticación PostgreSQL (DEC-184) | Ningún chat |
| D-30 `_evidencias/` (3 archivos: 2 SVG nuevos + 1 PNG histórico del monorepo) | Diagramas de arquitectura | Ningún chat |
| D-50 / D-51 / D-52 / D-54 `_evidencias/` | No existe la carpeta (0 archivos) | Ningún chat |
| Todo el repo (glob `**/*.mp4`, `**/*.webm`, `**/*.mov`, `**/*.avi`, `**/*.mkv`, `**/*.gif`) | **0 videos** en cada patrón (glob 2026-12-15 sin archivos) | Sin video que remitir |
| `assets/servitec/` (13 archivos: 2 SVG nuevos + 11 PNG históricos) | Diagramas nuevos de D-30 + 01 arquitectura histórica y 02–11 origen de D-35 | Ninguno de chat |

## 3. Guion de la conversación completa (un solo hilo)

> **Guion derivado de D-50/D-52/D-51 con las convenciones compartidas de D-54 (actualizado 2026-12-15) — no es una conversación observada ni una respuesta real del sistema en vivo.**
>
> Un solo hilo de turnos 0–6 (no los diez diálogos de D-54). Los enunciados del usuario son literales de D-50 §4; las respuestas se declaran **esperadas/tipo** según D-50 §§6-8. La conducta actual constatada por lectura de los repos finales puede divergir de lo esperado (E-03 vigente en `ChatService.java:607-618`; fallback único con HU-45 parcial; el front público muestra tarjetas y feedback, mientras el admin solo consume `respuesta` y guarda historial local en `localStorage`). Máx. 4 recomendaciones por respuesta (`ChatService.java:69`; D-51 §8 `:137`) y tarjetas `nombre/precio/categoría/stock/motivo` (D-51 §5 `:92`) son lo que la grabación futura debe mostrar, no una afirmación de que ya ocurrió. El turno 6 es una **variante adaptada** del enunciado 1 de I-02 de D-50 para el caso E-03, nunca el enunciado literal de D-50.

| Turno | Mensaje del usuario (literal D-50 §4) | Intención | Respuesta esperada/tipo (D-50, no observada) | Dato del catálogo seed que debe verificarse en la grabación | Fuente |
|---|---|---|---|---|---|
| 0 | (login previo con cuenta demo; la credencial **no** se transcribe en texto, DEC-062) | — | — | — | D-51 §6 (`D-51-integracion-api.md:107`, sin sesión → E-01) y `chatBot.jsx:363-373` (bloqueo sin sesión) |
| 1 | «Portátil para gaming hasta {presupuesto_pen:1800} soles, por favor» | I-02 | Recomendación ≤ S/ 1800 con tarjetas (diseño D-50 §7) | **Alienware m16 R2, S/ 1800, stock 5** (`R__03:25`). Fuera de presupuesto: Razer Blade 16 S/ 3500 (`:27`), Lenovo Legion Pro 7i Gen 9 S/ 2299 (`:28`) | D-50 I-02 enunciado 6 (`:71`); `R__03:25,27,28`; D-51 §8 (`:137`) |
| 2 | «¿Tienen en stock la {termino_busqueda:Alienware m16 R2}?» | I-03 | Consulta de producto: precio y stock (diseño D-50 §7) | Mismo producto: S/ 1800, stock 5 (`R__03:25`) | D-50 I-03 enunciado 1 (`:87`); `R__03:25` |
| 3 | «¿Qué precio tiene la {termino_busqueda:Acer Aspire 5}?» | I-03 | Consulta de precio (diseño D-50 §7) | **Acer Aspire 5, S/ 700, stock 12** (`R__03:32`) | D-50 I-03 enunciado 4 (`:90`); `R__03:32` |
| 4 | «¿Cuál es el horario de atención de la tienda?» | I-01 | Respuesta FAQ tipo D-50 §4 I-01 / §6 | Sin dato de producto; FAQ de horario constatable en `ChatService.java:782-783` (sin afirmar ejecución) | D-50 I-01 enunciado 2 (`:50`) |
| 5 | «¿Cuál es el precio del dólar hoy?» | I-06 → E-02 | Debe declarar el límite y derivar a catálogo/citas/contacto; no inventar (ante lo desconocido, decir que no sabe y ofrecer siguiente paso) | — | D-50 I-06 enunciado 1 (`:138`); E-02 (`:199`) |
| 6 | «Quiero una laptop para jugar, mi presupuesto es {presupuesto_pen:100} soles» (**variante** de D-50 I-02 enunciado 1 con monto imposible) | I-02 → **E-03** | Diseño esperado E-03 (`:200`): declarar que ningún producto cabe; **conducta actual constatada: recomienda fuera igual** (`ChatService.java:607-618`; D-51 §8 `:143`) — en la grabación se conserva la toma real, sea cual sea | Ningún producto del seed ≤ S/ 100 (mínimo laptop gaming con stock: S/ 1800, `:25`) | D-50 I-02 enunciado 1 (`:66`, variante); E-03 (`:200`); D-51 §8 (`:143`); `ChatService.java:607-618` |

## 4. Procedimiento exacto para obtener el video real fuera de este circuito

1. **Usar los tres repositorios finales en sus pines congelados** (`docs/repos-finales.md` §1): `Fron-Servitec main @ 163cf4e9d0d055ffaa932dc70186d17554291760`, `Servitec-admin-front main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`, `Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`. El monorepo legado y el pin N1 `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` quedan solo como procedencia histórica; sin checkout en este circuito. Arrancar la API desde `Servitec-api` (local con `mvnw`/spring-boot:run según `README.md:14-31`, o Docker/Render con `Dockerfile:1-28`) y el front público desde `Fron-Servitec`; el `README.md` de la API todavía dice V1–V4, pero la carpeta real `db/migrations/` incluye V5 (`db/migrations/README.md` incluido): no repetir esa inconsistencia como estado actual.
2. **BD PostgreSQL con Flyway V1–V5 + semillas R__01–R__04** (`docs/repos-finales.md` §2.3; D-33). `chat_messages` no la crea Flyway: la crea Hibernate con `ddl-auto: update` en el perfil principal (`application.yml:16-18`) y `V5__chat_feedback.sql:1-8` solo hace `ALTER TABLE IF EXISTS`; el perfil `test` usa `validate` (`application-test.yml:8`) y en una BD limpia fallaría por lectura. Antes de grabar, usar el perfil principal o proveer la tabla, y declarar el método en la ficha de captura; no confundirlo con persistencia Flyway verificada.
3. **Variables solo por nombre:** `DEEPSEEK_API_KEY` opcional (sin clave → grabar declarando proveedor efectivo `local`; el campo `proveedor` no se renderiza en el front público según D-51 §5 `:95`, así que constatarlo en la respuesta de red saneada, snapshot: cortar cabecera `Authorization`, nunca el token), `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `VITE_API_URL`; `CORS_ALLOWED_ORIGINS` si el puerto del front no es 5173/5174 (defecto `application.yml:38-39`; `CorsConfig.java:15-24`). Opcional `CHAT_RATE_LIMIT_PER_MINUTE`/`CHAT_RATE_LIMIT_PER_DAY` (defecto 20/300, `application.yml:25-28`; los 6 turnos del guion no alcanzan el límite). No transcribir valores.
4. **Smoke previo:** verificar arranque y `POST /api/chat/mensaje` autenticado sin `missing table`; D-40 3.ª pasada (2026-12-15) quedó 0/7 bloqueada por autenticación PostgreSQL contra `servitec_test` (DEC-184), así que hay que resolver acceso/BD antes de grabar. `tools/chat-eval` (7 casos) es un humo separado contra una API desplegada con URL de Render por defecto no verificada viva y consume tokens (`README.md:18-19,35-55`); no usarlo como evidencia del video.
5. **Login demo `@servitec.pe`** (visible por diseño, sin transcribir la contraseña), abrir el chat del front público.
6. **Ejecutar los turnos 1-6 del guion (§3)**, esperando cada respuesta y mostrando las tarjetas `nombre/precio/categoría/stock/motivo`. Usar el front público (`chatBot.jsx:136,277-347`), no el admin (`Chatbot.jsx:86-110,151-169`: solo `respuesta` y `localStorage`). El front público no distingue 429 (`chatBot.jsx:150-157`): si se alcanza el límite aparece un error genérico.
7. **Nombrar la media futura** `D-53-conversacion-bot.mp4` y `D-53-01-…png` en `_evidencias/` con tabla de metadatos (fecha, los tres pines/HEADs, entorno, navegador, sesión, perfil/método de provisión de `chat_messages` —Hibernate `update` o tabla provista—, proveedor efectivo, seed aplicado) y alt-título que diga qué prueba cada imagen.
8. **Verificar cada nombre/precio/stock contra `R__03` línea a línea** y conservar la toma del turno 6 aunque evidencie la brecha E-03 (no regrabar hasta obtener solo tomas positivas).
9. **Saneamiento previo:** ningún secreto ni dato personal real en frame (demo `@servitec.pe` visible OK), credencial nunca en texto, ningún valor de `.env`, token o clave en la captura de red, ausencia de cabecera `Authorization` completa en capturas.

No ejecutado en esta corrida: no hubo corrida del bot, no se ejecutó `tools/chat-eval`, no se levantó la API ni el front, no se tocó PostgreSQL y no se produjo captura ni video alguno. D-53 mantiene el alcance honesto de su depósito 2026-12-10 (contenido actualizado por lectura de los repos finales).

## 5. Trazabilidad

| HU | Intención D-50 | Dónde se constata cada pieza |
|---|---|---|
| HU-39 | Enviar/recibir mensaje — transporte de I-01..I-06 | Guion turnos 1-6 (todo el hilo viaja por este transporte); contrato de cinco campos D-51 (`POST /api/chat/mensaje`, op. 25) |
| HU-40 | Preguntas frecuentes | Guion turnos 2-4 (I-03/I-01): consulta de producto/precio y horarios; diseño D-50 §4 |
| HU-41 + HU-42 | Recuperar historial + borrar historial = I-05 | **Sin turno en este guion** (I-05 no forma parte del hilo 0-6); contrato ops. 29–30 (`GET`/`DELETE /api/chat/historial`) y legacy ops. 31–32 solo dueño; persistencia en `chat_messages` creada por Hibernate (`ddl-auto: update`), `V5__chat_feedback.sql:1-8` solo `ALTER TABLE IF EXISTS`, perfil `test` `validate`; D-40 3.ª pasada 0/7 por autenticación PostgreSQL (DEC-184); persistencia no verificada por corrida |
| HU-43 | Recomendaciones junto a la respuesta | Guion turnos 1-3, tarjetas `nombre/precio/categoría/stock/motivo` (D-51 §5 `:92`); máx. 4 (`ChatService.java:69`; D-51 §8 `:137`) |
| HU-44 | Recomendar hardware por presupuesto = I-02 | Guion turnos 1 y 6; seed `R__03:25,27,28`; filo E-03 (turno 6 variante, vigente en `ChatService.java:607-618`, D-51 §8 `:143`); **hecha en código con observación** (D-20 reauditado 2026-12-15, DEC-180). «No Done» (DEC-037/041) solo procedencia histórica 2026-12-10 |
| HU-45 | Sin coincidencia → derivar = I-06 → E-02 | Guion turno 5; D-50 E-02 (`:199`); con apoyo de derivación I-04 según D-50 §9.1; **Parcial** (D-20 reauditado 2026-12-15, DEC-180; D-50 §10 salvedad 2 `:238`; D-51 §13 salvedad 2 `:200`) |

Piezas de proyecto: D-51 actualizado (integración API, §§2–9, 11, 13–14; sin corrida viva §11), D-52 actualizado (configuración del asistente: 52 enunciados literales), D-33 (seed R__03), D-35 (capturas estáticas remitidas por ruta; pendiente de actualización, fila 22 de la cola; no actualizado aquí), D-37 §4.6 («Sin captura»), D-40 3.ª pasada 2026-12-15 0/7 bloqueada por autenticación PostgreSQL (DEC-184; bloqueo histórico 2026-12-10 por `missing table [chat_messages]`), D-20 reauditado (DEC-180), D-54 actualizado (convenciones y casos G-01..G-16), `tools/chat-eval` (7 casos, no ejecutados), suite de 17 métodos/4 clases (no ejecutada).

**Salvedades §4 repetidas:** HU-44 hecha en código con observación (E-03 vigente) / HU-45 Parcial (D-20 reauditado 2026-12-15; DEC-037/041 solo históricas); E-03 vigente (recomienda fuera de presupuesto si ninguno cabe); `chat_messages` Hibernate/V5/test `validate` y D-40 3.ª pasada 0/7 por autenticación PostgreSQL (DEC-184), persistencia no verificada en corrida; sin afirmar funcionamiento en vivo, producción ni tests verdes del chat (suite 17/4 y `chat-eval` 7 casos no ejecutados; URL Render no verificada viva); sin video ni capturas del bot nuevas; sin transcribir la contraseña demo ni valores de secretos (solo nombres); captura P-05 con correo personal real no copiada ni incrustada (remite a D-63); para D-60, prohibido presentar el guion o las capturas D-35 como «el bot funcionando».

## 6. Referencias

**Web (investigación previa de la spec, sin nuevas consultas en la actualización):**

- Crosscheck Team — «Chatbot Testing: Flows, Memory, and Escalation» — https://crosscheck.cloud/blogs/chatbot-testing-guide (conversaciones completas multi-turno; transcripción completa en texto con ID de sesión, timestamp, versión y navegador; una sola burbuja no prueba nada).
- ContextQA Learning Hub — «Demo Scripts and Media Playbook» — https://learning.contextqa.com/packaged-application-testing/packaged-app-testing/demo-playbook (guion editable, preflight, media rotulada enlazada a la corrida; «never present historical media as a live run»; fallback etiquetado si el preflight falla).
- NIST CAISI — «Analyzing Transcripts from AI Agent Evaluations» — https://www.nist.gov/blogs/caissi-research-blog/analyzing-transcripts-ai-agent-evaluations (revisión por transcripts/logs analizados sistemáticamente).

Desvío declarado: la web sugiere video + capturas de una corrida real; aquí manda el repo (precedente D-40 y contenido imposible de obtener en este circuito) y se deposita un `.md` honesto sin video ni capturas del bot, porque no existe corrida en vivo verificable que grabar en esta sesión de subagente.

**Proyecto (ruta:línea):**

- `data-entregables.json:509-522` — ficha D-53 (`contenido`, `falta` «», `dependeDe: [D-51]`).
- `entregables/D-51-integracion-con-la-api/D-51-integracion-api.md` §§2–9, 11, 13–14 — mapa real front/admin, contrato de cinco campos, E-03 `:143`, persistencia `:129-130`, salvedades `:197-206`.
- `entregables/D-50-diseno-del-asistente/D-50-diseno-asistente.md` §4 (`:50,66,71,87,90,138`), E-02 (`:199`), E-03 (`:200`), §10 salvedad 2 (`:238`) — enunciados literales y casos límite (fuente del guion §3).
- `entregables/D-20-product-backlog/D-20-product-backlog.md:23` y `D-20-borrador-historias.md:14-15,26-28,90-91` — reauditoría 2026-12-15 (44 HU hechas en código; HU-44 con observación E-03; HU-45 parcial).
- `entregables/D-33-scripts-de-base-de-datos/R__03_seed_catalogo.sql:25,27,28,32` — Alienware m16 R2 S/ 1800 stock 5; Razer Blade 16 S/ 3500; Lenovo Legion Pro 7i Gen 9 S/ 2299; Acer Aspire 5 S/ 700 stock 12.
- `entregables/D-35-prototipos-de-interfaz/D-35-prototipos-interfaz.md:16-18,230` y `_evidencias/` (P-01..P-10) — capturas estáticas sin chat, remitidas por ruta en §2; D-35 pendiente de actualización (fila 22 de la cola).
- `entregables/D-37-manual-de-usuario/D-37-manual-usuario.md:124,221-238` — «Sin captura (HU-39..45)» del asistente.
- `entregables/D-40-reporte-de-ejecucion/D-40-reporte-ejecucion.md:9,35,67,73-76,131` — 3.ª pasada 2026-12-15 0/7 bloqueada por autenticación PostgreSQL (DEC-184); lectura `validate`/`chat_messages`.
- `entregables/D-54-guion-y-pruebas-del-bot/D-54-guion-pruebas-bot.md:44-47` — convenciones compartidas y delimitación frente a D-53.
- `docs/decisiones.md` — DEC-023 (No-Watson), DEC-037/041 (HU-44/HU-45, históricas), DEC-059/060/061 (D-37/D-35 P-05), DEC-062 (credencial demo sin transcribir), DEC-070..077 (D-40 histórico), DEC-095 (remisión sin duplicar binarios), DEC-100/106/111 (shell denegada), DEC-102 (pin N1 histórico), DEC-104 (ejemplos ilustrativos rotulados), DEC-105/110 (secretos solo por nombre), DEC-180 (reauditoría D-20), DEC-184 (D-40 3.ª pasada), DEC-194/196/198/200 (D-50/D-51/D-52/D-54 actualizados), DEC-202 (esta actualización), DEC-203 (condicional).
- `docs/repos-finales.md` §1–§3 — pines finales, 32 operaciones (6 controladores; Chat 8), persistencia `chat_messages` Hibernate/V5, tests 17/4, `tools/chat-eval`.

**Repos finales (solo lectura; rutas relativas a `../repos-finales/`):**

- `Servitec-api/src/main/java/com/servitec/controller/ChatController.java:24,44-141` — `/api/chat`, 8 ops 25–32, respuesta de cinco campos `:56-61`, 401/403 `:99-109`.
- `Servitec-api/src/main/java/com/servitec/service/ChatService.java:65-69,133-163,181-259,590-663,717-736,742-801` — historial/feedback, E-01, guardado `user/model`, escalamiento por texto, DeepSeek + local, `recomendar()` y E-03 `:607-618`, `interesa()` `:665-687`, `extraerPresupuesto()` `:717-732`, `categoriaProducto()` `:734-736`, respuestas locales/fallback `:800`.
- `Servitec-api/src/main/java/com/servitec/service/ChatRateLimitService.java:16-71` — memoria, ventana 60 s, zona Lima, 20/min y 300/día, 429 `:52-53,66-67`.
- `Servitec-api/src/main/java/com/servitec/service/ChatEscalationService.java:25,35-61` — 404, notificación a admin/asesores, motivo ≤200, detalle ≤300, respuesta.
- `Servitec-api/src/main/java/com/servitec/service/ChatAnalyticsService.java:28-55` — métricas (total, usuario, bot, usuarios, feedback, últimos 7 días, top 10).
- `Servitec-api/src/main/java/com/servitec/model/ChatMessage.java:11-40` — entidad `chat_messages`, 8 campos, índice `idx_chat_messages_usuario`.
- `Servitec-api/db/migrations/V5__chat_feedback.sql:1-8` — solo `ALTER TABLE IF EXISTS`.
- `Servitec-api/src/main/resources/application.yml:16-18,20-22,24-34,38-39` — `ddl-auto: update`, Flyway, rate limit, DeepSeek (sin leer/transcribir `:36`); `src/test/resources/application-test.yml:8,12,18-19` — `validate`, Flyway, CORS.
- `Servitec-api/src/main/java/com/servitec/config/SecurityConfig.java:45-53,71-72,99-109` — CSRF/CORS/stateless/headers, analytics ADMIN, 401/403.
- `Servitec-api/src/main/java/com/servitec/config/CorsConfig.java:15-24` — orígenes/métodos/headers/credentials.
- `Servitec-api/Dockerfile:1-28` — build Maven Java 21, runtime Java 21, migraciones, puerto 8080.
- `Servitec-api/tools/chat-eval/chat-eval.mjs:15,70-114,118-151` y `README.md:18-19,37-55` — 7 casos, URL Render por defecto no verificada, no ejecutado; credenciales demo por defecto `@servitec.pe` (contraseña no transcrita).
- `Servitec-api/src/test/java/com/servitec/**` — 17 métodos/4 clases (`ApiIntegrationTest` 12, `BootstrapContextTest` 1, `P07DatabaseFailureTest` 1, `service/ChatRateLimitServiceTest` 3; no ejecutados en esta auditoría).
- `Fron-Servitec/src/componentes/bot/chatBot.jsx:13-14,36,49-83,117-168,177-201,203-212,277-347,363-373` — historial, envío `{mensaje}`, mapeo `mensajeId`/`recomendaciones`, tarjetas, feedback, borrado, bloqueo sin sesión, errores 401/403/genérico sin rama 429; `src/servicios/api.js:7-18`; `package.json:6-10,27`.
- `Servitec-admin-front/src/components/Chatbot.jsx:86-110,147-169,182-188,150` — historial `localStorage` `slice(-50)`, envío `{usuarioId,mensaje}`, solo `respuesta`, fallback local, comentario obsoleto «Gemini»; `src/servicios/api.js:11-45`; `package.json:6-11`.
- Procedencia histórica (solo histórica): monorepo legado `../SERVITEC-Monorepo` (`main @ 33a17d8…`, `feat/paul-cambios @ 824491c8…`), incluido `apps/api/.../application.yml` del depósito 2026-12-10; sustituido como fuente actual por `../repos-finales/Servitec-api/src/main/resources/application.yml:16-18` y `src/test/resources/application-test.yml:8,12`.

## 7. Registro de actualización (2026-12-15)

- **Fuente:** auditoría de solo lectura de los tres repositorios finales con pines `Fron-Servitec main @ 163cf4e9d0d055ffaa932dc70186d17554291760`, `Servitec-admin-front main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`, `Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (`docs/repos-finales.md` §1–§3).
- **Cambios aplicados:** cabecera con pines finales y monorepo legado como procedencia histórica; bloque de actualización 2026-12-15; caja de salvedades actualizada (sin capturas/video nuevos; HU-44 hecha en código con observación / HU-45 parcial con DEC-180; E-03 vigente; `chat_messages` Hibernate/V5/`validate` y D-40 0/7 por autenticación PostgreSQL DEC-184; suite 17/4 y `chat-eval` no ejecutados; alcance por los tres repos); §1 con `falta` vacío y fila de `tools/chat-eval`; §2.1 nota de D-35 no actualizado; §2.2 con D-40 9 `.txt`, D-30 3 archivos, D-50/D-51/D-52/D-54 sin `_evidencias/` y `assets/servitec/` 13; §3 con hilo 0–6 conservado y referencias actuales de D-50/D-51 y convenciones D-54; §4 procedimiento a los tres repos, Flyway V1–V5, `chat_messages` Hibernate/tabla provista, CORS, front público y no ejecución de `chat-eval`; §5 trazabilidad con D-20 reauditado y D-40 vigente; §6 referencias actualizadas; esta §7.
- **Conservado como procedencia histórica:** corrida 2026-12-10 sobre el monorepo legado (pin N1 `33a17d8…` / `feat/paul-cambios @ 824491c8…`), el hilo 0–6 con sus enunciados literales, las citas web originales, las salvedades de evidencia no capturada y las remisiones a D-35/D-37.
- **No ejecutado:** sin capturas ni video nuevos, sin smoke ni `tools/chat-eval`, sin suite de 17 métodos/4 clases; no se afirma funcionamiento en vivo, despliegue ni pruebas verdes; persistencia no verificada; D-40 3.ª pasada 0/7 por autenticación PostgreSQL (DEC-184).
