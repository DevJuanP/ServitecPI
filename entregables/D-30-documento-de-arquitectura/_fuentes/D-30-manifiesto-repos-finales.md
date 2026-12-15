# D-30 — Manifiesto de los repositorios finales, figuras y hashes

| Campo | Valor |
| --- | --- |
| Entregable | D-30 — Documento de arquitectura (bloque 3 · AT2) |
| Objetos medidos | Tres repositorios finales (`Fron-Servitec`, `Servitec-admin-front`, `Servitec-api`), dos figuras SVG nuevas (fuente y copia), figura histórica PNG y DOCX histórico |
| Destino | `entregables/D-30-documento-de-arquitectura/` |
| Documento que sustenta | `D-30-arquitectura-monorepo.md` (nombre histórico conservado por remisiones) |
| Fecha de auditoría de referencia | 2026-12-15 |
| Método | Lectura directa de archivos y de `.git` de los clones de solo lectura en `../repos-finales/`; contraste con `docs/repos-finales.md` §1–§3; cálculo de hashes con `python -c` + `hashlib.sha256`; verificación del JSON con Python. En esta ejecución, los comandos directos `cat`, `tail`, `git -C …`, `python --version`, `git rev-parse` y `git ls-files --eol` devolvieron literalmente `Permission denied: shell` en el primer intento o de forma persistente; `git status` y `git diff` sí respondieron, y la contingencia `python -c` se ejecutó para crear/copiar archivos, calcular hashes y validar. No se ejecutó ningún comando de escritura en los clones. |
| Regla de contenido | Solo rutas, nombres, conteos, líneas y hashes; no se abrió ni se transcribió el contenido de `.env`; no se copió código ni SQL de los repositorios dentro de `entregables/`; no se transcribieron secretos, tokens, `JWT_SECRET`, `DEEPSEEK_API_KEY` ni hashes BCrypt. |

## 1. Pines congelados

| Aplicación | Origen (`.git/config`) | Ruta local | Rama | HEAD completo | Fecha / mensaje / commits / tracked | Ref verificada |
| --- | --- | --- | --- | --- | --- | --- |
| Portal público | `https://github.com/Yax-CalleCas/Fron-Servitec.git` | `../repos-finales/Fron-Servitec` | `main` | `163cf4e9d0d055ffaa932dc70186d17554291760` | 2026-12-10T07:36:47-05:00 · `feat(chat): agrega feedback util/no util en las respuestas` · 1 commit · 84 tracked | `.git/refs/heads/main:1` = `163cf4e9d0d055ffaa932dc70186d17554291760` |
| Panel de administración | `https://github.com/Yax-CalleCas/Servitec-admin-front.git` | `../repos-finales/Servitec-admin-front` | `main` | `da7b5c28b94abc8a0e9afc4c48490ad95babf544` | 2026-12-09T21:50:16-05:00 · `feat: sube el panel de administracion de SERVITEC` · 1 commit · 58 tracked | `.git/refs/heads/main:1` = `da7b5c28b94abc8a0e9afc4c48490ad95babf544` |
| API + migraciones | `https://github.com/Yax-CalleCas/Servitec-api.git` | `../repos-finales/Servitec-api` | `main` | `8366a31d1f2f7a724b063dafbe0a296d41fbe152` | 2026-12-10T07:34:28-05:00 · `feat(chat): feedback de respuestas, analitica admin y migracion V5` · 1 commit · 109 tracked | `.git/refs/heads/main:1` = `8366a31d1f2f7a724b063dafbe0a296d41fbe152` |

Notas de verificación: los HEADs se verificaron leyendo `.git/refs/heads/main:1` de cada clon; la URL de origen se leyó de `.git/config:8-9`. Fecha, mensaje, 1 commit y conteos tracked (84/58/109) proceden de `docs/repos-finales.md` §1, porque `git -C ../repos-finales/... rev-parse HEAD` devolvió literalmente `Permission denied: shell` en esta ejecución. No se ejecutó `fetch` ni `pull` en ningún clon y no se modificó ninguno.

## 2. Estructura y stack verificado

### 2.1 Ausencias verificadas en los tres repositorios

