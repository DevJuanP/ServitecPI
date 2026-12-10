# D-36 — Aplicación desarrollada: identificación trazable de SERVITEC

| Campo | Valor |
| --- | --- |
| Entregable | **D-36 · Aplicación desarrollada** |
| Bloque / momento | Bloque 3 — Entregables técnicos · **Final** |
| Proyecto / curso | SERVITEC · Proyecto Integrador 02423 |
| Artefacto identificado | Sistema SERVITEC (portal público, panel de administración, API REST y base de datos), custodiado en el repositorio externo `SERVITEC-Monorepo` |
| Repositorio (web) | `https://github.com/DevJuanP/SERVITEC-Monorepo` |
| Clonación | `https://github.com/DevJuanP/SERVITEC-Monorepo.git` |
| Rama auditada | `feat/paul-cambios` |
| **HEAD auditado (SHA completo)** | `824491c8c928f526c32a1a9c910139a267b8b7b9` |
| URL de la versión exacta | `https://github.com/DevJuanP/SERVITEC-Monorepo/tree/824491c8c928f526c32a1a9c910139a267b8b7b9` |
| Rama default remota | `main` (foto local: `ca7dafa26ae7246a4d416661e3f6025db5dbc209`) |
| Tags / releases | **No consta** (0 tags en la lectura local) |
| Fecha de auditoría | 2026-12-10 |
| Método | **Fallback `.git` + árbol de trabajo** (git CLI denegado en la sesión). Detalle en [`_fuentes/D-36-manifiesto-monorepo.md`](_fuentes/D-36-manifiesto-monorepo.md) |
| Depende de | — (raíz del grafo) |
| Desbloquea a | D-37, D-41, D-62, D-63, D-71 |

> Este documento **identifica** la aplicación; no la contiene. El código fuente, las migraciones y la configuración viven en `../SERVITEC-Monorepo`, conforme a AGENTS.md §«Código de la aplicación»: *«El sistema (front, admin, API, migraciones) vive en el repo hermano `../SERVITEC-Monorepo`; este repo guarda inventario, fichas y documentos del curso. No mezclar ambos en un mismo commit.»*

---

## 1. Alcance — qué es y qué no es

**Es** la identificación trazable del artefacto «aplicación desarrollada»: dónde está, qué rama y qué commit exacto constituyen la versión auditada, cuántos archivos componen cada aplicación, qué declara su propio README y qué no consta. Es lo que permite a un evaluador llegar desde este repositorio de inventario hasta el artefacto y fijarlo sin ambigüedad.

**No es**, y este documento no sustituye a:

| No es | Dónde está de verdad |
| --- | --- |
| Código fuente ni copia del monorepo | `../SERVITEC-Monorepo` (repo hermano, solo lectura) |
| Documento de arquitectura (vistas, componentes, despliegue) | **D-30** → [`D-30-arquitectura-monorepo.md`](../D-30-documento-de-arquitectura/D-30-arquitectura-monorepo.md) |
| Especificación de la API REST (contrato, endpoints) | **D-34** → [`D-34-especificacion-api-rest.md`](../D-34-especificacion-de-api/D-34-especificacion-api-rest.md) y [`D-34-openapi.yaml`](../D-34-especificacion-de-api/D-34-openapi.yaml) |
| Prototipos y capturas de interfaz | **D-35** → [`D-35-prototipos-interfaz.md`](../D-35-prototipos-de-interfaz/D-35-prototipos-interfaz.md) |
| Guía de instalación y despliegue paso a paso | **D-38** → [`../D-38-guia-de-instalacion/`](../D-38-guia-de-instalacion/) |

Tampoco se duplican aquí diagramas, tablas de componentes, listados de endpoints, capturas de pantalla ni pasos de instalación: se remiten para evitar divergencia entre documentos.

---

## 2. Inventario de aplicaciones

Conteos del manifiesto (§3.1), medidos sobre el **árbol de trabajo visible** (excluye dotfiles, `node_modules/`, `target/`, `dist/`); no son cifras de `git ls-files`.

