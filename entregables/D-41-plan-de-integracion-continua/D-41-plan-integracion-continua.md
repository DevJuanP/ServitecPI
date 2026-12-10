# D-41 — Plan de integración continua

| Campo | Valor |
| --- | --- |
| Entregable | **D-41 · Plan de integración continua** |
| Repo objetivo | `https://github.com/DevJuanP/SERVITEC-Monorepo` |
| Destino | `entregables/D-41-plan-de-integracion-continua/` |
| Rama auditada (D-36) | `main` @ `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` |
| Rama local constatada en esta corrida (sin fetch) | monorepo HEAD → `feat/paul-cambios` @ `824491c8c928f526c32a1a9c910139a267b8b7b9`; `main` local y `origin/main` (refs locales) @ `ca7dafa26ae7246a4d416661e3f6025db5dbc209`. **Discrepancia** con el SHA de D-36 declarada sin afirmar el estado remoto hoy, sin fetch. |
| Estado | **Pipeline propuesto, no instalado.** El YAML anexo `D-41-servitec-ci.yml` es una propuesta validada solo por parseo YAML: no está instalado en el monorepo ni ha sido ejecutado, y no se afirma ningún resultado verde de ninguna compuerta. |
| Depende de | D-36 (hecho) |
| Manifiesto de constataciones | [`_fuentes/D-41-manifiesto-constataciones.md`](_fuentes/D-41-manifiesto-constataciones.md) |

> **Desvío declarado.** La documentación web de GitHub sugiere crear el workflow en `.github/workflows/` del repo objetivo y ejecutarlo. Aquí manda la regla de `AGENTS.md` de no mezclar repos en un mismo commit: el YAML va como **anexo propuesto** en este repo y su instalación en `SERVITEC-Monorepo` es una tarea posterior (§7), fuera de esta corrida.

## 1. Diagnóstico constatado

**No existe CI instalado en ninguno de los dos repos**, constatado el 2026-12-10 con el método siguiente (detalle en el manifiesto):

- Glob oculto de `.github/**/*` vacío en `SERVITEC-Monorepo` y en `ServitecPI`; glob de `**/Jenkinsfile` y `**/.gitlab-ci.yml` en el monorepo también sin archivos. No hay ningún workflow de ningún sistema de CI en disco.
- Página de Actions del monorepo consultada **sin sesión** (`https://github.com/DevJuanP/SERVITEC-Monorepo/actions`): página genérica de bienvenida de GitHub Actions, sin lista de workflows ni de runs. No prueba por sí sola la ausencia remota (sin sesión), pero coincide con la ausencia local constatada.
- `statusCheckRollup` vacío en los PRs #9–24 de `ServitecPI` (hecho del orquestador): ningún check de CI aparece asociado a esos PRs.
- **Discrepancia de referencias sin fetch:** las refs locales leídas de `.git` del monorepo (HEAD → `feat/paul-cambios` @ `824491c…`, `main`/`origin/main` locales @ `ca7dafa…`) no coinciden con el SHA auditado en D-36 (`main` @ `33a17d8…`). Sin fetch no se afirma el estado remoto hoy ni se reconcilia la divergencia; se declara tal cual. En `ServitecPI`, HEAD es `entregable/D-41-plan-de-integracion-continua` y los packed-refs locales de `main` y `origin/main` difieren entre sí; tampoco se reconcilia sin fetch. El patrón del curso observado en `ServitecPI` es rama `entregable/D-xx-…` → PR → squash a `main`.
- **Protección de `main`: no consta en ningún archivo.** Toda protección propuesta en §2 es configuración posterior, no instalada ni constatada.

## 2. Flujo de ramas

Propuesta: **GitHub Flow simplificado**, rotulada como propuesta en lo que no consta.

