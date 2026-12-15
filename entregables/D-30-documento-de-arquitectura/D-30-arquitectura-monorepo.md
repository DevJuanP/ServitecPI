# D-30 — Documento de arquitectura de SERVITEC

| Campo | Valor |
| --- | --- |
| Entregable | D-30 · Documento de arquitectura |
| Bloque / momento | Bloque 3 — Entregables técnicos · AT2 |
| Proyecto / curso | SERVITEC · Proyecto Integrador 02423 |
| Dependencia inversa | Desbloquea a **D-34** (especificación de API REST) y a **D-42** (documento de seguridad) |
| Fuentes del sistema (estado actual) | `../repos-finales/Fron-Servitec` (`main @ 163cf4e9…`), `../repos-finales/Servitec-admin-front` (`main @ da7b5c28…`) y `../repos-finales/Servitec-api` (`main @ 8366a31d…`), con la auditoría `docs/repos-finales.md` (2026-12-15). Procedencia histórica: informe Grupo 10, capítulo 4, e infografía del monorepo. |
| Insumo de este documento | [`_fuentes/D-30-extraccion-capitulo-4.md`](_fuentes/D-30-extraccion-capitulo-4.md) (volcado literal histórico, índices `P[]`/`T[]`, lectura de la infografía y contraste del monorepo); [`_fuentes/D-30-manifiesto-repos-finales.md`](_fuentes/D-30-manifiesto-repos-finales.md) |
| Manifiesto | [`_fuentes/D-30-manifiesto-repos-finales.md`](_fuentes/D-30-manifiesto-repos-finales.md) |
| Figuras vigentes | `_evidencias/D-30-arquitectura-repos-finales.svg` (Figura 1) y `_evidencias/D-30-despliegue-docker-render.svg` (Figura 2), copias idénticas de `assets/servitec/12-arquitectura-repos-finales.svg` y `assets/servitec/13-despliegue-docker-render.svg`. Figura histórica: `_evidencias/D-30-arquitectura-monorepo.png` (solo procedencia). |
| Nota de alcance | Se documenta el **subconjunto útil** de arc42: §§3, 5 y 7. **No** se declara conformidad formal con ISO/IEC/IEEE 42010 |
| Numeración | `P[i]` = párrafo e `T[i]` = tabla del DOCX histórico fuente, según la extracción de `_fuentes/` |

**Nota sobre el nombre del archivo.** El archivo conserva el nombre histórico `D-30-arquitectura-monorepo.md` para no romper remisiones externas (D-36, D-38, D-10, D-70, D-72, D-60, D-42); su contenido vigente describe los tres repositorios finales.

---

## 1. Alcance, fuentes y mapa de vistas

Este documento describe la arquitectura de SERVITEC en tres planos: **contexto**, **contenedores y componentes** y **despliegue**.

Las figuras vigentes son dos **diagramas SVG vectoriales editables** elaborados desde hechos verificados de los repositorios finales (no son capturas ni infografías de terceros): la Figura 1 (contexto, contenedores y componentes) en §2 y la Figura 2 (despliegue local/Docker-Render y DeepSeek) en §4. Además, en §9 se conserva una **figura histórica** del monorepo legado, solo como procedencia.

El documento distingue dos capas de fuentes:

1. **Estado actual (vigente):** los tres repositorios finales en `../repos-finales/` (`Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760`, `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`, `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`), leídos directamente el 2026-12-15 con citas archivo:línea, y el manifiesto `_fuentes/D-30-manifiesto-repos-finales.md`.
2. **Procedencia histórica (no describe el estado actual):** el informe del Grupo 10 (capítulo 4, párrafos `P[]` y tablas `T[]`), la infografía PNG del monorepo y el monorepo legado `../SERVITEC-Monorepo`; todo ello se conserva en §9 y en `_fuentes/D-30-extraccion-capitulo-4.md`.

**Tabla 1.1 — Mapa de vistas.** *Derivada de la investigación de marcos (arc42, C4, Kruchten 4+1); no es contenido del sistema.*

| Exigencia del JSON | Vista arc42 | Nivel C4 | Vista 4+1 | Sección de este documento | Fuente sustentante |
| --- | --- | --- | --- | --- | --- |
| Contexto | §3 Contexto y alcance (negocio y técnico) | Nivel 1 — contexto de sistema | — (no aplica; el modelo 4+1 no tiene vista de contexto) | §2 | Repositorios finales (`Fron-Servitec/src/componentes/bot/chatBot.jsx`, `servicios/api.js`; `Servitec-admin-front/src/App.jsx`, `components/Chatbot.jsx`; `Servitec-api/src/main/resources/application.yml:29-34`); Figura 1; manifiesto |
| Componentes | §5 Vista de bloques de construcción | Niveles 2 y 3 — contenedores y componentes | Desarrollo (organización estática) y lógica | §3 | Repositorios finales (controladores, servicios, entidades, migraciones); Figura 1; manifiesto |
| Despliegue | §7 Vista de despliegue | Diagrama de despliegue (nodos e instancias) | Física (mapeo software → hardware) | §4 | `Servitec-api/Dockerfile`, `README.md:58-78`, `application.yml:13-42`; `vite.config.js` y `servicios/api.js` de ambos fronts; Figura 2; manifiesto |

El mapeo anterior se declara **derivado del marco teórico** y sirve solo para justificar qué se documenta y con qué vocabulario. Ninguna fila de la tabla describe el sistema.

Las secciones **6 (§Vista runtime)**, **10 (requisitos de calidad)** y **11 (riesgos y deuda)** de arc42 no se rellenan: no se aportan comportamiento en ejecución medido ni atributos de calidad verificados, y la cautela histórica del capítulo 4 (`P[227]`: sin reportes «no debe afirmarse que todos los escenarios aprobaron») impide fabricarlos. El nivel 4 de C4 (código) tampoco se documenta: el detalle de clases vive en `Servitec-api`, que este entregable no copia.

## 2. Contexto