| Ruta en el monorepo | Aplicación | Stack declarado (README) | Estado declarado (README) | Conteo tracked (manifiesto) | Remisión |
| --- | --- | --- | --- | --- | --- |
| `apps/api` | Backend REST | Spring Boot 4.1.x · Java 21 (LTS) · Maven · Controller–Service–Repository · Spring Security 7 con OAuth2 Resource Server | **implementado** (API REST completa, pruebas P01–P13 en verde) | 90 archivos (82 `*.java`) | Arquitectura → D-30 · Contrato → D-34 · Arranque → D-38 |
| `apps/front` | Portal público (React 19 + Vite) | React 19 + Vite (JS) · `axios` · `react-router-dom` 7 | **implementado** (citas por franjas, calendario semanal, mis citas, notificaciones, contacto) | 81 archivos (29 `*.css`) | Pantallas → D-35 · Contrato consumido → D-34 · Arranque → D-38 |
| `apps/admin` | Panel de administración | React 19 + Vite (JS) · `axios` · `react-router-dom` 7 | **implementado** (login con guardas por rol, dashboard, catálogo, citas, usuarios) | 54 archivos (20 `*.jsx`) | Pantallas → D-35 · Contrato consumido → D-34 · Arranque → D-38 |
| `db/migrations` | Migraciones Flyway (inventario) | Flyway sobre PostgreSQL 18 (esquema + semilla) | **implementado** (`V1`–`V4` + `R__01`–`R__04`) | 9 archivos (8 `*.sql` + `README.md`) | Modelo y diccionario → D-31, D-32 · Scripts → D-33 |
| `tools/db-setup` | Utilidad Node.js de preparación de base de datos (inventario) | Node.js + `pg`; crea rol/bases, genera entorno y aplica Flyway sin arrancar la API | **implementado** | 10 archivos (7 `*.mjs`) | Arranque → D-38 |
| `README.md` · `render.yaml` (raíz) | Documento de arranque y blueprint de despliegue (inventario) | — | — | 1 + 1 archivos | El README es fuente citada (§5 del manifiesto); el despliegue se remite a D-38 |

Nombres de las migraciones (solo nombres, sin contenido): `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql` y `README.md`.

**Puertos y variables declarados por el README** (solo nombres y valores por defecto; ninguna credencial):

| Servicio | URL por defecto | Variables que la definen |
| --- | --- | --- |
| Backend API | `http://localhost:8080` | `SERVER_PORT`, `CORS_ALLOWED_ORIGINS` |
| Portal público | `http://localhost:5173` | `VITE_PORT`, `VITE_API_URL` |
| Panel de administración | `http://localhost:5174` | `VITE_PORT`, `VITE_API_URL`, `VITE_ADMIN_URL` |

Prerrequisitos, variables de entorno, migración y resolución de problemas: **D-38**, no aquí.

---

## 3. Rama estable frente a rama auditada

| Concepto | Valor | Evidencia |
| --- | --- | --- |
| Rama **default** del remoto | `main` (`.git/refs/remotes/origin/HEAD` → `refs/remotes/origin/main`) | Manifiesto §2 |
| SHA local de `origin/main` | `ca7dafa26ae7246a4d416661e3f6025db5dbc209` (`packed-refs`; igual a la rama local `main`) | Manifiesto §2 |
| Rama **auditada** (la que se entrega a efectos de D-30/D-34) | `feat/paul-cambios` | Manifiesto §2 |
| SHA de la rama auditada | `824491c8c928f526c32a1a9c910139a267b8b7b9` (idéntico en ref local y en `origin/feat/paul-cambios`) | Manifiesto §2 |
| ¿`main` es la rama de entrega? | **No.** `main` es la rama default remota; la versión auditada es `feat/paul-cambios` y su SHA **difiere** del de `main` | Manifiesto §2 |
| Tags / releases | **No consta**: `.git/refs/tags/` vacío y `packed-refs` sin entradas `refs/tags/*` | Manifiesto §2 |
| Licencia | **No consta**: ningún archivo de licencia en la raíz y 0 coincidencias por patrón en el árbol | Manifiesto §5.3 |
| Visibilidad del repositorio | **No consta**: no verificable por lectura local de archivos | Manifiesto §5.4 |

La distinción importa: la versión que respalda D-30 y D-34 es el commit `824491c…` de `feat/paul-cambios`, **no** el estado de `main`. Presentar `main` como «rama de entrega auditada» sería una afirmación falsa a esta fecha.

---

## 4. Historial de commits y decisión pendiente

**Medición.** El historial **no consta medible** con el método aplicado (git CLI denegado; ver manifiesto §1 y §4): no se declaran ni el total de commits en HEAD, ni los de `origin/main`, ni los commits por delante del merge-base, ni fechas o asuntos de extremos del rango. No se estima ninguna cifra.

**Formato declarado.** Según el README auditado, §«Convenciones», los commits siguen *Conventional Commits*. Es una declaración de la fuente: **no** se auditó el historial commit a commit, de modo que no se certifica el cumplimiento individual de esa convención.

