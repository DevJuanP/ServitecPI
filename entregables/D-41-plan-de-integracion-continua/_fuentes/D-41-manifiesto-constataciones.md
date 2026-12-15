# D-41 — Manifiesto de constataciones

| Campo | Valor |
| --- | --- |
| Entregable | D-41 · Plan de integración continua |
| Repos medidos | 3 repositorios finales: `Fron-Servitec`, `Servitec-admin-front`, `Servitec-api` |
| Rama | `main` en los tres |
| HEADs congelados | `Fron-Servitec` @ `163cf4e9d0d055ffaa932dc70186d17554291760` (84 tracked); `Servitec-admin-front` @ `da7b5c28b94abc8a0e9afc4c48490ad95babf544` (58 tracked); `Servitec-api` @ `8366a31d1f2f7a724b063dafbe0a296d41fbe152` (109 tracked); 1 commit cada uno |
| Fecha de auditoría | 2026-12-15 |
| Documento que sustenta | [`../D-41-plan-integracion-continua.md`](../D-41-plan-integracion-continua.md) |
| Anexo | [`../D-41-servitec-ci.yml`](../D-41-servitec-ci.yml) |
| Método | Lectura directa y globs sobre `../repos-finales/` (solo lectura; sin fetch/pull/checkout; sin abrir `.env`; sin ejecutar `mvn`/`npm`/workflows) |
| Límites | No se ejecutaron tests, builds ni workflows; no hay runs ni despliegue verificados; sin secretos ni valores transcritos; sin código ni SQL copiado |

## 1. Pines y regla de procedencia

Fuente: `docs/repos-finales.md:7-15`.

| Aplicación | Repo remoto | Ruta local | Rama | HEAD |
| --- | --- | --- | --- | --- |
| Portal público (front) | `https://github.com/Yax-CalleCas/Fron-Servitec` | `../repos-finales/Fron-Servitec` | `main` | `163cf4e9d0d055ffaa932dc70186d17554291760` |
| Panel de administración (admin) | `https://github.com/Yax-CalleCas/Servitec-admin-front` | `../repos-finales/Servitec-admin-front` | `main` | `da7b5c28b94abc8a0e9afc4c48490ad95babf544` |
| API + migraciones | `https://github.com/Yax-CalleCas/Servitec-api` | `../repos-finales/Servitec-api` | `main` | `8366a31d1f2f7a724b063dafbe0a296d41fbe152` |

Cada repo tiene 1 commit en `main` y ningún workflow en `.github/workflows` (`docs/repos-finales.md:13`). El monorepo legado `../SERVITEC-Monorepo` (`DevJuanP/SERVITEC-Monorepo`) queda solo como antecedente histórico (`docs/repos-finales.md:15`); no se usa para describir el estado actual.

## 2. Constataciones sin fetch (2026-12-15, clones congelados)

| Comprobación | Método | Resultado literal |
| --- | --- | --- |
| Workflows en los 3 repos finales | Glob oculto `.github/**/*` en `../repos-finales` | **Sin archivos.** |
| Workflows en `ServitecPI` | Glob oculto `.github/**/*` (hidden) | **Sin archivos.** |
| Otros sistemas CI | Glob `**/{Jenkinsfile,.gitlab-ci.yml,.circleci/**,azure-pipelines.yml}` en los 3 repos | **Sin archivos.** |
| YAML en los 3 repos | Glob `**/*.{yml,yaml}` en los 3 repos | Solo `Servitec-api/src/main/resources/application.yml` y `Servitec-api/src/test/resources/application-test.yml` (ningún YAML de CI). |
| Blueprint Render | Glob `**/render.yaml` en `../repos-finales` | **Sin archivos.** |
| `tools/db-setup` / `node_modules` | Glob `**/{node_modules,tools/db-setup}` en `Servitec-api` | **Sin archivos**; `Servitec-api/tools/` solo contiene `chat-eval/`. |
| Config Playwright | Glob `**/playwright.config.*` en los 3 repos | **Sin archivos.** |
| Tests de admin | Glob `**/*test*` en `Servitec-admin-front` | **Sin archivos.** |
| Lockfiles | Glob `package-lock.json` en los 3 repos | Presentes en la raíz de ambos fronts (`Fron-Servitec`, `Servitec-admin-front`). |
| `.env` de fronts | Glob `.env*` en los 3 repos (solo listado, sin abrir) | `.env` y `.env.example` presentes en la raíz de ambos fronts; no se abrió su contenido. |
| Página de Actions de los 3 repos | No consultada (sin sesión/fetch) | No consta ningún run remoto. |