| Hecho | Evidencia en repo final |
| --- | --- |
| Cada repo tiene la aplicación en su raíz, sin carpeta `apps/` | Listado de raíz de los tres clones; `glob **/apps/**` en `../repos-finales` → 0 archivos |
| `Servitec-api` contiene `db/`, `src/`, `tools/`, `.mvn/`, `Dockerfile`, `mvnw`, `mvnw.cmd`, `pom.xml`, `.dockerignore`, `.gitignore`, `README.md` | Listado raíz de `../repos-finales/Servitec-api/` |
| `tools/` de la API contiene solo `tools/chat-eval/` (`chat-eval.mjs`, `README.md`); no existe `tools/db-setup` | Listado de `Servitec-api/tools/`; `glob **/db-setup/**` → 0 |
| No existe `render.yaml` en ningún repo | `glob **/render.yaml` en `../repos-finales` → 0 archivos |
| No existe `.github/workflows` en ningún repo | `glob **/.github/**` en `../repos-finales` → 0 archivos |
| No hay OpenAPI/Springdoc | `Servitec-api/pom.xml:27-76` (dependencias sin Springdoc); `glob **/*openapi*` → 0 |
| No hay `playwright.config.*` en el front público | `glob **/playwright.config.*` → 0; `Fron-Servitec/package.json:6-11` sin script `test`; `Fron-Servitec/tests/users.test.ts:1-32` |
| `.env` y `.env.example` existen en ambos fronts; no se abrieron | Listado raíz de `Fron-Servitec/` y `Servitec-admin-front/`; claves según `docs/repos-finales.md` §2.1–§2.2 (`VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT` en el público; `VITE_API_URL`, `VITE_PORT` en el admin) |

### 2.2 `Servitec-api` (raíz del repo)

