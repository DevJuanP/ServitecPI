# D-36 — Manifiesto del monorepo externo (refs, conteos e historial)

> **Actualización 2026-12-10 (reauditoría).** La auditoría original se hizo sin git CLI. La reauditoría posterior, con git CLI disponible, fija la entrega en `main` @ `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`: 0 commits por delante y 0 por detrás de `origin/main`, 39 commits en total. Los valores de rama/SHA de §2 y los conteos de §3 corresponden a la foto anterior y se conservan como registro; el documento principal D-36 ya refleja los valores vigentes.

> **Antecedente histórico (nota 2026-12-15).** Este manifiesto documenta la auditoría del monorepo legado `../SERVITEC-Monorepo` del 2026-12-10 y se conserva como procedencia histórica; **no describe el estado actual**. La identificación vigente está en [`../D-36-aplicacion-desarrollada-identificacion.md`](../D-36-aplicacion-desarrollada-identificacion.md) y su manifiesto en [`D-36-manifiesto-repos-finales.md`](D-36-manifiesto-repos-finales.md).

| Campo | Valor |
| --- | --- |
| Entregable | D-36 — Aplicación desarrollada (bloque 3 · momento Final) |
| Objeto medido | `../SERVITEC-Monorepo` (repositorio hermano; aquí solo lectura) |
| Destino de este manifiesto | `entregables/D-36-aplicacion-desarrollada/_fuentes/` |
| Documento que sustenta | [`../D-36-aplicacion-desarrollada-identificacion.md`](../D-36-aplicacion-desarrollada-identificacion.md) |
| Fecha de auditoría | 2026-12-10 |
| **Método usado** | **Fallback `.git` + árbol de trabajo** (§1). El **git CLI está denegado** en esta sesión (`Permission denied: shell`, probado en primer plano y en segundo plano). |
| Advertencia | **Sin fetch ni pull**: las refs remotas que se citan son la *foto local* de `.git/refs/remotes/` a la fecha de auditoría, no una consulta al servidor. |
| Regla de contenido | Solo nombres de rutas, nombres de variables y conteos. **No** se abre ningún `.env` ni `.env.example`, **no** se copia SQL ni código fuente y **no** se reproducen valores de secretos. |

---

## 1. Método y límites declarados

1. **Compuerta de rama (ServitecPI).** Leído `.git/HEAD` → `ref: refs/heads/entregable/D-36-aplicacion-desarrollada`. Coincide con la rama de trabajo exigida. El `git status --porcelain` de ServitecPI **no pudo ejecutarse** (CLI denegado); ver §6.
2. **Lectura del monorepo por archivos de `.git`** (solo lectura con las herramientas de lectura de archivos, nunca escritura):
   - `.git/HEAD`, `.git/refs/heads/feat/paul-cambios`, `.git/refs/heads/main`, `.git/refs/remotes/origin/feat/paul-cambios`, `.git/refs/remotes/origin/HEAD`, `.git/packed-refs`, `.git/refs/tags/`, `.git/config` (solo la sección `[remote "origin"]`).
3. **Conteos por árbol de trabajo** (§3): enumeración de rutas por patrón glob `<ruta>/**/*`, con el criterio de exclusión de §3.2. **No** son conteos de `git ls-files`, porque el índice no es legible sin CLI; se declara así para no presentarlos como equivalentes.
4. **Historial de commits:** **no consta medible** por este método (§4). No se estima ni se infiere a partir de refs.
5. **Verificación posterior:** tras redactar este manifiesto y el documento principal se volvieron a leer `.git/HEAD`, `.git/refs/heads/feat/paul-cambios` y `.git/refs/remotes/origin/feat/paul-cambios`: mismos valores que en §2. Ninguna escritura en `../SERVITEC-Monorepo` (solo lectura de archivos y listados de directorio).

---

## 2. Referencias medidas

| Ref | Valor medido | Origen de la lectura |
| --- | --- | --- |
| URL de `origin` | `https://github.com/DevJuanP/SERVITEC-Monorepo.git` | `.git/config`, sección `[remote "origin"]` |
| URL web derivada | `https://github.com/DevJuanP/SERVITEC-Monorepo` | Se deriva quitando el sufijo `.git` |
| Rama en HEAD | `feat/paul-cambios` | `.git/HEAD` → `ref: refs/heads/feat/paul-cambios` |
| **HEAD completo** | `824491c8c928f526c32a1a9c910139a267b8b7b9` | `.git/refs/heads/feat/paul-cambios` |
| `origin/feat/paul-cambios` | `824491c8c928f526c32a1a9c910139a267b8b7b9` (idéntico a HEAD) | `.git/refs/remotes/origin/feat/paul-cambios` |
| Rama default remota | `main` | `.git/refs/remotes/origin/HEAD` → `ref: refs/remotes/origin/main` |
| `origin/main` (foto local) | `ca7dafa26ae7246a4d416661e3f6025db5dbc209` | `.git/packed-refs` |
| `main` local | `ca7dafa26ae7246a4d416661e3f6025db5dbc209` (idéntico a `origin/main`) | `.git/refs/heads/main` |
| merge-base HEAD ↔ `origin/main` | **No consta medible** (requiere CLI) | — |
| Tags | **0 entradas**: `.git/refs/tags/` vacío y `.git/packed-refs` solo contiene `refs/remotes/origin/main` (ninguna línea `refs/tags/*`) | `.git/refs/tags/`, `.git/packed-refs` |