## 3. Archivos y líneas constatados por repo

### 3.1 `Servitec-api`

| Archivo | Líneas | Contenido constatado |
| --- | --- | --- |
| `pom.xml` | `:7-12` (SB 4.1.0 en `:10`), `:22` (`java.version=17`), `:56-60` (driver PostgreSQL) | Spring Boot 4.1.0; Java 17; dependencias de test y Flyway. |
| `pom.xml` | `:85-110` | Plugin Flyway; el comentario heredado menciona `tools/db-setup` (solo comentario, no implica que exista). |
| `mvnw` | `:1` (`#!/bin/sh`) | Wrapper Maven real. |
| `.mvn/wrapper/maven-wrapper.properties` | `:3` | Apache Maven 3.9.16. |
| `Dockerfile` | `:5` (`maven:3.9-eclipse-temurin-21`), `:13` (`mvn -B -q -DskipTests package`), `:16` (`eclipse-temurin:21-jre`), `:20,23` (`db/migrations`, `SPRING_FLYWAY_LOCATIONS=filesystem:/app/db/migrations`), `:24-25,28` (`SERVER_PORT=8080`, `EXPOSE 8080`, `${PORT:-8080}`) | Java 21 solo para construir/ejecutar la imagen; diverge del `pom.xml`/README (Java 17). |
| `src/main/resources/application.yml` | `:8` (import opcional `.env`), `:13` (datasource local `localhost:5432/servitec`), `:16-19` (`ddl-auto: update`, `:18`), `:20-22` (Flyway `filesystem:db/migrations`, `:22`), `:25-28` (rate limit chat 20/min, 300/día), `:29-34` (DeepSeek `DEEPSEEK_API_KEY`/`DEEPSEEK_MODEL`/`DEEPSEEK_URL` con respaldo local), `:35-37` (`JWT_SECRET` y expiración 120 min; valor por defecto no transcrito), `:38-39` (`CORS_ALLOWED_ORIGINS` default `localhost:5173,localhost:5174`), `:42` (`SERVER_PORT` 8080) | Configuración principal. |
| `src/test/resources/application-test.yml` | `:3` (`SPRING_DATASOURCE_URL`, default `jdbc:postgresql://localhost:5432/servitec_test`), `:4-5` (usuario/clave de test; valores no transcritos), `:8` (`ddl-auto: validate`), `:12` (`SPRING_FLYWAY_LOCATIONS:filesystem:db/migrations`), `:16` (`JWT_SECRET` de test; valor no transcrito) | Perfil `test`. |
| `README.md` | `:3,7` («Spring Boot 4.1 + Java 17», requisito Java 17+, wrapper Maven), `:36-47` (variables de entorno), `:51,77` (lista `V1`–`V4` + semillas: divergencia documental, no estado actual), `:58-81` (despliegue Render vía Docker; health `/api/productos` `:75`; variables `:69-73`) | Documentación del API. |
| `db/migrations/` | `V1`–`V4` + `V5__chat_feedback.sql` + `R__01`–`R__04` + `README.md` (9 SQL + README) | Migraciones reales en la carpeta. |
| `db/migrations/V5__chat_feedback.sql` | `:1-8` | Solo `ALTER TABLE IF EXISTS chat_messages ADD COLUMN …` (`feedback`, `feedback_comentario`, `feedback_en`); comentario `:2-4` declara que `chat_messages` la crea Hibernate, no Flyway. Ninguna migración crea `chat_messages`. |
| `src/test/java/com/servitec/ApiIntegrationTest.java` | `:33` (`@ActiveProfiles("test")`), `@Test` en `:59,68,78,96,113,129,144,168,186,205,236,269` (p01–p06/p08–p13, líneas 60–270) | 12 métodos. |
| `src/test/java/com/servitec/BootstrapContextTest.java` | `:8` (`@ActiveProfiles("test")`), `@Test` `:11` | 1 método. |
| `src/test/java/com/servitec/P07DatabaseFailureTest.java` | `:21` (`@ActiveProfiles("test")`), `@MockitoBean` `:27-28`, `@Test` `:30` | 1 método simulado. |
| `src/test/java/com/servitec/service/ChatRateLimitServiceTest.java` | `@Test` `:14,25,34` | 3 métodos unitarios sin Spring/BD. |
| `tools/chat-eval/README.md` | `:8-9`, `:18`, `:37-45`, `:49` | Node 18+, API viva con `DEEPSEEK_API_KEY`, URL Render por defecto `https://servitec-api-9ak9.onrender.com`, 7 casos, consume tokens. |
| `tools/chat-eval/chat-eval.mjs` | `:15` | URL por defecto de Render (no verificada). |