- **`main` es la única rama larga y desplegable.** Todo el trabajo nace de `main` y vuelve a `main` por PR.
- **Ramas cortas, una por trabajo:** `feat/<slug>` en el monorepo; en `ServitecPI`, la convención del curso `entregable/D-xx-<slug>`. Cada rama corta vive lo justo para su PR.
- **Deuda declarada:** hoy existe una rama larga por persona, `feat/paul-cambios` en el monorepo (HEAD constatado). Se propone acortarla con trabajo futuro, **sin reescribir historia** ya compartida.
- **Todo cambio entra por PR con revisión cruzada** de alguien que no lo redactó: es la compuerta humana (G4, §4) y la regla de «JSON primero» de `AGENTS.md`. Ningún push directo a `main`.
- **Merge:** en `ServitecPI` lo observado es **squash** (patrón del curso). Para el monorepo se **propone squash** (historial lineal), rotulado propuesta: el ajuste de GitHub para el monorepo **no consta**.
- **Protección de `main` PROPUESTA** (configuración posterior de GitHub, no instalada ni constatada): PR obligatorio, 1 aprobación cruzada, checks requeridos (los nombres de job de §3) y sin force-push. Solo se activa tras checks verdes (§7).

## 3. Pipeline definido

Forma según GitHub Actions: workflow YAML en `.github/workflows/`, eventos `push`/`pull_request`/manual, jobs en paralelo ordenados con `needs`, steps secuenciales dentro de cada job (ver §9).

**Disparadores:** `push` a `main` y a `feat/**`; `pull_request` a `main`; `workflow_dispatch` (manual, para la primera corrida, §7).

**Orden de jobs (`needs`):** `backend-test` → (`front-build`, `admin-build`). Los builds de front consumen minutos de runner: tiene sentido pagarlos solo si la API carga y sus tests pasan. `permissions: contents: read` y `concurrency` por rama que cancela corridas viejas en curso.

| Job | Pasos | Detalle constatado |
| --- | --- | --- |
| `backend-test` | `actions/checkout@v4` → `actions/setup-java@v4` (temurin 21, caché Maven con `apps/api/pom.xml`) → servicio PostgreSQL efímero → `./mvnw -B test` en `apps/api` | Java 21 desde `apps/api/Dockerfile:2` (temurin-21) y D-38 §1.1; **divergencia declarada:** `apps/api/pom.xml:22` fija `java.version=17`. Manda la corrida real. Servicio PG: imagen `postgres:17` (propuesta de runner: D-38 §1.1 documenta PG 18 local con «13+ funciona» y D-40 observó PostgreSQL 17.10 en local; la versión del servicio del runner es hilo del runner, no requisito del proyecto), BD `servitec_test`, healthcheck `pg_isready`. Env de test por nombres de `application-test.yml:3-5` (`SPRING_DATASOURCE_URL/USERNAME/PASSWORD`): URL JDBC a `servitec_test` en `localhost:5432`, usuario/clave de test del runner efímero (rotulados como tales en el YAML; ninguno es un secreto de producción). |
| `front-build` | checkout → `actions/setup-node@v4` (Node 22.12.0, caché npm con `apps/front/package-lock.json`) → `npm ci` → `npm run lint` → `npm run build` en `apps/front` | Node desde `render.yaml:75` (`NODE_VERSION=22.12.0`); scripts literales de `apps/front/package.json:6-11`. |
| `admin-build` | ídem en `apps/admin` | Lint es `oxlint` (`apps/admin/package.json:9`), no eslint. |

El esqueleto completo y literal está en el anexo `D-41-servitec-ci.yml` (primera línea: «PROPUESTO — NO INSTALADO. Copiar como .github/workflows/servitec-ci.yml en SERVITEC-Monorepo.»), validado solo por parseo YAML (§9 y manifiesto).

## 4. Compuertas de calidad

