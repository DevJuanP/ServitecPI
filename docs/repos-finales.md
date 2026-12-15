# Repositorios finales de SERVITEC — fuente de verdad para la actualización de entregables

> **Auditoría de solo lectura:** 2026-12-15. Los tres repositorios están clonados en `../repos-finales/` y son la **fuente de verdad del estado actual del código**. Sustituyen al monorepo legado `../SERVITEC-Monorepo` (`DevJuanP/SERVITEC-Monorepo`) como fuente para describir la versión final del sistema.

## 1. Pines congelados

| Aplicación | Repositorio remoto | Ruta local | Rama | HEAD congelado | Fecha del commit | Mensaje | Archivos tracked |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Portal público (front) | `https://github.com/Yax-CalleCas/Fron-Servitec` | `../repos-finales/Fron-Servitec` | `main` | `163cf4e9d0d055ffaa932dc70186d17554291760` | 2026-12-10T07:36:47-05:00 | `feat(chat): agrega feedback util/no util en las respuestas` | 84 |
| Panel de administración (admin) | `https://github.com/Yax-CalleCas/Servitec-admin-front` | `../repos-finales/Servitec-admin-front` | `main` | `da7b5c28b94abc8a0e9afc4c48490ad95babf544` | 2026-12-09T21:50:16-05:00 | `feat: sube el panel de administracion de SERVITEC` | 58 |
| API + migraciones | `https://github.com/Yax-CalleCas/Servitec-api` | `../repos-finales/Servitec-api` | `main` | `8366a31d1f2f7a724b063dafbe0a296d41fbe152` | 2026-12-10T07:34:28-05:00 | `feat(chat): feedback de respuestas, analitica admin y migracion V5` | 109 |

- Cada repo tiene **1 solo commit** en `main` (sin historial previo en ese remoto) y **ningún workflow** en `.github/workflows`.
- No se modifican estos clones: son solo lectura para los agentes. Cualquier afirmación sobre código se contrasta contra estos HEADs.
- El **monorepo legado** `../SERVITEC-Monorepo` (`DevJuanP/SERVITEC-Monorepo`, `main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`) queda como **antecedente histórico**. Los entregables que ya lo citen pueden conservarlo solo como procedencia histórica declarada; no debe usarse para describir la versión actual.

## 2. Contenido de cada repositorio

### 2.1 `Fron-Servitec` — portal público

- React 19 + Vite 7 + `axios` + `react-router-dom` 7; lint con ESLint.
- `src/componentes/bot/chatBot.jsx`: consume `POST /api/chat/mensaje`, `GET /api/chat/historial`, `DELETE /api/chat/historial` y `POST /api/chat/feedback`; muestra recomendaciones y feedback útil/no útil.
- `src/servicios/api.js`: `baseURL = VITE_API_URL ?? http://localhost:8080`; inyecta `Authorization: Bearer` desde `localStorage`.
- `tests/users.test.ts` (Playwright) sin `playwright.config.*` ni script `test` en `package.json`.
- `.env` y `.env.example` versionados: solo variables `VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT` (URLs/puertos locales, sin secretos).
- `README.md` (plantilla Vite) y `README_PRESENTACION.md` (documento expositivo del front).

### 2.2 `Servitec-admin-front` — panel de administración

- React 19 + Vite 8 + `axios` + `react-router-dom` 7; lint con `oxlint`; sin tests.
- Rutas: `/login`, `/` (dashboard, roles admin/asesor), `/catalogo` (admin), `/citas` (admin/asesor), `/citas/nueva` (admin), `/usuarios` (admin).
- `src/components/Chatbot.jsx` consume `POST /api/chat/mensaje`; guarda historial local en `localStorage`.
- `.env` y `.env.example` versionados: solo `VITE_API_URL` y `VITE_PORT` (sin secretos).

### 2.3 `Servitec-api` — API REST, datos y despliegue