Total de tests: 17 métodos `@Test` en 4 clases; no ejecutados en la auditoría (`docs/repos-finales.md:52`).

### 3.2 `Fron-Servitec`

| Archivo | Líneas | Contenido constatado |
| --- | --- | --- |
| `package.json` | `:6-11` (`dev`=vite, `build`=vite build, `lint`=eslint ., `preview`=vite preview; sin `test` ni `typecheck`), `:15` (axios), `:18,20` (React 19), `:21` (react-router-dom 7), `:27` (`@playwright/test`), `:33` (eslint), `:39` (Vite 7) | Scripts y dependencias. |
| `eslint.config.js` | `:1-29` | Config flat `@eslint/js`, react-hooks, react-refresh. |
| `vite.config.js` | `:18` | Puerto por defecto 5173 vía `VITE_PORT`; comentarios heredados `:5-6` mencionan `apps/front/.env` y `tools/db-setup` (no estado actual). |
| `tests/users.test.ts` | `:1-8` | Importa `test`/`expect` de `@playwright/test`; no existe `playwright.config.*` ni script `test`. |
| `package-lock.json` | — | Presente en la raíz. |
| `.env`, `.env.example` | — | Presentes en la raíz; no abiertos; claves `VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT` según `docs/repos-finales.md:25`. |

### 3.3 `Servitec-admin-front`

| Archivo | Líneas | Contenido constatado |
| --- | --- | --- |
| `package.json` | `:6-11` (`dev`=vite, `build`=vite build, `lint`=oxlint `:9`, `preview`=vite preview; sin `test` ni `typecheck`), `:13` (axios), `:14-15` (React 19), `:16` (react-router-dom 7), `:23` (oxlint), `:24` (Vite 8) | Scripts y dependencias. |
| `.oxlintrc.json` | `:1-8` | Plugins `react`/`oxc`. |
| `vite.config.js` | `:13` | Puerto por defecto 5174 vía `VITE_PORT`; comentarios heredados `:5-6` mencionan `apps/admin/.env` y `tools/db-setup` (no estado actual). |
| `package-lock.json` | — | Presente en la raíz. |
| `.env`, `.env.example` | — | Presentes en la raíz; no abiertos; claves `VITE_API_URL`, `VITE_PORT` según `docs/repos-finales.md:33`. |
| Tests | Glob `**/*test*` | Sin archivos. |

## 4. Comandos CI: constatados vs bloqueados/excluidos

| Compuerta / comando | Estado | Motivo constatado |
| --- | --- | --- |
| G1 — `bash ./mvnw -B test` (raíz `Servitec-api`, bash sobre wrapper real Maven 3.9.16) | **Bloqueado por lectura** (no ejecutado) | Perfil `test` con `ddl-auto: validate` (`application-test.yml:8`) + Flyway `filesystem:db/migrations` (`:12`) + migraciones V1–V5 y seeds R__01–R__04 donde ninguna crea `chat_messages` (`V5:1-8` solo `ALTER TABLE IF EXISTS`): en una BD limpia la carga de contexto fallará. La 3.ª pasada de D-40 (DEC-184) no llegó a `validate` porque el smoke se detuvo antes por un error de autenticación de PostgreSQL. |
| G2 — `npm ci && npm run lint && npm run build` (raíz `Fron-Servitec`) | Constatado por archivo/script; **no ejecutado** | `package.json:6-11` (`lint`=eslint ., `build`=vite build), `eslint.config.js:1-29`, `package-lock.json` en la raíz. |
| G3 — `npm ci && npm run lint && npm run build` (raíz `Servitec-admin-front`) | Constatado por archivo/script; **no ejecutado** | `package.json:6-11` (`lint`=oxlint `:9`, `build`=vite build), `.oxlintrc.json:1-8`, `package-lock.json` en la raíz. |
| `tools/chat-eval` | Excluido de CI v1 | Requiere API viva y `DEEPSEEK_API_KEY` (`README.md:9`), URL Render por defecto no verificada (`:18`, `chat-eval.mjs:15`), consume tokens (`:49`) y hace login. |
| Tests de front (Playwright) | Excluido de CI v1 | `tests/users.test.ts:1-8` sin `playwright.config.*` ni script `test`. |
| Tests de admin | Excluido de CI v1 | No existen tests en `Servitec-admin-front`. |
| `db:verify` | Inexistente | `tools/db-setup` del monorepo legado ya no existe en los repos finales; no hay comando `db:verify`. |
| Typecheck | Excluido de CI v1 | Ningún `package.json` declara script de typecheck. |