| Hecho | Evidencia |
| --- | --- |
| Spring Boot **4.1.0** | `pom.xml:7-12` (`<version>4.1.0</version>` en línea 10) |
| `java.version=17` en el POM | `pom.xml:21-25` (línea 22) |
| Dependencias: web, data-jpa, validation, security, oauth2-resource-server, flyway, postgresql, test/webmvc-test/security-test | `pom.xml:28-75` |
| Maven wrapper presente | `Servitec-api/mvnw`, `mvnw.cmd`; `README.md:7` |
| Dockerfile multi-etapa: build `maven:3.9-eclipse-temurin-21`, runtime `eclipse-temurin:21-jre`; empaqueta con `-DskipTests`; copia `db/migrations`; `SPRING_FLYWAY_LOCATIONS=filesystem:/app/db/migrations`; `SERVER_PORT=8080`; `EXPOSE 8080`; arranque `java -jar app.jar --server.port=${PORT:-8080}` | `Dockerfile:5,12-13,16,19-20,23-25,28` |
| 6 controladores y **32 operaciones** (Auth 2, Producto 6, Cita 9, User 5, Notificación 2, Chat 8) | `AuthController.java:19,28,34`; `ProductoController.java:22,31,36,43,49,55,60`; `CitaController.java:29,38,43,48,54,63,70,76,82,88`; `UserController.java:25,34,41,46,51,56`; `NotificacionController.java:19,28,33`; `ChatController.java:24,44,71,80,94,103,109,124,133` |
| Endpoints de chat: `POST /api/chat/mensaje`, `POST /api/chat/escalar`, `POST /api/chat/feedback`, `GET /api/chat/analytics`, `GET /api/chat/historial`, `DELETE /api/chat/historial`, `GET /api/chat/historial/{usuarioId}`, `DELETE /api/chat/limpiar/{usuarioId}` (las dos últimas legacy, solo dueño) | `ChatController.java:44,71,80,94,103,109,124,133`; control de dueño `:127-129,136-138` |
| `POST /api/chat/mensaje` devuelve `respuesta`, `recomendaciones`, `proveedor`, `mensajeId`, `usuarioId` | `ChatController.java:56-61`; `RespuestaChatDto.java:9-10` |
| `GET /api/chat/analytics` valida rol `admin` en controlador y `hasRole("ADMIN")` en seguridad | `ChatController.java:94-99`; `SecurityConfig.java:71` |
| Feedback: valida `mensajeId`, `valor` 1/-1 (400), existencia y propiedad (404), solo rol `model` (400) | `ChatService.java:146-163` |
| Escalamiento crea notificación para administradores y asesores | `ChatEscalationService.java:18-19,41,52` |
| Analytics expone `totalMensajes`, `feedbackPositivo`, `feedbackNegativo` (y series por día/top preguntas) | `ChatAnalyticsService.java:28-51` |
| Rate limit del chat en memoria: 20/min y 300/día por usuario → 429; ventana 1 min y zona Lima; se reinicia si la API se reinicia | `ChatRateLimitService.java:16-22,27,42-70`; `application.yml:25-28` |
| Seguridad: JWT HS256, OAuth2 Resource Server, sesión stateless, 401 `No autenticado`, 403 `Acceso denegado`, expiración 120 min; reglas por rol | `SecurityConfig.java:44-82,87-92,100-109`; `application.yml:35-37`; `AppProperties.java:21-27` (sin transcribir valor por defecto) |
| CORS configurable por `CORS_ALLOWED_ORIGINS` (defecto `http://localhost:5173,http://localhost:5174`); métodos GET/POST/PUT/DELETE/PATCH/OPTIONS, headers `*`, credenciales | `CorsConfig.java:15-24`; `application.yml:38-39` |
| `spring.jpa.hibernate.ddl-auto: update` en principal; `validate` en test | `application.yml:16-19`; `src/test/resources/application-test.yml:6-9` |
| Flyway habilitado, `locations` por defecto `filesystem:db/migrations` | `application.yml:20-22`; `Dockerfile:23` |
| Migraciones: `V1`–`V4` + `R__01`–`R__04` + `V5__chat_feedback.sql`; V5 hace `ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS` de `feedback`, `feedback_comentario`, `feedback_en` | `db/migrations/` (listado de 9 SQL + README); `V5__chat_feedback.sql:1-8` |
| `chat_messages` no la crea Flyway: la crea Hibernate; entidad `ChatMessage` con 8 campos e índice `idx_chat_messages_usuario (usuario_id, creado_en)` | `ChatMessage.java:12-13,17-40`; `V5__chat_feedback.sql:1-4`; `docs/repos-finales.md` §2.3 |
| Runtime: 10 tablas (9 de Flyway + `chat_messages`) y 57 campos | `docs/repos-finales.md` §2.3 y §3.3 |
| DeepSeek: `app.deepseek.api-key` (`DEEPSEEK_API_KEY`), `model` (`DEEPSEEK_MODEL`, defecto `deepseek-ai/deepseek-v4.1-flash-1017`), `url` (`DEEPSEEK_URL`, defecto `https://api-cdn.deploy.com/api/v1/chat/completions`); sin clave o fallo responde local con `proveedor="local"`, con clave y éxito `proveedor="deepseek"` | `application.yml:29-34`; `ChatService.java:48-55,92-103,217-259,358-392`; `RespuestaChatDto.java:5-10` |
| Tests: 4 clases, 17 métodos (`ApiIntegrationTest` 12, `BootstrapContextTest` 1, `P07DatabaseFailureTest` 1, `ChatRateLimitServiceTest` 3); **no ejecutados en la auditoría** | `@Test` en `ApiIntegrationTest.java:59,68,78,96,113,129,144,168,186,205,236,269`; `BootstrapContextTest.java:11`; `P07DatabaseFailureTest.java:30`; `ChatRateLimitServiceTest.java:14,25,34`; `docs/repos-finales.md` §2.3 |
| `tools/chat-eval`: script de humo con 7 casos; URL por defecto `https://servitec-api-9ak9.onrender.com` **no verificada** | `tools/chat-eval/README.md:18,37-45` |
| Divergencias documentales: `README.md` de la API y `db/migrations/README.md` siguen diciendo V1–V4 + semillas; `README.md:75` health check `/api/productos`; `application.yml:11` menciona `render.yaml` inexistente | `README.md:51,75,77`; `db/migrations/README.md:15-22`; `application.yml:9-13` |

### 2.3 `Fron-Servitec` (portal público)

