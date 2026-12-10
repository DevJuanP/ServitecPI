# D-41 — Manifiesto de constataciones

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
