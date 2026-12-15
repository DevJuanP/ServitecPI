# D-54 — Manifiesto de fuentes e inventario

- **Entregable:** D-54 — Guión y pruebas del bot.
- **Destino:** `entregables/D-54-guion-y-pruebas-del-bot/`.
- **Archivo principal:** `D-54-guion-pruebas-bot.md` (slug reducido; la ficha generada homónima conserva el slug completo).
- **Dependencia formal:** D-50 (`hecho`, `data-entregables.json:461-476`). D-51, D-52, D-53 y D-33 son fuentes de contraste/oráculo ya depositadas.
- **Pin normativo N1 (solo remisión futura, sin checkout):** `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, remitido por D-51/D-53.
- **Fecha de la corrida:** 2026-12-10.
- **Método:** relectura de archivos depositados en ServitecPI por ruta:línea; sin checkout/fetch, sin levantar servicios, sin tests, sin copiar código/prompts/migraciones del monorepo.

> **Procedencia histórica; actualización 2026-12-15 en §§10–13.** Las §§1–9 de este manifiesto corresponden a la corrida del 2026-12-10 sobre el monorepo legado (`33a17d8…` / `824491c…`) y se conservan como procedencia histórica. La actualización por auditoría de los tres repositorios finales (`Fron-Servitec`, `Servitec-admin-front`, `Servitec-api`) está en §§10–13 y prevalece sobre las afirmaciones de estado actual de §§1–9.

## 1. Verificación inicial de rama y árbol

- Comando simple `git status --porcelain=v1 -b` → `## entregable/D-54-guion-y-pruebas-del-bot` (rama correcta, sin líneas de cambios: árbol limpio al inicio).
- Glob inicial de la carpeta: `entregables/D-54-guion-y-pruebas-del-bot/` contenía únicamente la ficha generada `D-54-guion-y-pruebas-del-bot.md`.
- Sin denegaciones de shell en esta corrida (ver §7-§8 tras la regeneración).

## 2. Inventario de fuentes por ruta:línea