Vista de caja negra: qué hay fuera del sistema, qué entrega y qué recibe. El sistema vigente se compone de dos SPA —`Fron-Servitec` (portal público) y `Servitec-admin-front` (panel de administración)— que consumen por HTTP/REST una API REST `Servitec-api`; la API lee y escribe en PostgreSQL por JDBC y, de forma opcional, consulta el servicio externo **DeepSeek**. Si no hay clave de DeepSeek o la llamada falla, la API responde localmente con `proveedor="local"` (`application.yml:29-34`; `ChatService.java:48-55,242-259`).

![Figura 1. Arquitectura de los repositorios finales](_evidencias/D-30-arquitectura-repos-finales.svg)

**Figura 1.** Arquitectura de los repositorios finales (contexto, contenedores y componentes). Fuente vectorial editable: `assets/servitec/12-arquitectura-repos-finales.svg`; copia idéntica en `_evidencias/D-30-arquitectura-repos-finales.svg` (SHA-256 en §8.4 y en `_fuentes/D-30-manifiesto-repos-finales.md`).

**Tabla 2.1 — Partes externas y roles.**

| Parte externa o rol | Entrada / interacción | Salida | Canal / tecnología | Fuente |
| --- | --- | --- | --- | --- |
| Usuario / cliente (portal público) | Consulta catálogo y categorías, agenda citas, se registra e inicia sesión, recibe notificaciones; usa el chatbot con historial y feedback | Solicitudes al backend; cita agendada, notificaciones y respuesta del asistente | HTTP/REST desde la SPA con Bearer JWT | `Fron-Servitec/src/servicios/api.js:7-18`; `src/componentes/bot/chatBot.jsx:58,136,177-201`; `src/pages/logReg/login.jsx:26`; `register.jsx:40`; `src/pages/productos/Productos.jsx:91,122`; `src/pages/citas/FormularioCitas.jsx:75,81,87,125`; `src/componentes/header/Notificaciones.jsx:19,32,45` |
| Administrador / asesor (panel) | Accede con rol admin/asesor a dashboard, catálogo, citas y usuarios; usa el chatbot del panel | Operaciones sobre catálogo, citas y usuarios; respuesta del asistente | HTTP/REST desde la SPA con Bearer JWT; manejo de 401/403 | `Servitec-admin-front/src/App.jsx:32-75`; `src/servicios/api.js:11-45`; `src/components/Chatbot.jsx:86-110,151` |
| DeepSeek API (servicio externo) | La API envía un HTTP POST a `DEEPSEEK_URL` solo si `DEEPSEEK_API_KEY` está definida | Respuesta del modelo; si falla o no hay clave, la API usa respaldo local (`proveedor="local"`) | HTTPS POST desde `Servitec-api` | `application.yml:29-34`; `ChatService.java:48-55,92-103,242-259,358-392`; `RespuestaChatDto.java:5-10` |

**No constan** actores institucionales externos ni otros proveedores de IA: no hay Watson ni Gemini en los repositorios finales (el comentario de `Servitec-admin-front/src/components/Chatbot.jsx:150` que menciona Gemini es heredado y se declara en §8.3).

## 3. Contenedores y componentes

### 3.1 Contenedores

**Tabla 3.1 — Contenedores y almacenes.**

| Contenedor | Responsabilidad | Tecnología verificada | Se comunica con | Fuente |
| --- | --- | --- | --- | --- |
| `Fron-Servitec` (portal público) | SPA pública: catálogo, citas, acceso, notificaciones y chatbot con historial/feedback | React 19.1.1 + Vite 7.1.2; dev `5173` (`VITE_PORT`); axios `VITE_API_URL`; Bearer JWT desde `localStorage` | `Servitec-api` por HTTP/REST; consume chat (`/api/chat/mensaje`, `/historial`, `/feedback`), auth, catálogo, citas y notificaciones | `package.json:15,18,21,39`; `vite.config.js:18`; `src/servicios/api.js:7-18`; `src/componentes/bot/chatBot.jsx:58,136,180,195`; `src/pages/logReg/login.jsx:26`; `src/pages/productos/Productos.jsx:91,122`; `src/pages/citas/FormularioCitas.jsx:75,81,87,125` |
| `Servitec-admin-front` (panel) | Panel de administración con rutas y roles admin/asesor; chatbot con historial local | React 19.2.8 + Vite 8.3.0; dev `5174` (`VITE_PORT`); axios `VITE_API_URL`, Bearer JWT, manejo 401/403 | `Servitec-api` por HTTP/REST; `/api/chat/mensaje` con `usuarioId` y `mensaje`; historial en `localStorage` (`servitec_chatbot_historial`) | `package.json:13,14,16,24`; `vite.config.js:13`; `src/App.jsx:32-75`; `src/components/Chatbot.jsx:86-110,151`; `src/servicios/api.js:11-45` |
| `Servitec-api` (API REST) | API REST y lógica de negocio; seguridad, chat, rate limit y acceso a datos | Spring Boot 4.1.0; Java 17 en `pom.xml`; Maven wrapper; 6 controladores / 32 operaciones; Spring Security OAuth2 Resource Server (JWT HS256); CORS; Flyway; Hibernate; rate limit de chat | Recibe HTTP/REST de ambas SPA; escribe/lee PostgreSQL por JDBC; consulta DeepSeek por HTTPS POST (opcional) | `pom.xml:10,22`; controladores citados en §3.4; `SecurityConfig.java:44-109`; `CorsConfig.java:15-24`; `application.yml:16-42`; `ChatRateLimitService.java:16-22,42-70` |
| PostgreSQL | Almacén de persistencia | 10 tablas en runtime (9 de Flyway + `chat_messages` creada por Hibernate); 57 campos; migraciones `V1`–`V5` + semillas `R__01`–`R__04` | Recibe JDBC de `Servitec-api`; recibe migraciones Flyway y `ddl-auto=update` de Hibernate | `db/migrations/`; `ChatMessage.java:12-40`; `V5__chat_feedback.sql:1-8`; `application.yml:18,22`; `docs/repos-finales.md` §2.3 |
| DeepSeek API (servicio externo) | Proveedor externo opcional del chatbot | HTTP/HTTPS; `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`; defectos de modelo/URL en `application.yml:33-34`; respaldo local en `ChatService` | Recibe HTTPS POST de `Servitec-api` solo con clave; si falta o falla, no se usa | `application.yml:29-34`; `ChatService.java:48-55,96-103,242-259,358-392` |