**Lectura relevante para la entrega:** el HEAD auditado (`824491c…`) **no** coincide con `origin/main` (`ca7dafa…`). La rama auditada y la rama default son distintas a fecha de auditoría.

---

## 3. Conteos por ruta

### 3.1 Tabla de conteos

| Ruta | Archivos contados | Patrón empleado | Observación |
| --- | --- | --- | --- |
| `apps/api` | **90** | `apps/api/**/*` | 82 `*.java` (verificado con `apps/api/**/*.java` = 82) + `pom.xml`, `Dockerfile`, `mvnw`, `mvnw.cmd`, `README.md`, `application.yml`, `application.properties`, `application-test.yml` |
| `apps/front` | **81** | `apps/front/**/*` | Incluye 29 `*.css` (verificado con `apps/front/**/*.css` = 29) |
| `apps/admin` | **54** | `apps/admin/**/*` | 20 `*.jsx`, 18 `*.css`, 6 `*.js`, 5 `*.svg`, 1 `*.png`, 2 `*.json`, 1 `*.html`, 1 `*.md` |
| `db/migrations` | **9** | `db/migrations/*` | 8 `*.sql` + `README.md` (nombres en §3.3) |
| `tools/db-setup` | **10** | `tools/db-setup/**/*` | 7 `*.mjs` + `README.md`, `package.json`, `package-lock.json` |

### 3.2 Criterio de exclusión (obligatorio para reproducir la cifra)

- Se excluyen **entradas ocultas** (dotfiles y directorios que empiezan por `.`): `.env`, `.env.example`, `.gitignore`, `apps/admin/.oxlintrc.json`, `apps/api/.mvn/`, `apps/front/.planning/`.
- Se excluyen `node_modules/`, `target/` y `dist/` (ninguno presente en el árbol a la fecha; no se descargaron dependencias ni se compiló).
- **No se abrió ningún archivo `.env*`**: solo se constató su existencia por nombre en el listado del directorio padre.
- Consecuencia: las cifras describen el **árbol de trabajo visible**, no el índice de git. Sirven para dimensionar cada componente, no como `git ls-files` exacto.

### 3.3 Inventario nominal de `db/migrations` (solo nombres, sin contenido)

`V1__esquema_inicial.sql` · `V2__catalogo.sql` · `V3__citas.sql` · `V4__contacto_notificaciones.sql` · `R__01_seed_roles.sql` · `R__02_seed_usuarios.sql` · `R__03_seed_catalogo.sql` · `R__04_seed_citas.sql` · `README.md`

### 3.4 Raíz del monorepo (12 entradas, para contraste)

`.git/` · `apps/` · `db/` · `tools/` · `.dockerignore` · `.env` · `.env.example` · `.gitignore` · `dev-env.ps1` · `dev-env.sh` · `README.md` · `render.yaml`

No hay en la raíz: `docs/` (§5.2) ni ningún archivo `LICENSE`/`LICENCE` (§5.3).

---

## 4. Historial de commits

| Medición | Resultado |
| --- | --- |
| N.º de commits en HEAD (`git rev-list --count HEAD`) | **No consta medible** |
| N.º de commits en `origin/main` | **No consta medible** |
| N.º de commits entre merge-base y HEAD | **No consta medible** |
| Fecha y asunto del primer commit del rango | **No consta medible** |
| Fecha y asunto del último commit | **No consta medible** |

Motivo único: el git CLI está denegado en esta sesión y el formato binario/empaquetado del historial en `.git/objects` + `packed-refs` no se interpreta por lectura de archivos. **No se estima ninguna cifra**; el documento principal declara la misma ausencia.

---

## 5. Constataciones del README auditado

Lectura íntegra de `../SERVITEC-Monorepo/README.md` (294 líneas). Secciones localizadas y usadas:

| Sección del README | Qué se toma | Resultado |
| --- | --- | --- |
| «Estructura» | Árbol declarado: `apps/front`, `apps/admin`, `apps/api`, `db/migrations`, `tools/db-setup`, `docs/…`, `.env.example`, `.gitignore` | Coincide en `apps/*`, `db/migrations` y `tools/db-setup`; **discrepa en `docs/`** (§5.2) |
| «Stack» | React 19 + Vite ×2 (`axios`, `react-router-dom` 7); Spring Boot 4.1.x · Java 21 · Maven; PostgreSQL 18; Flyway; JUnit + MockMvc | Se cita tal cual, como **declaración del README** |
| «Estado actual» | `apps/front`, `apps/admin`, `apps/api`, `db/migrations` y `tools/db-setup` → «implementado» | Se cita tal cual |
| «URLs finales (valores por defecto)» | API `:8080`, front `:5173`, admin `:5174`; puertos gobernados por variables (`SERVER_PORT`, `VITE_PORT`, `VITE_API_URL`, `VITE_ADMIN_URL`, `CORS_ALLOWED_ORIGINS`) | Se citan **nombres de variables** y puertos por defecto, sin valores de secretos |
| «Despliegue en Render» | `render.yaml` con 4 recursos: `servitec-api` (Docker), `servitec-front` (Static), `servitec-admin` (Static), `servitec-db` (PostgreSQL) | Se cita tal cual |
| «Convenciones» | Specs y JSON/BD en español, código Java en inglés; commits en Conventional Commits | Se cita tal cual; **no** se auditó commit a commit |
| «Changelog» | Entradas 2026-10-17 y 2026-10-18 (F1, F2, F3 verificadas) | Se usa solo para fechar el estado declarado |

