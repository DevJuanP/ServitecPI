# D-38 — Guía de instalación de SERVITEC

| Campo | Valor |
| --- | --- |
| Entregable | **D-38 · Guía de instalación** |
| Bloque / momento | Bloque 3 — Entregables técnicos · **Final** |
| Proyecto / curso | SERVITEC · Proyecto Integrador 02423 |
| Contenido (JSON) | Requisitos, configuración, despliegue y solución de problemas |
| Artefacto instalado | Sistema SERVITEC en tres repositorios independientes: `Fron-Servitec` (portal público), `Servitec-admin-front` (panel de administración) y `Servitec-api` (API REST + migraciones) |
| Rama de entrega | `main` en los tres repositorios |
| HEAD auditados | `Fron-Servitec`: `163cf4e9d0d055ffaa932dc70186d17554291760` · `Servitec-admin-front`: `da7b5c28b94abc8a0e9afc4c48490ad95babf544` · `Servitec-api`: `8366a31d1f2f7a724b063dafbe0a296d41fbe152` |
| Versión exacta en el navegador | `https://github.com/Yax-CalleCas/Fron-Servitec/tree/163cf4e9d0d055ffaa932dc70186d17554291760` · `https://github.com/Yax-CalleCas/Servitec-admin-front/tree/da7b5c28b94abc8a0e9afc4c48490ad95babf544` · `https://github.com/Yax-CalleCas/Servitec-api/tree/8366a31d1f2f7a724b063dafbe0a296d41fbe152` |
| Identificación completa | **D-36** → [`D-36-aplicacion-desarrollada-identificacion.md`](../D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada-identificacion.md) |
| Fuentes de esta guía | Archivos de los tres repositorios finales en esos HEADs (`README.md`, `application.yml`, `application-test.yml`, `Dockerfile`, `pom.xml`, `db/migrations/`, `package.json`, `vite.config.js`, `src/servicios/api.js`) y `docs/repos-finales.md` (auditoría 2026-12-15) |
| Fecha de auditoría | 2026-12-15 |
| Remisiones | **D-30** (arquitectura y puertos) · **D-34** (32 operaciones / contrato API) · **D-36** (identificación) |
| Trazabilidad de fuentes | [`_fuentes/D-38-manifiesto-fuentes.md`](_fuentes/D-38-manifiesto-fuentes.md) |

> **Advertencia de secretos.** Esta guía **no contiene** valores de contraseñas, de `JWT_SECRET`, de `DEEPSEEK_API_KEY`, de hashes BCrypt ni de `.env`. Los fronts `Fron-Servitec` y `Servitec-admin-front` tienen `.env` y `.env.example` versionados en su raíz, pero solo con claves locales `VITE_*` (se nombran en §3.1, sin transcribir valores). `Servitec-api` **no** tiene `.env` ni `.env.example` versionados en la raíz: puede importar un `.env` local opcional en la raíz (`application.yml:4-8`) y también lee variables de entorno de la terminal o del servicio. No copies ni versiones secretos: define tus propios valores en tu `.env` local (sin versionarlo) y en el dashboard de Render para producción. De los defectos solo se reproducen puertos, URLs `localhost`, modelo y URL de DeepSeek, que son públicos; los valores por defecto de credenciales de desarrollo no se transcriben.

Los comandos se transcriben **tal como constan** en la fuente (PowerShell o bash, según se indique), con la sección citada al pie de cada bloque. Esta guía no aporta capturas ni evidencia de ejecución: describe el procedimiento documentado, no una instalación realizada por el autor.

---

## 1. Requisitos

### 1.1 Versiones exigidas por la fuente

| Requisito | Versión según la fuente | Fuente | Nota / atribución |
| --- | --- | --- | --- |
| **Node.js** + **npm** | Versión mínima **No consta** en los `package.json` de los fronts | `Fron-Servitec/package.json:1-41`; `Servitec-admin-front/package.json:1-26` | Se requiere Node/npm para instalar y ejecutar los fronts (`scripts` en `package.json:6-10` de ambos). Aparte, `tools/chat-eval/chat-eval.mjs` pide **Node 18+** (`tools/chat-eval/README.md:8`). Dato histórico del monorepo (Node 20+): §9 |
| **JDK** | **Java 17+** | `Servitec-api/README.md:3,7`; `Servitec-api/pom.xml:22` (`<java.version>17</java.version>`) | El `pom.xml` declara Spring Boot `4.1.0` (`pom.xml:10`). El `Dockerfile` compila con `maven:3.9-eclipse-temurin-21` (`:5`) y ejecuta con `eclipse-temurin:21-jre` (`:16`) solo para la imagen Docker/Render. Divergencia D1 (§8), sin reconciliar |
| **Maven** | No se instala como herramienta: el repo incluye Maven wrapper (`mvnw` / `mvnw.cmd`) | `Servitec-api/README.md:7` | **Instalación de Maven como herramienta: No consta**; se usa el wrapper desde la raíz de `Servitec-api` |
| **PostgreSQL** | Versión **No consta**; debe estar corriendo en `localhost:5432` con la base creada | `Servitec-api/README.md:8-12`; `Servitec-api/src/test/resources/application-test.yml:3` | Solo consta `CREATE DATABASE servitec;` (`README.md:10-12`) y la base de test `servitec_test` (`application-test.yml:3`). El procedimiento manual de creación de rol/bases/test **No consta**. Dato histórico 18/13+: §9 |
| **Git** | Sin versión mínima declarada | — | Se usa en §2 para clonar y fijar cada commit; versión mínima: **No consta** |
| **Docker** | Solo necesario para construir o ejecutar la imagen de la API | `Servitec-api/Dockerfile:5-28` | No es requisito para el arranque local con `mvnw`; el despliegue Docker/Render está documentado en `Servitec-api/README.md:58-81` |
| **Credenciales de PostgreSQL** | Sin valor en esta guía | `Servitec-api/src/main/resources/application.yml:14-15`; `README.md:41,69` | Se configuran con `SPRING_DATASOURCE_USERNAME` / `_PASSWORD` o `DB_USER` / `DB_PASSWORD`; los defectos de desarrollo no se transcriben. No hay `tools/db-setup` ni superusuario documentado en los repos finales |

