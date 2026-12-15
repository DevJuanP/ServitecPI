# D-41 — Plan de integración continua

| Campo | Valor |
| --- | --- |
| Entregable | **D-41 · Plan de integración continua** |
| Repos objetivo | Tres repositorios finales: `Fron-Servitec` (https://github.com/Yax-CalleCas/Fron-Servitec), `Servitec-admin-front` (https://github.com/Yax-CalleCas/Servitec-admin-front), `Servitec-api` (https://github.com/Yax-CalleCas/Servitec-api) |
| Destino | `entregables/D-41-plan-de-integracion-continua/` |
| Rama auditada (D-36) | `main` en los tres repos con HEAD congelados: `Fron-Servitec` @ `163cf4e9d0d055ffaa932dc70186d17554291760` (84 tracked), `Servitec-admin-front` @ `da7b5c28b94abc8a0e9afc4c48490ad95babf544` (58), `Servitec-api` @ `8366a31d1f2f7a724b063dafbe0a296d41fbe152` (109); 1 commit cada uno |
| Fecha de auditoría | 2026-12-15 · `docs/repos-finales.md` |
| Estado | **Pipeline propuesto, no instalado.** El YAML anexo `D-41-servitec-ci.yml` es una propuesta validada solo por parseo YAML: no está instalado en ninguno de los tres repositorios finales ni ha sido ejecutado; no se afirma ningún resultado verde de ninguna compuerta ni la existencia de runs. |
| Depende de | D-36 (hecho) |
| Manifiesto de constataciones | [`_fuentes/D-41-manifiesto-constataciones.md`](_fuentes/D-41-manifiesto-constataciones.md) |

> **Procedencia histórica.** Depósito original 2026-12-10 (DEC-078…081) contra el monorepo legado `DevJuanP/SERVITEC-Monorepo`; se conserva únicamente como antecedente en `_fuentes/D-41-manifiesto-constataciones.md` (anexo histórico) y no describe el estado actual.

> **Desvío declarado.** La documentación web de GitHub sugiere crear el workflow en `.github/workflows/` del repo objetivo y ejecutarlo. Aquí manda la regla de `AGENTS.md` de no mezclar repos en un mismo commit: el YAML va como **anexo propuesto** en este repo y su instalación en los tres repositorios finales es una tarea posterior (§7), fuera de esta corrida.

## 1. Diagnóstico constatado

**No existe CI instalado en ninguno de los tres repositorios finales**, constatado el 2026-12-15 en los clones congelados de `../repos-finales/` (detalle en el manifiesto):

- Glob oculto `.github/**/*` vacío en `Fron-Servitec`, `Servitec-admin-front` y `Servitec-api`; sin `Jenkinsfile`, `.gitlab-ci.yml`, `.circleci/**` ni `azure-pipelines.yml` en ninguno; en los tres solo existen los dos `application*.yml` de Spring (`Servitec-api/src/main/resources/application.yml` y `src/test/resources/application-test.yml`). En `ServitecPI` tampoco hay `.github/workflows` (glob oculto vacío).
- No se consultó la página de Actions de los tres repos (sin sesión/fetch) y no consta ningún run remoto; tampoco hay workflow local que pueda ejecutarse.
- **Protección de `main`: no consta en ningún archivo** de los tres repositorios finales. Toda protección propuesta en §2 es configuración posterior, no instalada ni constatada.

## 2. Flujo de ramas

Propuesta: **GitHub Flow simplificado**, rotulada como propuesta en lo que no consta.

- **`main` es la única rama larga y desplegable.** Todo el trabajo nace de `main` y vuelve a `main` por PR.
- **Ramas cortas, una por trabajo:** `feat/**` en cualquiera de los tres repositorios finales; en `ServitecPI`, la convención del curso `entregable/D-xx-<slug>`. Cada rama corta vive lo justo para su PR.
- **Deuda histórica:** la rama larga `feat/paul-cambios` del monorepo legado no existe en los tres repositorios finales (cada uno tiene 1 commit en `main`); se conserva solo como procedencia histórica en el manifiesto.
- **Todo cambio entra por PR con revisión cruzada** de alguien que no lo redactó: es la compuerta humana (G4, §4) y la regla de «JSON primero» de `AGENTS.md`. Ningún push directo a `main`.
- **Merge:** en `ServitecPI` lo observado es **squash** (patrón del curso). Para los tres repositorios finales se **propone squash** (historial lineal), rotulado propuesta: el ajuste de GitHub para esos repos **no consta**.
- **Protección de `main` PROPUESTA** (configuración posterior de GitHub, no instalada ni constatada): PR obligatorio, 1 aprobación cruzada, checks requeridos (los nombres de job de §3) y sin force-push. Solo se activa tras checks verdes (§7).

## 3. Pipeline definido

Forma según GitHub Actions: workflow YAML en `.github/workflows/`, eventos `push`/`pull_request`/manual, jobs en paralelo y steps secuenciales dentro de cada job (ver §9).

**Un único archivo `D-41-servitec-ci.yml` instalable tal cual** como `.github/workflows/servitec-ci.yml` en cada uno de los tres repositorios finales. Cada job se activa solo en su repo con `if: github.repository == '<owner>/<repo>'` (nombres exactos de `docs/repos-finales.md` §1); sin `needs` entre jobs (cada repo ejecuta solo su job y los otros quedan omitidos).

**Disparadores:** `push` a `main` y a `feat/**`; `pull_request` a `main`; `workflow_dispatch` (manual, para la primera corrida, §7). `permissions: contents: read` y `concurrency` por rama que cancela corridas viejas en curso. El YAML no usa filtros `paths` para no dejar cambios fuera de las compuertas; los paths relevantes por repo se listan en la tabla (referencia para filtros opcionales futuros).

| Job | Repo (guard) | Raíz / paths relevantes | Pasos | Detalle constatado |
| --- | --- | --- | --- | --- |
| `backend-test` | `Yax-CalleCas/Servitec-api` | Raíz del repo (`pom.xml`, `src/`, `db/migrations/`, `mvnw`) | `actions/checkout@v4` → `actions/setup-java@v4` (temurin 17, caché Maven con `pom.xml`) → servicio PostgreSQL efímero → `bash ./mvnw -B test` con `SPRING_DATASOURCE_URL/USERNAME/PASSWORD` efímeros | `pom.xml:22` fija `java.version=17` y `README.md:7` pide Java 17+; el `Dockerfile:5,16` usa Java 21 solo para construir/ejecutar la imagen. Wrapper Maven real (`mvnw`, Maven 3.9.16 en `.mvn/wrapper/maven-wrapper.properties:3`). Perfil `test` con `ddl-auto: validate` (`application-test.yml:8`) y Flyway `filesystem:db/migrations` (`:12`). Suite real: 17 métodos en 4 clases. Servicio PG: imagen `postgres:17` (propuesta de runner; D-40 observó PostgreSQL 17.10 en local; no es requisito del proyecto), BD `servitec_test`, healthcheck `pg_isready`. |
| `front-build` | `Yax-CalleCas/Fron-Servitec` | Raíz del repo (`package.json`, `package-lock.json`, `eslint.config.js`) | checkout → `actions/setup-node@v4` (Node 22 LTS propuesto, caché npm con `package-lock.json`) → `npm ci` → `npm run lint` (`eslint .`) → `npm run build` (`vite build`) | Scripts literales de `package.json:6-11`; `eslint` en `package.json:33` y configuración `eslint.config.js:1-29`; `package-lock.json` presente en la raíz. |
| `admin-build` | `Yax-CalleCas/Servitec-admin-front` | Raíz del repo (`package.json`, `package-lock.json`, `.oxlintrc.json`) | checkout → `actions/setup-node@v4` (Node 22 LTS propuesto, caché npm con `package-lock.json`) → `npm ci` → `npm run lint` (`oxlint`) → `npm run build` (`vite build`) | Scripts literales de `package.json:6-11` (`lint` = `oxlint`, línea 9); `oxlint` en `package.json:23` y configuración `.oxlintrc.json:1-8`; `package-lock.json` presente en la raíz. |

**Node 22 es versión runner propuesta:** los repositorios finales no fijan `engines` ni `.nvmrc`; el pin `22.12.0` anterior provenía del `render.yaml` del monorepo legado y no aplica. **PostgreSQL 17** es la imagen de servicio propuesta del runner (no requisito del proyecto).

El esqueleto completo y literal está en el anexo `D-41-servitec-ci.yml` (primera línea: «PROPUESTO — NO INSTALADO. Copiar tal cual como .github/workflows/servitec-ci.yml en cada repositorio final: Servitec-api, Fron-Servitec y Servitec-admin-front.»), validado solo por parseo YAML (§9 y manifiesto).

## 4. Compuertas de calidad

| Compuerta | Comando exacto | Pasa si | Falla si |
| --- | --- | --- | --- |
| **G1** — Tests backend | `bash ./mvnw -B test` (en la raíz de `Servitec-api`) | Código de retorno 0 con la suite completa: 4 clases y 17 métodos (`ApiIntegrationTest` 12 métodos p01–p06 y p08–p13, `BootstrapContextTest` 1, `P07DatabaseFailureTest` 1 con mock, `ChatRateLimitServiceTest` 3) contra PostgreSQL efímero `servitec_test` (perfil `test` vía `@ActiveProfiles("test")` → Flyway `filesystem:db/migrations`, `ddl-auto: validate`; `application-test.yml:3,8,12`) | RC ≠ 0. **Nota de bloqueo:** por lectura, la primera corrida real se espera **roja en G1** porque en una BD limpia Flyway V1–V5 no crea `chat_messages` (V5:1-8 solo hace `ALTER TABLE IF EXISTS chat_messages ADD COLUMN …` y la tabla la crea Hibernate en `ddl-auto=update`) y `validate` falla. La 3.ª pasada de D-40 (DEC-184) no llegó a `validate` porque el smoke se detuvo antes por un error de autenticación de PostgreSQL. Es la compuerta funcionando, no un defecto del YAML; no se ajusta el YAML para pasar. |
| **G2** — Front lint + build | `npm ci && npm run lint && npm run build` (en la raíz de `Fron-Servitec`; `lint` = `eslint .`, `build` = `vite build`) | RC 0 en los tres comandos | RC ≠ 0 en cualquiera |
| **G3** — Admin lint + build | `npm ci && npm run lint && npm run build` (en la raíz de `Servitec-admin-front`; `lint` = `oxlint`, `build` = `vite build`) | RC 0 en los tres comandos | RC ≠ 0 en cualquiera |
| **G4** — Revisión cruzada (humana) | PR a `main` revisado por quien no lo redactó | Aprobación cruzada registrada en el PR | Sin revisión, o revisión del propio autor |

**Ningún verde se afirma.** Los tests del backend (17 métodos en 4 clases) no fueron ejecutados en la auditoría; la primera corrida real se espera **roja en G1** hasta que el repo `Servitec-api` incorpore en su esquema Flyway la tabla que exige Hibernate `validate` (tarea posterior del API, fuera de esta corrida; ver §7). El estado de G2/G3 en una primera corrida es desconocido hasta ejecutarla. El «14/14» histórico y los 3 clases/14 métodos del depósito anterior pertenecen al monorepo legado y no son evidencia vigente.

**Exclusiones cerradas, con motivo:**

| Excluido de CI v1 | Motivo constatado |
| --- | --- |
| Typecheck | Ningún `package.json` de los fronts declara script de typecheck (solo `dev`/`build`/`lint`/`preview` en ambos). |
| Tests de front | Existe `tests/users.test.ts:1-8` (Playwright, `@playwright/test` en `package.json:27`) pero **sin `playwright.config.*` ni script `test`** en `package.json:6-11`: no hay comando constatado que ejecutar. No es compuerta v1. |
| Tests de admin | No existen tests en `Servitec-admin-front` (glob `**/*test*` sin archivos). |
| `tools/chat-eval` | Script de humo de 7 casos contra una API desplegada (`tools/chat-eval/README.md:8-9,37-45`); requiere API viva y `DEEPSEEK_API_KEY` (`:9`), URL Render por defecto `https://servitec-api-9ak9.onrender.com` (`:18`, `chat-eval.mjs:15`) no verificada, consume tokens (`:49`) y hace login con usuarios demo. Fuera de CI v1. |
| Despliegue a Render | Fuera de CI v1: solo la API tiene `Dockerfile` y despliegue documentado (`Servitec-api/README.md:58-81`, health `/api/productos` `:75`); no hay `render.yaml` en ningún repo y los fronts no documentan despliegue (READMEs plantilla Vite). |

Nota: `tools/db-setup` y `db:verify` del monorepo legado ya no existen en los repositorios finales (no hay comando `db:verify` ni carpeta `tools/db-setup`).

## 5. Ambientes

Remisión sin duplicar: **instalación = D-38** (§§1, 3, 4.4, 6), **contrato API = D-34**, **identificación del repo = D-36**, puertos y defectos públicos = `application-test.yml` y `application.yml` de `Servitec-api`.

| Ambiente | API | Front | Admin | PostgreSQL | Notas |
| --- | --- | --- | --- | --- | --- |
| Local | 8080 (`application.yml:42`) | 5173 (`vite.config.js:18`) | 5174 (`vite.config.js:13`) | 5432 (`application.yml:13`) | Java 17 (`pom.xml:22`, `README.md:7`); el `Dockerfile:5,16` usa Java 21 solo para la imagen. Variables locales en `README.md:36-47`; `.env` de ambos fronts versionados con claves `VITE_*` (solo nombres, sin valores). |
| Test / CI (propuesto) | — (tests) | — (build) | — (build) | Servicio PostgreSQL efímero del runner, BD `servitec_test`, Flyway `filesystem:db/migrations`, `ddl-auto: validate` (`application-test.yml:3,8,12`) | Perfil `test` vía `@ActiveProfiles("test")`; `SPRING_DATASOURCE_URL/_USERNAME/_PASSWORD` efímeros del runner. Credenciales de test por defecto del perfil (nombres en §6), nunca valores de producción. |
| Render | Servicio Docker (`Servitec-api/Dockerfile`, health `/api/productos`; `README.md:58-81`, variables `DB_*`, `JWT_SECRET`, `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `CORS_ALLOWED_ORIGINS` en `:69-73`) | No consta despliegue documentado en los repos finales | No consta despliegue documentado en los repos finales | Base gestionada de Render (según `README.md:64-69`) | Sin `render.yaml` en ningún repositorio final; ningún recurso es ejecutable en esta sesión sin servicios previos. |

El backend usa solo **DeepSeek** con respaldo local (`application.yml:29-34`; `docs/repos-finales.md:46`); no figuran proveedores Gemini ni Watson en los repositorios finales.

## 6. Secretos y variables (solo nombres, sin valores)

**CI v1 no requiere ningún secreto de repositorio:** la BD es efímera del runner y el perfil `test` trae credenciales de test propias; en el YAML anexo solo se usa una credencial efímera del runner (rotulada como tal), que coincide con el default del perfil `test`. No se transcriben valores de `application-test.yml` ni de `application.yml`, ni hay ningún `secrets.*` en el YAML.

Nombres de test sobreescribibles por entorno: `SPRING_DATASOURCE_URL`, `SPRING_DATASOURCE_USERNAME`, `SPRING_DATASOURCE_PASSWORD`, `JWT_SECRET` (`application-test.yml:3-5,16`).

Nombres de producción de la API (`README.md:36-47,69-73` y `application.yml`): `SPRING_DATASOURCE_URL`, `SPRING_DATASOURCE_USERNAME`, `SPRING_DATASOURCE_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `JWT_SECRET`, `CORS_ALLOWED_ORIGINS`, `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `SERVER_PORT`, `SPRING_FLYWAY_LOCATIONS`, `CHAT_RATE_LIMIT_PER_MINUTE`, `CHAT_RATE_LIMIT_PER_DAY`.

Nombres en los fronts (sin abrir `.env`; claves según `docs/repos-finales.md:25,33` y `vite.config.js`): `Fron-Servitec` usa `VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT`; `Servitec-admin-front` usa `VITE_API_URL`, `VITE_PORT`.

## 7. Instalación posterior del YAML (tarea fuera de esta corrida)

Nota: cada repositorio final tiene 1 commit en `main`; no consta protección de rama ni runs de CI.

1. En cada repositorio final, crear una rama corta desde `main` (p. ej. `feat/ci-pipeline`).
2. Copiar el anexo `D-41-servitec-ci.yml` como `.github/workflows/servitec-ci.yml` en cada uno de los tres repositorios, retirando solo la línea de encabezado «PROPUESTO». Validar que GitHub lo reconoce como workflow.
3. Primera corrida: push de la rama o disparo manual `workflow_dispatch`.
4. Triage esperado:
   - **G1 roja por `chat_messages`:** la compuerta funciona; corregir el esquema del repo `Servitec-api` (nueva migración Flyway que cree la tabla que exige `validate`) en esa rama y repetir. No ajustar el YAML para «pasar».
   - **Falla el servicio PostgreSQL:** revisar healthcheck (`pg_isready`) y credenciales efímeras del runner.
   - **Falla lint/build (G2/G3):** corregir en la rama; no tocar los comandos de la compuerta.
5. Solo tras checks verdes, abrir el PR a `main` y **entonces** activar la protección de `main` (§2) con los nombres de job requeridos: `Backend tests`, `Front lint+build`, `Admin lint+build`.
6. La captura del primer run real se toma en ese momento (§8).

## 8. Captura del pipeline

**Captura del pipeline: no ejecutable en esta corrida.** Motivo exacto: no existe un workflow de CI instalado en `Fron-Servitec`, `Servitec-admin-front` ni `Servitec-api` (glob oculto de `.github/workflows/` vacío en los tres, constatado el 2026-12-15 en los clones congelados), por tanto no hay ninguna corrida real de pipeline que capturar. El workflow anexo `D-41-servitec-ci.yml` es una propuesta validada solo por parseo YAML: no está instalado en ninguno de los tres repositorios ni ha sido ejecutado, y no se afirma ningún resultado verde de ninguna compuerta. No se crea `_evidencias/` ni se fabrica ni simula captura alguna. La captura corresponderá al paso posterior de instalación descrito en §7, tras la primera corrida real.

## 9. Trazabilidad y referencias

| Pieza | Fuente exacta |
| --- | --- |
| Pines y regla de procedencia | `docs/repos-finales.md:7-15` (Fron-Servitec @ `163cf4e9…`, Servitec-admin-front @ `da7b5c28…`, Servitec-api @ `8366a31d…`, `main`, 1 commit cada uno). |
| Ausencia de CI en los tres repos | Glob oculto `.github/**/*` vacío en `Fron-Servitec`, `Servitec-admin-front` y `Servitec-api` (y en `ServitecPI`); sin `Jenkinsfile`, `.gitlab-ci.yml`, `.circleci/**` ni `azure-pipelines.yml`; glob `**/*.{yml,yaml}` en los tres solo devuelve `Servitec-api/src/main/resources/application.yml` y `src/test/resources/application-test.yml`; `**/render.yaml` sin archivos; `Servitec-api/tools/` solo contiene `chat-eval/`. Método y resultados literales en el manifiesto. |
| Backend: versión y wrapper | `Servitec-api/pom.xml:10` (Spring Boot 4.1.0), `pom.xml:22` (`java.version=17`), `README.md:3,7` (Java 17+), `mvnw:1` y `.mvn/wrapper/maven-wrapper.properties:3` (Apache Maven 3.9.16). |
| Backend: Docker (Java 21 solo imagen) | `Servitec-api/Dockerfile:5` (maven:3.9-eclipse-temurin-21), `:13` (`mvn -B -q -DskipTests package`), `:16` (eclipse-temurin:21-jre), `:20,23` (`db/migrations`, `SPRING_FLYWAY_LOCATIONS=filesystem:/app/db/migrations`), `:24-25,28` (`SERVER_PORT=8080`/`${PORT:-8080}`). |
| Backend: tests, perfil y variables | 4 clases y 17 métodos `@Test` en `Servitec-api/src/test/java/com/servitec/`: `ApiIntegrationTest.java` (12: líneas 59,68,78,96,113,129,144,168,186,205,236,269; `@ActiveProfiles("test")` línea 33), `BootstrapContextTest.java` (1: línea 11; `@ActiveProfiles("test")` línea 8), `P07DatabaseFailureTest.java` (1: línea 30; `@ActiveProfiles("test")` línea 21; `@MockitoBean` líneas 27-28) y `service/ChatRateLimitServiceTest.java` (3: líneas 14,25,34); `application-test.yml:3,4-5,8,12,16`; `application.yml:8,13,16-22,25-39,42`. No ejecutados en la auditoría (`docs/repos-finales.md:52`). |
| Bloqueo `chat_messages` | `Servitec-api/db/migrations/V5__chat_feedback.sql:1-8` (solo `ALTER TABLE IF EXISTS chat_messages ADD COLUMN …`; la tabla la crea Hibernate); `docs/repos-finales.md:49-51`; D-33/D-40 y DEC-184. |
| Front / admin: scripts y config | `Fron-Servitec/package.json:6-11` (`lint`=`eslint .`, sin test/typecheck; `@playwright/test` línea 27; `eslint` línea 33), `eslint.config.js:1-29`, `tests/users.test.ts:1-8` sin `playwright.config.*` ni script `test`, `vite.config.js:18` (puerto 5173); `Servitec-admin-front/package.json:6-11` (`lint`=`oxlint` línea 9; `oxlint` línea 23, `vite` línea 24; sin test/typecheck), `.oxlintrc.json:1-8`, `vite.config.js:13` (puerto 5174). `package-lock.json` presente en la raíz de ambos. `.env` y `.env.example` presentes en ambos (no abiertos). |
| `tools/chat-eval` | `Servitec-api/tools/chat-eval/README.md:8-9,18,37-45,49` y `chat-eval.mjs:15` (URL Render por defecto no verificada). |
| Sintaxis del workflow (forma) | GitHub Docs, *Understanding GitHub Actions*: https://docs.github.com/en/actions/get-started/understanding-github-actions (workflow YAML en `.github/workflows/`, eventos, jobs y steps secuenciales). IBM (ramas cortas que vuelven a principal, roles Gitflow), MTP (integración→compilación→pruebas→artefacto→feedback), InventiveHQ (anatomía del workflow) y DevToolbox (GitHub Flow) se usaron solo como snippet de forma en la investigación del planificador; ninguna afirma hechos de este repo. |
| Procedencia histórica | Manifiesto §Anexo histórico (constataciones 2026-12-10) y DEC-078…081, DEC-080/081; no describen el estado actual. |
| Forma de este documento y reglas | Precedentes D-31/D-34/D-37/D-38 y `AGENTS.md` (JSON primero, carpeta destino, no mezclar repos). |

**Desvío:** la web sugiere crear el workflow en `.github/workflows/` del repo objetivo y ejecutarlo; por `AGENTS.md` (no mezclar repos), el YAML queda como anexo propuesto no instalado, y su instalación es el paso posterior de §7.