| Compuerta | Comando exacto | Pasa si | Falla si |
| --- | --- | --- | --- |
| **G1** — Tests backend | `./mvnw -B test` (en `apps/api`) | Código de retorno 0 con la suite completa (3 clases: `BootstrapContextTest` 1 método, `ApiIntegrationTest` 12 métodos p01–p06 + p08–p13, `P07DatabaseFailureTest` 1 método = 14 métodos) contra PostgreSQL efímero `servitec_test` (perfil `test` → Flyway `filesystem:../../db/migrations`, `ddl-auto: validate`, `application-test.yml:1-19`) | RC ≠ 0. **Ojo:** la suite incluye el smoke `BootstrapContextTest`; si el contexto no carga por la tabla `chat_messages` ausente en el esquema Flyway v4 (bloqueo D-40/DEC-077), G1 se pone roja por esa misma causa: es la compuerta funcionando, no un defecto del YAML. |
| **G2** — Front lint + build | `npm ci && npm run lint && npm run build` (en `apps/front`; `lint` = `eslint .`, `build` = `vite build`) | RC 0 en los tres comandos | RC ≠ 0 en cualquiera |
| **G3** — Admin lint + build | `npm ci && npm run lint && npm run build` (en `apps/admin`; `lint` = `oxlint`, `build` = `vite build`) | RC 0 en los tres comandos | RC ≠ 0 en cualquiera |
| **G4** — Revisión cruzada (humana) | PR a `main` revisado por quien no lo redactó | Aprobación cruzada registrada en el PR | Sin revisión, o revisión del propio autor |

**Ningún verde se afirma.** La primera corrida real se espera **roja en G1** hasta que el monorepo incorpore en su esquema Flyway la tabla que exige Hibernate `validate` (tarea posterior del monorepo, fuera de esta corrida; ver §7). El estado de G2/G3 en una primera corrida es desconocido hasta ejecutarla. El «14/14» del README histórico (2026-10-18) no es evidencia vigente; la batería de D-39 quedó suspendida en D-40 (§8 allí) y ningún test de negocio corrió.

**Exclusiones cerradas, con motivo:**

| Excluido de CI v1 | Motivo constatado |
| --- | --- |
| Typecheck | Ningún `package.json` de front/admin declara script de typecheck (solo `dev`/`build`/`lint`/`preview`). |
| Tests de front | Existe `tests/users.test.ts` (Playwright, `@playwright/test` en devDependencies) pero **sin `playwright.config.*` ni script** en `apps/front/package.json`: no hay comando constado que ejecutar. No es compuerta v1. |
| `db:verify` | Exige `node_modules` (ausente en disco, D-40 §1) y el `.env` de la máquina local (origen de verdad `tools/db-setup/.env`, D-38 §3.1). Es verificación **LOCAL** previa (D-38), no un job de CI v1: meterlo exigiría fabricar secretos de superusuario en el runner. |
| Despliegue a Render | Fuera de CI v1: la producción se describe en D-38 §6 y no se despliega desde este pipeline propuesto. |

## 5. Ambientes

Remisión sin duplicar: **instalación = D-38** (§§1, 3, 4.4, 6), **contrato API = D-34**, **identificación del repo = D-36**, puertos y defectos públicos = `application-test.yml` y `application.yml` vigentes en el monorepo.

| Ambiente | API | Front | Admin | PostgreSQL | Notas |
| --- | --- | --- | --- | --- | --- |
| Local (D-38) | 8080 | 5173 | 5174 | 5432 | JDK 21 exigido vía D-38 §1.1 (divergencia `pom.xml:22` = 17 y JDK 25 observado en D-40 declaradas); origen de verdad de variables locales: `tools/db-setup/.env` (D-38 §3.1, solo nombres). |
| Test / CI (propuesto) | — (tests) | — (build) | — (build) | Efímero del runner, BD `servitec_test`, Flyway `filesystem:../../db/migrations`, `ddl-auto: validate` (`application-test.yml:1-12`) | `SPRING_DATASOURCE_URL` reasignada a `servitec_test` (D-38 §4.4). Credenciales de test por defecto del perfil (nombres en §6), nunca valores de producción. |
| Render (producción, D-38 §6) | Servicio Docker (`apps/api/Dockerfile`, healthcheck `/api/productos`, `render.yaml:24`) | Estático (`rootDir: apps/front`, `npm ci && npm run build`, `NODE_VERSION=22.12.0`) | Estático (`rootDir: apps/admin`, ídem) | Base gestionada `servitec-db` (4 recursos en `render.yaml`) | Sin `docker-compose` en el repo; ningún recurso es ejecutable en esta sesión sin servicios previos. |