- Spring Boot **4.1.0**, `pom.xml` con `java.version=17`; Maven wrapper (`mvnw` / `mvnw.cmd`); `Dockerfile` que compila y ejecuta con imágenes Java 21 para Render/Docker.
- **32 operaciones REST** en 6 controladores: Auth 2, Catálogo 6, Citas 9, Usuarios 5, Notificaciones 2 y Chat 8.
  - Chat: `POST /api/chat/mensaje`, `POST /api/chat/escalar`, `POST /api/chat/feedback`, `GET /api/chat/analytics` (solo ADMIN), `GET /api/chat/historial`, `DELETE /api/chat/historial`, `GET /api/chat/historial/{usuarioId}` y `DELETE /api/chat/limpiar/{usuarioId}` (estas dos últimas de compatibilidad, solo dueño).
  - `POST /api/chat/mensaje` devuelve `respuesta`, `recomendaciones`, `proveedor`, `mensajeId`, `usuarioId`.
  - Rate limit del chat en memoria: 20 mensajes/minuto y 300/día por usuario → `429`.
  - Escalamiento a atención humana crea notificaciones para admin/asesores; feedback valida `mensajeId`, `valor` 1 o -1 y solo respuestas del bot (`model`); analytics es solo ADMIN.
- Configuración en `src/main/resources/application.yml`:
  - `spring.jpa.hibernate.ddl-auto: update` (perfil principal) y `validate` en `src/test/resources/application-test.yml`.
  - `spring.flyway.locations` por defecto `filesystem:db/migrations`.
  - DeepSeek: `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL` (defecto `deepseek-ai/deepseek-v4.1-flash-1017`), `DEEPSEEK_URL` (defecto `https://api-cdn.deploy.com/api/v1/chat/completions`); sin API key o si falla responde localmente con datos reales del catálogo. Sin Watson ni Gemini.
  - `JWT_SECRET` con valor por defecto de desarrollo si falta (no transcribir el valor); expiración 120 min; CORS por `CORS_ALLOWED_ORIGINS` (defecto `localhost:5173,localhost:5174`).
- Persistencia:
  - `db/migrations/`: `V1`–`V4` + semillas `R__01`–`R__04` (byte-idénticas al monorepo legado, verificadas por SHA-256) más **`V5__chat_feedback.sql`** (`c00db92d186d7acc3a84c2baf1924205d533a06c66e8b8a19cdb40ff3518dc76`), que solo hace `ALTER TABLE IF EXISTS chat_messages ADD COLUMN ...` (feedback, feedback_comentario, feedback_en).
  - **`chat_messages` no la crea Flyway**: la crea Hibernate por `ddl-auto=update` en ejecución principal; la entidad `ChatMessage` tiene 8 campos (`id`, `usuarioId`, `rol`, `contenido`, `creadoEn`, `feedback`, `feedbackComentario`, `feedbackEn`) e índice `idx_chat_messages_usuario (usuario_id, creado_en)`. Son 10 tablas en runtime (9 de Flyway + `chat_messages`) y 57 campos si se suman a los 49 del diccionario previo.
  - El `README.md` de la API y `db/migrations/README.md` aún dicen `V1`–`V4` + semillas; la fuente real es la carpeta (existe V5). No repetir esa inconsistencia como si fuera estado actual.
- Tests: `src/test/java/com/servitec/`: `ApiIntegrationTest` (12 métodos: p01–p06, p08–p13), `BootstrapContextTest` (1), `P07DatabaseFailureTest` (1) y `service/ChatRateLimitServiceTest` (3). Total 17 métodos en 4 clases. **No fueron ejecutados en esta auditoría.**
- `tools/chat-eval/chat-eval.mjs` + README: script de humo con 7 casos contra una API desplegada; URL por defecto `https://servitec-api-9ak9.onrender.com` (no se verificó que esté viva).
- No hay archivo OpenAPI dentro de `Servitec-api` ni Springdoc en `pom.xml`, ni `tools/db-setup`, ni `render.yaml`; el despliegue documentado es Dockerfile + Render en el README.

## 3. Cambios materiales frente al monorepo legado