Nota: `tools/db-setup` no existe en los repos finales; `Servitec-api/tools/` solo contiene `chat-eval` (script de humo, fuera del flujo en ejecución; `tools/chat-eval/README.md:1-55`).

### 3.2 Componentes y paquetes

**Tabla 3.2 — Componentes, paquetes y carpetas reales.**

| Ámbito | Elemento / ruta | Contenido verificado | Fuente |
| --- | --- | --- | --- |
| `Servitec-api/src/main/java/com/servitec/` | `ServitecApplication.java`; `config/` (`AppProperties`, `CorsConfig`, `SecurityConfig`, `RestTemplateConfig`); `controller/` (`Auth`, `Cita`, `Chat`, `Notificacion`, `Producto`, `User`); `dto/` (`auth/`, `chat/`, `cita/`, `notificacion/`, `producto/`, `user/` + DTO raíz); `exception/` (`ApiException`, `GlobalExceptionHandler`); `model/` (10 entidades: `Caracteristica`, `Categoria`, `Cita`, `ChatMessage`, `Notificacion`, `Producto`, `Rol`, `Subcategoria`, `TipoCita`, `Usuario`); `repository/` (10 repositorios JPA, incluido `ChatMessageRepository`); `security/` (`JwtAuthoritiesConverter`, `TokenService`); `service/` (`AuthService`, `CitaService`, `CitaMapper`, `NotificacionService`, `ProductoService`, `UserService`, `ChatService`, `ChatRateLimitService`, `ChatEscalationService`, `ChatAnalyticsService`) | Estructura real del código en la raíz del repo `Servitec-api` | Listado de `Servitec-api/src/main/java/com/servitec/` |
| `Servitec-api/src/main/resources/` | `application.yml` | Configuración: datasource, JPA, Flyway, chat/DeepSeek, seguridad JWT, CORS y `server.port` | `application.yml:1-42` |
| `Servitec-api/src/test/java/com/servitec/` | 4 clases / 17 métodos + `resources/application-test.yml` (`validate`) | `ApiIntegrationTest` (12), `BootstrapContextTest` (1), `P07DatabaseFailureTest` (1), `service/ChatRateLimitServiceTest` (3); **no ejecutados** | `@Test` en `ApiIntegrationTest.java:59,68,78,96,113,129,144,168,186,205,236,269`; `BootstrapContextTest.java:11`; `P07DatabaseFailureTest.java:30`; `ChatRateLimitServiceTest.java:14,25,34`; `src/test/resources/application-test.yml:6-12` |
| `Fron-Servitec/` | `src/` (`componentes/bot/chatBot.jsx`, `servicios/api.js`, `servicios/productos.js`, `pages/` home, productos, servicios, citas, logReg, negocio, locales, mapSite, delivery, pago, users; `componentes/` header, footer, bot, Producto; `components/ui/`; `components/layout/`; `design-system/`); `public/`, `tests/users.test.ts`, `vite.config.js`, `eslint.config.js` | SPA pública en la raíz del repo, sin carpeta `apps/` | Listado de `Fron-Servitec/` y `Fron-Servitec/src/` |
| `Servitec-admin-front/` | `src/` (`App.jsx`; `auth/` `AuthContext`, `ProtectedRoute`, `RoleRoute`; `pages/` login, dashboard, catalogo, citas, usuarios; `components/` `Chatbot`, `DataTable`, `Modal`, `ProductoForm`, etc.; `layouts/AdminLayout.jsx`; `servicios/` `api`, `auth`, `citas`, `productos`, `usuarios`; `styles/`) | Panel de administración en la raíz del repo, sin carpeta `apps/` ni carpeta `tests/` | Listado de `Servitec-admin-front/` y `Servitec-admin-front/src/` |
| `Servitec-api/db/migrations/` | `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `V5__chat_feedback.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql`, `README.md` | 9 scripts SQL + README; el `README.md` está desactualizado y no lista `V5__chat_feedback.sql` | Listado de `db/migrations/`; `db/migrations/README.md:15-22`; `V5__chat_feedback.sql:1-8` |
| `Servitec-api/tools/chat-eval/` | `chat-eval.mjs`, `README.md` | Script de humo con 7 casos; URL por defecto `https://servitec-api-9ak9.onrender.com` **no verificada** | `tools/chat-eval/README.md:1-55` (línea 18) |

### 3.3 Repositorios y rutas reales

**Tabla 3.3 — Repositorios y rutas reales (estado vigente).**

| Ruta / repositorio | Tecnología | Responsabilidad verificada | Fuente |
| --- | --- | --- | --- |
| `Fron-Servitec` (raíz del repo) | React 19.1.1 / Vite 7.1.2 | Portal público: catálogo, citas, acceso, notificaciones y chatbot | `package.json:15,18,21,39`; `src/componentes/bot/chatBot.jsx`; `src/servicios/api.js` |
| `Servitec-admin-front` (raíz del repo) | React 19.2.8 / Vite 8.3.0 | Panel de administración: dashboard, catálogo, citas y usuarios con roles admin/asesor | `package.json:13,14,16,24`; `src/App.jsx:32-75`; `src/components/Chatbot.jsx:151` |
| `Servitec-api` (raíz del repo) | Java 17 / Spring Boot 4.1.0 / Maven wrapper | API REST, lógica de negocio, seguridad, chat y acceso a datos | `pom.xml:10,22`; `src/main/java/com/servitec/`; `Dockerfile` |
| `Servitec-api/db/migrations` | SQL / Flyway | Versionamiento del esquema y semillas | `db/migrations/` |
| `Servitec-api/tools/chat-eval` | Node.js | Script de humo del chatbot (7 casos), fuera del flujo en ejecución | `tools/chat-eval/README.md:1-55` |

La tabla **T[20]** literal del capítulo 4 (que enumeraba `apps/api`, `apps/front`, `apps/admin`, `db/migrations` y `tools/db-setup`) corresponde al monorepo legado y se conserva únicamente en §9 como procedencia histórica.

