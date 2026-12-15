# D-52 — Manifiesto de fuentes e inventario

> **Actualización 2026-12-15.** Fuente actual: los tres repositorios finales (Fron-Servitec @ 163cf4e9…, Servitec-admin-front @ da7b5c28…, Servitec-api @ 8366a31d…; docs/repos-finales.md §1–§3). Las secciones 1–7 se conservan íntegras como procedencia histórica del depósito 2026-12-10 sobre el monorepo legado y no describen el estado actual. Las secciones 8–11 registran la actualización de 2026-12-15.

## 1. Pin y método de lectura

- **Entregable:** D-52 — JSON del skill.
- **Archivo final:** `entregables/D-52-json-del-skill/D-52-skill-asistente.json` (JSON UTF-8, esquema propio `servitec.skill/v1`).
- **Procedencia honesta:** JSON de configuración del asistente **construido en esta corrida** desde el diseño D-50, el contrato D-34 y la verificación D-51. **No fue exportado desde IBM Watson, Dialogflow ni ninguna consola**: no existe tal consola en el proyecto (DEC-023) y el proveedor efectivo es un backend propio (DeepSeek por créditos + respaldo `local`, D-34 §9.1). La palabra «exportado» solo se cita como lo que dice el `contenido` del registro, con la equivalencia ya declarada en D-50 §2.
- **Pin normativo del monorepo:** `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` (DEC-102), vía inventario de D-51. En esta corrida no se hizo checkout/fetch del monorepo ni se copió código ni prompt alguno; se leyó el archivo depositado `D-50-diseno-asistente.md` completo (230 líneas) y los resultados de preexistencia por herramientas de lectura.
- **Fecha de la corrida:** 2026-12-10.

## 2. Búsqueda de preexistencia (re-ejecutada en esta corrida)

| Búsqueda | Alcance | Resultado |
|---|---|---|
| `glob **/*.json` | ServitecPI | Antes de depositar este entregable: un solo JSON, `data-entregables.json` (el inventario). Ningún JSON de skill/configuración del asistente. Tras esta corrida se añade únicamente `D-52-skill-asistente.json`. |
| `glob **/*.json` | `../SERVITEC-Monorepo` (solo lectura) | `tools/db-setup/package.json`, `tools/db-setup/package-lock.json`, `apps/admin/package.json`, `apps/admin/package-lock.json`, `apps/front/package.json`, `apps/front/package-lock.json`, `apps/front/public/productos.json`. El único no-administrativo es `productos.json`, catálogo estático de productos, no configuración del asistente. |
| Constancia D-51 del pin N1 | Inventario D-51 (manifiesto §3) | Ningún JSON de skill/configuración constatado en N1; el prompt existe solo como método Java en código (no serializado) y no se copia. |

**Tratamiento:** no hay nada parcial reutilizable como estructura de skill. El JSON se construye desde D-50 (§§2, 4, 5, 6, 7, 8, 9.2, 10) + contrato D-34 + correcciones/constataciones D-51. No se halló JSON de skill no constatado que declarar como divergencia.

## 3. Tabla de correspondencia JSON ↔ D-50 ↔ D-34

### 3.1 Intenciones (`intenciones[]`)

| JSON | D-50 (ruta:línea) | D-34 / acción |
|---|---|---|
| I-01 `saludar_consultar_faq_servitec`, 8 enunciados | `D-50-diseno-asistente.md:38-53` | `POST /api/chat/mensaje` op. 25 (rama FAQ local) — D-50 §6 `:164`, D-34 `D-34-openapi.yaml:625` |
| I-02 `recomendar_hardware_por_presupuesto`, 12 enunciados | `D-50-diseno-asistente.md:55-74` | `POST /api/chat/mensaje` op. 25, `recomendaciones[]`, sin ruta dedicada (máx. 4 vía `recomendar()`, D-51 §8) — D-50 §6 `:165` |
| I-03 `consultar_catalogo_disponibilidad`, 8 enunciados | `D-50-diseno-asistente.md:76-91` | `GET /api/productos` + `GET /api/categorias`, filtros `categoria`/`subcategoria`, resumido vía chat — D-50 §6 `:166` |
| I-04 `consultar_citas_y_derivar_a_agenda`, 8 enunciados | `D-50-diseno-asistente.md:93-108` | Consulta por contexto del chat; creación fuera del chat: `POST /api/cita/agregarCita`, op. 13 (única forma usada; no se emplea ninguna otra denominación de ruta) — D-50 §6 `:167` |
| I-05 `gestionar_historial_conversacion`, 8 enunciados | `D-50-diseno-asistente.md:110-125` | `GET`/`DELETE /api/chat/historial` ops. 26-27; legacy solo-dueño ops. 28-29 — D-50 §6 `:168` |
| I-06 `fallback_sin_coincidencia`, 8 enunciados | `D-50-diseno-asistente.md:127-142` | Sin acción de negocio; deriva a I-03/I-04/contacto — D-50 §6 `:169` |