### 1.2 Comprobación previa

Antes de empezar, verifica en tu máquina:

- [ ] **JDK 17+** instalado y accesible por `mvnw` / `mvnw.cmd` (`Servitec-api/README.md:7`; `pom.xml:22`). El JDK 21 solo es necesario dentro de la imagen Docker (`Dockerfile:5,16`).
- [ ] **Node.js y npm** disponibles en el `PATH` para los fronts (`package.json` de ambos); versión mínima de los fronts: **No consta**. Para `tools/chat-eval`: Node 18+ (`tools/chat-eval/README.md:8`).
- [ ] **Git** instalado, para clonar los tres repositorios (§2).
- [ ] **PostgreSQL corriendo** y accesible en `localhost:5432` —o configurado con `SPRING_DATASOURCE_URL` o `DB_HOST`/`DB_PORT`/`DB_NAME` (`application.yml:13`; `README.md:8`)— con la base `servitec` creada (`README.md:10-12`). Si vas a ejecutar pruebas, base `servitec_test` disponible (`application-test.yml:3`).
- [ ] **Credenciales de PostgreSQL** configuradas con `SPRING_DATASOURCE_USERNAME` / `SPRING_DATASOURCE_PASSWORD` o `DB_USER` / `DB_PASSWORD` (`application.yml:14-15`; `README.md:41,69`); el valor lo pones tú y no se documenta aquí. El procedimiento manual de creación de rol y bases: **No consta**.
- [ ] **Puertos libres** `8080` (API), `5173` (front público) y `5174` (panel admin), o variables reasignadas y coherentes (§3.3). `strictPort` hace fallar el dev server si el puerto está ocupado (`vite.config.js` de ambos fronts).
- [ ] Opcional: **Docker** disponible solo si vas a construir o ejecutar la imagen (`Dockerfile:5-28`).

---

## 2. Obtención de la versión auditada

Esta guía está fijada a los commits que identifica **D-36**; **no** describe la punta móvil de una rama. Los comandos son la comprobación 2 de D-36 §5 aplicada a cada repositorio:

```bash
git clone https://github.com/Yax-CalleCas/Fron-Servitec.git
git clone https://github.com/Yax-CalleCas/Servitec-admin-front.git
git clone https://github.com/Yax-CalleCas/Servitec-api.git

cd Fron-Servitec
git checkout 163cf4e9d0d055ffaa932dc70186d17554291760
git rev-parse HEAD

cd ../Servitec-admin-front
git checkout da7b5c28b94abc8a0e9afc4c48490ad95babf544
git rev-parse HEAD

cd ../Servitec-api
git checkout 8366a31d1f2f7a724b063dafbe0a296d41fbe152
git rev-parse HEAD
```

> **Fuente:** D-36 §5, comprobación 2 (clonación, checkout del SHA y `git rev-parse HEAD`); URLs `.git` de la tabla inicial de D-36. HEADs y rama `main` en `docs/repos-finales.md:7-11`.

Cada `git rev-parse HEAD` **debe devolver exactamente** el SHA correspondiente:

- `Fron-Servitec`: `163cf4e9d0d055ffaa932dc70186d17554291760`
- `Servitec-admin-front`: `da7b5c28b94abc8a0e9afc4c48490ad95babf544`
- `Servitec-api`: `8366a31d1f2f7a724b063dafbe0a296d41fbe152`

> **Si algún HEAD clonado difiere del auditado:** detente y contrasta con D-36 §5. La identidad del artefacto no coincide y este documento queda desactualizado; **no** «actualices» la guía a otro commit por tu cuenta.

---

## 3. Configuración

### 3.1 Variables de entorno y archivos de configuración

**Origen de configuración en los repos finales.**

- **`Servitec-api`**: la configuración vive en `src/main/resources/application.yml`. La aplicación hace un import opcional del `.env` de la raíz (`optional:file:.env[.properties]`, `application.yml:4-8`), útil en local; en Render/Docker las variables llegan por el entorno y la ausencia del archivo no falla. En la raíz de `Servitec-api` **no** hay `.env` ni `.env.example` versionados (listado del repo). Si creas un `.env` local, **no lo versiones**. También puedes definir las variables en la terminal antes de arrancar.
- **`Fron-Servitec`**: tiene `.env` y `.env.example` versionados en la raíz, **solo con claves locales `VITE_*`** (`VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT`; `docs/repos-finales.md:25`; D-36 manifiesto:88). Los valores no se abren ni se transcriben.
- **`Servitec-admin-front`**: tiene `.env` y `.env.example` versionados en la raíz, **solo con claves locales `VITE_*`** (`VITE_API_URL`, `VITE_PORT`; `docs/repos-finales.md:33`; D-36 manifiesto:88). Los valores no se abren ni se transcriben.
- Los flujos `tools/db-setup`, `dev-env.ps1` y la generación automática de `.env` **no existen** en los tres repos finales; se conservan solo como procedencia histórica en §9.

**Tabla 3.1 — Variables con defecto público** (puertos, URLs locales y valores públicos; los defectos provienen de `application.yml`, `vite.config.js`, `src/servicios/api.js` y README de la API).

