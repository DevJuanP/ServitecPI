# D-38 — Manifiesto de fuentes de la guía de instalación

> **Auditoría vigente: 2026-12-15 — tres repositorios finales.** Este manifiesto mide `Fron-Servitec`, `Servitec-admin-front` y `Servitec-api` en `main`, en los HEADs congelados de `docs/repos-finales.md` §1. El manifiesto de la auditoría 2026-12-10 del monorepo legado se conserva íntegro al final como **anexo histórico** y no describe el estado actual.

| Objeto medido | Valor |
| --- | --- |
| Repositorios medidos | `../repos-finales/Fron-Servitec`, `../repos-finales/Servitec-admin-front`, `../repos-finales/Servitec-api` (solo lectura) |
| Rama medida | `main` en los tres repositorios |
| HEAD medidos | `Fron-Servitec`: `163cf4e9d0d055ffaa932dc70186d17554291760` · `Servitec-admin-front`: `da7b5c28b94abc8a0e9afc4c48490ad95babf544` · `Servitec-api`: `8366a31d1f2f7a724b063dafbe0a296d41fbe152` |
| Fecha de auditoría | 2026-12-15 |
| Documento que sustenta | [`../D-38-guia-instalacion.md`](../D-38-guia-instalacion.md) |
| Identificación del artefacto | **D-36** → [`../../D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada-identificacion.md`](../../D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada-identificacion.md) |
| Método | Lectura directa de archivos de los tres clones en los HEADs congelados (`docs/repos-finales.md` §1, auditoría 2026-12-15), contrastada con D-36. En la planificación el shell devolvió literalmente `Permission denied: shell`; no se ejecutaron comandos git ni hashes. Fechas, commits y conteos provienen de `docs/repos-finales.md` §1; las refs fueron verificadas por D-36. En la ejecución del 2026-12-15 se aplicó contingencia con `python -c` y comandos simples (§6). |
| Límites | No se abrieron `.env`; solo se nombran variables de `.env.example` / `.env` según `docs/repos-finales.md:25,33` y D-36 manifiesto:88. No se ejecutaron instalación, build, tests, API ni Render. No se copió código ni SQL. No se transcriben valores de `.env`, contraseñas, `JWT_SECRET`, `DEEPSEEK_API_KEY`, hashes BCrypt ni la contraseña demo. |

---

## 1. Método y límites

| Aspecto | Declaración |
| --- | --- |
| Rama de trabajo de este manifiesto | `entregable/D-38-guia-de-instalacion` (ServitecPI) |
| Repositorios medidos | `../repos-finales/Fron-Servitec`, `../repos-finales/Servitec-admin-front`, `../repos-finales/Servitec-api`, **solo lectura** en todo momento |
| Cómo se fijaron los HEAD | HEADs congelados de `docs/repos-finales.md:7-11` (auditoría 2026-12-15), verificados por D-36 en `.git/refs/heads/main` y `packed-refs` de cada clon |
| Operaciones **no** ejecutadas contra los repos finales | `fetch`, `pull`, `checkout`, `reset`, `clean`, `commit`, `merge`, `tag`, `push`, builds, arranque de servicios, `npm install`, `mvnw`, `tools/chat-eval` |
| Archivos **no** abiertos | Cualquier `.env` real (fronts, API) y el contenido de los valores de `.env.example`; solo se constató su existencia en la raíz y los nombres de claves según la auditoría |
| Archivos `.env.example` | Se listan **solo claves**, nunca valores (`docs/repos-finales.md:25,33`; D-36 manifiesto:88) |
| Valores excluidos por norma | Contraseñas, `JWT_SECRET`, `DEEPSEEK_API_KEY`, credenciales por defecto de `application.yml` / `application-test.yml`, hashes BCrypt, contraseña demo de semillas y cualquier valor de `.env` |
| Código, SQL o scripts copiados | **Ninguno**. De las migraciones solo se citan nombres de archivo, conteos y la descripción de `V5`; no se copia contenido SQL |
| Medición de líneas | Los rangos remiten a los archivos leídos de los clones en los HEADs congelados; las líneas de `application.yml` 15 y 36 y de `application-test.yml` 5 y 16, con posibles secretos o credenciales de desarrollo, no se transcriben |

---

## 2. Archivos, secciones y líneas

### 2.1 `Servitec-api` (`main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`)