**Discrepancia declarada — proveedor de IA en producción.** D-38/D-36 fijaron DeepSeek sobre `main@33a17d8…`. La lectura actual de `render.yaml` en la rama local `feat/paul-cambios` declara `CHAT_PROVIDER=gemini` con `GEMINI_API_KEY` (`render.yaml:52-58`), mientras `application.yml:28-36` trae defaults vacíos para GEMINI/DEEPSEEK/WATSON con fallback local comentado (`application.yml:26-27`). El detalle del proveedor corresponde al monorepo en la rama que se instale; D-41 solo lista nombres de variables (§6) y remite a D-38 §6 y al `render.yaml`/`application.yml` vigentes al instalar. Ningún valor secreto se transcribe.

## 6. Secretos y variables (solo nombres, sin valores)

**CI v1 no requiere ningún secreto de repositorio:** la BD es efímera del runner y los defaults del perfil `test` constan en `application-test.yml` (no son secretos; no se reproducen aquí más allá de lo ya declarado en D-38).

Nombres de test sobreescribibles por entorno: `SPRING_DATASOURCE_URL`, `SPRING_DATASOURCE_USERNAME`, `SPRING_DATASOURCE_PASSWORD`, `JWT_SECRET` (`application-test.yml:3-5,16`). En el YAML anexo solo aparecen credenciales efímeras del runner, rotuladas como tales; no hay ningún `secrets.*`.