| Variable | Para qué | Dónde se define | Defecto público (si consta y no es secreto) |
| --- | --- | --- | --- |
| `SERVER_PORT` | Puerto HTTP de la API | Entorno de la terminal, `.env` local opcional o servicio | `8080` (`application.yml:42`; `README.md:30,46`) |
| `SPRING_FLYWAY_LOCATIONS` | Ruta de las migraciones que aplica Flyway | Entorno de la terminal, `.env` local o servicio | Defecto en `application.yml:22`: `filesystem:db/migrations`; los comandos del README fijan `filesystem:./db/migrations` (`README.md:20,26`); la imagen Docker fija `filesystem:/app/db/migrations` (`Dockerfile:23`) |
| `SPRING_DATASOURCE_URL` | URL JDBC del backend | Entorno, `.env` local o servicio | Patrón `jdbc:postgresql://localhost:5432/servitec`, sin credenciales (`application.yml:13`) |
| `DB_HOST`, `DB_PORT`, `DB_NAME` | Host, puerto y nombre de la BD cuando no existe `SPRING_DATASOURCE_URL` | Entorno o `.env` local | `localhost` / `5432` / `servitec` (`application.yml:13`) |
| `CORS_ALLOWED_ORIGINS` | Orígenes que el backend admite | Entorno, `.env` local o servicio | `http://localhost:5173,http://localhost:5174` (`application.yml:39`) |
| `DEEPSEEK_API_KEY` | API key del asistente IA (único proveedor) | `.env` local o entorno del servicio | Vacío por defecto: el backend usa respaldo local con datos del catálogo (`application.yml:32`; `README.md:43`; `docs/repos-finales.md:46`). En producción es un secreto tuyo |
| `DEEPSEEK_MODEL` | Modelo a usar en DeepSeek | `.env` local o entorno del servicio | `deepseek-ai/deepseek-v4.1-flash-1017` (`application.yml:33`; `README.md:44`) |
| `DEEPSEEK_URL` | Endpoint de DeepSeek | `.env` local o entorno del servicio | `https://api-cdn.deploy.com/api/v1/chat/completions` (`application.yml:34`; `README.md:45`) |
| `CHAT_RATE_LIMIT_PER_MINUTE` | Límite de mensajes de chat por usuario por minuto | Entorno o `.env` local | `20` (`application.yml:27`; aplicado en `POST /api/chat/mensaje`, `ChatController.java:44,53`) |
| `CHAT_RATE_LIMIT_PER_DAY` | Tope diario de mensajes de chat por usuario | Entorno o `.env` local | `300` (`application.yml:28`) |
| `VITE_PORT` | Puerto del dev server de cada front | `.env` / `.env.example` versionados de cada front | `5173` en `Fron-Servitec` (`vite.config.js:18`, `strictPort: true` en `:19-20`); `5174` en `Servitec-admin-front` (`vite.config.js:13`, `strictPort: true` en `:14-15`) |
| `VITE_API_URL` | URL de la API que consumen los fronts | `.env` / `.env.example` versionados de cada front | Si falta en el código: `http://localhost:8080` (`Fron-Servitec/src/servicios/api.js:8`; `Servitec-admin-front/src/servicios/api.js:12`) |
| `VITE_ADMIN_URL` | URL del panel que enlaza el front público | `.env` / `.env.example` versionados de `Fron-Servitec` | Si falta en el código: `http://localhost:5174` (`Fron-Servitec/src/componentes/header/Header.jsx:25`) |

> El chat usa **DeepSeek como único proveedor externo** y un respaldo local si no hay clave o falla el proveedor; no hay Watson ni Gemini en los repos finales (`docs/repos-finales.md:46`; `application.yml:29-34`).

**Tabla 3.2 — Variables sin valor en esta guía.** Su contenido depende de tu máquina o del servicio; se definen en tu `.env` local (sin versionar), en la terminal o como secreto en Render, y **no se documentan aquí**.

| Variable | Para qué | Dónde se define | Defecto |
| --- | --- | --- | --- |
| `SPRING_DATASOURCE_USERNAME` | Usuario de la BD para el backend | Entorno, `.env` local o servicio | **Definir según tu PostgreSQL**; el defecto de desarrollo de `application.yml:14` no se transcribe |
| `SPRING_DATASOURCE_PASSWORD` | Contraseña de ese usuario | Entorno, `.env` local o servicio | **Definir según tu PostgreSQL**; el defecto de desarrollo de `application.yml:15` no se transcribe |
| `DB_USER`, `DB_PASSWORD` | Credenciales de la BD del servicio en Render | Entorno del servicio en Render | **Secreto del servicio** (`README.md:69`) |
| `JWT_SECRET` | Firma de los JWT (HS256) | Entorno, `.env` local o servicio | Mínimo 32 bytes (`README.md:42`); si falta se usa un valor por defecto de desarrollo cuyo contenido **no se transcribe** (`application.yml:35-37`); expiración: `120` minutos (`application.yml:37`) |
| `DEEPSEEK_API_KEY` | API key de DeepSeek | Entorno del servicio en Render o `.env` local | **Secreto tuyo**; sin clave aplica el respaldo local (`README.md:43,71`; `application.yml:32`) |

> `JAVA_HOME` **no** es una variable de la aplicación: es una variable de la terminal si necesitas fijar el JDK 17+ antes de `mvnw`.

### 3.2 Base de datos y migraciones Flyway

**Base local.** Crea la base en tu instancia local de PostgreSQL (`localhost:5432`) con:

```sql
CREATE DATABASE servitec;
```

> **Fuente:** `Servitec-api/README.md:8-12`. El procedimiento manual de creación de rol y bases (incluida `servitec_test`) **No consta** en los repos finales; la base de test se declara en `application-test.yml:3`.

**Migraciones.** Flyway se aplica automáticamente al arrancar la API (`spring.flyway.enabled: true` y `locations` en `application.yml:20-22`; `README.md:51-52`).

Inventario real de `Servitec-api/db/migrations/` (9 archivos `.sql` + `README.md`):

| Archivo | Tipo | Contenido declarado |
| --- | --- | --- |
| `V1__esquema_inicial.sql` | Versionada | Esquema inicial |
| `V2__catalogo.sql` | Versionada | Catálogo |
| `V3__citas.sql` | Versionada | Citas |
| `V4__contacto_notificaciones.sql` | Versionada | Contacto y notificaciones |
| `V5__chat_feedback.sql` | Versionada | Columnas de feedback del chat |
| `R__01_seed_roles.sql` | Repetible | Semilla de roles |
| `R__02_seed_usuarios.sql` | Repetible | Semilla de usuarios demo `@servitec.pe` |
| `R__03_seed_catalogo.sql` | Repetible | Semilla de catálogo |
| `R__04_seed_citas.sql` | Repetible | Semilla de citas |

> **Fuente:** listado de `../repos-finales/Servitec-api/db/migrations/`; tipos y semillas en `db/migrations/README.md:13-22`; `README.md:51,77`. Solo nombres y conteos, sin copiar SQL.

**`V5__chat_feedback.sql` y `chat_messages` (Flyway vs Hibernate).**