Convención de enunciados: D-50 `:36` (entidad anotada entre llaves `{entidad:valor}` junto a valor de ejemplo; ningún enunciado se repite entre intenciones). Mapa a D-52: D-50 §2 `:23` («D-52 exporta, no redefine», §9.2 `:217`).

### 3.2 Entidades (`entidades[]`, 11)

| Entidad JSON | D-50 (ruta:línea) | Nota |
|---|---|---|
| `tema_faq` | `:148` | Obligatoria en I-01 |
| `categoria_hardware` | `:149` | Sinónimos laptop/portátil→laptops, computadora/pc de escritorio→pc (seed D-33 ids 1-3) |
| `subcategoria_hardware` | `:150` | 12 valores, seed ids 101-112 |
| `presupuesto_pen` | `:151` | Obligatoria **solo en I-02**; extracción por patrón (`extraerPresupuesto()`) |
| `uso` | `:152` | gaming, oficina, profesional, general |
| `termino_busqueda` | `:153` | Texto libre, nombre real del seed |
| `disponibilidad` | `:154` | con_stock, cualquiera |
| `tipo_cita` | `:155` | Presencial, Virtual |
| `fecha_cita` | `:156` | Texto libre; el chat no crea la cita |
| `confirmacion` | `:157` | si, no; obligatoria para ejecutar el borrado en I-05 |
| `rol_usuario` | `:158` | Contextual JWT, claim `rol` (D-34 §9.1); nunca del texto ni del cuerpo |

Conflicto constatado y resuelto: en la tabla §4.3 de la spec de planificación aparecía una forma de ruta de citas distinta; la ruta real verificada en D-50 §6 `:167` (y en D-34 op. 13 / revisor D-51) es `POST /api/cita/agregarCita`. El JSON usa solo esa ruta.

### 3.3 Mensajes de error (`mensajes_error[]`)

| Código JSON | D-50 (ruta:línea) | Texto / campo |
|---|---|---|
| E-01 | `:191` | Literal de usuario depositado |
| E-02 | `:192` | Variantes N1/N2 y derivación al agotar, sin redactar cierre nuevo |
| E-03 | `:193` | Plantilla con `S/ X`; `recomendaciones: []` |
| E-04 | `:194` | Literal de usuario depositado |
| E-05 | `:195` | `proveedor: "local"`; `texto: null` (sin error visible, sin texto inventado) |
| E-06 | `:196` | 401 y 403 «No autorizado», literales D-50/D-34 §9.3 |
| E-07 | `:197` | `texto: null`; mensaje honesto sin afirmar persistencia |
| E-08 | `:198` | `texto: null`; cierre del slot filling sin literal nuevo fuera de lo depositado |

## 4. Conteos constatados contra el archivo D-50 real

Releído `entregables/D-50-diseno-del-asistente/D-50-diseno-asistente.md` completo en esta corrida y contados los enunciados numerados de §4:

| Intención | Enunciados en D-50 §4 | Enunciados en JSON |
|---|---|---|
| I-01 | 8 (`:44-53`) | 8 |
| I-02 | 12 (`:61-74`) | 12 |
| I-03 | 8 (`:82-91`) | 8 |
| I-04 | 8 (`:99-108`) | 8 |
| I-05 | 8 (`:116-125`) | 8 |
| I-06 | 8 (`:133-142`) | 8 |
| **Total** | **52** | **52** |

Cada `texto` del JSON es el enunciado literal de D-50 con sus llaves `{entidad:valor}` conservadas; `parametros[]` se derivó mecánicamente de esas llaves (entidad y valor como cadena, en orden de aparición). Verificado por lectura/grep: 6 intenciones (`"id": "I-0…"` = 6), 11 entidades (§5 `:146-158`), E-01..E-08, 52 ejemplos. Ningún enunciado nuevo ni repetido entre intenciones.

## 5. Validación mecánica

