# D-50 — Manifiesto de fuentes e inventario

> **Actualización 2026-12-15.** Fuente actual: los tres repositorios finales (`Fron-Servitec @ 163cf4e9d0d055ffaa932dc70186d17554291760`, `Servitec-admin-front @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`, `Servitec-api @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`, rama `main`, `docs/repos-finales.md` §1–§3). Las secciones 1–7 se conservan íntegras como procedencia histórica del depósito 2026-12-10 sobre el monorepo legado y no describen el estado actual.

## 1. Pin del monorepo (re-fijado en esta corrida, solo lectura)

- Repositorio: `https://github.com/DevJuanP/SERVITEC-Monorepo` (`../SERVITEC-Monorepo/`).
- Baseline auditada por D-34/D-36: rama `main` @ `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`.
- **HEAD actual de `main` re-fijado el 2026-12-10** leyendo `../SERVITEC-Monorepo/.git/refs/heads/main`: `ca7dafa26ae7246a4d416661e3f6025db5dbc209`. **Cambió respecto de la baseline de la spec**; se consigna el valor nuevo con esta fecha, sin checkout.
- Rama de trabajo constatada: `.git/HEAD` → `refs/heads/feat/paul-cambios`; `.git/refs/heads/feat/paul-cambios` = `824491c8c928f526c32a1a9c910139a267b8b7b9` (coincide con la spec §3.3).
- Repo ServitecPI: `.git/HEAD` → `refs/heads/entregable/D-50-diseno-del-asistente`; `git status` inicial: rama correcta, árbol limpio. No se hizo checkout ni se tocó el monorepo.

## 2. Fuentes por pieza (ruta:línea)