| Hecho | Evidencia |
| --- | --- |
| React 19.1.1, Vite 7.1.2, axios 1.18, react-router-dom 7.8.1; scripts dev/build/lint/preview, sin script `test`; ESLint; Playwright en devDependencies sin config | `package.json:6-11,15,18,21,27,33,39` |
| Dev server puerto `5173` por `VITE_PORT` (strictPort) | `vite.config.js:17-21` (línea 18) |
| Cliente axios: `baseURL = VITE_API_URL ?? http://localhost:8080`, Bearer desde `localStorage` | `src/servicios/api.js:7-18` |
| Chat público consume `GET /api/chat/historial`, `POST /api/chat/mensaje`, `DELETE /api/chat/historial`, `POST /api/chat/feedback`; muestra recomendaciones y feedback | `src/componentes/bot/chatBot.jsx:58,136,177-201` |
| Otros endpoints consumidos: auth login/register, productos/categorías, notificaciones, citas, perfil/asesores | `src/pages/logReg/login.jsx:26`; `register.jsx:40`; `src/pages/productos/Productos.jsx:91,122`; `src/pages/home/Home.jsx:303`; `src/componentes/header/Notificaciones.jsx:19,32,45`; `src/pages/citas/FormularioCitas.jsx:75,81,87,125`; `CalendarioSemanal.jsx:27`; `FranjaPicker.jsx:25`; `MisCitas.jsx:14` |
| `.env` y `.env.example` versionados (claves `VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT` según auditoría, sin abrirlos) | Listado raíz; `docs/repos-finales.md` §2.1 |
| `README.md` es plantilla Vite; `README_PRESENTACION.md` es documento expositivo | `README.md:1-12`; `README_PRESENTACION.md:1-120` |
| Test Playwright `users.test.ts` presente, sin config ni script | `tests/users.test.ts:1-32`; `package.json:6-11` |

### 2.4 `Servitec-admin-front` (panel)

| Hecho | Evidencia |
| --- | --- |
| React 19.2.8, Vite 8.3.0, axios 1.20, react-router-dom 7.18.4; lint `oxlint`; sin script `test` ni tests | `package.json:6-11,13,14,16,23,24`; listado sin carpeta `tests/` |
| Dev server puerto `5174` por `VITE_PORT` (strictPort) | `vite.config.js:12-16` (línea 13) |
| Cliente axios: `baseURL = VITE_API_URL ?? http://localhost:8080`, Bearer desde `localStorage`, manejo 401 (redirige a `/login`) y 403 (toast) | `src/servicios/api.js:11-45` |
| Rutas y roles: `/login`; `/` dashboard (admin/asesor); `/catalogo` (admin); `/citas` (admin/asesor); `/citas/nueva` (admin); `/usuarios` (admin) | `src/App.jsx:32-75` |
| Chatbot admin consume `POST /api/chat/mensaje` (con `usuarioId` y `mensaje`) y guarda historial local en `localStorage` (`servitec_chatbot_historial`) | `src/components/Chatbot.jsx:86-110,135-173` (línea 151) |
| Servicios consumidos: `/api/auth/login`, `/api/user/myInfo`, `/api/user`, `/api/user/asesores`, `/api/user/clientesPorCorreo/...`, `/api/categorias`, `/api/productos/admin`, `/api/productos` (POST/PUT/DELETE), `/api/cita` y acciones de cita | `src/servicios/auth.js:9,50`; `servicios/usuarios.js:8,14,20`; `servicios/productos.js:8,14,20,26,32`; `servicios/citas.js:12,18,24,30,36,44,52,58,64,70` |
| `.env` y `.env.example` versionados (claves `VITE_API_URL`, `VITE_PORT` según auditoría, sin abrirlos) | Listado raíz; `docs/repos-finales.md` §2.2 |
| `README.md` es plantilla React+Vite | `README.md:1-16` |

## 3. Migraciones y datos