| Archivo | Líneas / secciones verificadas | Pieza de la guía sustentada |
| --- | --- | --- |
| `README.md` | 3, 7–12 (Spring Boot 4.1 + Java 17; requisitos Java 17+ y PostgreSQL local `localhost:5432` con `CREATE DATABASE servitec;`); 14–34 (arranque local con `SPRING_FLYWAY_LOCATIONS=filesystem:./db/migrations`, PowerShell/bash e IntelliJ); 30 (puerto 8080); 36–47 (variables útiles); 49–56 (Flyway y `flyway:migrate`); 58–81 (Render con Docker, variables, Health Check Path, semillas `admin@servitec.pe`) | §1, §3.1, §3.2, §3.3, §4.1, §5, §6.1 |
| `pom.xml` | 10 (Spring Boot 4.1.0); 22 (`java.version` 17); 27–76 (dependencias); 85–93 (comentario heredado sobre `tools/db-setup`); 94–110 (`flyway-maven-plugin`) | §1, §3.2, §8-D1, §8-D6 |
| `src/main/resources/application.yml` | 4–8 (import opcional de `.env`); 9–15 (datasource con nombres de variables; defectos de usuario/contraseña no transcritos); 16–19 (`ddl-auto: update` en 18); 20–22 (Flyway habilitado, `filesystem:db/migrations` en 22); 24–28 (rate limit 20/min y 300/día); 29–34 (DeepSeek: clave vacía, modelo y URL por defecto); 35–37 (JWT, valor por defecto no transcrito, expiración 120 min); 38–39 (CORS por defecto); 41–42 (puerto 8080) | §3.1, §3.2, §3.3, §5, §7 |
| `src/test/resources/application-test.yml` | 1–12: 3 (base `servitec_test`), 8 (`ddl-auto: validate`), 12 (Flyway `filesystem:db/migrations`); líneas 5 y 16 no transcritas | §3.2, §4.4, §7 |
| `Dockerfile` | 5 (build `maven:3.9-eclipse-temurin-21`), 13 (`mvn -DskipTests package`), 16 (runtime `eclipse-temurin:21-jre`), 19–28 (copia `db/migrations`, `SPRING_FLYWAY_LOCATIONS=filesystem:/app/db/migrations` en 23, `SERVER_PORT=8080` y `EXPOSE 8080` en 24–25, `ENTRYPOINT` con `${PORT:-8080}` en 28) | §1, §6.1, §7, §8-D1, §8-D5 |
| `db/migrations/` | 9 `.sql` + `README.md`: `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `V5__chat_feedback.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql` | §3.2, §5 |
| `db/migrations/README.md` | 5 (ruta heredada `../../db/migrations`); 13–22 (tabla `V1`–`V4` + semillas, sin `V5`); 37 (credencial demo, no transcrita); 40–47 (consultas `psql` y conteos esperados 60/300/5) | §3.2, §7, §8-D4, §8-D5 |
| `db/migrations/V5__chat_feedback.sql` | 1–8 (`ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS feedback`, `feedback_comentario`, `feedback_en`; declara que `chat_messages` la crea Hibernate y no Flyway) | §3.2, §4.4, §7 |
| `src/main/java/com/servitec/model/ChatMessage.java` | 11–40 (entidad `chat_messages`, índice `idx_chat_messages_usuario (usuario_id, creado_en)` en 12–13, 8 campos en 17–40) | §3.2, §5, §7 |
| `src/main/java/com/servitec/controller/ChatController.java` | 44 (`POST /api/chat/mensaje`), 53 (rate limit), 56–61 (campos de respuesta), 71 (`/escalar`), 80 (`/feedback`), 94 (`/analytics`), 103/109 (historial), 124/133 (compatibilidad solo dueño) | §3.1, §5, §7 |
| `src/main/java/com/servitec/config/SecurityConfig.java` | 56–60 (`GET /api/productos` público; `/api/productos/admin` y mutaciones ADMIN) | §5 |
| `tools/chat-eval/README.md` | 8 (Node 18+), 9 (API viva y `DEEPSEEK_API_KEY`), 13–16 (uso), 18 (URL Render por defecto no verificada; línea 19 con credencial demo no transcrita), 21–27 (variables), 37–45 (7 casos), 50–52 (rate limit y diagnóstico `proveedor=local`) | §1, §4.4, §5, §7, §8 |

### 2.2 `Fron-Servitec` (`main @ 163cf4e9d0d055ffaa932dc70186d17554291760`)

| Archivo | Líneas / elementos verificados | Pieza de la guía sustentada |
| --- | --- | --- |
| `package.json` | 1–41; scripts `dev`, `build`, `lint`, `preview` en 6–11 (sin `test`); React 19 en 18/20; Vite 7 en 39; `@playwright/test` en 27 y eslint en 33 | §1, §3.3, §4.2, §4.4 |
| `vite.config.js` | 5–6 (comentario heredado sobre `apps/front` y `tools/db-setup`); 17–21 (`VITE_PORT` por defecto 5173 en 18, `strictPort: true` en 19–20) | §3.1, §3.3, §4.2, §7, §8-D6 |
| `src/servicios/api.js` | 7–18 (`baseURL = VITE_API_URL ?? http://localhost:8080` en 8; Bearer desde `localStorage` en 12–18) | §3.1, §3.3, §4.2, §7 |
| `src/componentes/header/Header.jsx` | 25 (`VITE_ADMIN_URL` con defecto de código `http://localhost:5174`) | §3.1 |
| README y plantilla | `README.md:1-12` (plantilla Vite sin instrucciones propias); `README_PRESENTACION.md` existe (no usado como pieza técnica) | §4.2, §6.2 |
| `.env` / `.env.example` | Existen versionados en la raíz; solo claves `VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT` según `docs/repos-finales.md:25` y D-36 manifiesto:88; no abiertos | §3.1 |
| `tests/users.test.ts` | Existe test Playwright; no hay `playwright.config.*` ni script `test` en `package.json` | §4.4, §8 |

### 2.3 `Servitec-admin-front` (`main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`)

| Archivo | Líneas / elementos verificados | Pieza de la guía sustentada |
| --- | --- | --- |
| `package.json` | 1–26; scripts `dev`, `build`, `lint` (`oxlint`), `preview` en 6–11 (sin `test`); React 19 en 14/15; Vite 8 en 24; `oxlint` en 23 | §1, §3.3, §4.3, §4.4 |
| `vite.config.js` | 5–6 (comentario heredado sobre `apps/admin` y `tools/db-setup`); 12–16 (`VITE_PORT` por defecto 5174 en 13, `strictPort: true` en 14–15) | §3.1, §3.3, §4.3, §7, §8-D6 |
| `src/servicios/api.js` | 5–13 (`baseURL = VITE_API_URL ?? http://localhost:8080` en 12; Bearer en 16–22); 24–45 (manejo de 401/403) | §3.1, §3.3, §4.3, §7 |
| README y plantilla | `README.md:1-16` (plantilla Vite sin instrucciones propias); sin tests | §4.3, §4.4, §6.2 |
| `.env` / `.env.example` | Existen versionados en la raíz; solo claves `VITE_API_URL`, `VITE_PORT` según `docs/repos-finales.md:33` y D-36 manifiesto:88; no abiertos | §3.1 |