### 5.1 Nombres de variables de configuración mencionados (sin valores)

Raíz/backend: `SERVER_PORT`, `SPRING_DATASOURCE_URL`, `SPRING_DATASOURCE_USERNAME`, `SPRING_DATASOURCE_PASSWORD`, `JWT_SECRET`, `CORS_ALLOWED_ORIGINS`, `SPRING_FLYWAY_LOCATIONS`. Fronts: `VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT`. Asistente IA: `CHAT_PROVIDER`, `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`. Blueprint: `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`. **Ningún valor asociado se transcribe en este manifiesto.**

> Nota de seguridad detectada en el README: el propio README advierte que el `.env` versionado contiene credenciales **de desarrollo** y una API key que debe rotarse si el repositorio se comparte o se hace público. Esta constatación se registra como riesgo declarado por la fuente; **no** se reproduce ningún valor y su saneamiento no forma parte de D-36.

### 5.2 Divergencia verificada: carpeta `docs/`

| Comprobación | Resultado |
| --- | --- |
| El README declara `docs/` con `entregable_2_grupo10 (1).docx`, `actualizaciones-word/`, `specs/`, `plans/` | Declarado |
| Listado de la raíz del monorepo | **No existe `docs/`** entre las 12 entradas |
| Búsqueda de rutas `docs/**/*` en el árbol | **0 coincidencias** |

Se declara la divergencia sin maquillarla: el README describe una carpeta `docs/` que **no está presente** en el checkout auditado. Consecuencia práctica: las remisiones del README a `docs/specs/*.md` y `docs/plans/*.md` no se pueden resolver en esta lectura.

### 5.3 Licencia

| Comprobación | Resultado |
| --- | --- |
| Raíz del monorepo | Sin archivo `LICENSE`, `LICENSE.*`, `LICENCE`, `COPYING` |
| Búsqueda por patrón de licencia en todo el árbol | **0 coincidencias** |

Por tanto: **licencia no consta**. No se atribuye ninguna licencia.

### 5.4 Visibilidad del repositorio

Requiere consulta autenticada a la plataforma; no verificable por lectura local de archivos. **No consta**: no se afirma que sea público ni privado.

---

## 6. Estado del árbol de trabajo del monorepo

| Comprobación | Resultado |
| --- | --- |
| `git status --porcelain` | **No ejecutable** (git CLI denegado) |
| ¿Se modificó algún archivo? | **No.** Todas las operaciones fueron lecturas de archivos de `.git`, lecturas de `README.md` y enumeraciones de rutas por patrón. No hubo `fetch`, `pull`, `checkout`, `commit`, `merge`, `tag`, `push` ni apertura de `.env*` |
| Efecto sobre la identidad | Sin escrituras, el árbol de trabajo sigue correspondiendo al HEAD `824491c8c928f526c32a1a9c910139a267b8b7b9` |

**Límite declarado:** al no poder ejecutar `git status`, no es posible constatar por CLI si existían cambios sin commitear previos en `apps/`, `db/` o `tools/`. Como no se realizó ninguna escritura, cualquier cambio previo (si existiera) permanece exactamente como estaba y no fue introducido ni alterado por esta ejecución.

---

## 7. Reproducibilidad

Cualquiera puede repetir la medición sin credenciales:

1. `git -C ../SERVITEC-Monorepo rev-parse HEAD` → debe dar `824491c8c928f526c32a1a9c910139a267b8b7b9`.
2. `git -C ../SERVITEC-Monorepo branch --show-current` → `feat/paul-cambios`.
3. `git -C ../SERVITEC-Monorepo remote get-url origin` → la URL de §2.
4. `git -C ../SERVITEC-Monorepo rev-parse origin/main` → `ca7dafa26ae7246a4d416661e3f6025db5dbc209`.
5. `git -C ../SERVITEC-Monorepo tag -l` → salida vacía esperada.
6. Conteos: `git ls-files apps/api | wc -l` y análogos; **difieren** de §3.1 si hay archivos no versionados, porque §3.1 mide el árbol de trabajo y `git ls-files` mide el índice. Ambos criterios quedan declarados y no se mezclan.
7. Divergencia `docs/`: `git ls-files docs` → salida vacía esperada.