1. **Estructura**: un monorepo con `apps/front`, `apps/admin`, `apps/api`, `db/migrations`, `tools/db-setup` → **tres repositorios independientes** en la raíz de cada uno; `db/migrations` vive en `Servitec-api/db/migrations`.
2. **API**: 29 → **32 operaciones** (3 nuevas de chat: `/escalar`, `/feedback`, `/analytics`). Cambian la respuesta de `/api/chat/mensaje`, aparecen 429 por rate limit, feedback, escalamiento y analytics.
3. **Base de datos**: aparece `V5__chat_feedback.sql`; `chat_messages` sigue fuera de Flyway (Hibernate `ddl-auto=update`); total runtime 10 tablas, 57 campos. V1–V4 y seeds no cambiaron.
4. **Asistente**: DeepSeek + respaldo local implementado en `ChatService` (1031 líneas) con historial persistente, feedback, escalamiento y rate limit. El defecto de presupuesto **E-03 sigue vigente**: en `ChatService.recomendar()` si ningún producto cabe en el presupuesto se recomienda igual fuera de presupuesto. Hay que reauditar HU-44 y HU-45; no asumir 106/111 ni 0 Done sin revisar.
5. **Tests**: existe la suite descrita (17 métodos/4 clases; incluye P07 simulado y rate limit). El perfil `test` usa `ddl-auto: validate` y Flyway V1–V5 no crea `chat_messages`, por lo que en una BD de test limpia el bloqueo de contexto de D-40 se mantiene por lectura; hay que ejecutar para constatar el resultado real. No afirmar pruebas en verde sin corrida registrada.
6. **Fronts**: dos repos separados; chat público con historial y feedback; chatbot en admin; `.env` versionados solo con URLs/puertos; sin CI; sin tests de admin; Playwright del público sin script/config.
7. **CI/despliegue**: ningún repo tiene `.github/workflows`; el plan D-41 sigue siendo propuesto. El API trae Dockerfile para Render; el README de `tools/chat-eval` menciona una URL de Render no verificada.

## 4. Reglas para los agentes en la corrida de actualización

- **Los 44 entregables ya están `hecho`.** Esta corrida es de **actualización**, no de cierre: se mantiene `estado: hecho`, se actualiza `donde` en `data-entregables.json` cuando corresponda y se regeneran `index.html` y las fichas. No se cambia ningún entregable a otro estado ni se tocan D-xx fuera de la cola.
- **Fuente actual**: los tres repos de `../repos-finales/` en los HEADs de §1. Para cada afirmación nueva, citar archivo y línea (o ruta) verificada en el repo; si no se puede verificar, declararlo como «no consta / no ejecutado» y no inventar.
- **Procedencia histórica**: conservar las extracciones del informe Grupo 10 (`servitec - docs/`, `_fuentes/`), los rangos `P[]`/`T[]` y las menciones al monorepo legado solo cuando sean procedencia declarada. Reemplazar las afirmaciones de **estado actual** que sigan diciendo monorepo, `apps/*`, pin `33a17d8`/`824491c`, `V1`–`V4` sin V5, «9 tablas»/«49 campos» sin `chat_messages`, «29 operaciones», «chat_messages ausente» sin matiz o «sin rate limit» de forma absoluta.
- **Fechas**: la fecha de auditoría de esta actualización es **2026-12-15**. No se inventan fechas de ejecución de pruebas ni de despliegue.
- **Pruebas y verificación**: no afirmar que tests pasaron, que el bot funciona en vivo, que la API está desplegada o que hay conformidad. Si D-40/D-53/D-54 requieren ejecución, el planificador indicará cómo intentarla con las herramientas disponibles; si no se puede, se documenta el bloqueo con literal y se continúa la cola.
- **Secretos**: prohibido leer o transcribir `.env`, valores de `JWT_SECRET`, `DEEPSEEK_API_KEY`, hashes BCrypt o tokens. Solo se pueden nombrar variables y archivos; para `.env` versionados basta constatar que existen con `git ls-files` y qué claves contienen sin valores.
- **Datos demo**: no difuminar `@servitec.pe` ni la credencial demo; solo retirar datos personales reales ajenos al demo si la spec lo pide.
- **Código**: no copiar código de los repos finales dentro de `entregables/`; se citan rutas, archivos, clases y líneas. No modificar `../repos-finales/`.
- **Formato**: prevalece el formato ya depositado de cada entregable; no se re-investiga el formato salvo que el entregable lo exija. Toda actualización conserva nombre y carpeta `entregables/D-xx-<slug>/`.
- **Manifiestos/hashes**: si cambia un binario o manifiesto, recalcular SHA-256 y actualizar `_fuentes/`/`_evidencias/` según el precedente del entregable.