### 3.4 Operaciones por controlador (32 operaciones)

**Tabla 3.4 — Operaciones REST por controlador.**

| Controlador | Base | Operaciones | Fuente |
| --- | --- | --- | --- |
| Auth | `/api/auth` | 2: `POST /register`, `POST /login` | `AuthController.java:19,28,34` |
| Producto (catálogo) | `/api` | 6: `GET /categorias`, `GET /productos`, `GET /productos/admin`, `POST /productos`, `PUT /productos/{id}`, `DELETE /productos/{id}` | `ProductoController.java:22,31,36,43,49,55,60` |
| Cita | `/api/cita` | 9: `GET /tipoCita`, `GET /disponibilidad`, `GET /disponibilidadSemana`, `GET /api/cita`, `POST /agregarCita`, `POST /agregarCitaAdmin`, `POST /aprobarCita`, `POST /cancelarCita`, `POST /completarCita` | `CitaController.java:29,38,43,48,54,63,70,76,82,88` |
| User | `/api/user` | 5: `GET /myInfo`, `GET /`, `GET /asesores`, `GET /clientesPorCorreo/{texto}`, `POST /asesores` | `UserController.java:25,34,41,46,51,56` |
| Notificacion | `/api/notificaciones` | 2: `GET /`, `POST /leer` | `NotificacionController.java:19,28,33` |
| Chat | `/api/chat` | 8: `POST /mensaje`, `POST /escalar`, `POST /feedback`, `GET /analytics`, `GET /historial`, `DELETE /historial`, `GET /historial/{usuarioId}`, `DELETE /limpiar/{usuarioId}` | `ChatController.java:24,44,71,80,94,103,109,124,133` |

Detalle del chat verificado:

- `POST /api/chat/mensaje` devuelve `respuesta`, `recomendaciones`, `proveedor`, `mensajeId` y `usuarioId` (`ChatController.java:56-61`; `RespuestaChatDto.java:9-10`).
- `POST /api/chat/escalar` crea una notificación para administradores y asesores (`ChatEscalationService.java:18-19,41,52`).
- `POST /api/chat/feedback` acepta `valor` 1 o -1, valida `mensajeId`, existencia/propiedad y que el mensaje sea del rol `model` (`ChatService.java:146-163`).
- `GET /api/chat/analytics` es solo para rol `admin` (`ChatController.java:94-99`; `SecurityConfig.java:71`) y expone `totalMensajes`, `feedbackPositivo` y `feedbackNegativo`, además de series por día y top preguntas (`ChatAnalyticsService.java:28-51`).
- `GET /api/chat/historial`, `DELETE /api/chat/historial`, `GET /api/chat/historial/{usuarioId}` y `DELETE /api/chat/limpiar/{usuarioId}`: las dos últimas son legacy y validan dueño (`ChatController.java:103-138`).

El contrato REST completo (esquemas, códigos y ejemplos) no se duplica aquí: se remite a [D-34 — Especificación de la API REST](../D-34-especificacion-de-api/D-34-especificacion-api-rest.md).

## 4. Despliegue

La vista de despliegue se documenta en dos escenarios verificados por archivos: **desarrollo local** y **Docker/Render para la API**. El despliegue vivo no se verificó (ver §8.2).

### 4.1 Desarrollo local y puertos/variables

**Tabla 4.1 — Bloques, puertos y variables por defecto en local.**

| Bloque / repositorio | Entorno / nodo | Puerto o URL por defecto (variable) | Variables / notas | Fuente |
| --- | --- | --- | --- | --- |
| `Fron-Servitec` | Local — dev server de Vite | `5173` (`VITE_PORT`) | `VITE_API_URL` (defecto `http://localhost:8080`); build `npm run build`; `strictPort` | `package.json:6-10`; `vite.config.js:18`; `src/servicios/api.js:8` |
| `Servitec-admin-front` | Local — dev server de Vite | `5174` (`VITE_PORT`) | `VITE_API_URL` (defecto `http://localhost:8080`); build `npm run build`; `strictPort` | `package.json:6-10`; `vite.config.js:13`; `src/servicios/api.js:12` |
| `Servitec-api` | Local — proceso Spring Boot | `8080` (`SERVER_PORT`) | Java 17 (`pom.xml:22`); Maven wrapper (`mvnw`/`mvnw.cmd`); `SPRING_FLYWAY_LOCATIONS` defecto `filesystem:db/migrations`; `DB_HOST` localhost, `DB_PORT` 5432, `DB_NAME` servitec | `application.yml:13-22,42`; `README.md:7-31` |
| PostgreSQL local | Local — servicio PostgreSQL | `5432` | Migraciones `V1`–`V5` + semillas `R__01`–`R__04` (`db/migrations/`) | `application.yml:13`; `db/migrations/`; `README.md:8` |
| DeepSeek API | Servicio externo — salida HTTP desde la API | `DEEPSEEK_URL` (defecto `https://api-cdn.deploy.com/api/v1/chat/completions`) | `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL` (defecto `deepseek-ai/deepseek-v4.1-flash-1017`); sin clave → local | `application.yml:29-34`; `ChatService.java:48-55,242-259,358-392` |

### 4.2 Docker y Render (documentado; no verificado en vivo)

**Tabla 4.2 — Despliegue Docker/Render de la API documentado en el repo.**