- `V5__chat_feedback.sql:1-8` **solo** ejecuta `ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS feedback`, `feedback_comentario` y `feedback_en`; declara explícitamente que `chat_messages` **la crea Hibernate** (`ddl-auto=update`), no Flyway.
- En la ejecución principal, Hibernate usa `spring.jpa.hibernate.ddl-auto: update` (`application.yml:18`) y crea la tabla `chat_messages` a partir de la entidad `ChatMessage` (`ChatMessage.java:11-40`): **8 campos** (`id`, `usuarioId`, `rol`, `contenido`, `creadoEn`, `feedback`, `feedbackComentario`, `feedbackEn`) e índice `idx_chat_messages_usuario (usuario_id, creado_en)` (`ChatMessage.java:12-13,17-40`).
- En runtime son **10 tablas** (9 de Flyway + `chat_messages`) y **57 campos** (49 + 8) (`docs/repos-finales.md:50`).
- El perfil **test** usa `ddl-auto: validate` (`application-test.yml:8`) y Flyway `V1`–`V5` no crea `chat_messages` (`V5:2-4`): por lectura, en una base de test limpia la validación fallaría si falta la tabla. **No hay resultado de ejecución registrado en la auditoría ni procedimiento documentado de creación**; no se afirma que la suite pase (§4.4).

**Migrar sin arrancar la API (alternativa).** El `pom.xml:94-110` declara `flyway-maven-plugin` sin fase enlazada; el README documenta (`README.md:54-56`) la invocación desde la raíz de `Servitec-api`. Sustituye los marcadores por tus datos de conexión (no se escriben credenciales reales):

```powershell
.\mvnw.cmd flyway:migrate "-Dflyway.url=jdbc:postgresql://<host>:<puerto>/<base>" "-Dflyway.user=<usuario>" "-Dflyway.password=<contraseña>"
```

> **Fuente:** `Servitec-api/README.md:54-56` con marcadores de conexión; `pom.xml:94-110`. No apliques los `.sql` a mano.

**Divergencia documental a tener en cuenta.** `README.md:51,77` y `db/migrations/README.md:13-22` listan `V1`–`V4` sin `V5`; **prevalece la carpeta**, que contiene `V5__chat_feedback.sql`. Además, `db/migrations/README.md:5` conserva la ruta heredada `filesystem:../../db/migrations`; usa `filesystem:db/migrations` (`application.yml:22`) o `filesystem:./db/migrations` desde la raíz de `Servitec-api` (`README.md:20,26`).

**Verificación opcional de la semilla.** El `db/migrations/README.md:40-47` propone consultas `psql` y conteos esperados (`productos` = 60, `caracteristicas` = 300, `citas` = 5). No se ejecutaron en la auditoría; se citan sin credenciales ni valores de conexión.

### 3.3 Puertos y URLs por defecto

| Servicio | URL por defecto | Variable que la define | Fuente |
| --- | --- | --- | --- |
| Backend API | `http://localhost:8080` | `SERVER_PORT` | `application.yml:42`; `README.md:30` |
| Front público | `http://localhost:5173` | `VITE_PORT` (front) + `VITE_API_URL` | `Fron-Servitec/vite.config.js:18`; `Fron-Servitec/src/servicios/api.js:8` |
| Panel de administración | `http://localhost:5174` | `VITE_PORT` (admin) + `VITE_API_URL` | `Servitec-admin-front/vite.config.js:13`; `Servitec-admin-front/src/servicios/api.js:12` |
| CORS del backend | `http://localhost:5173` y `http://localhost:5174` | `CORS_ALLOWED_ORIGINS` | `application.yml:39` |
| PostgreSQL (JDBC) | `localhost:5432` | `SPRING_DATASOURCE_URL` / `DB_HOST` + `DB_PORT` | `application.yml:13`; `README.md:8` |

Arquitectura, vistas y contraste completo: **D-30** ([`D-30-arquitectura-monorepo.md`](../D-30-documento-de-arquitectura/D-30-arquitectura-monorepo.md), §§3–4).

---

## 4. Arranque local

Orden: **1)** PostgreSQL y base `servitec` (§3.2), **2)** `Servitec-api`, **3)** los dos fronts. Cada repositorio se ejecuta desde su propia raíz.

### 4.1 Backend (`Servitec-api`)

Desde la raíz de `Servitec-api`, en Windows PowerShell (`README.md:18-22`):

```powershell
cd Servitec-api
$env:SPRING_FLYWAY_LOCATIONS = "filesystem:./db/migrations"
.\mvnw.cmd spring-boot:run
```

En Linux / macOS / Git Bash (`README.md:24-28`):

```bash
cd Servitec-api
export SPRING_FLYWAY_LOCATIONS=filesystem:./db/migrations
./mvnw spring-boot:run
```

> **Fuente:** `Servitec-api/README.md:14-28`. El defecto de `application.yml:22` es `filesystem:db/migrations`; el README fija `filesystem:./db/migrations` al arrancar desde la raíz de `Servitec-api`. Si no usas los defectos de desarrollo, configura credenciales y secretos por variables de entorno o con un `.env` local en la raíz (sin versionarlo; `application.yml:4-8`). La API queda en `http://localhost:8080` (`README.md:30`; `application.yml:42`).

Alternativa en IntelliJ (`README.md:33-34`): en *Run → Edit Configurations → Environment variables* agrega `SPRING_FLYWAY_LOCATIONS=filesystem:./db/migrations` trabajando desde la raíz de `Servitec-api`.

Requisito de ejecución: **Java 17+** (`README.md:7`; `pom.xml:22`); el JDK 21 solo se usa dentro del `Dockerfile` para la imagen (`:5,16`). Si el puerto `8080` está ocupado, define `SERVER_PORT` (por ejemplo `8092`) y ajusta en consecuencia `VITE_API_URL` de los fronts y `CORS_ALLOWED_ORIGINS` (`application.yml:39,42`; `README.md:30,46`; derivado).

### 4.2 Front público (`Fron-Servitec`)

El `README.md` del repo es la plantilla de Vite sin instrucciones propias (`Fron-Servitec/README.md:1-12`); los scripts están en `package.json:6-11` y el puerto en `vite.config.js:17-21`:

```powershell
cd Fron-Servitec
npm install
npm run dev
```