| Fuente | Piezas usadas | Uso en D-54 |
|---|---|---|
| `data-entregables.json:523-537` | D-54: `contenido` «Diálogos de ejemplo, casos límite y resultado esperado.», `donde` «No existe.», `falta` «Documentar diez diálogos incluyendo casos sin coincidencia.», `dependeDe: [D-50]` | Veredicto de cobertura y cierre |
| `data-entregables.json:461-476` | D-50 `hecho` | Dependencia satisfecha |
| `AGENTS.md:7-16,20-25,33-37` | Carpeta por entregable, JSON primero, regeneración, no Watson, datos demo | Formato y cierre |
| `entregables/D-50-diseno-del-asistente/D-50-diseno-asistente.md:36` | Convención `{entidad:valor}` | Texto limpio vs. literal con llaves |
| `D-50-diseno-asistente.md:38-53` | I-01 y 8 enunciados | G-06, G-09 intento 1 |
| `D-50-diseno-asistente.md:55-74` | I-02 y 12 enunciados | G-01 a G-04, G-09 intento 2 |
| `D-50-diseno-asistente.md:63,68,69` | I-02 enunciados 1, 6 y 7 | G-03 (variante), G-02, G-01 |
| `D-50-diseno-asistente.md:76-91` | I-03 y 8 enunciados; `:89` Monitor | G-07 |
| `D-50-diseno-asistente.md:93-108` | I-04 y 8 enunciados; `:102,103,108` | G-08, cierre G-05 |
| `D-50-diseno-asistente.md:110-125` | I-05 y 8 enunciados; `:118,121,123,124` | G-10 |
| `D-50-diseno-asistente.md:127-142` | I-06 y 8 enunciados; `:135-137` | G-05 |
| `D-50-diseno-asistente.md:144-158` | Tabla global de 11 entidades | Columnas de entidades |
| `D-50-diseno-asistente.md:160-172` | Acciones/ops. D-34 | Endpoint por turno |
| `D-50-diseno-asistente.md:174-185` | Flujo por turnos, slot filling, máx. 2 repreguntas, máx. 3 errores | G-04, G-05 |
| `D-50-diseno-asistente.md:187-198` | E-01 a E-08 | Matrices y oráculos |
| `D-50-diseno-asistente.md:202-212` | HU-39 a HU-45 | Matrices HU |
| `D-50-diseno-asistente.md:214-218` | Interfaces; `:218` D-54 reutiliza enunciados y E-02 | Procedencia de literales |
| `D-50-diseno-asistente.md:220-226` | HU-44 No Done, HU-45 Parcial, `chat_messages` ausente, no operación real | Salvedades |
| `entregables/D-52-json-del-skill/D-52-skill-asistente.json:1-31,32-906` | Esquema `servitec.skill/v1`; intenciones `:32-653`; entidades `:655-806`; E-01..E-08 `:807-864`; reglas `:865-906` (remisión D-54 `:902-905`) | Contraste de literales; no se copia el JSON íntegro |
| `entregables/D-52-json-del-skill/_fuentes/D-52-manifiesto-fuentes-inventario.md:67-81` | Conteos 8/12/8/8/8/8 = 52 por lectura | Conteos constatados |
| `D-52-manifiesto…md:83-87` | `python -m json.tool` denegado en aquella corrida; validación mecánica no ejecutada | No se afirma en D-54 que ese comando corriera sobre D-52 |
| `entregables/D-51-integracion-con-la-api/D-51-integracion-api.md:17-28` | Mapa front↔API, ops. 25-27, sin ruta dedicada de recomendación | Acciones |
| `D-51-integracion-api.md:30-36` | JWT única autoridad (`sub`/`rol`), nunca del cuerpo | Precondiciones de sesión |
| `D-51-integracion-api.md:38-44` | `POST /api/chat/mensaje`, `recomendaciones[]` puede ir vacía | Contrato |
| `D-51-integracion-api.md:69-81` | Tarjetas y estados UI | Respuesta tipo |
| `D-51-integracion-api.md:83-101` | Sin sesión, 401, 403, E-01 `:95`, E-02 diseño objetivo `:101` | G-06, G-09, G-05 |
| `D-51-integracion-api.md:103-108` | Historial; `chat_messages` ausente, persistencia no verificada | G-10 |
| `D-51-integracion-api.md:110-122` | `recomendar()` máx. 4; E-03 no aplicado `:114-120` | G-01 a G-03 |
| `D-51-integracion-api.md:135-145` | Brechas remitidas al monorepo | Procedimiento futuro |
| `D-51-integracion-api.md:147-151,157-167` | Ausencia de corrida en vivo; salvedades | Naturaleza no ejecutada |
| `entregables/D-53-evidencia-de-funcionamiento/D-53-evidencia-funcionamiento.md:11-21` | Salvedades y rótulos | Delimitación |
| `D-53-evidencia-funcionamiento.md:23-34` | Cobertura/naturaleza | Delimitación |
| `D-53-evidencia-funcionamiento.md:70-84` | Hilo único turnos 0-6 | Solo contraste; no se copia la secuencia |
| `D-53-evidencia-funcionamiento.md:86-96` | Procedimiento futuro | Procedimiento §9 de D-54 |
| `D-53-evidencia-funcionamiento.md:98-111` | Trazabilidad | Matrices |
| `entregables/D-53-evidencia-de-funcionamiento/_fuentes/D-53-manifiesto-fuentes-inventario.md:83-84` | DEC-116 libre al cierre de D-53 | Correlativo de decisiones |
| `entregables/D-33-scripts-de-base-de-datos/R__03_seed_catalogo.sql:1-5` | Categorías `laptops`/`pc`/`componentes` | Oráculos |
| `R__03_seed_catalogo.sql:7-22` | Subcategorías (gaming 101, otras 102, monitores 106) | Oráculos |
| `R__03_seed_catalogo.sql:24-90` | Productos | Oráculos por línea |
| `R__03_seed_catalogo.sql:92-95` | Tipos de cita Presencial 1 / Virtual 2 | G-08 |
| `entregables/D-39-plan-de-pruebas/D-39-plan-pruebas.md:31-35` | Casos del asistente fuera de P01-P07 | Delimitación D-39 |
| `D-39-plan-pruebas.md:62-82` | Tabla 17 real y P01-P07 | Delimitación D-39/D-40 |
| `data-entregables.json:417-430` (según spec) | D-40 bloqueado 0/7 | Salvedad |
| `docs/decisiones.md` (DEC-001..115) | Historial; DEC-115 última; DEC-116 libre constatado por grep `DEC-11[3-6]` = solo 113/114/115 | Anexo DEC-116..119 (+120 condicional) |