## 5. Cola de actualización (orden de la corrida)

La cola se procesa en este orden; un PR por entregable. Si el planificador concluye que un D-xx no requiere cambio material tras contrastarlo con los repos finales, se registra como «sin cambios» con su motivo y se pasa al siguiente (sin PR vacío).

| # | D-ID | Tema principal a actualizar |
| --- | --- | --- |
| 1 | D-36 | Identificación de la aplicación: 3 repos, URLs, `main`, HEADs, 1 commit cada uno; manifiesto nuevo. |
| 2 | D-30 | Arquitectura: 3 repos independientes, nueva infografía/diagrama, contenedores/componentes, despliegue Docker/Render, DeepSeek como servicio externo; quitar `tools/db-setup` y `apps/*`. |
| 3 | D-33 | Scripts SQL: agregar `V5__chat_feedback.sql` y su hash; aclarar que `chat_messages` la crea Hibernate y no Flyway; actualizar manifiesto. |
| 4 | D-31 | Modelo de datos: agregar `chat_messages` (8 campos, índice, sin FK declarada) → 10 entidades; actualizar drawio/MD y aclarar Flyway vs Hibernate. |
| 5 | D-32 | Diccionario de datos: agregar los 8 campos de `chat_messages` → 57 campos; actualizar hojas y conteos. |
| 6 | D-34 | API: 29 → 32 operaciones; contrato nuevo de chat (mensaje, escalar, feedback, analytics, historial), 429, campos nuevos, roles; actualizar OpenAPI y evidencias. |
| 7 | D-38 | Guía de instalación para 3 repos: `Servitec-api` (Java 17 en pom, Maven wrapper, Flyway, DB, Docker/Render, variables), `.env` de fronts, puertos; quitar `tools/db-setup`; corregir README V1–V4 vs V5. |
| 8 | D-20 | Reauditar las 45 HU contra el código final (estado en código, HU-44/HU-45, funciones nuevas fuera del backlog); actualizar referencias al pin/monorepo. |
| 9 | D-39 | Plan de pruebas: 32 ops, suite real 17 métodos/4 clases (P01–P13 + P07 simulado + rate limit), referencias a repos finales; no afirmar resultados. |
| 10 | D-40 | Reporte de ejecución: intentar correr la suite en `Servitec-api`; registrar nuevo pin/evidencia; si no se puede, documentar el bloqueo exacto (perfil test `validate` vs `chat_messages` fuera de Flyway) y continuar. |
| 11 | D-41 | CI para 3 repos: jobs/paths/comandos por repo (`Servitec-api`, `Fron-Servitec`, `Servitec-admin-front`), Java 17 real vs Docker 21, oxlint/eslint, ausencia de workflows; actualizar YAML anexo y manifiesto. |
| 12 | D-42 | Seguridad: nuevo pin; rate limit de chat (429), analytics admin, feedback, escalamiento; RS-01 sigue (fallback JWT); añadir riesgos de DeepSeek/datos del chat; `.env` de fronts; actualizar controles/matriz. |
| 13 | D-27 | Informes de avance: reauditoría de puntos/estado en código y referencias a los repos finales; coherente con D-20/D-40. |
| 14 | D-13 | Conclusiones y recomendaciones: corregir C1/C3/R1/R3 a los 3 repos, estado de `chat_messages`/pruebas/rate limit y siguientes pasos. |
| 15 | D-50 | Diseño del asistente: alinear con implementación real (persistencia en `chat_messages`, escalamiento, feedback, analytics, rate limit, DeepSeek/modelo, E-03 vigente). |
| 16 | D-51 | Integración con la API: mapa real front/admin (`chatBot.jsx`, `Chatbot.jsx`) y endpoints de chat; nuevos campos y límites; pin nuevo. |
| 17 | D-52 | JSON del skill: proveedor/modelo/URL actuales, reglas de feedback/escalamiento/rate limit/historial, manifiesto. |
| 18 | D-54 | Guion y pruebas del bot: casos nuevos (escalar, feedback, 429, analytics, historial persistente, local vs DeepSeek). |
| 19 | D-53 | Evidencia de funcionamiento: nuevo pin; chat backend existente + `tools/chat-eval` (7 casos, URL Render no verificada); mantener salvedades de evidencia no capturada. |
| 20 | D-01 | Ficha de propuesta: referencia a los 3 repos y versión real de Java/stack. |
| 21 | D-26 | DoR/DoD: remisiones a D-34 (32 ops) y cualquier referencia al pin/monorepo. |
| 22 | D-35 | Prototipos: revisar manifest/referencias a la infografía del monorepo; no inventar capturas; declarar si las capturas existentes son de versión previa. |
| 23 | D-37 | Manual de usuario: versión auditada en D-36, 32 ops, flujos de chat/feedback/admin; capturas existentes con su límite declarado. |
| 24 | D-63 | Datos demo: pin/repos nuevos, `Servitec-api`/V5; confirmar semillas sin cambios (R__01–R__04 idénticas). |
| 25 | D-62 | Guion de video: pin/repos nuevos, estado real de `chat_messages`/chat; actualizar procedimiento y salvedades. |
| 26 | D-10 | Informe del proyecto: arquitectura, datos, API, repos, estado y remisiones actualizados (coherente con D-70). |
| 27 | D-70 | Informe consolidado: mismas actualizaciones + regenerar MD/DOCX/PDF y manifiesto/hashes. |
| 28 | D-72 | Índice de anexos: rutas, referencias, anexos y conteos afectados por los cambios. |
| 29 | D-71 | Paquete de entrega: reemplazar snapshot del monorepo por los 3 repos, excluir/redactar `.env` de fronts, actualizar manifiesto/hashes; incluye el D-60 vigente (se regenerará cuando se rehaga el PPT). |

