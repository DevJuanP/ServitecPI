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