Web consultada en la planificación (spec §2.1): Crosscheck Team, Conversational AI Design, QAPractices e ISTQB Glossary. Influye en: aserción por turno, propiedades must/must-not cuando no hay literal, oráculo independiente y separación esperado/observado. Desvío declarado en la spec §2.6: sin suite ejecutable ni corridas; aquí solo guion con resultados esperados.

## 3. Conteos constatados

| Conteo | Valor | Fuente |
|---|---:|---|
| Intenciones | **6** (I-01..I-06) | D-50 §4 `:38-142`; D-52 |
| Enunciados D-50/D-52 | **52** (8/12/8/8/8/8) | D-52 manifiesto `:67-81`, recontado por lectura de D-50 §4 en esta corrida |
| Entidades | **11** | D-50 §5 `:144-158` |
| Mensajes de error | **E-01..E-08** (8) | D-50 §8 `:187-198` |
| Diálogos D-54 | **10** (G-01..G-10) | Lista cerrada de la spec §4 |

## 4. Productos del seed usados por diálogo (verificados línea a línea en esta corrida)

Fuente: `R__03_seed_catalogo.sql`. Relectura completa de `:1-95` en esta corrida.

| Diálogo | Producto / dato | Precio (S/) | Stock | Línea `R__03` |
|---|---|---:|---:|---|
| G-01 (elegible ≤700) | Acer Aspire 5 | 700 | 12 | `:32` |
| G-01 (elegible ≤700) | Lenovo IdeaPad 3 | 600 | 6 | `:33` |
| G-01 (enumeración, fuera >700) | Alienware m16 R2 | 1800 | 5 | `:25` |
| G-01 (enumeración, fuera >700) | Asus ROG Strix Scar 18 | 3300 | 0 | `:26` |
| G-01 (enumeración, fuera >700) | Razer Blade 16 | 3500 | 3 | `:27` |
| G-01 (enumeración, fuera >700) | Lenovo Legion Pro 7i Gen 9 | 2299 | 7 | `:28` |
| G-01 (enumeración, fuera >700) | MSI Titan 18 HX AI | 5799 | 2 | `:29` |
| G-01 (enumeración, fuera >700) | Dell XPS 13 | 1200 | 10 | `:30` |
| G-01 (enumeración, fuera >700) | HP Pavilion 15 | 850 | 8 | `:31` |
| G-01 (enumeración, fuera >700) | Apple MacBook Air M2 | 1400 | 4 | `:34` |
| G-02 (único gaming ≤1800) | Alienware m16 R2 | 1800 | 5 | `:25` |
| G-02 (fuera por precio) | Razer Blade 16 | 3500 | 3 | `:27` |
| G-02 (fuera por precio) | Lenovo Legion Pro 7i Gen 9 | 2299 | 7 | `:28` |
| G-02 (fuera por precio) | MSI Titan 18 HX AI | 5799 | 2 | `:29` |
| G-02 (fuera por precio/stock) | Asus ROG Strix Scar 18 | 3300 | 0 | `:26` |
| G-03 (mínimo gaming; ninguna laptop ≤100) | Alienware m16 R2 | 1800 | 5 | `:25` |
| G-03 (mínimo entre todas las laptops) | Lenovo IdeaPad 3 | 600 | 6 | `:33` |
| G-07-T1 (existente) | `Monitor Gamer 24" Full HD 144Hz` | 750 | 8 | `:50` (subcategoría `monitores` id. 106, `:13`) |
| G-07-T2 (presente en seed; no sustituye al ausente) | Apple MacBook Air M2 | 1400 | 4 | `:34` |
| §5.6 de la spec (contexto, no oráculo de diálogo) | Combo Gamer Intel i3 + GTX 1660 | 950 | 9 | `:35` |
| §5.6 de la spec (contexto, no oráculo de diálogo) | PC Oficina Intel i3 | 1200 | 15 | `:45` |
| G-08 (tipos de cita) | Presencial id. 1 / Virtual id. 2 | — | — | `:92-95` |