### 2.4 Ausencias estructurales verificadas

- Raíz de cada repo sin `apps/`; `Servitec-api` sin `.env` ni `.env.example`, sin `render.yaml`, sin `tools/db-setup`, sin OpenAPI/Springdoc y sin `.github/workflows` (`docs/repos-finales.md:13,54`; listados de los tres clones).
- `Servitec-api` contiene `pom.xml`, `src/`, `db/migrations/`, `tools/chat-eval/`, `Dockerfile`, `mvnw`, `mvnw.cmd`, `README.md`.
- `db/migrations/README.md` y `README.md` de la API listan `V1`–`V4` sin `V5` (divergencia D4).

---

## 3. Inventario comando → sección fuente

Cada bloque de comandos de la guía y su procedencia exacta.

| # | Bloque de la guía | Comandos | Sección fuente |
| --- | --- | --- | --- |
| 1 | §2 — clonar y fijar cada commit | `git clone https://github.com/Yax-CalleCas/<repo>.git`, `cd <repo>`, `git checkout <SHA completo>`, `git rev-parse HEAD` (tres repos) | **D-36** §5, comprobación 2, con las URLs `.git` de su tabla inicial; HEADs de `docs/repos-finales.md:9-11` |
| 2 | §3.2 — crear base local | `CREATE DATABASE servitec;` | `Servitec-api/README.md:10-12` |
| 3 | §3.2 — migrar sin arrancar la API | `.\mvnw.cmd flyway:migrate "-Dflyway.url=…" "-Dflyway.user=…" "-Dflyway.password=…"` (marcadores, sin credenciales reales) | `Servitec-api/README.md:54-56`; `pom.xml:94-110` |
| 4 | §3.2 — verificación opcional de semilla | `psql -h localhost -U … -d servitec -c "select count(*) from …"` | `Servitec-api/db/migrations/README.md:42-46` |
| 5 | §4.1 — arranque API (PowerShell) | `cd Servitec-api`, `$env:SPRING_FLYWAY_LOCATIONS = "filesystem:./db/migrations"`, `.\mvnw.cmd spring-boot:run` | `Servitec-api/README.md:18-22` |
| 6 | §4.1 — arranque API (bash) | `export SPRING_FLYWAY_LOCATIONS=filesystem:./db/migrations`, `./mvnw spring-boot:run` | `Servitec-api/README.md:24-28` |
| 7 | §4.1 — alternativa IntelliJ (nota) | Definir `SPRING_FLYWAY_LOCATIONS=filesystem:./db/migrations` en *Run → Edit Configurations → Environment variables* | `Servitec-api/README.md:33-34` |
| 8 | §4.2 — front público | `cd Fron-Servitec`, `npm install`, `npm run dev` | Scripts `dev`/`build`/`lint`/`preview` en `Fron-Servitec/package.json:6-11`; puerto en `vite.config.js:17-21`; `npm install` es la instalación estándar de dependencias del `package.json` (el `README.md` es plantilla Vite, l.1–12) |
| 9 | §4.3 — panel admin | `cd Servitec-admin-front`, `npm install`, `npm run dev` | Scripts en `Servitec-admin-front/package.json:6-11`; puerto en `vite.config.js:12-16`; `npm install` según `package.json` (README plantilla, l.1–16) |
| 10 | §4.4 — pruebas backend | `.\mvnw.cmd test` / `./mvnw test` | Maven wrapper en `Servitec-api/README.md:7`; perfil test en `application-test.yml:1-12`; suite descrita en `docs/repos-finales.md:52` y D-36 manifiesto:85 |
| 11 | §4.4 — chat-eval (citado) | `cd tools/chat-eval`, `node chat-eval.mjs`; `API_URL=… node chat-eval.mjs` | `Servitec-api/tools/chat-eval/README.md:13-16,31-33` |

Los comandos de `tools/db-setup`, `npm run setup`, `db:create`, `db:migrate`, `db:verify`, `db:reset`, `dev-env.ps1` y el flujo del monorepo **no se usan como estado actual**; quedan solo en el anexo histórico §Anexo.

---

## 4. Nombres de variables (sin valores)

Solo claves. Ningún valor, ningún fragmento de valor. Los únicos valores públicos que la guía muestra son puertos, URLs `localhost`, el modelo/URL por defecto de DeepSeek y los defectos públicos de puertos/URLs.