- **Comando ejecutado:** `python -m json.tool entregables/D-52-json-del-skill/D-52-skill-asistente.json`
- **Resultado literal de la corrida:** `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}`
- **Estado declarado:** validación mecánica **NO ejecutada** en esta corrida (shell denegada para ese comando). No se afirma que el JSON haya sido validado con `json.tool`. Queda registrado en DEC-111 y la re-ejecución del comando queda como verificación pendiente del revisor/orquestador con shell disponible. El JSON se escribió como JSON estricto (sin comentarios, sin trailing commas, sin JSONC) y se verificó por lectura, conteos y barrido (§6), sin sustituir esa verificación por una validación mecánica afirmada.

## 6. Barrido de secretos y salvedades

- **Secretos:** el bloque `proveedor` nombra solo variables/propiedades (`DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `app.deepseek.api-key`, `app.deepseek.model`, `app.deepseek.url`), sin ningún valor de clave, modelo concreto, URL con credenciales, secreto JWT ni línea de `.env` en el JSON ni en este manifiesto (DEC-105, DEC-110; D-42 RS-01).
- **Datos demo de correo institucional:** no aparecen en este entregable; no aplica difuminado.
- **Procedencia:** construido desde D-50/D-34/D-51; no exportado desde ninguna consola (DEC-023). Sin afirmación de funcionamiento en vivo (eso es D-53), sin afirmar persistencia (`chat_messages` ausente en Flyway V1-V4, D-40 0/7; D-50 §10) y sin tests.
- **HU-44 No Done / HU-45 Parcial** (D-50 §10): este JSON no presenta el asistente como cerrado; E-03 sigue vigente como brecha (D-51 §8).
- **Sin invasión de dependientes:** sin capturas ni video (D-53); sin los diez diálogos escritos (D-54 solo se referencia en `reglas`), sin `_evidencias/`.

## 7. Regeneración de salidas

Ejecutados en esta corrida, en orden, uno por vez:

1. `python build.py` → salida literal: `Generado: index.html`
2. `python entregables/generar-entregables.py` → salida literal: `OK: 44 fichas + README.md (34 completados, 2 iniciados, 8 pendientes)`

La ficha `D-52-json-del-skill.md` y `index.html` nunca se editan a mano; solo se regeneran.

## 8. Fuentes por pieza (auditoría 2026-12-15)

Lectura de solo lectura de los tres repositorios finales en los HEADs de `docs/repos-finales.md` §1:

- `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760`.
- `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`.
- `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`.

| Pieza | Fuentes verificadas (ruta:líneas) |
|---|---|
| Operaciones de chat (25–32), identidad/rol JWT y acceso | `Servitec-api/src/main/java/com/servitec/controller/ChatController.java:24,44-141` (mensaje :44-64, escalar :71-77, feedback :80-91, analytics :94-100, historial GET :103-106, historial DELETE :109-118, legacy GET :124-131, legacy DELETE :133-141, usuario/rol :143-157); `D-34-especificacion-api-rest.md:135-142`; `D-34-openapi.yaml:633-853` |
| Respuesta de cinco campos y DTOs | `ChatController.java:56-61` (`respuesta`, `recomendaciones`, `proveedor`, `mensajeId`, `usuarioId`); `dto/chat/RespuestaChatDto.java:9-10`; `dto/chat/RecomendacionDto.java:9-15`; `service/ChatService.java:69` (`MAX_RECOMENDACIONES = 4`) |
| Proveedor DeepSeek, modelo, URL y respaldo local | `src/main/resources/application.yml:29-34` (solo nombres/defaults: `DEEPSEEK_API_KEY` sin valor; `DEEPSEEK_MODEL` defecto `deepseek-ai/deepseek-v4.1-flash-1017`; `DEEPSEEK_URL` defecto `https://api-cdn.deploy.com/api/v1/chat/completions`; línea 36 no transcrita); `ChatService.java:96-103,250-258,357-395`; `docs/repos-finales.md` §2.3; D-51 §9 |
| Ausencia de Watson/Gemini | Lectura del código de `Servitec-api`: sin Watson ni Gemini; único match en comentario obsoleto `Servitec-admin-front/src/components/Chatbot.jsx:150` |
| Heurísticas locales y prompt | `ChatService.java:742-801,906-994` (respuestaLocal/esFaq/esSaludo/esSolicitudAsesor/pideRecomendacion); `ChatService.java:261-351,361-395` (prompt/contexto real con clave DeepSeek) |
| Rate limit | `service/ChatRateLimitService.java:16-71` (memoria local, ventana 60 s, tope diario Lima −05:00; literales 429 en :52-53 y :66-67); `ChatController.java:53`; `application.yml:25-28` (defaults 20/min y 300/día); `Fron-Servitec/src/componentes/bot/chatBot.jsx:150-157` (no distingue 429) |
| Feedback | `ChatController.java:80-91`; `ChatService.java:145-163`; `chatBot.jsx:189-201,313-347` |
| Escalamiento | `ChatController.java:71-77`; `service/ChatEscalationService.java:25,35-61`; automático en `ChatService.java:197-208,969-976`; sin consumidor en los fronts |
| Analytics | `ChatController.java:94-100`; `service/ChatAnalyticsService.java:28-55`; `config/SecurityConfig.java:71-72,99-109`; sin consumidor en los fronts |
| Persistencia `chat_messages` y E-07 | `model/ChatMessage.java:11-40` (8 campos, índice `idx_chat_messages_usuario`); `application.yml:16-18` (`ddl-auto: update`); `db/migrations/V5__chat_feedback.sql:1-8` (solo `ALTER TABLE IF EXISTS ... IF NOT EXISTS`); `src/test/resources/application-test.yml:6-12` (perfil `test` `validate`, Flyway `filesystem:db/migrations`); `ChatService.java:137-139,191-195,233-237`; D-40 (DEC-184); `docs/repos-finales.md` §2.3 (10 tablas/57 campos runtime) |
| E-03, HU-44 y HU-45 | `ChatService.java:607-618` (E-03 vigente: si ningún producto cabe en el presupuesto, la base no se reemplaza y se recomienda fuera de presupuesto en :615-617); `ChatService.java:718-732` (`extraerPresupuesto()`); D-20 reauditado (DEC-180); D-50 §§8,10; D-51 §8 |
| E-01, E-02, E-04 | `ChatService.java:181-187` (texto E-01 en :185; retorno sin guardar con `local`, `[]`, `null`); `ChatService.java:800` (fallback local con texto fijo); `ChatService.java:831` (patrón E-04) |
| Front público | `Fron-Servitec/src/componentes/bot/chatBot.jsx:13-14,48-83,117-168,177-201,277-347` (historial, mensaje, feedback; 401 en :153-154; sin manejo de 429 en :150-157) |
| Panel de administración | `Servitec-admin-front/src/components/Chatbot.jsx:86-110,135-173` (`localStorage` `servitec_chatbot_historial`, solo `POST /api/chat/mensaje`; no mapea `recomendaciones[]`, `mensajeId`, feedback, escalamiento ni analytics) |
| `.env` de los fronts | No abiertos; solo se constata lo documentado en `docs/repos-finales.md` §2.1–§2.2 (`VITE_*`, sin secretos) |
| Tests y chat-eval | `Servitec-api/src/test/java/com/servitec/**`: 17 métodos en 4 clases (`ApiIntegrationTest` 12, `BootstrapContextTest` 1, `P07DatabaseFailureTest` 1, `ChatRateLimitServiceTest` 3), **no ejecutados**; `tools/chat-eval/README.md:18-19,37-55` (7 casos, URL de Render no verificada viva) |
| Documentos actualizados | D-50 (`D-50-diseno-asistente.md` §§4–10), D-34 (`D-34-especificacion-api-rest.md` §3 ops. 25–32 y §9; `D-34-openapi.yaml:633-853`), D-51 (`D-51-integracion-api.md` §§2–9, 13–14), D-20 reauditado |

## 9. Salvedades actualizadas 2026-12-15

- **Proveedor:** DeepSeek es el único proveedor externo (API compatible con OpenAI; créditos por DEC-023), con modelo y URL por `application.yml:33-34` (defaults `deepseek-ai/deepseek-v4.1-flash-1017` y `https://api-cdn.deploy.com/api/v1/chat/completions`; `DEEPSEEK_API_KEY` solo nombre, sin valor) y respaldo local sin clave, ante fallo HTTP/excepción o respuesta vacía (`proveedor=local`, `ChatService.java:250-258,357-395`). Sin Watson ni Gemini en los repos finales (solo comentario obsoleto en `Servitec-admin-front/src/components/Chatbot.jsx:150`).
- **E-03 vigente:** en `ChatService.recomendar()` (`ChatService.java:607-618`) si ningún producto cabe en el presupuesto la base no se reemplaza y se recomienda fuera de presupuesto (`:615-617`). El texto E-03 del JSON es diseño objetivo no constatado en código; corregirlo es trabajo de código en `Servitec-api`, no de D-52.
- **HU-44 / HU-45:** reauditoría D-20 (2026-12-15): HU-44 hecha en código con observación (E-03) y HU-45 parcial; las cifras históricas 106/111 de D-27 se conservan como registro y no se recalculan.
- **`chat_messages`:** la crea Hibernate con `ddl-auto: update` (`application.yml:16-18`; `ChatMessage.java:11-40`, 8 campos, índice `idx_chat_messages_usuario`); `V5__chat_feedback.sql:1-8` solo hace `ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS`; ninguna migración Flyway V1–V5 crea la tabla. Son 10 tablas / 57 campos en runtime (`docs/repos-finales.md` §2.3). El perfil `test` usa `validate` (`application-test.yml:8`) y en BD limpia falla por `missing table [chat_messages]` (por lectura). La 3.ª pasada de D-40 (2026-12-15) quedó bloqueada 0/7 por autenticación PostgreSQL (DEC-184). **Persistencia no verificada en ejecución.**
- **Sin ejecución:** no se ejecutaron pruebas, smoke, llamadas a la API ni operaciones de BD; no se afirma que la URL de Render (`servitec-api-9ak9.onrender.com`) esté viva ni que haya despliegue o conformidad. `tools/chat-eval/README.md:18-19,37-55` describe 7 casos contra esa URL no verificada.
- **Secretos:** no se leyeron ni transcribieron `.env`, `JWT_SECRET`, `DEEPSEEK_API_KEY`, tokens ni hashes BCrypt; solo se nombran variables y archivos. El JSON conserva solo nombres de variables.
- **Datos demo:** `@servitec.pe` no se difumina (no aparece en este entregable; se mantiene intacto en los demás).
- **Sin código copiado:** el JSON cita rutas, clases y líneas de los repos finales; no copia código.
- **Dependientes:** la evidencia de funcionamiento con datos reales es D-53 y los diez diálogos de prueba son D-54; este entregable solo los referencia.

## 10. Validación mecánica y hashes 2026-12-15

Comandos ejecutados con `python -c` y salidas literales:

1. Validación del JSON: `python -c "import json; d=json.load(open(r'entregables/D-52-json-del-skill/D-52-skill-asistente.json', encoding='utf-8')); print('json ok', len(d['intenciones']), sum(len(i['ejemplos']) for i in d['intenciones']), len(d['entidades']), len(d['operaciones_chat']), len(d['reglas']))"` → `json ok 6 52 11 8 18`
2. Validación de `data-entregables.json` y sintaxis del generador: `python -c "import json,ast; d=json.load(open('data-entregables.json', encoding='utf-8')); ast.parse(open('entregables/generar-entregables.py', encoding='utf-8').read()); print('data json + syntax ok', len(d))"` → `data json + syntax ok 44`

Hashes SHA-256 calculados con `python -c` + `hashlib` tras la regeneración final (2026-12-15):

| Archivo | SHA-256 |
|---|---|
| `entregables/D-52-json-del-skill/D-52-skill-asistente.json` | `1dbe816e58dbb8da4948ef977f9050515e7fd1c374361c12a4d9950e951fab5e` |
| `entregables/D-52-json-del-skill/D-52-json-del-skill.md` | `58e3f4be49f3927b874f767e1b52f900fb34ed120fd49e6e4a298baab9da2028` |

Nota: el SHA-256 de este propio manifiesto no puede autoincrustarse; se calcula tras la edición final y se informa en la respuesta del ejecutor / PR.

## 11. Regeneración salidas 2026-12-15

Ejecutados en esta corrida, en orden, uno por vez:

1. `python build.py` → salida literal: `Generado: index.html`
2. `python entregables/generar-entregables.py` → salida literal: `OK: 44 fichas + README.md (44 completados, 0 iniciados, 0 pendientes)`

La ficha `D-52-json-del-skill.md`, `entregables/README.md` e `index.html` no se editaron a mano; solo se regeneraron desde `data-entregables.json` y `entregables/generar-entregables.py`.

Resumen de cambios en el JSON: metadatos con pines de los tres repos finales, fecha de actualización 2026-12-15, fuentes actualizadas y referencias de repos (monorepo solo procedencia histórica); `proveedor` con DeepSeek único, modelo/URL por defecto de `application.yml:33-34`, respaldo local, `gemini` no usado y variables de rate limit; nuevos bloques `operaciones_chat` (8 operaciones 25–32) y `contrato_mensaje` (cinco campos, recomendaciones máx. 4, errores); I-02 con E-03 vigente, I-03 (ops. 3–4), I-05 (ops. 29–32); `origen` de `presupuesto_pen` y `rol_usuario`; estados `estado_repos_finales` de E-01…E-08 (E-03 vigente, E-07 Hibernate/V5/test/D-40); 8 reglas nuevas sobre contrato, rate limit, feedback, escalamiento, analytics, historial, HU-44/HU-45 y DeepSeek. Sin pruebas ni smoke ejecutados; sin afirmar persistencia verificada ni despliegue.