Nombres de variables de producción en Render, según `render.yaml`/`application.yml` vigentes **al momento de instalar** (no copiar valores de ningún `.env`): `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `JWT_SECRET`, `CORS_ALLOWED_ORIGINS`, `VITE_API_URL`, `VITE_ADMIN_URL`, y el proveedor de IA que conste en ese momento entre `CHAT_PROVIDER`, `GEMINI_API_KEY`, `GEMINI_MODEL`, `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL` (`application.yml:28-36`). Sin API key del proveedor, el backend usa el modo local (`application.yml:26-27`).

## 7. Instalación posterior del YAML (tarea fuera de esta corrida)

1. Crear una rama de trabajo en el monorepo (p. ej. `feat/ci-pipeline`) desde `main`.
2. Copiar el anexo `D-41-servitec-ci.yml` como `.github/workflows/servitec-ci.yml` en `SERVITEC-Monorepo`, retirando solo la línea de encabezado «PROPUESTO». Validar que GitHub lo reconoce como workflow.
3. Primera corrida: push de la rama o disparo manual `workflow_dispatch`.
4. Triage esperado:
   - **G1 roja por `chat_messages`:** la compuerta funciona; corregir el esquema del monorepo (nueva migración Flyway que cree la tabla que exige `validate`) en esa rama y repetir. No ajustar el YAML para «pasar».
   - **Falla el servicio PostgreSQL:** revisar healthcheck (`pg_isready`) y credenciales efímeras del runner.
   - **Falla lint/build (G2/G3):** corregir en la rama; no tocar los comandos de la compuerta.
5. Solo tras checks verdes, abrir el PR y **entonces** activar la protección de `main` (§2) con los nombres de job requeridos: `Backend tests`, `Front lint+build`, `Admin lint+build`.
6. La captura del primer run real se toma en ese momento (§8, rama A).

## 8. Captura del pipeline

**Captura del pipeline: no ejecutable en esta corrida.** Motivo exacto: no existe un workflow de CI instalado en `SERVITEC-Monorepo` ni en este repo (glob oculto de `.github/workflows/` vacío en ambos, constatado el 2026-12-10; la página de Actions del monorepo consultada sin sesión no mostró ningún run), por tanto no hay ninguna corrida real de pipeline que capturar. El workflow anexo `D-41-servitec-ci.yml` es una propuesta validada solo por parseo YAML: no está instalado en el monorepo ni ha sido ejecutado, y no se afirma ningún resultado verde de ninguna compuerta. La captura corresponderá al paso posterior de instalación descrito en §7, tras la primera corrida real.

## 9. Trazabilidad y referencias

| Pieza | Fuente exacta |
| --- | --- |
| Ausencia de CI en ambos repos | Glob oculto `.github/**/*` vacío en ambos; `**/Jenkinsfile` y `**/.gitlab-ci.yml` vacíos en el monorepo; webfetch sin sesión a `https://github.com/DevJuanP/SERVITEC-Monorepo/actions` (página genérica sin runs visibles); `statusCheckRollup` vacío en PRs #9–24 de `ServitecPI` (hecho del orquestador). Método y resultados literales en el manifiesto. |
| Referencias de ramas (sin fetch) | `.git/HEAD` y refs del monorepo (`feat/paul-cambios` @ `824491c…`; `main`/`origin/main` locales @ `ca7dafa…`), contrastadas con D-36 (`main` @ `33a17d8…`): discrepancia declarada. |
| Backend: tests y perfil test | `apps/api/pom.xml:22` (Java 17), `:78-112` (plugins); wrapper Maven (`mvnw` + `.mvn/wrapper`, Maven 3.9.16); 3 clases de test en `apps/api/src/test/java/com/servitec/`; `apps/api/src/test/resources/application-test.yml:1-19`. |
| Bloqueo `chat_messages` | Manifiesto de D-40 §§1, 2 bis, 4 y DEC-077 (`docs/decisiones.md:916-926`). |
| Front / admin: scripts | `apps/front/package.json:6-11` (`lint`=`eslint .`, sin test/typecheck; `@playwright/test` en devDependencies), `tests/users.test.ts:1-3` sin `playwright.config.*` ni script; `apps/admin/package.json:6-11` (`lint`=`oxlint`, sin test/typecheck). `package-lock.json` presente en ambos. |
| `db:verify` y verificación local | `tools/db-setup/package.json:10-16`; sin `node_modules` en disco (D-40 §1); D-38 §§3.1–3.2. |
| Ambientes, puertos y Render | D-38 §§1, 3, 4.4, 6; `render.yaml:1-103` (lectura actual; discrepancia de proveedor declarada en §5); `apps/api/Dockerfile:1-26`; `apps/api/src/main/resources/application.yml:26-36` (solo nombres de variables). |
| Sintaxis del workflow (forma) | GitHub Docs, *Understanding GitHub Actions*: https://docs.github.com/en/actions/get-started/understanding-github-actions (workflow YAML en `.github/workflows/`, eventos, jobs con `needs`, steps secuenciales). IBM (ramas cortas que vuelven a principal, roles Gitflow), MTP (integración→compilación→pruebas→artefacto→feedback), InventiveHQ (anatomía del workflow) y DevToolbox (GitHub Flow) se usaron solo como snippet de forma en la investigación del planificador; ninguna afirma hechos de este repo. |
| Forma de este documento y reglas | Precedentes D-31/D-34/D-37/D-38 y `AGENTS.md` (JSON primero, carpeta destino, no mezclar repos). |

**Desvío:** la web sugiere crear el workflow en `.github/workflows/` del repo objetivo y ejecutarlo; por `AGENTS.md` (no mezclar repos), el YAML queda como anexo propuesto no instalado, y su instalación es el paso posterior de §7.