> **Fuente:** `Fron-Servitec/package.json:6-11` (`dev`, `build`, `lint`, `preview`; sin script `test`), `vite.config.js:17-21`. Abre `http://localhost:5173`. El repo tiene `.env` y `.env.example` versionados con claves locales `VITE_*`; si falta `VITE_API_URL`, el código usa `http://localhost:8080` (`src/servicios/api.js:8`). No hay script `test` en `package.json`.

### 4.3 Panel de administración (`Servitec-admin-front`)

El `README.md` del repo es la plantilla de Vite (`Servitec-admin-front/README.md:1-16`); los scripts están en `package.json:6-11` y el puerto en `vite.config.js:12-16`:

```powershell
cd Servitec-admin-front
npm install
npm run dev
```

> **Fuente:** `Servitec-admin-front/package.json:6-11` (`dev`, `build`, `lint` con `oxlint`, `preview`; sin script `test`), `vite.config.js:12-16` (`VITE_PORT` por defecto 5174, `strictPort: true`). Abre `http://localhost:5174`. El repo no tiene tests (`docs/repos-finales.md:63`).

### 4.4 Pruebas del backend (opcional)

Desde la raíz de `Servitec-api`:

```powershell
.\mvnw.cmd test
```

o, en bash:

```bash
./mvnw test
```

> **Fuente:** Maven wrapper (`Servitec-api/README.md:7`); perfil de test en `application-test.yml:1-12`. El perfil `test` usa la base `servitec_test` en `localhost:5432` (`application-test.yml:3`), `ddl-auto: validate` (`:8`) y Flyway en `filesystem:db/migrations` (`:12`); las credenciales de test se configuran por variables o se usan los defectos de test, que **no se transcriben**.

La suite declarada en el repo tiene **17 métodos en 4 clases** (`ApiIntegrationTest` 12, `BootstrapContextTest` 1, `P07DatabaseFailureTest` 1, `ChatRateLimitServiceTest` 3). **No fue ejecutada en la auditoría** (`docs/repos-finales.md:52`; D-36 manifiesto:85,96): no se afirma que pase.

> **Advertencia por lectura (no ejecutado):** Flyway `V1`–`V5` no crea `chat_messages` (`V5__chat_feedback.sql:2-4`) y el perfil `test` usa `validate` (`application-test.yml:8`). En una base de test limpia la validación fallaría si falta la tabla; no hay procedimiento documentado para crearla en test. Si intentas ejecutar la suite, registra el resultado real en **D-40** y no des por buena una solución no documentada.

**Pruebas de los fronts:** `Fron-Servitec/tests/users.test.ts` (Playwright) existe, pero no hay `playwright.config.*` ni script `test` en `package.json` (`docs/repos-finales.md:24,63`); `Servitec-admin-front` no tiene tests. **No se afirma ninguna ejecución.**

**`tools/chat-eval` (opcional, requiere API viva):** `chat-eval.mjs` + `README.md` definen 7 casos (`README.md:37-45`), requieren Node 18+ (`:8`) y una API viva con `DEEPSEEK_API_KEY` (`:9`). Su URL por defecto es `https://servitec-api-9ak9.onrender.com` (`:18`), **no verificada** en la auditoría; **no se ejecutó**. Variables opcionales: `API_URL`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`, `CLIENTE_EMAIL`, `CLIENTE_PASSWORD` (`:21-27`); el README contiene una credencial demo que no se transcribe aquí.

---

## 5. Verificación de la instalación

Checklist mínimo, descrito **solo** con lo que declaran las fuentes citadas:

- [ ] **Base de datos y Flyway.** La API arranca y aplica `V1`–`V5` + `R__01`–`R__04` (`application.yml:20-22`; `README.md:51-52`). `chat_messages` la crea Hibernate con `ddl-auto: update` (`application.yml:18`; `ChatMessage.java:11-40`); en runtime son 10 tablas y 57 campos (`docs/repos-finales.md:50`). Verificación opcional de semilla: consultas y conteos de `db/migrations/README.md:40-47` (no ejecutadas en la auditoría).
- [ ] **API arriba.** Debe responder en `http://localhost:8080` (`application.yml:42`; `README.md:30`).
- [ ] **Catálogo servido.** `GET http://localhost:8080/api/productos` es público (`SecurityConfig.java:56`) y es la ruta usada como *Health Check Path* en Render (`README.md:75`). Es paginada y admite filtros `categoria` y `subcategoria` según **D-34** (§§2–3). No consta un endpoint de salud ni `actuator` (§8).
- [ ] **Front público arriba.** Abrir `http://localhost:5173` (`Fron-Servitec/vite.config.js:18`; `api.js:8`).
- [ ] **Panel de administración arriba.** Abrir `http://localhost:5174` (`Servitec-admin-front/vite.config.js:13`; `api.js:12`).
- [ ] **CORS coherente.** Los orígenes reales de ambos fronts deben estar en `CORS_ALLOWED_ORIGINS` (`application.yml:39`). Si cambias `VITE_PORT`, alinea `CORS_ALLOWED_ORIGINS` y `VITE_API_URL` (`application.yml:39`; `vite.config.js` de ambos fronts; derivado).
- [ ] **Opcional:** `tools/chat-eval` contra una API viva; no se afirma la URL de Render ni su funcionamiento vivo (`tools/chat-eval/README.md:9,18`; `docs/repos-finales.md:53`).

Alcance de la verificación: aquí solo se nombra `GET /api/productos`. Las **32 operaciones** del contrato, sus roles y formatos de error están en **D-34** ([`D-34-especificacion-api-rest.md`](../D-34-especificacion-de-api/D-34-especificacion-api-rest.md), §§1–3) y no se duplican en esta guía.

---

## 6. Despliegue

### 6.1 API (`Servitec-api`) en Render con Docker

El README de la API documenta el despliegue con el `Dockerfile` de la raíz (`README.md:58-81`; `Dockerfile:1-28`). **No existe `render.yaml` ni blueprint** en los repos finales (`docs/repos-finales.md:54`): la configuración se hace en el dashboard.