## 5. Validación del YAML (2026-12-15)

Comando ejecutado (shell simple, un comando):

```
python -c "import yaml; d=yaml.safe_load(open(r'entregables/D-41-plan-de-integracion-continua/D-41-servitec-ci.yml',encoding='utf-8')); print(list(d.keys())); print(list(d['jobs'].keys()))"
```

Salida literal:

```
['name', True, 'permissions', 'concurrency', 'jobs']
['backend-test', 'front-build', 'admin-build']
```

Interpretación: PyYAML (YAML 1.1) parsea la clave `on:` como booleano `True`; es un artefacto del parser local y **no** invalida el workflow en GitHub Actions (que interpreta `on` como disparadores). El YAML es válido por parseo; **no está instalado ni ejecutado**, y no se afirma ningún resultado de corrida.

**Denegación de shell observada:** al ejecutar `git branch --show-current` el shell devolvió literalmente `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}`. Se aplicó la contingencia (comandos simples por separado y `python -c`); la rama se constató con `git status` y todos los pasos obligatorios (validación YAML, hashes, JSON, regeneración y commit) se completaron sin editar a mano los generados.

## 6. SHA-256 de los archivos del entregable (2026-12-15)

Hashes calculados después de la última edición de ambos archivos, con `python -c` + `hashlib.sha256` (un comando por archivo).

| Archivo | Ruta relativa a la carpeta D-41 | SHA-256 | Método |
| --- | --- | --- | --- |
| D-41-plan-integracion-continua.md | ./D-41-plan-integracion-continua.md | `f0cdacb68681db966b6c241f0631dc737a97edced5aa0036b6c24a56da9cab10` | python -c + hashlib.sha256 (2026-12-15) |
| D-41-servitec-ci.yml | ./D-41-servitec-ci.yml | `9f7c6f3077b90eda96007527131802c3307cdc63954081f303cc76924f88aada` | python -c + hashlib.sha256 (2026-12-15) |

No se incluye hash de este manifiesto.

## 7. Declaración de alcance (2026-12-15)

Nada de `../repos-finales/` fue modificado, ejecutado ni copiado a `entregables/` en esta corrida: solo lectura y globs. No se abrió ningún `.env`; no se transcribieron secretos, tokens, hashes BCrypt ni valores de credenciales. El YAML anexo usa solo una credencial efímera del runner rotulada como tal. No se ejecutaron `mvn`, `npm`, `chat-eval` ni workflows; no se disparó nada. Los únicos archivos actualizados son los del entregable D-41 en `ServitecPI` (plan `.md`, anexo YAML, este manifiesto), `data-entregables.json` (solo `donde` de D-41), las salidas regeneradas (ficha, `entregables/README.md`, `index.html`) y el anexo de decisiones DEC-186 (y DEC-187 por la denegación de shell registrada en §5).

---

# Anexo histórico — constataciones 2026-12-10 (monorepo legado; no describe el estado actual)

Método y resultados literales de las constataciones de esta corrida (2026-12-10). Nada del monorepo `../SERVITEC-Monorepo` fue modificado, ejecutado ni versionado en esta corrida: solo lectura (sin fetch/pull/checkout, sin abrir ningún `.env*`, sin ejecutar `mvn`/`npm`/`db:verify`, sin instalar workflows). Ningún valor de secreto se transcribe; de los `.env` solo se constata existencia/nombres ya declarados en D-38.

## 1. Relecturas (paso 1)