- **`Servitec-api` (`application.yml`, entorno o `.env` local opcional)**: `SERVER_PORT`, `SPRING_DATASOURCE_URL`, `SPRING_DATASOURCE_USERNAME`, `SPRING_DATASOURCE_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `SPRING_FLYWAY_LOCATIONS`, `JWT_SECRET`, `CORS_ALLOWED_ORIGINS`, `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `CHAT_RATE_LIMIT_PER_MINUTE`, `CHAT_RATE_LIMIT_PER_DAY`.
- **`Fron-Servitec` (`.env` / `.env.example` versionados)**: `VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT`.
- **`Servitec-admin-front` (`.env` / `.env.example` versionados)**: `VITE_API_URL`, `VITE_PORT`.
- **`Servitec-api/tools/chat-eval` (`README.md:21-27`)**: `API_URL`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`, `CLIENTE_EMAIL`, `CLIENTE_PASSWORD`.
- **Configuración de test (`application-test.yml`)**: `SPRING_DATASOURCE_URL`, `SPRING_DATASOURCE_USERNAME`, `SPRING_FLYWAY_LOCATIONS` (nombres citados; valores de credenciales de test no transcritos).

Los `.env` de los fronts no se abrieron; las claves se toman de `docs/repos-finales.md:25,33` y D-36 manifiesto:88. `Servitec-api` no tiene `.env` ni `.env.example` versionados en la raíz.

---

## 5. Divergencias y ausencias declaradas

| # | Pieza | Estado | Fuente que lo intentó |
| --- | --- | --- | --- |
| D1 | Versión de Java | `pom.xml:22` y `README.md:3,7` dicen **Java 17+**; `Dockerfile:5,16` compila y ejecuta con **Temurin 21**. Atribuida por fuente, sin reconciliar | `Servitec-api/pom.xml:22`; `README.md:3,7`; `Dockerfile:5,16` |
| D2 | PostgreSQL | Versión **No consta** en los repos finales; solo `localhost:5432` y `CREATE DATABASE servitec;`. El dato 18/13+ es histórico del monorepo | `README.md:8-12`; anexo histórico |
| D3 | Node | Versión mínima **No consta** en `package.json` de los fronts; `tools/chat-eval/README.md:8` pide Node 18+. El dato 20+/24 es histórico | `package.json` de ambos fronts; `tools/chat-eval/README.md:8` |
| D4 | Migraciones listadas | `README.md:51,77` y `db/migrations/README.md:13-22` listan `V1`–`V4` sin `V5`; prevalece la carpeta (`V5__chat_feedback.sql`) | `Servitec-api/README.md`; `db/migrations/README.md`; carpeta `db/migrations/` |
| D5 | Ruta Flyway | `db/migrations/README.md:5` dice `filesystem:../../db/migrations` (heredada); `application.yml:22` dice `filesystem:db/migrations`; `README.md:20,26` dice `filesystem:./db/migrations`; `Dockerfile:23` dice `filesystem:/app/db/migrations` | archivos citados |
| D6 | Comentarios heredados | `pom.xml:85-93` y `vite.config.js:5-6` de ambos fronts mencionan `tools/db-setup` o `apps/*`, que no existen en los repos finales | `pom.xml`; `vite.config.js` de ambos fronts |
| A1 | `tools/db-setup` | **No existe** en los tres repos finales; solo comentarios heredados | listados de los tres clones; D-36 manifiesto:95 |
| A2 | `render.yaml` / blueprint | **No existe** en los repos finales; despliegue API documentado en `README.md:58-81` y `Dockerfile` | `docs/repos-finales.md:54`; listado de `Servitec-api` |
| A3 | CI | **No existe** `.github/workflows` en los tres repos; **D-41** sigue propuesto | `docs/repos-finales.md:13,64` |
| A4 | OpenAPI / Springdoc | **No constan** en `Servitec-api` | `docs/repos-finales.md:54`; `pom.xml:27-76` |
| A5 | `docs/specs/07-install-guide.md` | **No consta** en los repos finales | listados; D-36 |
| A6 | Endpoint salud / actuator | **No consta**; solo *Health Check Path* `/api/productos` | `Servitec-api/README.md:75` |
| A7 | Licencia / visibilidad / SO / desinstalación | **No consta** | D-36; archivos de los repos finales |
| A8 | Maven como herramienta | **No consta**; se usa el wrapper `mvnw` / `mvnw.cmd` | `README.md:7` |
| A9 | Versión PostgreSQL / Node de fronts | **No consta** | `README.md:8`; `package.json` de fronts |
| A10 | Despliegue de fronts | **No consta** procedimiento en los repos finales; READMEs plantilla y scripts `build` de Vite | READMEs; `package.json` de ambos fronts |
| A11 | URL Render de `chat-eval` | `https://servitec-api-9ak9.onrender.com` **no verificada**; script no ejecutado | `tools/chat-eval/README.md:18`; `docs/repos-finales.md:53` |
| A12 | Resultados de tests | **No ejecutados** en la auditoría; 17 métodos en 4 clases; Playwright del front sin script/config; admin sin tests | `docs/repos-finales.md:24,52,63`; D-36 manifiesto:85,96 |
| A13 | Procedimiento manual rol/bases test | **No consta**; solo base `servitec_test` declarada | `application-test.yml:3` |
| A14 | Secretos y demo | No se transcriben `.env`, credenciales de desarrollo, `JWT_SECRET`, `DEEPSEEK_API_KEY`, hashes BCrypt ni contraseña demo; `@servitec.pe` visible por diseño | `AGENTS.md`; `docs/repos-finales.md:73-74` |

---

## 6. Comprobaciones hechas y no hechas

**Hechas (solo lectura):**

1. Lectura directa de los archivos citados de `Fron-Servitec`, `Servitec-admin-front` y `Servitec-api` en los HEADs congelados de `docs/repos-finales.md` §1.
2. Contraste de líneas de `README.md`, `pom.xml`, `Dockerfile`, `application.yml`, `application-test.yml`, `db/migrations/README.md`, `V5__chat_feedback.sql`, `ChatMessage.java`, `ChatController.java`, `SecurityConfig.java`, `tools/chat-eval/README.md`, `package.json`, `vite.config.js`, `src/servicios/api.js` y `Header.jsx`.
3. Verificación de existencia de `.env` y `.env.example` en la raíz de ambos fronts y de ausencia de `.env` / `.env.example` en `Servitec-api`; valores de `.env` **no** abiertos.
4. Inventario de `db/migrations/` (9 `.sql` + `README.md`).
5. Verificación de remisiones D-30, D-34, D-36 y `docs/repos-finales.md` en ServitecPI.

**No hechas (explícito):**

- En la **planificación** el shell devolvió literalmente `Permission denied: shell`; no se ejecutaron comandos `git` ni medición de hashes en esa sesión.
- En la **ejecución del 2026-12-15** un comando compuesto (`ls ... && ...`) devolvió literalmente `Permission denied: shell`; se aplicó la contingencia con comandos simples y `python -c` para validar JSON, regenerar `index.html`/fichas y verificar el diff. No se afirmó como ejecutado ningún paso no realizado; el detalle real se consigna en el reporte al orquestador.
- **No** se ejecutó instalación, build del sistema, `npm install`, `mvnw`, `tools/chat-eval` ni arranque de servicios.
- **No** se ejecutaron tests del backend ni de los fronts; no se afirma resultado.
- **No** se abrió ningún `.env` real ni se transcribieron valores de `.env.example`, `JWT_SECRET`, `DEEPSEEK_API_KEY`, credenciales por defecto, BCrypt ni contraseña demo.
- **No** se copió código Java/JavaScript, SQL, YAML de configuración ni fragmentos de scripts.
- **No** se abrieron URLs de Render ni se comprobó despliegue real.
- **No** se capturaron pantallas: la guía no aporta evidencia de ejecución.

---

## 7. Hashes

- D-38 no copia binarios ni pares fuente=destino dentro del entregable: no hay hashes de artefactos que recalcular.
- SHA-256 auditado de `Servitec-api/db/migrations/V5__chat_feedback.sql`, **atribuido** a `docs/repos-finales.md:49` y confirmado en D-33 §2: `c00db92d186d7acc3a84c2baf1924205d533a06c66e8b8a19cdb40ff3518dc76`. No se recalcularon otros hashes en esta ejecución ni se inventan valores adicionales.
- No se añaden manifiestos de hashes nuevos, `_evidencias/` ni capturas.

---

## Anexo histórico — Manifiesto 2026-12-10 (monorepo legado)

> **Procedencia histórica — monorepo legado; no describe el estado actual.** Se conserva íntegro el manifiesto de la auditoría 2026-12-10 del monorepo `DevJuanP/SERVITEC-Monorepo` (`main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`; `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`), incluidos `tools/db-setup`, `render.yaml` y `.env.example` de la raíz, como registro de procedencia. No es el procedimiento vigente ni la fuente del estado actual; la auditoría vigente es la 2026-12-15 de la parte superior.

# D-38 — Manifiesto de fuentes de la guía de instalación

> **Actualización 2026-12-10 (reauditoría).** La rama de entrega es `main` @ `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` y el asistente usa DeepSeek como único proveedor (se eliminaron Gemini y Watson). Las listas de variables y las referencias de línea del cuerpo de este manifiesto corresponden a la auditoría anterior y se conservan como registro; la guía D-38 ya refleja la configuración vigente.

| Objeto medido | Valor |
| --- | --- |
| Repositorio medido | `../SERVITEC-Monorepo` (repo hermano, **solo lectura**) |
| Rama medida | `main` |
| HEAD medido | `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` |
| Fecha de medición | 2026-12-10 |
| Método | Lectura directa de archivos + git CLI (reauditoría 2026-12-10) |
| Documento que sustenta | [`../D-38-guia-instalacion.md`](../D-38-guia-instalacion.md) |
| Identificación del artefacto | **D-36** → [`../../D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada-identificacion.md`](../../D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada-identificacion.md) |

---

## 1. Método y límites

| Aspecto | Declaración |
| --- | --- |
| Rama de trabajo de este manifiesto | `entregable/D-38-guia-de-instalacion` (ServitecPI) |
| Repositorio medido | `../SERVITEC-Monorepo`, **solo lectura** en todo momento |
| Cómo se fijó el HEAD | Git CLI sobre el monorepo **no disponible** en la sesión; fallback declarado (el mismo de D-36): lectura de `../SERVITEC-Monorepo/.git/HEAD` → `ref: refs/heads/feat/paul-cambios` y de `.git/refs/heads/feat/paul-cambios` → `824491c8c928f526c32a1a9c910139a267b8b7b9` |
| Operaciones **no** ejecutadas contra el monorepo | `fetch`, `pull`, `checkout`, `reset`, `clean`, `commit`, `merge`, `tag`, `push`, builds, arranque de servicios, `npm install`, `npm run setup`, `mvnw` |
| Archivos **no** abiertos | Cualquier `.env` real (raíz, `apps/front`, `apps/admin`, `tools/db-setup`), `dev-env.ps1`, `dev-env.sh`, `*.bak` y scripts de `tools/db-setup/src/` |
| Archivos `.env.example` | Abiertos **solo por nombre de variable**: se listan claves, nunca valores |
| Valores excluidos por norma | Contraseñas, `JWT_SECRET`, API keys, contraseña semilla de desarrollo citada en db-setup §«Después del setup», las URLs de servicios de Render de `render.yaml` y cualquier valor tras `=` de una variable secreta |
| Código, SQL o scripts copiados | **Ninguno**. De las migraciones solo se citan nombres de archivo; de `db-setup/src/*.mjs` no se transcribe nada |
| Medición de líneas | Los rangos son los del archivo leído íntegro en esta sesión (README raíz: 294 líneas; `tools/db-setup/README.md`: 253 líneas) |

---

## 2. Archivos, secciones y líneas

### 2.1 `README.md` (raíz del monorepo)

| Sección | Líneas | Pieza de la guía sustentada |
| --- | --- | --- |
| «Estructura» | 7–26 | Mapa de `apps/*`, `db/migrations`, `tools/db-setup` (§3.2, §4) |
| «Stack» | 28–38 | Spring Boot 4.1.x / Java 21 / Maven; React 19 + Vite; PostgreSQL 18; Flyway (§1.1) |
| «Estado actual» | 40–48 | Estado declarado; línea 45: `V1`–`V4` + `R__01`–`R__04` (§3.2) |
| «Requisitos previos» | 50–55 | Node 20+ (rec. 24) + npm (52); JDK 21 con nota JDK 17 (53); PostgreSQL 18 (54); Git (55) (§1.1) |
| «0. Camino automatizado (recomendado)» | 59–80 | Bloque de setup (64–69) y carga de entorno + arranque (73–77) (§3.2, §4.1) |
| «1. Variables de entorno» | 82–131 | Copia del `.env.example` (84–89); bloque-ejemplo **no reproducido** (91–108); nota de puertos configurables (110–116); `spring.config.import` del `.env` (119–122); advertencia de seguridad del `.env` versionado (124–126); «en otra máquina» (128–131) (§3.1) |
| «2. Levantar el backend» | 133–156 | JDK 21 + PostgreSQL + puerto por defecto (135–136); arranque (138–142); puerto alterno (144–148); pruebas con `servitec_test` (150–156) (§4.1, §4.4) |
| «3. Levantar el front público» | 158–165 | Comandos de `apps/front` y puerto 5173 (§4.2) |
| «4. Panel de administración» | 167–176 | Comandos de `apps/admin` y puerto 5174 (§4.3) |
| «5. URLs finales (valores por defecto)» | 178–185 | Tabla servicio → URL → variable (§3.3, §5) |
| «Despliegue en Render» | 187–251 | Tabla de 4 recursos (192–197); pasos 1–4 (202–216), incluido `SPRING_FLYWAY_LOCATIONS` (215); variables del blueprint (218–229); proveedor de IA y tabla de DeepSeek (231–244); limitaciones del plan gratuito (246–251) (§6) |
| «Documentación» | 253–267 | Línea 263: `docs/specs/07-install-guide.md` declarado; ausencia del archivo (§3.2, §8) |
| «Convenciones» | 280–283 | Contexto del repo (no se usa como pieza técnica) |

### 2.2 `tools/db-setup/README.md`

| Sección | Líneas | Pieza de la guía sustentada |
| --- | --- | --- |
| «Qué hace» | 11–18 | Tabla de 4 pasos del flujo automatizado (§3.2) |
| «Puertos: un solo lugar» | 20–36 | Propagación `API_PORT`/`FRONT_PORT`/`ADMIN_PORT` → `SERVER_PORT`/`VITE_PORT`/`VITE_API_URL`/`VITE_ADMIN_URL`/`CORS_ALLOWED_ORIGINS`; defectos 8080/5173/5174 (§3.1, §3.3) |
| «Detalles de diseño» | 38–47 | Por qué no ejecuta los `.sql` y error `Found non-empty schema but no schema history table` (§3.2) |
| «Requisitos» | 49–55 | Node 20+ y npm (51); PostgreSQL 18 documentado / 13+ funciona (52); JDK 21 y aviso de otro JDK (53); credenciales de superusuario (54–55) (§1.1, §1.2) |
| «Uso» | 57–68 | Copia de `tools/db-setup/.env.example`, `npm install`, `npm run setup` (§3.2) |
| «Alternativa sin instalar dependencias» | 70–74 | Invocación directa del CLI (§3.2, inventario §3) |
| «Comandos» | 76–84 | `setup`, `db:create`, `db:migrate`, `db:verify`, `db:reset` y aviso de borrado (§3.2) |
| «Opciones» | 86–104 | `--only-create`, `--skip-create`, `--skip-migrate`, `--skip-env-files`, `--verify`, `--reset`, `--yes`, `--help`; paso de opciones con `--` (§3.2) |
| «Archivos que genera» | 106–124 | `.env` raíz, `dev-env.ps1`, `dev-env.sh`, `apps/front/.env`, `apps/admin/.env`; `dev-env.ps1` necesario porque Spring Boot no lee `.env` (123–124) (§3.1) |
| «Otra máquina» | 126–193 | «el origen de verdad es `tools/db-setup/.env`» (149–150); tabla del único archivo a editar (131–150); pasos en máquina nueva (152–166); sin contraseña de superusuario → `db:migrate`/`db:verify` (168–176); colaboración (178–193) (§3.1, §3.2) |
| «Después del setup» | 195–215 | Carga de `dev-env.ps1` y arranque de las tres apps (197–202); reasignación a `servitec_test` antes de `mvnw test` (204–212). Línea 214 (credenciales de la semilla) **no se transcribe** por norma de la cola |
| «Estructura» | 217–232 | Nombres de archivos de `tools/db-setup` (no se abre ninguno) |
| «Por qué Flyway y no el SQL directo» | 234–241 | Plugin `flyway-maven-plugin` sin fase enlazada; migrar sin arrancar la API (§3.2) |
| «Problemas frecuentes» | 243–253 | Las 7 filas de la tabla síntoma → causa/solución (§7) |

### 2.3 Contraste de puertos y nombres (lectura acotada)

| Archivo | Línea / elemento | Uso |
| --- | --- | --- |
| `apps/api/src/main/resources/application.yml` | 13 (`url` con `${DB_HOST:localhost}`, `${DB_PORT:5432}`, `${DB_NAME:servitec}`), 22 (`SPRING_FLYWAY_LOCATIONS` local), 28 (`CHAT_PROVIDER` por defecto), 36 (`DEEPSEEK_URL` por defecto), 48 (`CORS_ALLOWED_ORIGINS` por defecto), 51 (`server.port` vía `SERVER_PORT`, defecto 8080) | Defectos públicos de §3.1 y §3.3. **No** se transcriben los defectos de usuario/contraseña/`JWT_SECRET` (líneas 14, 15 y 45) |
| `apps/api/Dockerfile` | 21 | `SPRING_FLYWAY_LOCATIONS` en Render/Docker (§3.1) |
| `apps/front/vite.config.js` | 18 (`VITE_PORT`, defecto 5173), 19–20 (`strictPort`) | §3.1, §3.3 y fila de puerto ocupado en §7 |
| `apps/admin/vite.config.js` | 13 (`VITE_PORT`, defecto 5174), 14–15 (`strictPort`) | §3.1, §3.3 y §7 |
| `render.yaml` | 8–14 (`databases`), 17–24 (`type`, `runtime`, `dockerContext`, `dockerfilePath`, `healthCheckPath`), 27–65 (claves `DB_*`, `JWT_SECRET` con `generateValue`, `CHAT_PROVIDER`, `GEMINI_MODEL`, `GEMINI_API_KEY` con `sync: false`, `CORS_ALLOWED_ORIGINS`, `JAVA_TOOL_OPTIONS`), 68–81 y 88–99 (`runtime: static`, `rootDir`, `NODE_VERSION`, `VITE_API_URL`, `VITE_ADMIN_URL`) | §6.1–§6.3 **solo nombres, tipos, carpetas y política de origen**. No se transcriben las URLs de servicios de Render (líneas 62, 79, 81, 99) |
| `.env.example` (raíz) | 20 claves (12–49) | Lista de nombres en §4 de este manifiesto |
| `tools/db-setup/.env.example` | 19 claves (12–55) | Lista de nombres en §4 de este manifiesto |
| `apps/front/.env.example` | 3 claves | Lista de nombres en §4 |
| `apps/admin/.env.example` | 2 claves | Lista de nombres en §4 |
| `db/migrations/` | 8 `*.sql` + `README.md` | Solo inventario de nombres (§3.2); ningún contenido SQL leído ni copiado |

---

## 3. Inventario comando → sección fuente

Cada bloque de comandos de la guía y su procedencia exacta. Ningún comando es de elaboración propia.

| # | Bloque de la guía | Comandos | Sección fuente |
| --- | --- | --- | --- |
| 1 | §2 — clonar y fijar el commit | `git clone …`, `cd SERVITEC-Monorepo`, `git checkout <SHA>`, `git rev-parse HEAD` | **D-36** §5, comprobación 2 (con la URL de clonación de su tabla inicial) |
| 2 | §3.2 — setup automatizado | `copy tools\db-setup\.env.example tools\db-setup\.env`, `cd tools\db-setup`, `npm install`, `npm run setup` | `README.md` l.64–69; `tools/db-setup/README.md` §«Uso» l.59–68 |
| 3 | §3.2 — comandos | `npm run setup`, `npm run db:create`, `npm run db:migrate`, `npm run db:verify`, `npm run db:reset` | `tools/db-setup/README.md` §«Comandos» l.78–84 |
| 4 | §3.2 — opciones | `--only-create`, `--skip-create`, `--skip-migrate`, `--skip-env-files`, `--verify`, `--reset`, `--yes`, `--help`; `npm run setup -- --skip-create`; `npm run setup -- --reset --yes` | `tools/db-setup/README.md` §«Opciones» l.88–104 |
| 5 | §3.2 — camino manual | `npm run db:migrate`, `npm run db:verify` | `tools/db-setup/README.md` §«Si no tienes la contraseña del superusuario» l.173–176 |
| 6 | §4 — arranque resumido | `. .\dev-env.ps1`; `cd apps/api; .\mvnw.cmd spring-boot:run`; `cd apps/front; npm run dev`; `cd apps/admin; npm run dev` | `tools/db-setup/README.md` §«Después del setup» l.197–202 |
| 7 | §4.1 — backend | `. .\dev-env.ps1`, `cd apps/api`, `.\mvnw.cmd spring-boot:run` | `README.md` §«0» l.73–77 |
| 8 | §4.1 — variante con `JAVA_HOME` | `$env:JAVA_HOME = "C:\Program Files\Java\jdk-21"`, `cd apps/api`, `.\mvnw.cmd spring-boot:run` | `README.md` §«2» l.138–142 (ruta del ejemplo etiquetada «ajustar a tu máquina») |
| 9 | §4.1 — puerto alterno | `$env:SERVER_PORT = "8092"` | `README.md` §«2» l.146–148 |
| 10 | §4.2 — front | `cd apps/front`, `copy .env.example .env`, `npm install`, `npm run dev` | `README.md` §«3» l.160–165 |
| 11 | §4.3 — admin | `cd apps/admin`, `copy .env.example .env`, `npm install`, `npm run dev` | `README.md` §«4» l.171–176 |
| 12 | §4.4 — pruebas | `$env:SPRING_DATASOURCE_URL = "jdbc:postgresql://localhost:5432/servitec_test"`, `.\mvnw.cmd test` | `README.md` §«2» l.153–155; `tools/db-setup/README.md` §«Después del setup» l.209–212 |
| 13 | §5 — verificación de BD | `npm run db:verify` | `tools/db-setup/README.md` §«Comandos» l.83; §«Qué hace» l.18 |

Comandos de la fuente **deliberadamente no reproducidos**: `node tools/db-setup/src/index.mjs` (alternativa del §«Uso», no necesaria para instalar), `git update-index --skip-worktree …` (§«Colaboración», operación de mantenimiento de los `.env` versionados) y las invocaciones internas de `mvnw` del script (diseño, no instrucción al lector).

---

## 4. Nombres de variables (sin valores)

Solo claves. Ningún valor, ningún fragmento de valor.

- **`.env.example` de la raíz**: `SERVER_PORT`, `VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT`, `SPRING_DATASOURCE_URL`, `SPRING_DATASOURCE_USERNAME`, `SPRING_DATASOURCE_PASSWORD`, `JWT_SECRET`, `CORS_ALLOWED_ORIGINS`, `CHAT_PROVIDER`, `GEMINI_API_KEY`, `GEMINI_MODEL`, `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `WATSON_API_KEY`, `WATSON_URL`, `WATSON_ASSISTANT_ID`, `WATSON_ENVIRONMENT_ID`, `WATSON_VERSION`.
- **`tools/db-setup/.env.example`**: `PGHOST`, `PGPORT`, `PGSUPERUSER`, `PGSUPERPASSWORD`, `DB_NAME`, `DB_TEST_NAME`, `APP_DB_USER`, `APP_DB_PASSWORD`, `API_PORT`, `FRONT_PORT`, `ADMIN_PORT`, `VITE_API_URL`, `VITE_ADMIN_URL`, `CORS_ALLOWED_ORIGINS`, `JWT_SECRET`, `SPRING_FLYWAY_LOCATIONS`, `CHAT_PROVIDER`, `GEMINI_API_KEY`, `GEMINI_MODEL`.
- **`apps/front/.env.example`**: `VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT`.
- **`apps/admin/.env.example`**: `VITE_API_URL`, `VITE_PORT`.
- **`application.yml` (solo lectura de defaults públicos)**: `SERVER_PORT`, `SPRING_DATASOURCE_URL`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `SPRING_FLYWAY_LOCATIONS`, `CHAT_PROVIDER`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `CORS_ALLOWED_ORIGINS`.
- **`render.yaml` (claves)**: `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `JWT_SECRET`, `CHAT_PROVIDER`, `GEMINI_MODEL`, `GEMINI_API_KEY`, `CORS_ALLOWED_ORIGINS`, `JAVA_TOOL_OPTIONS`, `NODE_VERSION`, `VITE_API_URL`, `VITE_ADMIN_URL`.

La guía muestra una selección de estos nombres (§3.1) con su función, sin transcribir valores distintos de puertos y URLs `localhost` públicas.

---

## 5. Divergencias y ausencias declaradas

| # | Pieza | Estado | Fuente que lo intentó |
| --- | --- | --- | --- |
| V1 | Versión de Java | `README.md` dice JDK 21 (el equipo usa JDK 17); la infografía del capítulo 4 dice «Java 17+». **Atribuida por fuente, sin reconciliar** (ya declarada en D-30 §8.3-D1) | `README.md` l.53; D-30 §8.3 |
| V2 | PostgreSQL | `README.md` exige 18; `tools/db-setup/README.md` matiza «18 documentado; 13+ funciona» | ambos README |
| V3 | Node | `README.md` pide 20+ (recomendado 24); `render.yaml` fija `NODE_VERSION` en 22.12.0 para los static sites | ambos |
| A1 | `docs/specs/07-install-guide.md` | Citado por `README.md` l.263 y `db-setup` l.170, pero **no existe** en el checkout `824491c…` (verificado además en D-36 §7 y su manifiesto §5.2). Procedimiento manual completo de creación de rol/bases: **No consta** | ambos README |
| A2 | Endpoint local de salud / actuator | **No consta**. El único health check documentado es `healthCheckPath: /api/productos` de `render.yaml` (Render) | `render.yaml` l.24 |
| A3 | Sistemas operativos soportados | **No consta**. Solo constan ejemplos PowerShell y la variante bash de `dev-env.sh` | ambos README |
| A4 | Licencia | **No consta** (D-36 §7) | D-36 |
| A5 | Desinstalación | **No consta** en las fuentes ni en el contenido JSON del entregable; no se inventan pasos | JSON D-38 |
| A6 | Instalación de Maven como herramienta | **No consta**. Se usa el wrapper `mvnw`/`mvnw.cmd` | `README.md` |
| A7 | Contraseña semilla de desarrollo | Existe en `db-setup` §«Después del setup» l.214; **no se transcribe** por la norma de cero secretos de la cola | `tools/db-setup/README.md` |

---

## 6. Comprobaciones hechas y no hechas

**Hechas (solo lectura):**

1. HEAD y rama del monorepo por fallback `.git`: `feat/paul-cambios` @ `824491c8c928f526c32a1a9c910139a267b8b7b9`.
2. Lectura íntegra de `README.md` (294 líneas) y `tools/db-setup/README.md` (253 líneas).
3. Contraste de puertos por defecto en `application.yml` (13, 51), `apps/front/vite.config.js` (18), `apps/admin/vite.config.js` (13), `render.yaml` (24, 75–76, 96–97).
4. Lectura por clave de los cuatro `.env.example` (solo nombres).
5. Inventario de `db/migrations/` (8 `*.sql` + `README.md`), sin abrir el contenido SQL.
6. Verificación de que las remisiones D-30, D-34 y D-36 existen en ServitecPI.
7. Relectura final de `.git/refs/heads/feat/paul-cambios` para confirmar que el SHA no cambió y que no hubo escrituras.

**No hechas (explícito):**

- **No** se ejecutó la instalación ni ningún paso de la guía (ni `git clone`, ni `npm install`, ni `npm run setup`, ni `mvnw`, ni arranque de servicios).
- **No** se ejecutó build alguno del monorepo ni de este repo como parte de la instalación.
- **No** se abrió ningún `.env` real, `dev-env.*`, `*.bak` ni script de `tools/db-setup/src/`.
- **No** se copió código Java/JavaScript, SQL, YAML de configuración ni fragmentos de scripts.
- **No** se abrieron las URLs de servicios de Render ni se comprobó el despliegue real en Render.
- **No** se capturaron pantallas: la guía no aporta evidencia de ejecución (ver §5 de la guía y las desviaciones de la spec).