**Verificación Dell/HP (nota de orquestación):** `:30` = `(6, 'Dell XPS 13', 1200, 10, …, 102)` y `:31` = `(7, 'HP Pavilion 15', 850, 8, …, 102)` — coinciden carácter a carácter con lo previsto; sin discrepancia. Ambas son laptops (categoría 1 vía subcategoría 102 `otras`) fuera del presupuesto de G-01.

**Ausencia verificada:** grep `MacBook Pro 16 M3 Max` en `R__03_seed_catalogo.sql` → sin coincidencias; el término está ausente en `:25-84` (bloque de productos `:24-90`). G-07-T2 lo usa solo como término de prueba ausente, rotulado «entrada de guion D-54», sin precio/stock atribuido.

## 5. Diferencias de alcance (no confundir)

- **D-53:** un solo hilo de turnos 0-6 como recreación para evidencia futura; D-54 no copia su secuencia ni la convierte en batería.
- **D-39/D-40:** batería técnica P01-P07 (login, citas, catálogo, API); D-39 excluye los casos del asistente de su batería (`D-39-plan-pruebas.md:31-35`); D-40 bloqueado 0/7. Nada de eso se afirma ejecutado.
- **D-54:** diez guiones conversacionales G-01..G-10 por intención/riesgo, con resultado **esperado de diseño**; ningún diálogo ejecutado en esta corrida.

## 6. Barrido de secretos y contraseñas