- `ServitecPI`: entrada D-41 de `data-entregables.json` (estado `falta`, contenido «Ramas, pipeline, compuertas de calidad y ambientes; captura del pipeline.», donde «No existe plan de CI.», falta «Definir el flujo de ramas y montar el pipeline con captura.», `dependeDe: [D-36]`, destino `entregables/D-41-plan-de-integracion-continua/`); ficha generada `D-41-plan-de-integracion-continua.md` (no editada a mano); `AGENTS.md`; `plan-de-accion.md` (carril CI: Juan — Backend/Datos/CI, titular de D-41); `docs/decisiones.md` hasta DEC-077 (líneas 916–926; bloqueo `chat_messages` del smoke en D-40).
- Monorepo (solo lectura): `apps/api/pom.xml` (`java.version=17` línea 22; plugins 78–112); `apps/api/src/test/resources/application-test.yml:1-19` (perfil test, `servitec_test`, `validate`); las 3 clases de test en `apps/api/src/test/java/com/servitec/` (`BootstrapContextTest`, `ApiIntegrationTest`, `P07DatabaseFailureTest`); `apps/front/package.json:6-11` (`dev`/`build`/`lint`=`eslint .`/`preview`, sin test ni typecheck); `apps/admin/package.json:6-11` (`lint`=`oxlint`, sin test ni typecheck); `tools/db-setup/package.json:10-16` (`db:verify` entre otros); `render.yaml:1-103`; `apps/api/Dockerfile:1-26` (temurin-21, diverge de pom 17 — declarado); `apps/api/src/main/resources/application.yml:26-36` y `:9-15` (solo nombres de variables).
- D-38 completo (guía de instalación: ambientes, puertos, `tools/db-setup/.env` como origen de verdad local, `servitec_test`); D-36 §3 (identificación `main@33a17d8…`); manifiesto/ejecución de D-40 §§1–4 (bloqueo `chat_messages`, DEC-077).
- Glob `**/playwright.config.*` en `apps/front`: **sin archivos** (confirma: `tests/users.test.ts` sin config ni script).

## 2. Constataciones sin fetch (paso 2)

| Comprobación | Método | Resultado literal |
| --- | --- | --- |
| Workflows en `ServitecPI` | Glob oculto `.github/**/*` (hidden) | **Sin archivos.** |
| Workflows en `SERVITEC-Monorepo` | Glob oculto `.github/**/*` (hidden, path `../SERVITEC-Monorepo`) | **Sin archivos.** |
| Otros CI en el monorepo | Glob `**/Jenkinsfile`, glob `**/.gitlab-ci.yml` | **Sin archivos en ambos.** |
| Rama/HEAD monorepo (sin fetch) | Lectura de `.git/HEAD`; `git rev-parse` vía `python -c` + subprocess (lista de argumentos; solo lectura) | `.git/HEAD` → `ref: refs/heads/feat/paul-cambios`. HEAD = `feat/paul-cambios` = `origin/feat/paul-cambios` = `824491c8c928f526c32a1a9c910139a267b8b7b9`. `main` local = `origin/main` (refs locales) = `ca7dafa26ae7246a4d416661e3f6025db5dbc209`. |
| Rama/HEAD `ServitecPI` | `git status` | Rama `entregable/D-41-plan-de-integracion-continua`, árbol limpio al iniciar. |

**Discrepancia declarada (no reconciliada):** las refs locales del monorepo (`main` @ `ca7dafa…`) difieren del SHA auditado en D-36 (`main` @ `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`). Sin fetch no se afirma el estado remoto hoy; mandan los valores re-leídos en esta corrida. En `ServitecPI`, el patrón observado es rama `entregable/D-xx-…` → PR → squash a `main`; los packed-refs locales de `main` y `origin/main` difieren entre sí y no se reconcilian sin fetch. La protección de `main` no consta en ningún archivo leído: toda protección es propuesta posterior no instalada ni constatada.

**Discrepancia declarada — proveedor IA:** `render.yaml:52-58` actual (rama local `feat/paul-cambios`) declara `CHAT_PROVIDER=gemini`/`GEMINI_MODEL`/`GEMINI_API_KEY`, mientras D-38/D-36 fijaron DeepSeek (`main@33a17d8…`) y `application.yml:28-36` trae defaults vacíos GEMINI/DEEPSEEK/WATSON con fallback local comentado (`:26-27`). D-41 solo lista nombres (§6 del plan); el proveedor vigente corresponde al monorepo al momento de instalar.