1. **Crea antes una PostgreSQL en Render** y copia sus datos de conexión (`README.md:64`).
2. En Render: **New → Web Service** → conecta el repositorio `Servitec-api` y la rama `main`; *Language*: **Docker** (detectado automáticamente); plan gratuito (`README.md:60-63`).
3. En *Environment* define (`README.md:65-73`):

| Variable | Valor |
| --- | --- |
| `DB_HOST` / `DB_PORT` / `DB_NAME` / `DB_USER` / `DB_PASSWORD` | Los de tu PostgreSQL de Render (`README.md:69`) |
| `JWT_SECRET` | Cadena aleatoria de 32+ caracteres (`README.md:70`) |
| `DEEPSEEK_API_KEY` | Tu API key de DeepSeek (`README.md:71`) |
| `DEEPSEEK_MODEL` | `deepseek-ai/deepseek-v4.1-flash-1017` (opcional; `README.md:72`) |
| `CORS_ALLOWED_ORIGINS` | URL del front y del admin, separadas por coma (`README.md:73`) |

> Alternativa documentada: usar `SPRING_DATASOURCE_URL=jdbc:postgresql://HOST:5432/servitec` en lugar de las variables `DB_*` (`README.md:80-81`).

4. *Health Check Path*: `/api/productos` (`README.md:75`).
5. El `Dockerfile` compila con `maven:3.9-eclipse-temurin-21` (`:5,13`) y ejecuta con `eclipse-temurin:21-jre` (`:16`); copia `db/migrations` (`:20`), fija `SPRING_FLYWAY_LOCATIONS=filesystem:/app/db/migrations` (`:23`), declara `SERVER_PORT=8080` y `EXPOSE 8080` (`:24-25`), y usa `${PORT:-8080}` en el `ENTRYPOINT` (`:28`). Las migraciones Flyway se aplican solas al arrancar y las semillas crean el usuario `admin@servitec.pe` (`README.md:77-78`).

### 6.2 Fronts (`Fron-Servitec` y `Servitec-admin-front`)

**No consta** un procedimiento de despliegue en Render para los fronts en los repos finales: sus `README.md` son plantilla de Vite (`Fron-Servitec/README.md:1-12`; `Servitec-admin-front/README.md:1-16`), no hay `render.yaml` ni configuración de despliegue, y solo existen los scripts `build` de Vite (`package.json:8` de ambos). Las variables `VITE_*` se incrustan en tiempo de build (fuente Vite citada en §10.3). No se inventan blueprint ni URLs de Render.

### Nota de rama

La rama de entrega es `main` en los tres repositorios, con los tres HEADs de la tabla inicial (`docs/repos-finales.md:7-11`; **D-36**); desplegar otra rama queda **fuera de lo auditado** aquí.

---

## 7. Solución de problemas

No hay una sección de troubleshooting en el README de la API ni en los README de los fronts. Las filas siguientes se derivan de la configuración y de los requisitos documentados; cuando una causa no está documentada se indica como **derivado** y no se inventa un comando inexistente.

| Síntoma | Causa probable | Solución | Fuente / tipo |
| --- | --- | --- | --- |
| PostgreSQL no responde en `localhost:5432` | El servicio no está iniciado o la conexión es distinta | Arranca el servicio o configura `SPRING_DATASOURCE_URL` / `DB_HOST` + `DB_PORT` + `DB_NAME` | `README.md:8`; `application.yml:13` — derivado |
| La base `servitec` no existe | No se creó la base local | Ejecuta `CREATE DATABASE servitec;` | `README.md:10-12` — transcrito/derivado |
| Error de autenticación en PostgreSQL | Usuario o contraseña no coinciden | Ajusta `SPRING_DATASOURCE_USERNAME` / `SPRING_DATASOURCE_PASSWORD` o `DB_USER` / `DB_PASSWORD`; no uses los defectos de desarrollo en producción | `application.yml:14-15`; `README.md:41,69` — derivado |
| Flyway no encuentra las migraciones | Se arrancó desde otro directorio o se usó la ruta heredada `../../db/migrations` | Arranca desde la raíz de `Servitec-api` y usa `filesystem:./db/migrations` o `filesystem:db/migrations`; ignora la ruta `../../db/migrations` de `db/migrations/README.md:5` | `README.md:20-27`; `application.yml:22`; `db/migrations/README.md:5` — derivado/divergencia |
| Flyway falla por checksum o `validate` | Se editó un `V*.sql` ya aplicado o el esquema no coincide | No edites migraciones aplicadas; revisa el historial de Flyway y la BD. En los repos finales **no existe `db:reset`** ni comando de borrado documentado: no inventes uno | `docs/repos-finales.md:49-51`; `db/migrations/README.md` — derivado; comando de reseteo **No consta** |
| `mvnw` falla por versión de JDK | `JAVA_HOME` apunta a un JDK incompatible | Usa **JDK 17+** (`README.md:7`; `pom.xml:22`); la imagen Docker usa Java 21 (`Dockerfile:5,16`) | `README.md:7`; `pom.xml:22`; `Dockerfile:5,16` — derivado |
| Un front no arranca porque el puerto está ocupado | `strictPort` hace fallar si `VITE_PORT` (5173 / 5174) está en uso | Cambia `VITE_PORT` en el `.env` del front y ajusta `CORS_ALLOWED_ORIGINS` y `VITE_API_URL` | `vite.config.js:18-20` (front) y `:13-15` (admin); `application.yml:39` — derivado |
| Un front no muestra datos o da error de CORS | `VITE_API_URL`/puerto no coincide con CORS o la API no está arriba | Verifica `VITE_API_URL` (defecto de código `http://localhost:8080`) y `CORS_ALLOWED_ORIGINS`; reinicia `npm run dev` tras cambiar `.env` | `api.js:8` (front) y `:12` (admin); `application.yml:39` — derivado |
| El chat responde con `proveedor=local` | Falta `DEEPSEEK_API_KEY` o falla el proveedor | Define `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL` y `DEEPSEEK_URL`; sin clave el respaldo local está documentado | `application.yml:30-34`; `tools/chat-eval/README.md:51-52` — derivado |
| `POST /api/chat/mensaje` devuelve `429` | Rate limit por usuario: 20/minuto y 300/día | Espera la ventana o ajusta `CHAT_RATE_LIMIT_PER_MINUTE` / `CHAT_RATE_LIMIT_PER_DAY` en entorno de desarrollo | `application.yml:27-28`; `ChatController.java:53` — derivado |
| Los tests fallan al validar `chat_messages` | Perfil `test` con `validate`; Flyway `V1`–`V5` no crea `chat_messages` | Por lectura, en BD de test limpia la validación fallaría si falta la tabla; no hay procedimiento documentado. Si lo intentas, registra el resultado real en D-40 y no afirmes que pase | `application-test.yml:8`; `V5__chat_feedback.sql:2-4` — derivado por lectura, no ejecutado |
| Render no detecta el servicio o falla el health check | Servicio configurado sin Docker o variables incompletas | Usa Language **Docker**, define `DB_*`, secretos y `CORS_ALLOWED_ORIGINS`, y *Health Check Path* `/api/productos` | `README.md:60-75`; `Dockerfile:28` — derivado |