### Fuera de esta cola

- **D-60, D-61 y D-64**: quedan fuera de esta corrida porque la exposición de 10 min se está rediseñando por separado (enfoque en el proceso de desarrollo). Se actualizarán al cerrar ese rediseño.
- **D-28**: no lo afectan los repositorios; no se toca en esta corrida.
- **D-02, D-03, D-04, D-05, D-11, D-12, D-21, D-22, D-23, D-24, D-25**: no requieren cambios materiales por los repos finales; si un agente detecta una referencia obsoleta al monorepo en ellos, debe reportarlo al orquestador en lugar de abrir un PR fuera de la cola.
- **D-70/D-71/D-72**: se hacen al final porque consolidan a todos los anteriores.

## 6. Evidencia que no se puede afirmar sin verificación nueva

- Tests en verde, cantidad de casos ejecutados o resultados de D-40/D-39/D-54.
- Que la API de Render (`servitec-api-9ak9.onrender.com`) esté desplegada o responda.
- Que `chat_messages` exista en una BD de test limpia (por lectura, no; Hibernate `validate` falla si falta).
- Que HU-44/HU-45 estén cerradas o que el conteo 106/111 haya cambiado; la reauditoría de D-20/D-27 debe hacerlo constar.
- Cualquier valor de secreto, credencial, hash o contenido de `.env`.

## 7. Cómo se actualiza cada entregable

1. El **orquestador** crea la rama `entregable/D-xx-<slug>` desde `main` y llama al **planificador**.
2. El **planificador** contrasta el entregable con los repos finales, produce la spec de actualización (hallazgos con archivo/línea, cambios exactos, checklist, decisiones previstas) y criterios de revisión.
3. El **ejecutor** aplica la spec en la misma rama: actualiza archivos y manifiestos/hashes, actualiza `donde` en `data-entregables.json` (mantiene `estado: hecho`), regenera `python build.py` y `python entregables/generar-entregables.py`, anexa decisiones `DEC-xxx` a `docs/decisiones.md` y commitea.
4. El **revisor** contrasta el diff contra la spec, los repos finales y la ficha; emite PASS o FAIL (máximo 2 rondas de corrección).
5. Con PASS, el orquestador hace push, abre PR a `main`, espera checks si existen, hace merge squash, borra rama local/remota y verifica `main` actualizado antes de pasar al siguiente D-xx de la cola.