**Divergencia JDK declarada:** `apps/api/Dockerfile:2` usa temurin-21 y D-38 §1.1 exige JDK 21, pero `apps/api/pom.xml:22` fija `java.version=17` (en D-40 se observó JDK 25). Manda la corrida real; el YAML propuesto usa temurin 21 según Dockerfile/D-38.

## 3. Captura intentada (paso 3) — Rama B

- URL: `https://github.com/DevJuanP/SERVITEC-Monorepo/actions`
- Sesión autenticada: **no** (webfetch sin sesión).
- Resultado literal observado: página genérica de bienvenida de GitHub Actions («Automate your workflow from idea to production…»), con enlaces de «Sign in»/«Sign up»; **sin lista de workflows ni de runs visibles**. No prueba por sí sola la ausencia remota, pero coincide con el glob oculto vacío en ambos repos (§2).
- No apareció ningún run real constatable. **No se disparó nada** (ni `Run workflow`/`workflow_dispatch` ni re-runs) y no se fabricó ninguna imagen.
- **Resultado: rama B.** No se crea `_evidencias/` y el plan incluye en su §8 el texto literal de la spec («Captura del pipeline: no ejecutable en esta corrida. …»). `statusCheckRollup` vacío en PRs #9–24 de `ServitecPI` (hecho del orquestador) refuerza la misma constatación.

## 4. Validación del YAML (paso 5)

Comando ejecutado (shell simple):

```
python -c "import yaml, json; d=yaml.safe_load(open(r'entregables/D-41-plan-de-integracion-continua/D-41-servitec-ci.yml',encoding='utf-8')); print(list(d.keys())); print(list(d.get('jobs',{}).keys()))"
```

Salida literal:

```
['name', True, 'permissions', 'concurrency', 'jobs']
['backend-test', 'front-build', 'admin-build']
```

Interpretación: PyYAML (YAML 1.1) parsea la clave `on:` como booleano `True`; es un artefacto del parser local y **no** invalida el workflow en GitHub Actions (que interpreta `on` como disparadores). Lo constatado por parseo son las claves de jobs: `backend-test`, `front-build`, `admin-build`, más `name`, `permissions` y `concurrency`. El YAML es válido por parseo; **no está instalado ni ejecutado**, y no se afirma ningún resultado de corrida.

## 5. Versiones y comandos constatados (sin ejecutar el monorepo)

- Backend: wrapper Maven 3.9.16 (`apps/api/mvnw` + `.mvn/wrapper`); `pom.xml:22` Java 17; tests: 3 clases, 14 métodos (`BootstrapContextTest` 1, `ApiIntegrationTest` 12, `P07DatabaseFailureTest` 1); perfil `test` → `servitec_test`, `ddl-auto: validate`, Flyway `filesystem:../../db/migrations` (`application-test.yml:3-12`).
- Front: `dev=vite`, `build=vite build`, `lint=eslint .`, sin test/typecheck; Playwright en devDependencies sin config ni script. Admin: `lint=oxlint`, sin test/typecheck. `package-lock.json` presente en ambos (constado por el planificador; no se ejecutó `npm`).
- `db-setup`: `setup`/`db:create`/`db:migrate`/`db:verify`/`db:reset` (`package.json:10-16`); sin `node_modules` en disco (D-40 §1) → `db:verify` no ejecutado y fuera de CI v1.
- **Bloqueo vigente:** smoke `BootstrapContextTest` falló dos veces en D-40 (DEC-077) por `missing table [chat_messages]` (Hibernate `validate` contra Flyway v4, también con URL explícita a `servitec_test`); batería de D-39 suspendida (§8) sin que corriera ningún test de negocio. El «14/14» del README (2026-10-18) es histórico, no evidencia vigente.

## 6. Declaración de alcance

Nada del monorepo fue modificado, copiado a `entregables/` ni versionado en esta corrida. Los únicos archivos nuevos son los del entregable D-41 en `ServitecPI` (plan `.md`, anexo YAML propuesto y este manifiesto), más la actualización del JSON, la regeneración de salidas y el anexo DEC-078…081. No se leyó ningún valor de `.env*` de ningún repo.