No se documentan otros problemas ni se inventan fallos del sistema.

---

## 8. Divergencias, ausencias y «No consta»

**Divergencias (atribuidas por fuente, sin reconciliar):**

| # | Punto | Lo que dice cada fuente |
| --- | --- | --- |
| D1 | Versión de Java | `pom.xml:22` y `README.md:3,7` declaran **Java 17+**; el `Dockerfile:5,16` compila y ejecuta con **Temurin 21**. No se reconcilian; el JDK 21 obligatorio del monorepo es histórico (§9) |
| D2 | PostgreSQL | Versión **No consta** en los repos finales; solo `localhost:5432` y `CREATE DATABASE servitec;` (`README.md:8-12`). El dato 18/13+ es histórico (§9) |
| D3 | Node | Versión **No consta** en los `package.json` de los fronts; `tools/chat-eval/README.md:8` pide Node 18+. El dato 20+/24 es histórico (§9) |
| D4 | Migraciones listadas | `README.md:51,77` y `db/migrations/README.md:13-22` listan `V1`–`V4` sin `V5`; prevalece la carpeta (`V5__chat_feedback.sql`) |
| D5 | Ruta de migraciones | `db/migrations/README.md:5` dice `filesystem:../../db/migrations` (heredada); `application.yml:22` usa `filesystem:db/migrations`; `README.md:20,26` usa `filesystem:./db/migrations`; `Dockerfile:23` usa `filesystem:/app/db/migrations` |
| D6 | Comentarios heredados | `pom.xml:85-93` y `vite.config.js:5-6` de ambos fronts mencionan `tools/db-setup` o `apps/*`, aunque esos directorios no existen en los repos finales |

**Ausencias:**

- **`tools/db-setup`: No existe** en los tres repos finales; solo quedan comentarios heredados (`pom.xml:85-93`; `vite.config.js:5-6` de ambos fronts).
- **`render.yaml` / blueprint: No existe** en los repos finales (`docs/repos-finales.md:54`); solo consta el despliegue Docker/Render de la API documentado en su README.
- **CI: No existe** `.github/workflows` en los tres repos (`docs/repos-finales.md:13,64`); **D-41** sigue propuesto.
- **OpenAPI / Springdoc: No constan** en `Servitec-api` (`docs/repos-finales.md:54`; `pom.xml:27-76`).
- **`docs/specs/07-install-guide.md`: No consta** en los repos finales.
- **Endpoint local de salud / `actuator`: No consta**; el único health check documentado es *Health Check Path* `/api/productos` (`README.md:75`).
- **Licencia: No consta.** **Visibilidad: No consta.** **Sistemas operativos soportados: No consta** (solo ejemplos PowerShell y la variante bash de la API). **Desinstalación: No consta**; no se inventan pasos.
- **Instalación de Maven como herramienta: No consta**; se usa el wrapper incluido (`mvnw` / `mvnw.cmd`).
- **Versión de PostgreSQL y de Node de los fronts: No consta** en los repos finales.
- **Despliegue de los fronts: No consta** procedimiento en los repos finales.
- **URL de Render de `tools/chat-eval`: no verificada** (`tools/chat-eval/README.md:18`); no se afirma que la API esté viva.
- **Resultados de tests: no ejecutados** en la auditoría (17 métodos / 4 clases; Playwright del front sin script/config; admin sin tests); no se afirma que pasen.
- **Procedimiento manual de rol/bases de test: No consta** en los repos finales.

**Secretos y datos demo:** esta guía no transcribe valores de `.env`, `JWT_SECRET`, `DEEPSEEK_API_KEY`, credenciales por defecto de `application.yml` / `application-test.yml`, hashes BCrypt ni la contraseña demo de las semillas; `@servitec.pe` se conserva visible por diseño (`AGENTS.md`; `docs/repos-finales.md:73-74`).

---

## 9. Procedencia histórica — no describe el estado actual

> Esta sección conserva únicamente **procedencia histórica declarada**; no es el procedimiento vigente.

La auditoría anterior (2026-12-10) describía el monorepo legado `DevJuanP/SERVITEC-Monorepo`: `main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3` y `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`. Sus fuentes eran el `README.md` y `tools/db-setup/README.md` del monorepo; documentaban el blueprint `render.yaml` de 4 recursos, el flujo `npm run setup` / `db:verify` y `dev-env.ps1`, requisitos JDK 21 / PostgreSQL 18 / Node 20+, y variables versionadas de versiones anteriores del asistente (Gemini y Watson) junto con DeepSeek. Nada de eso describe el procedimiento vigente de los tres repositorios finales: `tools/db-setup` y `render.yaml` no existen en ellos y el asistente actual usa DeepSeek con respaldo local (§3.1). El detalle de líneas y el método de esa auditoría se conservan en el anexo histórico de [`_fuentes/D-38-manifiesto-fuentes.md`](_fuentes/D-38-manifiesto-fuentes.md), sin reescribir su historial; las extracciones que no dependen de los repos finales se mantienen como registro.

---

## 10. Trazabilidad y referencias

### 10.1 Pieza de la guía → fuente exacta