**Decisión pendiente (literal del plan).** El plan de acción (Fase 0, nota D-36) y la ficha del entregable registran: *«la URL ya existe (`https://github.com/DevJuanP/SERVITEC-Monorepo`, rama activa `feat/paul-cambios` sobre `main`); falta decidir si se deja el historial tal cual o se consolida en `main` antes de la entrega»*.

Esa decisión **sigue pendiente** a la fecha de auditoría. En consecuencia:

- **No** se afirma que se haya consolidado, mergeado ni «ordenado» el historial.
- **No** se afirma que `feat/paul-cambios` se haya integrado en `main`.
- El estado real observable es: rama auditada por delante y distinta de `main`, sin tag que fije la entrega.

---

## 5. Cómo verificar la identidad del artefacto (sin duplicar D-38)

Tres comprobaciones independientes, todas de lectura:

1. **En el navegador, sin clonar.** Abrir `https://github.com/DevJuanP/SERVITEC-Monorepo/tree/824491c8c928f526c32a1a9c910139a267b8b7b9`. La barra de la plataforma muestra el SHA abreviado del commit seleccionado; la URL completa del árbol es la prueba de que se está viendo **ese** commit y no la punta de una rama que puede moverse.
2. **Clonando y fijando el commit.** Clonar `https://github.com/DevJuanP/SERVITEC-Monorepo.git`, hacer checkout de `824491c8c928f526c32a1a9c910139a267b8b7b9` (o de la rama `feat/paul-cambios`) y comprobar con `git rev-parse HEAD` que devuelve exactamente ese SHA. Si devuelve otro, la identidad **no** coincide con la auditada y este documento queda desactualizado.
3. **Contraste de inventario.** Comparar los conteos de la §2 con el árbol clonado usando el criterio del manifiesto §3.2 (árbol de trabajo, sin dotfiles, `node_modules/`, `target/` ni `dist/`). Diferencias en esas cifras son esperables entre métodos de conteo (`git ls-files` frente a árbol de trabajo) y **no** invalidan la identidad; lo que la invalida es que cambie el SHA.

**Arranque.** Prerrequisitos, variables de entorno, orden de migración, puertos y resolución de problemas están en **D-38** (`../D-38-guia-de-instalacion/`). Aquí solo se fijan las URLs locales por defecto de la §2 como dato de identificación del sistema. **No se incluye ninguna credencial** en este documento.

---

## 6. Trazabilidad y método

| Aspecto | Declaración |
| --- | --- |
| Repositorio medido | `../SERVITEC-Monorepo`, **solo lectura** |
| Método | **Fallback `.git` + árbol de trabajo**, porque el git CLI está denegado en la sesión (`Permission denied: shell`, probado en primer plano y en segundo plano) |
| Archivos de `.git` leídos | `HEAD`, `refs/heads/feat/paul-cambios`, `refs/heads/main`, `refs/remotes/origin/feat/paul-cambios`, `refs/remotes/origin/HEAD`, `packed-refs`, `refs/tags/`, `config` (solo la URL de `origin`) |
| Conteos | Enumeración de rutas por patrón glob; criterio de exclusión en manifiesto §3.2 |
| Historial | No consta medible con este método (manifiesto §4) |
| Sincronización con el remoto | **Sin `fetch` ni `pull`**: las refs remotas son la foto local de `.git/refs/remotes/` a la fecha de auditoría |
| Escrituras en el monorepo | **Ninguna.** No hubo `fetch`, `pull`, `checkout`, `commit`, `merge`, `tag` ni `push`; no se creó ni editó archivo alguno, y no se abrió ningún `.env*` |
| HEAD antes / después | `824491c8c928f526c32a1a9c910139a267b8b7b9` en ambas lecturas: sin cambios |
| Contenido copiado | **Ninguno**: no hay código, SQL, configuración ni valores de secretos en este documento ni en el manifiesto; solo rutas, nombres de variables, conteos y referencias |
| Regla de oro | Toda afirmación de este documento tiene su fila en [`_fuentes/D-36-manifiesto-monorepo.md`](_fuentes/D-36-manifiesto-monorepo.md); lo que no está medido se declara «No consta» |

---

## 7. Ausencias y divergencias declaradas («No consta»)