| Elemento | Contenido verificado | Fuente |
| --- | --- | --- |
| `Dockerfile` (raíz de `Servitec-api`) | Build `maven:3.9-eclipse-temurin-21`; runtime `eclipse-temurin:21-jre`; copia `db/migrations`; `SPRING_FLYWAY_LOCATIONS=filesystem:/app/db/migrations`; `SERVER_PORT=8080`; `EXPOSE 8080`; entrypoint `java -jar app.jar --server.port=${PORT:-8080}` | `Dockerfile:5,13,16,20,23-28` |
| Render Web Service (Docker) | `README.md:58-78`: Web Service Docker desde la rama `main`; PostgreSQL en Render; variables `DB_HOST`/`DB_PORT`/`DB_NAME`/`DB_USER`/`DB_PASSWORD`, `JWT_SECRET`, `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `CORS_ALLOWED_ORIGINS`; health check `/api/productos` | `README.md:58-78` |

**Ausencias declaradas:** no existe `render.yaml` en ningún repositorio (el comentario de `application.yml:11` está desactualizado); no hay configuración de despliegue para los fronts en sus repos; no existe `.github/workflows` en ningún repo. No se nombran recursos del blueprint antiguo.

![Figura 2. Despliegue local y Docker/Render](_evidencias/D-30-despliegue-docker-render.svg)

**Figura 2.** Despliegue local y Docker/Render (documentado; no verificado en vivo). Fuente vectorial editable: `assets/servitec/13-despliegue-docker-render.svg`; copia idéntica en `_evidencias/D-30-despliegue-docker-render.svg` (SHA-256 en §8.4 y en `_fuentes/D-30-manifiesto-repos-finales.md`). Límite declarado: recoge lo documentado en `Dockerfile`, `README.md` y configuración; no constituye evidencia de despliegue vivo.

**CORS:** la API permite los orígenes configurables por `CORS_ALLOWED_ORIGINS` (defecto `http://localhost:5173,http://localhost:5174`), métodos GET/POST/PUT/DELETE/PATCH/OPTIONS, headers `*` y credenciales (`CorsConfig.java:15-24`; `application.yml:38-39`).

## 5. Conceptos transversales

**Tabla 5.1 — Conceptos transversales verificados.**