- El manifiesto y el documento principal **no transcriben** la contraseña demo, ningún valor de `DEEPSEEK_API_KEY`/`DEEPSEEK_MODEL`/`DEEPSEEK_URL`/`VITE_API_URL`, ningún JWT ni cabecera `Authorization`: solo nombres de variable/propiedad, según la spec §9.
- Se admite «cuenta demo `@servitec.pe`» como referencia (dato demo visible por diseño, `AGENTS.md`); no aparece correo personal real alguno.
- No se copia código, prompt ni migración del monorepo; no hay `_evidencias/` en D-54.
- **Actualización 2026-12-15:** tampoco se transcribe ningún valor de `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `VITE_API_URL`, `CHAT_RATE_LIMIT_PER_MINUTE`, `CHAT_RATE_LIMIT_PER_DAY`, `JWT_SECRET`, tokens, contraseña demo ni contenido de `.env`/`application.yml:36`; solo se nombran variables/propiedades y defaults públicos de `application.yml:33-34`. Los datos demo `@servitec.pe` permanecen visibles sin difuminar. No se copió código de los repos finales (solo literales cortos de contrato/UI/errores con `archivo:línea`).

## 7. Errores literales de herramientas y regeneración

- **Sin denegaciones en esta corrida.** Comandos simples ejecutados uno por uno: `git status --porcelain=v1 -b`, `git diff --stat`, lecturas/grep de fuentes y barridos con `python -c …`, y la regeneración de §8. Ningún comando devolvió denegación ni error que impidiera el inventario.
- DEC-120: **no aplica** (sin contingencia de shell denegada en esta corrida); no se anexa.

## 8. Regeneración de salidas (resultado literal)

Ejecutados en orden, uno por uno, sin denegación:

1. `python build.py` → salida literal: `Generado: index.html`
2. `python entregables/generar-entregables.py` → salida literal: `OK: 44 fichas + README.md (36 completados, 2 iniciados, 6 pendientes)`

La ficha `D-54-guion-y-pruebas-del-bot.md` y `index.html` nunca se editaron a mano; solo se regeneraron. La actualización de este §8 (manifiesto) no altera el JSON D-54 ya cerrado, por lo que no exige una regeneración adicional; las fichas propagadas por la regeneración (si las hay) provienen solo de los scripts.

## 9. Declaración de no ejecución en vivo

Ningún diálogo G-01..G-10 fue ejecutado, observado ni grabado en esta corrida. Todo PASS/FAIL del documento principal es **PASS/FAIL esperado (diseño)**; el veredicto de ejecución queda «no ejecutado». La conducta actual citada proviene solo de la verificación por lectura de D-51.

**Actualización 2026-12-15:** tampoco se ejecutó ningún diálogo G-01..G-16 ni grabación/captura alguna; no hay `_evidencias/`. La conducta actual del documento proviene solo de la lectura de los tres repositorios finales y de D-51 actualizado. Como comprobación auxiliar ordenada por la spec (paso 3), solo se ejecutó aisladamente el unitario `ChatRateLimitServiceTest` (3 métodos) sobre una copia temporal fuera de los clones; su resultado literal consta en §12 y no es corrida de D-40/D-53 ni de G-01..G-16.

## 10. Actualización 2026-12-15 — auditoría de repositorios finales

- **Fuente actual:** `docs/repos-finales.md` §1–§6.
- **Pines finales:** `Fron-Servitec main @ 163cf4e9d0d055ffaa932dc70186d17554291760`; `Servitec-admin-front main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`; `Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (solo lectura, sin checkout).
- **Rama del ejecutor:** `entregable/D-54-guion-y-pruebas-del-bot`, HEAD de partida `41f33baa01e77fea6f47b2c23cc8f0d3e6f57625` (árbol limpio verificado con `git status`).
- **Procedencia histórica:** monorepo legado `DevJuanP/SERVITEC-Monorepo` (`main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, rama `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`) y corrida 2026-12-10; no describen el estado actual.

**Archivos leídos en los repos finales (ruta:línea):**

| Repo / archivo | Líneas contrastadas | Uso en D-54 |
|---|---|---|
| `Servitec-api/.../controller/ChatController.java` | `:24,44-64,71-77,80-91,94-100,103-106,109-118,124-131,133-141,143-157` | 8 ops. 25–32, 5 campos, 401/403/404/429, literales de escalar/feedback/historial |
| `service/ChatService.java` | `:62-69,133-163,165-171,181-259,261-351,357-395,398-431,434-442,590-663,665-687,717-736,742-801,803-833,848-893,906-994` | E-01, E-02, escalamiento por texto, DeepSeek+local, recomendación/E-03, FAQ garantía, citas, detección de intención |
| `service/ChatRateLimitService.java` | `:16-71` | 20/min, 300/día, Lima -05:00, 429 minuto/diario, memoria |
| `service/ChatEscalationService.java` | `:25,35-61` | 404, notificación tipo chat a admin/asesores, motivo ≤200/detalle ≤300, salida |
| `service/ChatAnalyticsService.java` | `:28-55` | métricas totalMensajes…topPreguntas |
| `repository/ChatMessageRepository.java` | `:17-54` | orden asc, top12, dueño, conteos, topPreguntas, mensajesPorDia, deleteByUsuarioId |
| `model/ChatMessage.java` | `:11-41` | tabla `chat_messages`, índice, 8 campos |
| `dto/chat/RespuestaChatDto.java` y `RecomendacionDto.java` | `:9-10`, `:9-15` | 4 campos DTO + `usuarioId` del controlador; recomendación de 6 campos |
| `config/SecurityConfig.java` | `:71-72,99-109` | analytics solo ADMIN; `/api/chat/**` roles; 401/403 |
| `db/migrations/V5__chat_feedback.sql` | `:1-8` | solo `ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS` |
| `src/main/resources/application.yml` | `:16-22,25-34` (solo nombres/defaults; `:36` no transcrita) | `ddl-auto: update`, Flyway filesystem, rate limit, DeepSeek |
| `src/test/resources/application-test.yml` | `:8,12` | perfil `test` `validate`, Flyway filesystem |
| `src/test/java/com/servitec/**` | `ApiIntegrationTest` 12 métodos (`:59-60,68-69,78-79,96-97,113-114,129-130,144-145,168-169,186-187,205-206,236-237,269-270`), `BootstrapContextTest` 1 (`:9-11`), `P07DatabaseFailureTest` 1 (`:30-31`), `ChatRateLimitServiceTest` 3 (`:14-23,25-32,34-43`); grep `/api/chat` en `src/test` = 0 | suite real 17 métodos/4 clases; no ejecutada como batería |
| `tools/chat-eval/chat-eval.mjs` y `README.md` | `:15,70-114` y `:18-19,37-55` | 7 casos, URL Render no verificada viva, variables solo por nombre; no ejecutado |
| `Fron-Servitec/src/componentes/bot/chatBot.jsx` | `:36,58,59-73,136,150-160,177-186,189-201,231-242,313-347,363-373` | público: mensaje/historial/feedback, 401/403/otro (429 genérico), borrado directo sin confirmación |
| `Servitec-admin-front/src/components/Chatbot.jsx` | `:86-110,150-169,182-188` | admin: `{usuarioId, mensaje}`, solo `respuesta`, fallback local ante cualquier error, localStorage, comentario obsoleto «Gemini» |

**Cambios por sección del documento principal:** cabecera y bloque de actualización 2026-12-15; caja de salvedades (12 puntos: esperado≠observado G-01..G-16, reauditoría D-20, E-03 vigente, `chat_messages` Hibernate/V5/test/D-40 0/7, suite 17/4 no ejecutada y unitario aislado en §12, login demo, secretos, datos demo, alcance por repo, no Watson/Gemini, D-39/D-40 otra batería, funciones fuera del backlog); §1 fila G-11..G-16; §2 delimitación D-53 (depósito 2026-12-10, actualización fila 19 posterior) y D-39 actualizado; §3 convenciones; §4 tabla resumen G-01..G-16; §5.1–§5.10 G-01..G-10 con refs D-50/D-51/D-52 actuales y conducta actual; §5.11–§5.16 nuevos G-11..G-16; §6 matrices 6.1–6.4; §7 procedimiento futuro; §8 referencias/archivos contrastados y nota web; §9 registro de actualización.

**Casos nuevos:** G-11 escalamiento (op. 26 y por texto), G-12 feedback y validaciones, G-13 rate limit 20/min y 300/día → 429 solo op. 25, G-14 analytics solo ADMIN, G-15 historial persistente ops. 29–32, G-16 proveedor local vs DeepSeek. **Conservado:** los diez diálogos G-01..G-10 (enunciados, oráculos `R__03_seed_catalogo.sql` por línea, PASS/FAIL de diseño), procedencia histórica del pin N1/monorepo y las 4 citas web de planificación (sin nueva consulta web el 2026-12-15).

## 11. Conteos constatados (actualización 2026-12-15)

| Conteo | Valor | Fuente |
|---|---:|---|
| Intenciones | **6** (I-01..I-06) | D-50 §4 `:41-145`; D-52 `:172-864` |
| Enunciados D-50/D-52 | **52** (8/12/8/8/8/8) | D-50 §4; D-52 manifiesto `:69-83` |
| Entidades | **11** | D-50 §5 `:147-161` |
| Mensajes de error | **E-01..E-08** (8) | D-50 §8 `:194-205` |
| Casos D-54 | **16** = 10 de diseño G-01..G-10 + 6 nuevos G-11..G-16 | Documento §4–§5 |
| Operaciones de chat | **8** (ops. 25–32) | `ChatController.java:24,44-141`; `docs/repos-finales.md` §2.3 |
| Campos de respuesta de `POST /api/chat/mensaje` | **5** (`respuesta`, `recomendaciones`, `proveedor`, `mensajeId`, `usuarioId`) | `ChatController.java:56-61`; `RespuestaChatDto.java:9-10` |
| Campos de `chat_messages` | **8** (`id`, `usuarioId`, `rol`, `contenido`, `creadoEn`, `feedback`, `feedbackComentario`, `feedbackEn`) + índice `idx_chat_messages_usuario` | `ChatMessage.java:11-41` |
| Tablas/campos en runtime | **10 tablas / 57 campos** (9 de Flyway + `chat_messages` de Hibernate) | `docs/repos-finales.md` §2.3 |
| Suite de tests de `Servitec-api` | **17 métodos / 4 clases** (ApiIntegrationTest 12, BootstrapContextTest 1, P07DatabaseFailureTest 1, ChatRateLimitServiceTest 3) | `src/test/java/com/servitec/**`; `docs/repos-finales.md` §2.3 |
| Productos del seed R__03 | **60** productos en archivo de **399 líneas** (`:1-95` datos, características desde `:97`) | `R__03_seed_catalogo.sql` |

## 12. Validación, hashes, regeneración e intento de prueba

- **Procedencia de esta actualización:** 2026-12-15. Documento principal `D-54-guion-pruebas-bot.md` (editado en sitio, sin crear archivos nuevos ni `_evidencias/`).
- **SHA-256 de `D-54-guion-pruebas-bot.md`** (calculado con `hashlib` tras la edición final): `20be15323804b1dd4af2afd78220d5fcce98320d77ac4e35725374aeed12ab7f` (hex completo; este manifiesto no se auto-hashea).
- **Validación de JSON y sintaxis del generador:** se registra en la ejecución de cierre más abajo (solo con resultado real; si una herramienta deniega, se consigna el literal).
- **Regeneración:** `python build.py` y `python entregables/generar-entregables.py` se ejecutan en el cierre y su salida literal se transcribe aquí (no se editan a mano ficha, `README.md` ni `index.html`).
- **Intento de prueba/smoke (paso 3 de la spec):**
  - Herramientas: `java` `openjdk 25.0.4.1 2026-08-18 LTS` (`C:\Program Files\Eclipse Adoptium\jdk-25.0.4.101-hotspot\bin\java.EXE`), `node v24.22.1` (`C:\Program Files\nodejs\node.EXE`), `mvnw.cmd` existe en `../repos-finales/Servitec-api/`.
  - Copia temporal fuera de los clones: `C:\Users\juan2\AppData\Local\Temp\opencode\D-54-run-2026-12-15\Servitec-api` (copia de `../repos-finales/Servitec-api` con `shutil.copytree`, excluyendo `target` y `.git`; el clon de solo lectura quedó intacto).
  - Comando ejecutado en la copia: `cmd /c .\mvnw.cmd test -Dtest=ChatRateLimitServiceTest` vía `python -c` + `subprocess.run`.
  - Resultado literal saneado: `RC 0`; `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`; `BUILD SUCCESS` (clase `com.servitec.service.ChatRateLimitServiceTest`; total time 4.827 s; `Finished at: 2026-12-15T08:09:51-05:00`). No se imprimió ni transcribió credencial alguna; es un unitario sin contexto Spring/BD.
  - `tools/chat-eval/chat-eval.mjs`: **no ejecutado** (la URL Render por defecto `https://servitec-api-9ak9.onrender.com` no está verificada viva y consumiría créditos; no se afirma API viva ni despliegue).
  - Alcance: este resultado **no** es corrida de D-40/D-53 ni de la batería completa de 17 métodos/4 clases, no altera D-40 (0/7, DEC-184) y no convierte ningún PASS/FAIL esperado de G-01..G-16 en observado.
- **Denegaciones de shell:** constan en §12.1 con el literal exacto.

### 12.1 Denegaciones y errores literales de herramientas

- En esta ejecución (2026-12-15) el shell devolvió literalmente `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}` en `ls -la "entregables/D-54-guion-y-pruebas-del-bot" "entregables/D-54-guion-y-pruebas-del-bot/_fuentes"`, `wc -l ...` y `ls entregables/D-54-guion-y-pruebas-del-bot` (comandos simples/con comillas). Se aplicó la contingencia con `read`/`glob`/`grep` y `python -c` por separado; los pasos mecánicos restantes se completaron (ver abajo). No se editó a mano ningún generado.

### 12.2 Cierre mecánico (resultado literal)

Ejecutados uno por uno con `python -c` / comandos simples:

1. Validación de `data-entregables.json` con `json.load` y de `entregables/generar-entregables.py` con `ast.parse` → salida literal: `json ok 44`; `syntax ok`.
2. `python build.py` → salida literal: `Generado: index.html`.
3. `python entregables/generar-entregables.py` → salida literal: `OK: 44 fichas + README.md (44 completados, 0 iniciados, 0 pendientes)`.

La ficha `D-54-guion-y-pruebas-del-bot.md`, `entregables/README.md` e `index.html` no se editaron a mano: solo se regeneraron. `data-entregables.json` cambió solo en el campo `donde` de D-54 (estado `hecho` mantenido y demás campos intactos). `entregables/generar-entregables.py` solo recibió `NOTAS["D-54"]`. `docs/decisiones.md` recibe DEC-200 (y DEC-201 por la denegación literal de §12.1).

## 13. Salvedades de la actualización (2026-12-15)

1. **E-03 vigente:** `ChatService.java:607-618`; si ningún producto cabe en el presupuesto, `recomendar()` recomienda fuera de presupuesto igual (D-51 §8 `:143`); HU-44 hecha en código con observación y HU-45 parcial (D-20 reauditado 2026-12-15, DEC-180).
2. **`chat_messages`:** la crea Hibernate (`ddl-auto: update`, `application.yml:18`; `ChatMessage.java:11-41`, 8 campos e índice); `V5__chat_feedback.sql:1-8` solo `ALTER TABLE IF EXISTS`; ninguna migración Flyway V1–V5 la crea; 10 tablas/57 campos runtime; perfil `test` `validate` (`application-test.yml:8`); D-40 3.ª pasada 2026-12-15 0/7 bloqueada por autenticación PostgreSQL (DEC-184); persistencia efectiva no verificada en corrida.
3. **Sin ejecución de G-01..G-16 ni capturas:** ningún diálogo ejecutado; sin `_evidencias/`; sin API viva, despliegue, tests verdes de la batería ni PASS/FAIL observado. El unitario aislado `ChatRateLimitServiceTest` (RC 0, 3/0/0/0) está en §12 y no altera D-40/D-53.
4. **Sin secretos:** solo nombres de variables/propiedades y defaults públicos; sin valores de `DEEPSEEK_API_KEY`/`MODEL`/`URL`, `JWT_SECRET`, `.env`, tokens, contraseña demo ni BCrypt; `@servitec.pe` visible sin difuminar.
5. **Sin Watson ni Gemini como estado actual:** DeepSeek + respaldo `local`; único «Gemini» es comentario obsoleto en `Servitec-admin-front/src/components/Chatbot.jsx:150`.
6. **Sin código copiado:** solo rutas, clases, referencias y literales cortos de contrato/UI/errores con `archivo:línea`; `../repos-finales` no fue modificado.
7. **Alcance:** actualización solo de `entregables/D-54-guion-y-pruebas-del-bot/`, `data-entregables.json` (solo `donde` de D-54), `entregables/generar-entregables.py` (`NOTAS["D-54"]`), `docs/decisiones.md` (DEC-200; DEC-201 si aplica) y generados regenerados; sin otros D-xx ni `_evidencias/`.