| Pieza | Fuente exacta |
|---|---|
| HU-39..45 (alcance) | `entregables/D-20-product-backlog/D-20-borrador-historias.md:75-81` |
| Contrato API chat | `entregables/D-34-especificacion-de-api/D-34-especificacion-api-rest.md:117-121` (ops. 25–29) y `:352-390` (§9); schemas en `D-34-openapi.yaml:1185-1224` (según spec §3.2) |
| Baseline DeepSeek único | D-34 `:373-376`; identificación D-36 (`data-entregables.json` D-36) |
| Categorías/subcategorías seed | `entregables/D-33-scripts-de-base-de-datos/R__03_seed_catalogo.sql:1-22` |
| Tipos de cita seed | `R__03_seed_catalogo.sql:92-94` (`Presencial`, `Virtual`) |
| Productos ejemplo seed | `R__03_seed_catalogo.sql:25` (Alienware m16 R2, S/ 1800), `:32` (Acer Aspire 5, S/ 700), `:50` (Monitor Gamer 24", S/ 750) |
| Backend chat | `../SERVITEC-Monorepo/apps/api/src/main/java/com/servitec/controller/ChatController.java`, `service/ChatService.java` (`responderMensaje` :160; `consultarGemini` :253; `consultarDeepSeek` :428; `WatsonService` :125 — verificados por grep de solo lectura), `service/WatsonService.java`, `model/ChatMessage.java`, `repository/ChatMessageRepository.java`, `dto/chat/RespuestaChatDto.java`, `dto/chat/RecomendacionDto.java` |
| Front chat | `apps/front/src/componentes/bot/chatBot.jsx`; `apps/admin/src/components/Chatbot.jsx` (existencia citada en spec §3.3; no leído en detalle en esta corrida) |
| Migraciones | `../SERVITEC-Monorepo/db/migrations/` = V1, V2, V3, V4, R__01..R__04 (+README); grep `chat_messages` en `db/` = **0 coincidencias** (verificado en esta corrida) |
| Tests de chat | grep `ChatService\|/api/chat` en `apps/api/src/test` = **0 coincidencias** (verificado en esta corrida) |
| Variables de configuración | solo nombres (`CHAT_PROVIDER`, `DEEPSEEK_*`, `GEMINI_*`, `WATSON_*`) según spec §3.3; **sin valores reproducidos** |

Sin código copiado al repo ServitecPI: este manifiesto registra solo rutas, firmas y líneas.

## 3. Spot-check HU-39..45 en el XLSX (ejecutado)

- Primero se leyó el borrador depositado (`D-20-borrador-historias.md:75-81`).
- Comando simple ejecutado sobre `D-20-product-backlog.xlsx` (lectura de `xl/sharedStrings.xml` vía `zipfile`): se constataron las cadenas `HU-39`, `HU-44`, `HU-45` y las notas «HU-44 (con observación): el presupuesto se respeta cuando existe al menos un producto dentro de él; si ninguno cabe, hoy se recomienda igual fuera del presupuesto», «HU-45 (parcial): el asistente declara su límite ante un tema desconocido, pero la derivación a agendar una cita no ocurre en todos los casos» y «44 historias hechas y HU-45 parcial». Concordante con el borrador.

## 4. Antecedente Grupo 13 (extracción mínima ejecutada)

- Archivo: `servitec - docs/Gupo 13 - EFSRT IV - Entregbale Final.docx`.
- Extracción mínima (zip/XML, solo menciones a «chat»; sin transcribir el documento): «Chatbot de apoyo básico para consultas de primer nivel» y referencia al «chatbot basado en palabras clave» como punto de partida hacia una API de IA generativa. No se atribuyen al antecedente intenciones, entidades ni textos de D-50: el diseño se apoya en HU-39..45 (D-20) y el contrato D-34.

## 5. Errores literales de herramientas

- Un comando simple fue denegado en esta corrida: `git rev-parse HEAD` → `Permission denied: shell` (literal: `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}`). No se afirma como ejecutado. Comandos simples posteriores (p. ej. `git status --porcelain`, lecturas del XLSX/DOCX y `python build.py`) sí se ejecutaron; la variante aplicada está en DEC-100.

## 6. Discrepancia declarada DeepSeek vs. rama constatada

La baseline D-34 (main @33a17d8 en su auditoría) declara DeepSeek único (enum `deepseek|local`) y que Gemini/Watson «ya no existen en el código». En la rama constatada `feat/paul-cambios` @824491c aún existen `consultarGemini`, la referencia a `WatsonService` y `WatsonService.java`. D-50 adopta como normativo el contrato D-34 y declara la rama como estado divergente (ver salvedad 1 del diseño). Además, `main` avanzó a `ca7dafa…`: si esa rama ya cerró la brecha, corresponde constatarlo en D-51/D-36, no en este diseño documental.

## 7. Regeneración de salidas

- `python build.py` → «Generado: index.html» (ejecutado en el cierre, orden obligatorio).
- `python entregables/generar-entregables.py` → «OK: 44 fichas + README.md (32 completados, 2 iniciados, 10 pendientes)» (ejecutado después de `build.py`).
- Ficha `D-50-diseno-del-asistente.md` e `index.html` no se editan a mano; ambos se regeneraron con los comandos anteriores.

## 8. Auditoría 2026-12-15 — fuentes por pieza (repos finales)

| Pieza | Fuente exacta |
|---|---|
| API chat: controlador, rutas y 8 operaciones | `../repos-finales/Servitec-api/src/main/java/com/servitec/controller/ChatController.java:24,44-141` (`/@RequestMapping("/api/chat")` :24; `POST /mensaje` :44-64; `/escalar` :71-77; `/feedback` :80-91; `GET /analytics` :94-100; `GET`/`DELETE /historial` :103-118; legacy `/historial/{usuarioId}` y `/limpiar/{usuarioId}` :124-141) |
| Identidad y rol desde JWT | `ChatController.java:49-51,143-157` (usuarioId del `sub`, nunca del cuerpo; rol normalizado a minúsculas, defecto `cliente`) |
| Respuesta de cinco campos y DTOs | `ChatController.java:56-61`; `dto/chat/RespuestaChatDto.java:9-10` (4 campos del DTO, `usuarioId` lo añade el controlador); `dto/chat/RecomendacionDto.java:9-15` |
| Lógica del asistente (prompt, contexto, respuestas locales, recomendaciones) | `service/ChatService.java:62-79,90-103,133-171,181-259,261-351,357-395,398-431,445-455,462-530,590-663,690-736,742-801,803-833,848-900,906-994,969-976` |
| E-03 vigente | `ChatService.java:607-618`; `ChatService.java:718-732` (`extraerPresupuesto`) |
| Rate limit | `service/ChatRateLimitService.java:16-23,27-28,35-40,43-71`; `src/main/resources/application.yml:24-28`; `ChatController.java:53` |
| Escalamiento | `service/ChatEscalationService.java:25,35-61,64-70`; automático `ChatService.java:197-208,969-976`; `ChatController.java:71-77` |
| Feedback | `ChatService.java:145-163`; `ChatController.java:80-91` |
| Analytics | `service/ChatAnalyticsService.java:28-55`; `repository/ChatMessageRepository.java:25-49`; `ChatController.java:94-100` |
| Seguridad | `config/SecurityConfig.java:56,71-72,73,99-116` |
| Persistencia | `model/ChatMessage.java:11-40` (8 campos, índice `idx_chat_messages_usuario`); `repository/ChatMessageRepository.java:17-54`; `src/main/resources/application.yml:16-22`; `src/test/resources/application-test.yml:6-12`; `db/migrations/` V1–V5 + `R__01`–`R__04` + `README.md` |
| V5 | `db/migrations/V5__chat_feedback.sql:1-8`; SHA-256 `c00db92d186d7acc3a84c2baf1924205d533a06c66e8b8a19cdb40ff3518dc76` (`docs/repos-finales.md` §2.3) |
| DeepSeek: modelo y URL | `src/main/resources/application.yml:29-34`; `ChatService.java:96-103,250-258,357-395`; sin Watson ni Gemini en código (grep `Watson\|Gemini\|CHAT_PROVIDER` = 1 coincidencia, comentario obsoleto en `Servitec-admin-front/src/components/Chatbot.jsx:150`) |
| Suite de pruebas | `src/test/java/com/servitec/**` (17 métodos en 4 clases; no ejecutados en la auditoría; `docs/repos-finales.md` §2.3) |
| Build | `pom.xml:10,22,27-76` (Spring Boot 4.1.0, Java 17; sin Springdoc/OpenAPI) |
| READMEs de la API | `Servitec-api/README.md:51,77`; `db/migrations/README.md:13-22` (listan V1–V4 + semillas; existe V5 en la carpeta) |
| chat-eval | `tools/chat-eval/README.md:18-19,37-55` (7 casos; URL por defecto de Render no verificada viva) |
| Chat público | `../repos-finales/Fron-Servitec/src/componentes/bot/chatBot.jsx:13-14,48-83,117-168,177-201,277-347` |
| Chat admin | `../repos-finales/Servitec-admin-front/src/components/Chatbot.jsx:86-110,135-173` (historial `localStorage`; POST `/api/chat/mensaje` con `usuarioId` en el cuerpo, ignorado por la API que toma el JWT; comentario obsoleto «Gemini» en `:150`) |
| Semillas y ejemplos | `db/migrations/R__03_seed_catalogo.sql:1-22,25,32,50,92-94` (idénticas al monorepo legado; `docs/repos-finales.md` §2.3) |

Declaración de límites: esta auditoría se hizo por lectura de archivos y grep de solo lectura sobre los tres clones finales; no se ejecutaron pruebas, smoke, llamadas a la API ni consultas a base de datos; no se verificó que la URL de Render esté viva; no se leyeron `.env*` ni secretos (solo nombres de variables en `docs/repos-finales.md` §2.1–2.2); no se copió código de los repos finales a este repo.

## 9. Regeneración de salidas (2026-12-15)

- `python build.py` → «Generado: index.html» (ejecutado en el cierre, orden obligatorio).
- `python entregables/generar-entregables.py` → «OK: 44 fichas + README.md (44 completados, 0 iniciados, 0 pendientes)» (ejecutado después de `build.py`).
- Ficha `D-50-diseno-del-asistente.md`, `entregables/README.md` e `index.html` no se editan a mano; se regeneraron con los comandos anteriores.
- Validaciones mecánicas: JSON (`json.load` sobre `data-entregables.json`) → `json ok 44`; sintaxis del generador (`ast.parse` sobre `entregables/generar-entregables.py`) → `syntax ok`.
- Incidencia de shell: el comando simple `tail -n 80 docs/decisiones.md` devolvió literalmente `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}`; se aplicó la contingencia con `python -c` por separado (DEC-195). Los comandos de regeneración y validación anteriores sí se ejecutaron y su salida real queda consignada.