| Concepto | Dónde consta (archivo:línea) | Observación verificada |
| --- | --- | --- |
| HTTP/REST | `Fron-Servitec/src/servicios/api.js:7-18`; `Servitec-admin-front/src/servicios/api.js:11-45`; controladores en `Servitec-api/src/main/java/com/servitec/controller/` | Ambas SPA consumen la API REST; los 6 controladores exponen 32 operaciones |
| JDBC | `application.yml:13`; `pom.xml:56-60` | Driver PostgreSQL en runtime; conexión a PostgreSQL |
| JWT HS256 + OAuth2 Resource Server | `SecurityConfig.java:44-82,87-92,100-109`; `application.yml:35-37`; `TokenService.java` | Sesión stateless; 401 `No autenticado`, 403 `Acceso denegado`; expiración 120 min; reglas por rol |
| CORS | `CorsConfig.java:15-24`; `application.yml:38-39` | Orígenes configurables por `CORS_ALLOWED_ORIGINS` |
| Flyway + Hibernate | `application.yml:16-22`; `src/test/resources/application-test.yml:6-12`; `db/migrations/` | `ddl-auto=update` en principal y `validate` en test; Flyway `locations` por defecto `filesystem:db/migrations` |
| `chat_messages` creada por Hibernate | `ChatMessage.java:12-40`; `V5__chat_feedback.sql:1-8`; `docs/repos-finales.md` §2.3 | No la crea Flyway; Hibernate `ddl-auto=update` la crea; V5 añade columnas con `IF EXISTS`/`IF NOT EXISTS` |
| Rate limit en memoria | `ChatRateLimitService.java:16-22,27,42-70`; `application.yml:25-28` | 20/min y 300/día por usuario → 429; ventana 1 min, zona Lima; se reinicia al reiniciar la API |
| Feedback | `ChatController.java:80-91`; `ChatService.java:146-163` | `valor` 1/-1; valida `mensajeId`, propiedad y que la respuesta sea del rol `model` |
| Escalamiento | `ChatController.java:71-77`; `ChatEscalationService.java:18-19,41,52` | Crea notificación para administradores y asesores |
| Analytics solo ADMIN | `ChatController.java:94-99`; `SecurityConfig.java:71`; `ChatAnalyticsService.java:28-51` | Métricas desde `chat_messages`; totalMensajes, feedbackPositivo, feedbackNegativo, series y top preguntas |
| DeepSeek externo + fallback local | `application.yml:29-34`; `ChatService.java:48-55,92-103,217-259,358-392`; `RespuestaChatDto.java:5-10` | `proveedor="deepseek"` si hay clave y éxito; `proveedor="local"` si falta clave o falla; respuestas fijas también locales |
| Variables de entorno para secretos | `application.yml:29-39`; `README.md:36-47` | `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `JWT_SECRET`, `CORS_ALLOWED_ORIGINS`, `DB_*`, `SERVER_PORT`; no se transcriben valores |
| `.env` de fronts versionados | Listado raíz de ambos fronts; `docs/repos-finales.md` §2.1–§2.2 | Existen `.env` y `.env.example` solo con variables `VITE_*` (URLs/puertos locales); no se abrió su contenido ni se transcriben valores |
| CI ausente | `glob **/.github/**` en `../repos-finales` → 0 | Ningún repo tiene `.github/workflows` |
| Tests presentes, no ejecutados | `Servitec-api/src/test/java/com/servitec/` | 4 clases / 17 métodos; no se ejecutaron en la auditoría ni en esta actualización |

## 6. Restricciones y decisiones declaradas

**Tabla 6.1 — Restricciones y decisiones verificables en el código y la configuración.**

| Restricción / decisión | Evidencia |
| --- | --- |
| `ddl-auto=update` en el perfil principal y `validate` en el perfil de test | `application.yml:16-19`; `src/test/resources/application-test.yml:6-9` |
| `chat_messages` queda fuera de Flyway; la crea Hibernate y V5 solo añade columnas si la tabla existe | `V5__chat_feedback.sql:1-8`; `ChatMessage.java:12-40`; `docs/repos-finales.md` §2.3 |
| Rate limit del chat en memoria: se pierde al reiniciar y no es apto para varias instancias | `ChatRateLimitService.java:19-22,27,42-70` |
| Secreto JWT de desarrollo si `JWT_SECRET` falta o es demasiado corto (valor no transcrito) | `AppProperties.java:11-27`; `application.yml:35-37` |
| `README.md` de la API y `db/migrations/README.md` desactualizados en V1–V4 (no listan V5) | `README.md:51,77`; `db/migrations/README.md:15-22`; listado de `db/migrations/` |
| No existe `render.yaml`; el comentario de `application.yml:11` está desactualizado | `glob **/render.yaml` → 0; `application.yml:9-13` |
| Tests presentes pero no ejecutados; perfil test con `validate` | `src/test/java/com/servitec/`; `src/test/resources/application-test.yml:6-12`; `docs/repos-finales.md` §3.5 |
| URL Render de `tools/chat-eval` no verificada | `tools/chat-eval/README.md:18` |
| E-03 vigente según la auditoría (no se afirma cierre de HU-44/HU-45 ni conteos 106/111) | `docs/repos-finales.md` §3 (punto 4) y §6 |
| Sin CI en ningún repositorio | `glob **/.github/**` → 0 |

Las declaraciones literales del capítulo 4 (`P[212]`, `P[217]`, `P[224]`, `P[229]`, `P[235]`, `P[223]`) se conservan en §9 como procedencia histórica y no como estado actual.

## 7. Glosario

*Derivado del marco teórico de la investigación; no es contenido del sistema.*

| Término | Definición breve | Uso en este documento |
| --- | --- | --- |
| Repositorio independiente | Repositorio Git con una aplicación en su raíz | Unidad actual del sistema: `Fron-Servitec`, `Servitec-admin-front`, `Servitec-api` |
| Monorepo (antecedente histórico) | Repositorio único que agrupaba varias aplicaciones y herramientas | Solo aparece en §9 como procedencia histórica |
| SPA | Aplicación de una sola página servida como estáticos y ejecutada en el navegador | `Fron-Servitec` y `Servitec-admin-front` |
| API REST | Interfaz HTTP con recursos y verbos, consumida por los clientes | `Servitec-api` y canal del contexto |
| JDBC | API de Java para acceso a bases de datos relacionales | Canal `Servitec-api` → PostgreSQL |
| JWT (HS256) | Token firmado con HMAC-SHA256 usado como Bearer | Autenticación de ambas SPA contra la API; expiración 120 min |
| Flyway | Herramienta de versionado de esquema con migraciones numeradas y repetibles | `V1`–`V5` y `R__01`–`R__04` |
| Hibernate / `ddl-auto` | ORM de JPA y política de actualización del esquema | `update` en principal; `validate` en test; crea `chat_messages` |
| `chat_messages` | Tabla de historial del chatbot creada por Hibernate, con feedback | Persistencia del chat; 8 campos e índice |
| DeepSeek | Proveedor externo de IA configurado por `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL` y `DEEPSEEK_URL` | Servicio externo opcional del contexto |
| Fallback local | Respuesta generada por `ChatService` con datos del catálogo cuando DeepSeek no está disponible | `proveedor="local"` |
| Rate limit | Límite de uso del chat por usuario en memoria (20/min, 300/día → 429) | Concepto transversal de la API y del chat |
| Feedback | Valoración útil/no útil (1/-1) de una respuesta del bot (`rol=model`) | Tabla `chat_messages` y `POST /api/chat/feedback` |
| CORS | Política de orígenes cruzados configurable por `CORS_ALLOWED_ORIGINS` | Permite los dev servers de ambos fronts |
| Contenedor (C4) | Unidad desplegable o almacén que ejecuta código o guarda datos | Tabla 3.1 |
| Componente (C4) | Agrupación de código con responsabilidad propia dentro de un contenedor | Tabla 3.2 |
| Vista de despliegue | Correspondencia entre bloques de software y nodos de infraestructura, por entorno | §4 |
| Punto de vista (ISO 42010) | Convención que enmarca las preocupaciones de un interesado | §1 (declarado, sin conformidad formal) |

## 8. Trazabilidad, ausencias y divergencias

### 8.1 Trazabilidad pieza → fuente

| Pieza de este documento | Fuente exacta | Ubicación registrada |
| --- | --- | --- |
| Figura 1 y paneles citados | `assets/servitec/12-arquitectura-repos-finales.svg`; copia `_evidencias/D-30-arquitectura-repos-finales.svg` | `_fuentes/D-30-manifiesto-repos-finales.md` §2 y §5 |
| Tabla 2.1 (contexto) | `chatBot.jsx:58,136,180,195`; `api.js:7-18` de ambos fronts; `App.jsx:32-75`; `Chatbot.jsx:151`; `application.yml:29-34`; `ChatService.java:48-55,242-259` | Manifiesto §2 |
| Tabla 3.1 (contenedores) | `package.json` y `vite.config.js` de ambos fronts; `servicios/api.js`; `pom.xml:10,22`; `SecurityConfig.java:44-109`; `CorsConfig.java:15-24`; `application.yml:16-42`; `ChatMessage.java:12-40`; `V5__chat_feedback.sql:1-8` | Manifiesto §2 |
| Tabla 3.2 (componentes) | Listados de `Servitec-api/src`, `Fron-Servitec/src`, `Servitec-admin-front/src`, `db/migrations`, `tools/chat-eval`; `@Test` de las 4 clases de test | Manifiesto §2 y §4 |
| Tabla 3.3 (repositorios y rutas) | Listados de raíz de los tres clones; `docs/repos-finales.md` §1–§2 | Manifiesto §1–§2 |
| Tabla 3.4 (32 operaciones) | Mapeos de `AuthController`, `ProductoController`, `CitaController`, `UserController`, `NotificacionController`, `ChatController`; `RespuestaChatDto`; `ChatService`; `ChatEscalationService`; `ChatAnalyticsService` | Manifiesto §2.2 |
| Tabla 4.1 (despliegue local) | `package.json:6-10`; `vite.config.js:18` y `:13`; `servicios/api.js:8` y `:12`; `application.yml:13-22,42`; `README.md:7-31`; `db/migrations/` | Manifiesto §2 |
| Tabla 4.2 (Docker/Render) | `Dockerfile:5,13,16,20,23-28`; `README.md:58-78`; ausencias por `glob` | Manifiesto §2.1 y §2.2 |
| Tabla 5.1 y Tabla 6.1 | `SecurityConfig`, `CorsConfig`, `ChatRateLimitService`, `ChatService`, `ChatEscalationService`, `ChatAnalyticsService`, `application.yml`, `application-test.yml`, `V5__chat_feedback.sql`, `ChatMessage.java` | Manifiesto §2–§4 |
| §9 Procedencia histórica | `_fuentes/D-30-extraccion-capitulo-4.md`; `assets/servitec/01-arquitectura-monorepo.png`; `_evidencias/D-30-arquitectura-monorepo.png`; `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` | Extracción §A–§E; manifiesto §8 |

### 8.2 «No consta / no verificado»

- **Despliegue vivo en Render:** documentado en `README.md:58-78` y `Dockerfile`, pero no existe `render.yaml` ni evidencia de despliegue vivo.
- **URL Render de `tools/chat-eval`:** `https://servitec-api-9ak9.onrender.com` (`tools/chat-eval/README.md:18`) no fue verificada.
- **Versión exacta de PostgreSQL:** no consta en los repos finales; el README solo indica PostgreSQL en `localhost:5432` (`README.md:8`).
- **Resultados de tests:** no se ejecutaron; no se afirma ningún resultado en verde.
- **Funcionamiento en vivo del bot:** no verificado.
- **OpenAPI / Springdoc:** ausente (`pom.xml:27-76`; `glob **/*openapi*` → 0).
- **`render.yaml`, `tools/db-setup`, `.github/workflows`:** ausentes (`glob` → 0; `Servitec-api/tools/` solo contiene `chat-eval/`).
- **CI:** ausente en los tres repositorios.
- **Contenido de `.env`:** no se abrió ni se transcribe ningún valor.
- **Credenciales / hashes BCrypt:** no se leen ni transcriben.

### 8.3 Divergencias declaradas (no reconciliadas)

| # | Materia | Fuente A | Fuente B | Tratamiento |
| --- | --- | --- | --- | --- |
| D1 | Versión de Java | `pom.xml:22`: `java.version=17` | `Dockerfile:5,16`: Java 21 (`maven:3.9-eclipse-temurin-21`, `eclipse-temurin:21-jre`) | Se declara; no se promedia |
| D2 | Versión de Spring Boot | `pom.xml:10`: `4.1.0` | `README.md:3`: «Spring Boot 4.1 + Java 17» («4.1+») | Se declara; prevalece la versión exacta del POM |
| D3 | Migraciones listadas en READMEs | `README.md:51,77` y `db/migrations/README.md:15-22`: V1–V4 + semillas | Carpeta `db/migrations/` con `V5__chat_feedback.sql` | Se declara; la fuente real es la carpeta |
| D4 | Comentarios heredados de `vite.config.js` | `Fron-Servitec/vite.config.js:5-6` y `Servitec-admin-front/vite.config.js:5-6`: mencionan `apps/front/.env`, `apps/admin/.env` y `tools/db-setup` | Repos finales sin `apps/` ni `tools/db-setup` | Se declara; son comentarios heredados |
| D5 | Proveedor de IA mencionado en comentario | `Servitec-admin-front/src/components/Chatbot.jsx:150`: menciona Gemini | `application.yml:29-34`: DeepSeek único proveedor; fallback local | Se declara; el comentario es heredado |
| D6 | Comentario de configuración sobre Render | `application.yml:11`: menciona el blueprint `render.yaml` | `glob **/render.yaml` → 0 archivos | Se declara; el comentario está desactualizado |

### 8.4 Hashes de figuras y documentos

Los hashes de esta sección se recalcularon con `hashlib.sha256` en esta ejecución y coinciden con los valores declarados previamente para los históricos. El detalle completo y los comandos de reproducción están en `_fuentes/D-30-manifiesto-repos-finales.md` §5.

| Archivo | Bytes | SHA-256 | Procedencia |
| --- | --- | --- | --- |
| `assets/servitec/12-arquitectura-repos-finales.svg` (fuente) | 6 704 | `21de0383b43cfd234cdb0b4646750f8e57d74cb7479b8c64a18a72a4214630f8` | Calculado en esta ejecución |
| `_evidencias/D-30-arquitectura-repos-finales.svg` (copia) | 6 704 | `21de0383b43cfd234cdb0b4646750f8e57d74cb7479b8c64a18a72a4214630f8` | Copia byte-idéntica de la fuente |
| `assets/servitec/13-despliegue-docker-render.svg` (fuente) | 7 916 | `c82dfe3d18f7681f0c4978c75a7ae813a582654fc4643f5bf5dff5cac52b8902` | Calculado en esta ejecución |
| `_evidencias/D-30-despliegue-docker-render.svg` (copia) | 7 916 | `c82dfe3d18f7681f0c4978c75a7ae813a582654fc4643f5bf5dff5cac52b8902` | Copia byte-idéntica de la fuente |
| `assets/servitec/01-arquitectura-monorepo.png` (histórica) | 2 537 756 | `21b1959a5a9bac9b222aca52ba3b95f084622b3c278a309d85c0bc7a70b771a6` | Histórico; recalculado y coincide con lo declarado |
| `_evidencias/D-30-arquitectura-monorepo.png` (histórica) | 2 537 756 | `21b1959a5a9bac9b222aca52ba3b95f084622b3c278a309d85c0bc7a70b771a6` | Histórico; copia byte-idéntica de la fuente |
| `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` (histórico) | 6 382 814 | `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68` | Histórico; recalculado y coincide con lo declarado |

## 9. Procedencia histórica — no describe el estado actual

Esta sección conserva la procedencia histórica por trazabilidad. **Nada de lo que sigue describe el estado actual del sistema**; el estado actual son los tres repositorios finales documentados en §§1–8. No debe citarse como descripción vigente.

### 9.1 Infografía histórica del monorepo

![Figura histórica. Infografía del monorepositorio SERVITEC](_evidencias/D-30-arquitectura-monorepo.png)

**Figura histórica.** Infografía «SERVITEC-Monorepo | Estructura del Proyecto». Fuente: `assets/servitec/01-arquitectura-monorepo.png`; copia `_evidencias/D-30-arquitectura-monorepo.png`. Bytes: 2 537 756. SHA-256: `21b1959a5a9bac9b222aca52ba3b95f084622b3c278a309d85c0bc7a70b771a6` (declarado en D-30 §8 previo y en manifiestos D-60/D-70/D-35). Es solo una imagen raster; no hay fuente editable ni generador en el repositorio, por lo que no es regenerable ni sustituye a las figuras vectoriales vigentes.

### 9.2 Monorepo legado y capítulo 4 del informe Grupo 10

- **Monorepo legado:** `../SERVITEC-Monorepo` (`DevJuanP/SERVITEC-Monorepo`), `main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`.
- **Capítulo 4 del informe Grupo 10:** extraído literalmente en `_fuentes/D-30-extraccion-capitulo-4.md` (cuyo cuerpo no se altera; solo lleva un aviso de procedencia histórica al inicio).
- **Tabla T[20] literal** (capítulo 4; rutas del monorepo histórico):

| Ruta principal | Tecnología | Responsabilidad |
| --- | --- | --- |
| apps/api | Java / Spring Boot / Maven | Servicios REST, lógica de negocio, JPA y seguridad |
| apps/front | React / Vite | Portal público: catálogo, servicios, citas y acceso de clientes |
| apps/admin | React / Vite | Panel de administración: dashboard, catálogo, citas y usuarios |
| db/migrations | SQL / Flyway (propuesto en estructura) | Versionamiento del esquema y carga de datos |
| tools/db-setup | Node.js | Configuración inicial, migraciones y validación del entorno |

Párrafos históricos citados del capítulo 4 (`P[]`, literal):

> **[P212]** Esta ampliación integra el Entregable N.º 2 con el informe técnico, el inventario de carpetas SERVITEC-Monorepo y las evidencias visuales. Se conserva la distinción entre componentes identificados, pantallas observadas y funcionalidades que todavía requieren pruebas o implementación. El inventario describe la estructura aportada, no equivale a una auditoría completa del código fuente.
>
> **[P217]** Flujo arquitectónico previsto: usuario o administrador → SPA React → API REST Spring Boot → servicios y repositorios JPA → PostgreSQL. La autorización utiliza una estructura preparada para JWT y roles; el funcionamiento efectivo de seguridad y conectividad debe corroborarse con pruebas.
>
> **[P223]** La carpeta db/migrations contiene V1__esquema_inicial.sql, V2__catalogo.sql, V3__citas.sql y V4__contacto_notificaciones.sql, además de cuatro scripts repetibles R__01_seed_roles.sql, R__02_seed_usuarios.sql, R__03_seed_catalogo.sql y R__04_seed_citas.sql. El contenido exacto de sus sentencias no está disponible en los materiales para comprobar índices, claves y restricciones.
>
> **[P224]** El asistente Node.js de tools/db-setup agrupa index.mjs, config.mjs, env.mjs, flyway.mjs, generate-env.mjs, postgres.mjs y verify.mjs. Los archivos .env se deben conservar fuera del control de versiones cuando incluyan secretos; .env.example documenta la configuración sin credenciales.
>
> **[P229]** La documentación gráfica muestra interfaz del catálogo, combos, inicio de sesión, registro y consulta de citas, acceso administrativo, dashboard, usuarios y listado de citas. Las secciones delivery y modalidades de pago aparecen como vistas informativas, pero se mantienen fuera del alcance transaccional de esta etapa. No se adjuntaron comprobantes de despliegue a producción ni de procesamiento real de pagos.
>
> **[P235]** • Mantener pagos, reparto y facturación electrónica como fases posteriores hasta contar con integraciones verificables.

Esta sección y la extracción `_fuentes/D-30-extraccion-capitulo-4.md` se conservan únicamente por trazabilidad histórica y no deben citarse como descripción vigente del sistema.

## 10. Referencias

**Fuentes del sistema (estado actual):**

1. `../repos-finales/Fron-Servitec` (HEAD `163cf4e9d0d055ffaa932dc70186d17554291760`), `../repos-finales/Servitec-admin-front` (HEAD `da7b5c28b94abc8a0e9afc4c48490ad95babf544`) y `../repos-finales/Servitec-api` (HEAD `8366a31d1f2f7a724b063dafbe0a296d41fbe152`), rama `main`.
2. `docs/repos-finales.md` — auditoría de los repositorios finales (2026-12-15).
3. `_fuentes/D-30-manifiesto-repos-finales.md` — pines, hechos verificados, ausencias, divergencias y hashes.

**Procedencia histórica (no describe el estado actual):**

4. `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` (SHA-256 `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68`, 6 382 814 bytes), capítulo 4; extracción literal en `_fuentes/D-30-extraccion-capitulo-4.md`.
5. `../SERVITEC-Monorepo` (`main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`) — antecedente histórico.
6. Infografía histórica `assets/servitec/01-arquitectura-monorepo.png` y copia `_evidencias/D-30-arquitectura-monorepo.png`.

**Remisiones:**

- [D-34 — Especificación de la API REST](../D-34-especificacion-de-api/D-34-especificacion-api-rest.md) — contrato REST sin duplicar aquí.
- [D-42 — Documento de seguridad](../D-42-documento-de-seguridad/D-42-documento-de-seguridad.md) — seguridad sin duplicar aquí.

**Marcos teóricos consultados (no describen el sistema):**

1. arc42 — <https://docs.arc42.org/home/> (secciones 3, 5 y 7: <https://docs.arc42.org/section-3/>, <https://docs.arc42.org/section-5/>, <https://docs.arc42.org/section-7/>).
2. G. Starke, *Documenting software architecture with arc42 — A brief introduction*, INNOQ, 2022 — <https://www.innoq.com/en/blog/2022/08/brief-introduction-to-arc42/>.
3. S. Brown, *The C4 model* — <https://c4model.com/>, <https://c4model.com/diagrams>, <https://c4model.com/diagrams/container>, <https://c4model.com/diagrams/deployment>.
4. P. Kruchten, *Architectural Blueprints — The 4+1 View Model of Software Architecture*, IEEE Software, 1995 — <https://arxiv.org/abs/2006.04975>.
5. ISO/IEC/IEEE 42010, *Architecture Descriptions* — <http://www.iso-architecture.org/42010/ads/> (consultada como vocabulario; el documento no declara conformidad).