| Punto | Estado | Detalle |
| --- | --- | --- |
| Tag o release que fije la entrega | **No consta** | 0 tags en la lectura local. No se creó ninguno: el SHA completo hace de referencia inmutable a efectos documentales |
| Licencia | **No consta** | Sin archivo de licencia en la raíz; no se atribuye ninguna licencia |
| Visibilidad del repositorio | **No consta** | No verificable sin consulta autenticada |
| Consolidación / merge en `main` | **No ejecutada y pendiente de decisión** | §3 y §4: `main` = default remota; la rama auditada y su SHA son distintos |
| Carpeta `docs/` declarada por el README | **Divergencia verificada** | El README la describe con `specs/`, `plans/`, `actualizaciones-word/` y un DOCX; **no existe** en la raíz del checkout auditado y la búsqueda `docs/**/*` devuelve 0 coincidencias. Las remisiones del README a `docs/specs/*` y `docs/plans/*` no se resuelven en esta lectura |
| Historial de commits (cifras) | **No consta medible** | git CLI denegado; no se estima |
| `merge-base` HEAD ↔ `origin/main` | **No consta medible** | Requiere CLI |
| Estado del árbol de trabajo del monorepo | **No consta por CLI** | `git status` no ejecutable; al no haber escrituras, nada fue alterado por esta ejecución (manifiesto §6) |
| Conteos como `git ls-files` | **No equivalentes** | Las cifras de §2 son árbol de trabajo, no índice de git; diferencia esperable y declarada |
| Credenciales del `.env` versionado | **Riesgo declarado por la fuente** | El propio README advierte que contiene credenciales de desarrollo y pide rotación si el repositorio se comparte. **No** se reproduce ningún valor; su saneamiento no es alcance de D-36 |

---

## 8. Referencias

**Fuentes internas del proyecto**

- `../SERVITEC-Monorepo/README.md` — estructura, stack, estado actual, URLs finales, despliegue en Render y convenciones.
- [`_fuentes/D-36-manifiesto-monorepo.md`](_fuentes/D-36-manifiesto-monorepo.md) — manifiesto medido que sustenta cada afirmación de este documento.
- **D-30** — [Documento de arquitectura](../D-30-documento-de-arquitectura/D-30-arquitectura-monorepo.md): vistas, componentes y despliegue (no se duplican aquí).
- **D-34** — [Especificación de API REST](../D-34-especificacion-de-api/D-34-especificacion-api-rest.md) y [`openapi.yaml`](../D-34-especificacion-de-api/D-34-openapi.yaml): contrato y endpoints.
- **D-35** — [Prototipos de interfaz](../D-35-prototipos-de-interfaz/D-35-prototipos-interfaz.md): pantallas y capturas.
- **D-38** — [Guía de instalación](../D-38-guia-de-instalacion/): prerrequisitos, variables, despliegue y troubleshooting.
- `plan-de-accion.md`, Fase 0, nota D-36 — decisión pendiente sobre el historial.
- `AGENTS.md` §«Código de la aplicación» — el sistema vive en el repo hermano; no se mezcla en un mismo commit.

**Marco del criterio «URL + rama + SHA de entrega»** (investigación de formato, solo como justificación del criterio; ninguna de estas fuentes describe SERVITEC):

1. *Code Submission Guidelines* — CS3203, National University of Singapore — `https://nus-cs3203.github.io/course-website/contents/project-requirement-guidelines/csg.html`: la entrega universitaria es el repositorio con `README.md` y la versión a calificar fijada por commit/tag, verificable con la URL `…/tree/<commit hash>`.
2. *Term Project: GitHub Setup* — 15-112, Carnegie Mellon University in Qatar — `https://cs.cmu.edu/~112q/term_project/github.html`: un repositorio por proyecto; cada hito se entrega taggeando un commit; el `README.md` describe arranque exacto y recursos.
3. *Immutable releases* — GitHub Docs — `https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/immutable-releases`: una release inmutable ata el tag a un SHA concreto, que no puede moverse ni borrarse.
4. *About protected branches* — GitHub Docs — `https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches`: la rama importante se protege frente a force-push y borrado; protección ≠ rama de trabajo.
5. *Git Basics — Tagging* — Pro Git Book — `https://git-scm.com/book/en/v2/Git-Basics-Tagging`: un tag marca un punto importante del historial; el anotado guarda tagger, fecha y mensaje.

**Desvío declarado respecto de esa práctica.** La web sugiere entregar taggeando un commit en el propio repositorio de código. Aquí manda AGENTS.md: sobre `../SERVITEC-Monorepo` el trabajo es de **solo lectura**, sin crear tags ni integrar en `main`. Por eso la inmutabilidad se logra **documentalmente** —URL + rama + SHA completo + fecha y método de auditoría— y la consolidación en `main` queda declarada **pendiente**, no ejecutada.