- `Servitec-api/db/migrations/` contiene **9 scripts SQL** y un `README.md`:
  - Versionadas: `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, **`V5__chat_feedback.sql`**.
  - Repetibles: `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql`.
- `V5__chat_feedback.sql` — 470 bytes, SHA-256 `c00db92d186d7acc3a84c2baf1924205d533a06c66e8b8a19cdb40ff3518dc76` (recalculado en esta ejecución con `hashlib.sha256`; coincide con `docs/repos-finales.md` §2.3).
- `V5` hace `ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS` de `feedback`, `feedback_comentario` y `feedback_en`; su propio comentario aclara que `chat_messages` la crea Hibernate (`ddl-auto=update`), no Flyway (`V5__chat_feedback.sql:1-8`).
- `chat_messages` corresponde a la entidad `ChatMessage`, con 8 campos (`id`, `usuarioId`, `rol`, `contenido`, `creadoEn`, `feedback`, `feedbackComentario`, `feedbackEn`) e índice `idx_chat_messages_usuario (usuario_id, creado_en)` (`ChatMessage.java:12-40`).
- Runtime: **10 tablas** (9 de Flyway + `chat_messages`) y **57 campos** (`docs/repos-finales.md` §2.3 y §3.3).
- `V1`–`V4` y las semillas `R__01`–`R__04` están declaradas byte-idénticas al monorepo legado según la auditoría (`docs/repos-finales.md` §2.3); no se recalcularon en esta ejecución.
- `db/migrations/README.md:15-22` está desactualizado: no lista `V5__chat_feedback.sql`. La fuente real es la carpeta indicada arriba.

## 4. Tests

- **4 clases y 17 métodos** en `src/test/java/com/servitec/`:
  - `ApiIntegrationTest.java`: 12 métodos (`@Test` en líneas 59, 68, 78, 96, 113, 129, 144, 168, 186, 205, 236, 269).
  - `BootstrapContextTest.java`: 1 método (`@Test` línea 11).
  - `P07DatabaseFailureTest.java`: 1 método (`@Test` línea 30).
  - `service/ChatRateLimitServiceTest.java`: 3 métodos (`@Test` líneas 14, 25, 34).
- **No ejecutados** en la auditoría ni en esta ejecución; no se afirma ningún resultado en verde.
- Perfil de test: `src/test/resources/application-test.yml:6-9` usa `spring.jpa.hibernate.ddl-auto: validate` y Flyway habilitado (`:10-12`).
- Por lectura, en una base de datos de test limpia `chat_messages` no existe porque Flyway V1–V5 no la crea y Hibernate en `validate` no la crea; el bloqueo de contexto de D-40 se mantiene por lectura hasta ejecutar la suite (`docs/repos-finales.md` §3.5).

## 5. Hashes de figuras y documentos

Todos los valores de esta tabla se recalcularon en esta ejecución con `python -c` + `hashlib.sha256` sobre los archivos locales del repo `ServitecPI`. Las fuentes y copias SVG son byte-idénticas entre sí.

| Archivo | Bytes | SHA-256 | Procedencia |
| --- | --- | --- | --- |
| `assets/servitec/12-arquitectura-repos-finales.svg` (fuente) | 6 704 | `21de0383b43cfd234cdb0b4646750f8e57d74cb7479b8c64a18a72a4214630f8` | Calculado en esta ejecución |
| `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-repos-finales.svg` (copia) | 6 704 | `21de0383b43cfd234cdb0b4646750f8e57d74cb7479b8c64a18a72a4214630f8` | Calculado en esta ejecución; copia byte-idéntica de la fuente |
| `assets/servitec/13-despliegue-docker-render.svg` (fuente) | 7 916 | `c82dfe3d18f7681f0c4978c75a7ae813a582654fc4643f5bf5dff5cac52b8902` | Calculado en esta ejecución |
| `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-despliegue-docker-render.svg` (copia) | 7 916 | `c82dfe3d18f7681f0c4978c75a7ae813a582654fc4643f5bf5dff5cac52b8902` | Calculado en esta ejecución; copia byte-idéntica de la fuente |
| `assets/servitec/01-arquitectura-monorepo.png` (histórica) | 2 537 756 | `21b1959a5a9bac9b222aca52ba3b95f084622b3c278a309d85c0bc7a70b771a6` | Recalculado en esta ejecución; coincide con D-30 §8 previo y manifiestos D-60/D-70/D-35 |
| `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-monorepo.png` (histórica) | 2 537 756 | `21b1959a5a9bac9b222aca52ba3b95f084622b3c278a309d85c0bc7a70b771a6` | Recalculado en esta ejecución; coincide con la fuente histórica |
| `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` (histórico) | 6 382 814 | `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68` | Recalculado en esta ejecución; coincide con D-30 §8 previo |

No se detectó ninguna discrepancia entre los valores declarados previamente y los recalculados. Los binarios históricos no se modificaron.

## 6. Ausencias, límites y divergencias

### 6.1 «No consta / no verificado»

- **Pruebas ejecutadas:** no se ejecutaron; no se afirma ningún resultado en verde.
- **Despliegue en Render:** documentado en `Servitec-api/README.md:58-78` y `Dockerfile`, pero no hay `render.yaml`, no hay evidencia de despliegue vivo y la URL de `tools/chat-eval/README.md:18` no se verificó.
- **Versión exacta de PostgreSQL:** no consta en los repos finales; el README solo indica PostgreSQL en `localhost:5432` (`README.md:8`).
- **Contenido de `.env`:** no se abrió ni se transcribe ningún valor.
- **Credenciales / hashes BCrypt:** no se leen ni transcriben.
- **OpenAPI / Springdoc:** ausentes (`pom.xml:27-76`; `glob **/*openapi*` → 0).
- **`render.yaml`, `tools/db-setup`, `.github/workflows`:** ausentes (`glob` → 0; `Servitec-api/tools/` solo contiene `chat-eval/`).
- **Configuración de despliegue de los fronts en sus repos:** no consta.
- **Funcionamiento en vivo del bot:** no verificado.

### 6.2 Divergencias declaradas

| # | Divergencia | Evidencia |
| --- | --- | --- |
| 1 | Java 17 en el POM frente a Java 21 en el Dockerfile | `pom.xml:22` (`java.version=17`); `Dockerfile:5,16` (`maven:3.9-eclipse-temurin-21`, `eclipse-temurin:21-jre`) |
| 2 | Spring Boot 4.1.0 en el POM frente a «Spring Boot 4.1 + Java 17» / «4.1+» en el README | `pom.xml:10`; `README.md:3` |
| 3 | `README.md` y `db/migrations/README.md` listan solo V1–V4 + semillas frente a la carpeta con `V5__chat_feedback.sql` | `README.md:51,77`; `db/migrations/README.md:15-22`; listado de `db/migrations/` |
| 4 | Comentarios heredados de `vite.config.js` mencionan `apps/front/.env` / `apps/admin/.env` y `tools/db-setup` | `Fron-Servitec/vite.config.js:5-6`; `Servitec-admin-front/vite.config.js:5-6` |
| 5 | Comentario de `Chatbot.jsx:150` menciona Gemini frente a DeepSeek real | `Servitec-admin-front/src/components/Chatbot.jsx:150`; `application.yml:29-34` |
| 6 | Comentario de `application.yml:11` menciona `render.yaml` inexistente | `Servitec-api/src/main/resources/application.yml:9-13`; `glob **/render.yaml` → 0 |

## 7. Reproducibilidad

Comandos de verificación previstos para los clones (en esta ejecución fueron denegados literalmente por el shell; los HEADs se verificaron leyendo los refs):

```bash
git -C ../repos-finales/Fron-Servitec rev-parse HEAD
git -C ../repos-finales/Fron-Servitec branch --show-current
git -C ../repos-finales/Fron-Servitec rev-list --count HEAD
git -C ../repos-finales/Fron-Servitec ls-files | wc -l
```

Equivalentes para `../repos-finales/Servitec-admin-front` y `../repos-finales/Servitec-api`. Para recalcular los hashes en Python:

```python
import hashlib, os
files = [
    "assets/servitec/12-arquitectura-repos-finales.svg",
    "entregables/D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-repos-finales.svg",
    "assets/servitec/13-despliegue-docker-render.svg",
    "entregables/D-30-documento-de-arquitectura/_evidencias/D-30-despliegue-docker-render.svg",
    "assets/servitec/01-arquitectura-monorepo.png",
    "entregables/D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-monorepo.png",
    "servitec - docs/SERVITEC_Informe_Final_Grupo10.docx",
]
for f in files:
    print(os.path.getsize(f), hashlib.sha256(open(f, "rb").read()).hexdigest(), f)
```

## 8. Procedencia histórica

- **Monorepo legado:** `../SERVITEC-Monorepo` (`DevJuanP/SERVITEC-Monorepo`), `main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`.
- **Infografía histórica:** `assets/servitec/01-arquitectura-monorepo.png`, copiada en `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-monorepo.png`; solo raster, sin fuente editable ni generador en el repositorio.
- **Extracción histórica:** `entregables/D-30-documento-de-arquitectura/_fuentes/D-30-extraccion-capitulo-4.md` (volcado literal del capítulo 4 del DOCX del Grupo 10, con rangos `P[]`/`T[]` y contraste con el monorepo).
- **DOCX histórico:** `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx`.

Esta procedencia **no describe el estado actual del sistema**; el estado actual son los tres repositorios finales (`Fron-Servitec`, `Servitec-admin-front`, `Servitec-api`) documentados en `D-30-arquitectura-monorepo.md` y `docs/repos-finales.md` (auditoría 2026-12-15).