| Pieza | Fuente exacta |
| --- | --- |
| Identificación (3 repos, rama, HEADs, URL del árbol, fecha de auditoría) | `docs/repos-finales.md:7-11`; **D-36** tabla inicial y §5 |
| Clonación y fijación de cada commit | **D-36** §5, comprobación 2; URLs `.git` de la tabla de D-36 |
| Requisitos (§1.1) | `Servitec-api/README.md:3,7-12`; `Servitec-api/pom.xml:10,22`; `Servitec-api/Dockerfile:5,16`; `Fron-Servitec/package.json:1-41`; `Servitec-admin-front/package.json:1-26`; `tools/chat-eval/README.md:8` |
| Variables de la API (§3.1) | `Servitec-api/src/main/resources/application.yml:4-42`; `Servitec-api/README.md:36-47,65-73`; `docs/repos-finales.md:43-47` |
| Variables y puertos de los fronts (§3.1, §3.3) | `Fron-Servitec/vite.config.js:17-21`; `Fron-Servitec/src/servicios/api.js:7-18`; `Fron-Servitec/src/componentes/header/Header.jsx:25`; `Servitec-admin-front/vite.config.js:12-16`; `Servitec-admin-front/src/servicios/api.js:11-14`; `docs/repos-finales.md:25,33`; D-36 manifiesto:88 |
| `.env` / `.env.example` de fronts (solo claves) | Listado de raíz de ambos fronts; claves según `docs/repos-finales.md:25,33` y D-36 manifiesto:88 (no abiertos) |
| Base de datos, Flyway y `V5`/Hibernate (§3.2) | `Servitec-api/README.md:8-12,49-56`; `application.yml:16-22`; `application-test.yml:3,6-12`; `db/migrations/`; `V5__chat_feedback.sql:1-8`; `ChatMessage.java:11-40`; `db/migrations/README.md:5,13-22,40-47`; `pom.xml:94-110`; `docs/repos-finales.md:49-51,62` |
| Arranque local (§4) | `Servitec-api/README.md:14-34`; `application.yml:20-22,41-42`; `Fron-Servitec/package.json:6-11`; `Fron-Servitec/vite.config.js:17-21`; `Servitec-admin-front/package.json:6-11`; `Servitec-admin-front/vite.config.js:12-16`; READMEs plantilla de ambos fronts |
| Pruebas (§4.4) | `docs/repos-finales.md:24,52,62-63`; `application-test.yml:1-12`; `V5__chat_feedback.sql:2-4`; `Servitec-api/src/test/java/com/servitec/`; `Fron-Servitec/tests/users.test.ts`; D-36 manifiesto:85,96; `tools/chat-eval/README.md:8,18,37-52` |
| Verificación (§5) | `SecurityConfig.java:56`; `Servitec-api/README.md:30,75`; `application.yml:18,20-22,39,42`; `ChatMessage.java:11-40`; `docs/repos-finales.md:50`; `db/migrations/README.md:40-47`; **D-34** §§1–3 (32 operaciones) |
| Despliegue (§6) | `Servitec-api/README.md:58-81`; `Dockerfile:1-28`; `docs/repos-finales.md:37,54` |
| Solución de problemas (§7) | Fuentes por fila en la tabla; cuando no hay fuente se declara derivado o **No consta** |
| Procedencia histórica (§9) | Anexo histórico 2026-12-10 del manifiesto D-38; `docs/repos-finales.md:15`; **D-36** §4 |
| Matriz completa y método | [`_fuentes/D-38-manifiesto-fuentes.md`](_fuentes/D-38-manifiesto-fuentes.md) |

### 10.2 Referencias del proyecto

- `Servitec-api` (`main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`) — `README.md`, `db/migrations/README.md`, `src/main/resources/application.yml`, `src/test/resources/application-test.yml`, `Dockerfile`, `pom.xml`, `tools/chat-eval/README.md`.
- `Fron-Servitec` (`main @ 163cf4e9d0d055ffaa932dc70186d17554291760`) — `package.json`, `vite.config.js`, `src/servicios/api.js`, `src/componentes/header/Header.jsx`, `.env.example` (solo claves), `README.md` (plantilla Vite).
- `Servitec-admin-front` (`main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`) — `package.json`, `vite.config.js`, `src/servicios/api.js`, `.env.example` (solo claves), `README.md` (plantilla Vite).
- **D-30** — [`D-30-arquitectura-monorepo.md`](../D-30-documento-de-arquitectura/D-30-arquitectura-monorepo.md): arquitectura, vistas, puertos y despliegue.
- **D-34** — [`D-34-especificacion-api-rest.md`](../D-34-especificacion-de-api/D-34-especificacion-api-rest.md): las **32 operaciones** del contrato REST.
- **D-36** — [`D-36-aplicacion-desarrollada-identificacion.md`](../D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada-identificacion.md): identificación trazable (URL, rama, SHA) de los tres repositorios.
- `docs/repos-finales.md` — auditoría 2026-12-15 de los tres repositorios finales (solo lectura).
- [`_fuentes/D-38-manifiesto-fuentes.md`](_fuentes/D-38-manifiesto-fuentes.md): manifiesto de este entregable.

### 10.3 Marco de formato (no describe el sistema)

Las siguientes fuentes se consultaron para **justificar la forma** de la guía; no describen SERVITEC y de ellas no se toma ningún dato técnico del proyecto:

- indoc.pro — *Write a great installation guide for a software application* — <https://indoc.pro/documentation-types/installation-guide> (introducción versionada, requisitos con versiones exactas, pasos copiables como texto, configuración con valores esperados, checklist post-instalación, troubleshooting).
- Document360 — *Software Installation Guide: Best Practices and Examples* — <https://document360.com/blog/installation-guide/> (visión general → requisitos → pasos numerados → configuración → verificación → troubleshooting).
- Wiggins, A. — *Store config in the environment* (The Twelve-Factor App, factor III) — <https://12factor.net/config> (configuración por variables de entorno, separada del código).
- Vite — *Env Variables and Modes* — <https://vite.dev/guide/env-and-mode> (solo `VITE_*` llega al cliente y se incrusta en build; no debe contener secretos).
- Spring Boot — *System Requirements* — <https://docs.spring.io/spring-boot/system-requirements.html> (contraste genérico del framework; **no** sustituye el requisito de Java 17+ de `pom.xml:22` y `README.md:7` ni el JDK 21 del `Dockerfile:5,16`).
