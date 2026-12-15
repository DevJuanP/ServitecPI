# D-36 — Aplicación desarrollada: identificación trazable de SERVITEC

| Campo | Valor |
| --- | --- |
| Entregable | **D-36 · Aplicación desarrollada** |
| Bloque / momento | Bloque 3 — Entregables técnicos · **Final** |
| Proyecto / curso | SERVITEC · Proyecto Integrador 02423 |
| Artefacto identificado | Sistema SERVITEC en tres repositorios independientes: portal público, panel de administración y API REST + migraciones |
| Repositorios (web) | `https://github.com/Yax-CalleCas/Fron-Servitec` · `https://github.com/Yax-CalleCas/Servitec-admin-front` · `https://github.com/Yax-CalleCas/Servitec-api` |
| Clonación | `https://github.com/Yax-CalleCas/Fron-Servitec.git` · `https://github.com/Yax-CalleCas/Servitec-admin-front.git` · `https://github.com/Yax-CalleCas/Servitec-api.git` |
| Rama de entrega | `main` en los tres repositorios |
| **HEAD auditados (SHA completo)** | `Fron-Servitec`: `163cf4e9d0d055ffaa932dc70186d17554291760` · `Servitec-admin-front`: `da7b5c28b94abc8a0e9afc4c48490ad95babf544` · `Servitec-api`: `8366a31d1f2f7a724b063dafbe0a296d41fbe152` |
| URL de la versión exacta | `https://github.com/Yax-CalleCas/Fron-Servitec/tree/163cf4e9d0d055ffaa932dc70186d17554291760` · `https://github.com/Yax-CalleCas/Servitec-admin-front/tree/da7b5c28b94abc8a0e9afc4c48490ad95babf544` · `https://github.com/Yax-CalleCas/Servitec-api/tree/8366a31d1f2f7a724b063dafbe0a296d41fbe152` |
| Rama default remota | `main` en los tres repositorios (misma rama de entrega) |
| Tags / releases | **No consta**: 0 tags en los tres (`refs/tags` vacío) |
| Fecha de auditoría | 2026-12-15 |
| Método | Lectura directa de `.git` (HEAD, `refs/heads/main`, `packed-refs`, `logs`, `config`) y de archivos de los tres clones en `../repos-finales/` en los HEADs congelados, contrastada con `docs/repos-finales.md` §1–§3 (auditoría 2026-12-15). Detalle en [`_fuentes/D-36-manifiesto-repos-finales.md`](_fuentes/D-36-manifiesto-repos-finales.md) |
| Depende de | — (raíz del grafo) |
| Desbloquea a | D-37, D-41, D-62, D-63, D-71 |

> Este documento **identifica** la aplicación; no la contiene. El código fuente, las migraciones y la configuración viven en `../repos-finales/Fron-Servitec`, `../repos-finales/Servitec-admin-front` y `../repos-finales/Servitec-api`, conforme a `AGENTS.md` §«Código de la aplicación»: el estado actual del sistema vive en tres repositorios finales; este repo guarda inventario, fichas y documentos del curso, y no se mezclan los repositorios de código en commits de este repo ni se copia su código dentro de `entregables/`.

---

## 1. Alcance — qué es y qué no es

**Es** la identificación trazable del artefacto «aplicación desarrollada»: dónde está, qué rama y qué commit exacto constituyen la versión auditada de cada uno de los tres repositorios, cuántos archivos tracked componen cada aplicación, qué stack y estructura declaran, y qué no consta. Es lo que permite a un evaluador llegar desde este repositorio de inventario hasta el artefacto y fijarlo sin ambigüedad.

**No es**, y este documento no sustituye a:

| No es | Dónde está de verdad |
| --- | --- |
| Código fuente ni copia de los repositorios | `../repos-finales/Fron-Servitec`, `../repos-finales/Servitec-admin-front`, `../repos-finales/Servitec-api` (solo lectura) |
| Documento de arquitectura (vistas, componentes, despliegue) | **D-30** → [`D-30-arquitectura-monorepo.md`](../D-30-documento-de-arquitectura/D-30-arquitectura-monorepo.md) |
| Especificación de la API REST (contrato, endpoints) | **D-34** → [`D-34-especificacion-api-rest.md`](../D-34-especificacion-de-api/D-34-especificacion-api-rest.md) y [`D-34-openapi.yaml`](../D-34-especificacion-de-api/D-34-openapi.yaml) |
| Prototipos y capturas de interfaz | **D-35** → [`D-35-prototipos-interfaz.md`](../D-35-prototipos-de-interfaz/D-35-prototipos-interfaz.md) |
| Guía de instalación y despliegue paso a paso | **D-38** → [`../D-38-guia-de-instalacion/`](../D-38-guia-de-instalacion/) |

No se duplican aquí diagramas, tablas de componentes, listados completos de endpoints, capturas de pantalla ni pasos de instalación: se remiten para evitar divergencia entre documentos.

---

## 2. Inventario de aplicaciones

Conteos de **archivos tracked** (`git ls-files`) de la auditoría 2026-12-15 registrados en `docs/repos-finales.md` §1. No son conteos de árbol de trabajo y no se mezclan con ellos.

| Repositorio (raíz) | Aplicación | Stack verificado (fuente) | Estructura y estado | Archivos tracked | Remisión |
| --- | --- | --- | --- | --- | --- |
| `Fron-Servitec` | Portal público | React `^19.1.1` + Vite `^7.1.2` + `axios` `^1.18.0` + `react-router-dom` `^7.8.1`; lint ESLint (`package.json:6-39`) | Raíz del repo (sin `apps/`): `src/` (`assets/`, `pages/`, `componentes/`, `components/`, `design-system/`, `lib/`, `servicios/`), `public/`, `tests/`. Chat público con `POST /api/chat/mensaje`, historial (`GET`/`DELETE /api/chat/historial`) y feedback útil/no útil (`chatBot.jsx:58,136,180,195`). `tests/users.test.ts` (Playwright) sin `playwright.config.*` ni script `test`. `.env` y `.env.example` versionados solo con claves `VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT` (sin secretos; no abiertos). `README.md` plantilla Vite + `README_PRESENTACION.md`. | 84 | Pantallas → D-35 · Contrato consumido → D-34 · Arranque → D-38 |
| `Servitec-admin-front` | Panel de administración | React `^19.2.8` + Vite `^8.3.0` + `axios` `^1.20.0` + `react-router-dom` `^7.18.4`; lint `oxlint` (`package.json:6-24`) | Raíz del repo: `src/` (`assets/`, `auth/`, `layouts/`, `pages/`, `components/`, `servicios/`, `styles/`), `public/`. Rutas `/login`, `/` (admin/asesor), `/catalogo` (admin), `/citas` (admin/asesor), `/citas/nueva` (admin), `/usuarios` (admin) (`App.jsx:32-75`). `Chatbot.jsx:151` consume `POST /api/chat/mensaje` y guarda historial local en `localStorage` (`:89,103`). Sin tests. `.env` y `.env.example` versionados solo con claves `VITE_API_URL`, `VITE_PORT` (sin secretos; no abiertos). `README.md` plantilla. | 58 | Pantallas → D-35 · Contrato consumido → D-34 · Arranque → D-38 |
| `Servitec-api` | API REST + datos + despliegue | Spring Boot `4.1.0` (`pom.xml:10`), `<java.version>17</java.version>` (`pom.xml:22`), Maven wrapper (`mvnw`/`mvnw.cmd`), Spring Web/Data JPA/Security/OAuth2 Resource Server/Flyway (`pom.xml:27-76`). `Dockerfile` compila con `maven:3.9-eclipse-temurin-21` (`:5`) y ejecuta con `eclipse-temurin:21-jre` (`:16`) para Render/Docker | Raíz del repo: `pom.xml`, `src/`, `db/migrations/`, `tools/chat-eval/`, `Dockerfile`, `mvnw`, `mvnw.cmd`, `README.md`. 32 operaciones REST en 6 controladores (Auth 2, Catálogo 6, Citas 9, Usuarios 5, Notificaciones 2, Chat 8); chat con mensaje, escalar, feedback, analytics (solo admin), historial y limpieza; rate limit 20/min y 300/día por usuario → `429` (`application.yml:24-28`; `ChatRateLimitService.java:42-70`). `ddl-auto: update` (`application.yml:18`); perfil test `validate` (`application-test.yml:8`). Suite de 17 métodos en 4 clases, **no ejecutada en la auditoría**. `tools/chat-eval` (7 casos; URL Render por defecto no verificada). Sin OpenAPI/Springdoc, ni `render.yaml`, ni `tools/db-setup`. | 109 | Contrato → D-34 · Modelo/diccionario → D-31, D-32 · Scripts → D-33 · Pruebas → D-39, D-40 · Despliegue → D-38 |
| `Servitec-api/db/migrations` | Migraciones Flyway (inventario) | Flyway sobre PostgreSQL | 10 archivos: `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `V5__chat_feedback.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql` y `README.md`. `V5` solo hace `ALTER TABLE IF EXISTS chat_messages ADD COLUMN ...`; `chat_messages` la crea Hibernate (`ddl-auto=update`), no Flyway. | incluidos en 109 | Modelo y diccionario → D-31, D-32 · Scripts → D-33 |
| `Servitec-api/tools/chat-eval` | Script de humo del asistente | Node.js 18+ (`README.md:8`) | `chat-eval.mjs` + `README.md`; 7 casos contra API desplegada; URL por defecto `https://servitec-api-9ak9.onrender.com` no verificada. | incluidos en 109 | Evidencia → D-53 · Guion/pruebas → D-54 |
| `Servitec-api/Dockerfile` | Despliegue Docker/Render | Maven 3.9 + Temurin 21 (build) / Temurin 21 JRE (runtime) | Copia `db/migrations`, fija `SPRING_FLYWAY_LOCATIONS=filesystem:/app/db/migrations` y `ENTRYPOINT` con `${PORT:-8080}`. | incluido en 109 | Despliegue → D-38 |

Nombres de las migraciones (solo nombres, sin contenido): los 10 archivos listados arriba. `chat_messages` queda fuera de Flyway: la crea Hibernate en ejecución principal (`application.yml:18`), por eso `V5__chat_feedback.sql:1-8` usa `IF EXISTS`/`IF NOT EXISTS`.

**Puertos y variables declarados** (solo nombres y valores por defecto; ninguna credencial):

| Servicio | URL por defecto | Variables que la definen |
| --- | --- | --- |
| Backend API | `http://localhost:8080` | `SERVER_PORT`, `CORS_ALLOWED_ORIGINS` (defecto `http://localhost:5173,http://localhost:5174`) |
| Portal público | `http://localhost:5173` | `VITE_PORT`, `VITE_API_URL`, `VITE_ADMIN_URL` |
| Panel de administración | `http://localhost:5174` | `VITE_PORT`, `VITE_API_URL` |

Prerrequisitos, variables de entorno, migración y resolución de problemas: **D-38**, no aquí.

---

## 3. Rama estable frente a rama auditada

| Concepto | `Fron-Servitec` | `Servitec-admin-front` | `Servitec-api` | Evidencia |
| --- | --- | --- | --- | --- |
| Rama default remota | `main` | `main` | `main` | `.git/config` (`[branch "main"]`) y `.git/packed-refs:2` (`refs/remotes/origin/main`) |
| SHA de `main` local | `163cf4e9d0d055ffaa932dc70186d17554291760` | `da7b5c28b94abc8a0e9afc4c48490ad95babf544` | `8366a31d1f2f7a724b063dafbe0a296d41fbe152` | `.git/refs/heads/main:1` |
| SHA de `origin/main` (foto local) | mismo SHA | mismo SHA | mismo SHA | `.git/packed-refs:2` |
| Rama auditada | `main` | `main` | `main` | `.git/HEAD` → `ref: refs/heads/main` |
| ¿`main` es la rama de entrega? | **Sí** | **Sí** | **Sí** | No hay rama de trabajo separada en `refs/heads` |
| Commits en `main` | **1** | **1** | **1** | `docs/repos-finales.md:13`; `.git/logs/refs/heads/main:1` registra solo el clonado |
| Tags / releases | **No consta**: 0 tags | **No consta**: 0 tags | **No consta**: 0 tags | `.git/refs/tags` vacío en los tres |
| Licencia | **No consta** | **No consta** | **No consta** | Sin archivo de licencia en la raíz de ningún repo |
| Visibilidad | **No consta** | **No consta** | **No consta** | No verificable sin consulta autenticada |

Los HEADs anteriores son la referencia de la auditoría 2026-12-15. Las remisiones a D-30, D-34 y D-38 se actualizan en sus propios entregables de la cola.

---

## 4. Historial de commits y decisión resuelta

**Medición (auditoría 2026-12-15, registrada en `docs/repos-finales.md` §1).** Cada repositorio tiene **1 solo commit** en `main`; no hay historial previo en ese remoto.

| Repositorio | Fecha del commit | Mensaje del commit | Commits en `main` |
| --- | --- | --- | --- |
| `Fron-Servitec` | `2026-12-10T07:36:47-05:00` | `feat(chat): agrega feedback util/no util en las respuestas` | 1 |
| `Servitec-admin-front` | `2026-12-09T21:50:16-05:00` | `feat: sube el panel de administracion de SERVITEC` | 1 |
| `Servitec-api` | `2026-12-10T07:34:28-05:00` | `feat(chat): feedback de respuestas, analitica admin y migracion V5` | 1 |

No se audita el historial commit a commit más allá de ese único commit por repo; no se certifica conformidad con Conventional Commits.

**Decisión resuelta (2026-12-15).** La rama de entrega es `main` en los tres repositorios, con los HEADs completos de §3. En consecuencia:

- El historial se mantiene tal cual, sin reescritura ni «ordenamiento» artificial.
- `main` es la rama auditada y la rama default remota en los tres repos; no hay rama de trabajo separada a efectos de la entrega.
- No se creó tag: el SHA completo hace de referencia inmutable.

**Procedencia histórica declarada.** El monorepo legado `../SERVITEC-Monorepo` (`DevJuanP/SERVITEC-Monorepo`, `main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`), su auditoría del 2026-12-10 y el manifiesto [`_fuentes/D-36-manifiesto-monorepo.md`](_fuentes/D-36-manifiesto-monorepo.md) se conservan **solo como procedencia histórica**; no describen el estado actual.

---

## 5. Cómo verificar la identidad del artefacto (sin duplicar D-38)

Comprobaciones independientes, todas de lectura, por cada repositorio:

1. **En el navegador, sin clonar.** Abrir la URL de versión exacta de §tabla inicial (`…/tree/<SHA completo>`). La URL completa del árbol es la prueba de que se ve **ese** commit y no la punta de una rama que puede moverse.
2. **Clonando y fijando el commit.** Clonar la URL `.git`, hacer checkout del SHA completo (o de `main`) y comprobar con `git rev-parse HEAD` que devuelve exactamente ese SHA. Si devuelve otro, la identidad no coincide con la auditada y este documento queda desactualizado.
3. **Contraste de inventario.** Comparar los conteos de §2 (84, 58 y 109 archivos tracked) con `git ls-files` en cada clon. Diferencias en esas cifras invalidan la foto de inventario; lo que invalida la identidad es que cambie el SHA.

**Arranque.** Prerrequisitos, variables de entorno, orden de migración, puertos y resolución de problemas están en **D-38** (`../D-38-guia-de-instalacion/`). Aquí solo se fijan las URLs locales por defecto de §2 como dato de identificación del sistema. **No se incluye ninguna credencial** en este documento.

---

## 6. Trazabilidad y método

| Aspecto | Declaración |
| --- | --- |
| Repositorios medidos | `../repos-finales/Fron-Servitec`, `../repos-finales/Servitec-admin-front`, `../repos-finales/Servitec-api`, **solo lectura** |
| Método | Lectura directa de archivos de `.git` y del árbol de los tres clones en los HEADs de `docs/repos-finales.md` §1, contrastada con la auditoría congelada 2026-12-15. En la sesión de planificación el shell devolvió literalmente `Permission denied: shell`; las fechas, mensajes, 1 commit y conteos tracked se toman de `docs/repos-finales.md` §1 y las refs se verificaron por lectura de `.git/refs/heads/main`, `.git/packed-refs` y `.git/config`. |
| Archivos de `.git` leídos | `HEAD`, `refs/heads/main`, `packed-refs`, `logs/refs/heads/main`, `refs/tags/`, `config` (solo URL de `origin`) en los tres clones |
| Conteos | 84 / 58 / 109 archivos tracked (`git ls-files` de la auditoría); no se mezclan con árbol de trabajo |
| Historial | 1 commit por repo en `main`; fechas y mensajes según `docs/repos-finales.md` §1 |
| Sincronización con el remoto | **Sin `fetch` ni `pull`**: clones solo lectura en los HEADs congelados |
| Escrituras en los repos finales | **Ninguna.** No hubo `fetch`, `pull`, `checkout`, `commit`, `merge`, `tag` ni `push`; no se creó ni editó archivo alguno, y no se abrió ningún `.env*` |
| HEAD antes / después | Iguales en las dos lecturas de `.git/refs/heads/main`: sin cambios |
| Contenido copiado | **Ninguno**: no hay código, SQL, configuración ni valores de secretos en este documento ni en el manifiesto; solo rutas, nombres de variables, conteos y referencias |
| Regla de oro | Toda afirmación de este documento tiene su fila en [`_fuentes/D-36-manifiesto-repos-finales.md`](_fuentes/D-36-manifiesto-repos-finales.md); lo que no está medido se declara «No consta» |

---

## 7. Ausencias y divergencias declaradas («No consta»)

| Punto | Estado | Detalle |
| --- | --- | --- |
| Tag o release que fije la entrega | **No consta** | 0 tags en `refs/tags` de los tres repos. El SHA completo hace de referencia inmutable a efectos documentales |
| Licencia | **No consta** | Sin archivo de licencia en la raíz de los tres repos; no se atribuye ninguna licencia |
| Visibilidad de los repositorios | **No consta** | No verificable sin consulta autenticada |
| Consolidación en `main` | **Ejecutada** | §3 y §4: `main` es la rama de entrega en los tres repos y su HEAD es el SHA indicado |
| Migraciones `V1`–`V4` en READMEs | **Divergencia verificada en la fuente** | `Servitec-api/README.md:51,77` y `db/migrations/README.md:15-22` aún describen `V1`–`V4` + semillas; la carpeta contiene además `V5__chat_feedback.sql`. La fuente real es la carpeta; no se repite la inconsistencia como estado actual |
| Ruta de Flyway en `db/migrations/README.md` | **Divergencia verificada en la fuente** | `db/migrations/README.md:5` cita `filesystem:../../db/migrations` (ruta heredada); `application.yml:22` usa `filesystem:db/migrations` y `Dockerfile:23` fija `filesystem:/app/db/migrations` |
| `chat_messages` en Flyway | **No la crea Flyway** | `V5__chat_feedback.sql:2-4` y `application.yml:18`: la crea Hibernate (`ddl-auto=update`); el perfil test usa `validate` (`application-test.yml:8`), por lo que una BD de test limpia sin `chat_messages` no se resuelve por lectura |
| Tests de la API | **No ejecutados en la auditoría** | Existen 17 métodos en 4 clases; no se afirma que pasen ni resultado alguno |
| Tests del portal público | **Sin script/config** | `tests/users.test.ts` (Playwright) existe, pero `package.json` no tiene script `test` ni hay `playwright.config.*` |
| Tests del panel admin | **Sin tests** | No hay carpeta de tests ni script `test` en `package.json` |
| Workflows CI | **Ausentes** | Ningún `.github/workflows` en los tres repos; el plan D-41 sigue siendo propuesto |
| URL de Render de `chat-eval` | **No verificada** | `tools/chat-eval/README.md:18` usa `https://servitec-api-9ak9.onrender.com`; no se comprobó que esté viva |
| OpenAPI / Springdoc / `render.yaml` / `tools/db-setup` | **Ausentes en `Servitec-api`** | No hay archivo OpenAPI ni dependencia Springdoc en `pom.xml`, ni `render.yaml`, ni `tools/db-setup`; el despliegue documentado es Dockerfile + Render en `README.md:58-81` |
| `.env` versionados en fronts | **Con solo variables locales** | `.env` y `.env.example` existen en `Fron-Servitec` y `Servitec-admin-front`; según `docs/repos-finales.md:25,33` contienen solo `VITE_API_URL`, `VITE_ADMIN_URL`, `VITE_PORT` (URLs/puertos locales, sin secretos). No se abrieron ni se transcriben valores. `Servitec-api` no tiene `.env` versionado en la raíz; `application.yml:8` importa `optional:file:.env[.properties]` |
| Credenciales o secretos | **No transcritos** | Este documento no reproduce valores de `JWT_SECRET`, `DEEPSEEK_API_KEY`, `.env`, tokens ni hashes BCrypt |

---

## 8. Referencias

**Fuentes internas del proyecto (estado actual)**

- `../repos-finales/Fron-Servitec` — `package.json`, `src/servicios/api.js`, `src/componentes/bot/chatBot.jsx`, `tests/users.test.ts`, `README.md`, `README_PRESENTACION.md`.
- `../repos-finales/Servitec-admin-front` — `package.json`, `src/App.jsx`, `src/components/Chatbot.jsx`, `src/servicios/api.js`, `README.md`.
- `../repos-finales/Servitec-api` — `pom.xml`, `Dockerfile`, `README.md`, `src/main/resources/application.yml`, `src/test/resources/application-test.yml`, `src/main/java/com/servitec/controller/ChatController.java`, `model/ChatMessage.java`, `service/ChatRateLimitService.java`, `db/migrations/`, `tools/chat-eval/README.md`, `src/test/java/com/servitec/`.
- `docs/repos-finales.md` — pines congelados, hechos verificados y reglas de la auditoría 2026-12-15.
- [`_fuentes/D-36-manifiesto-repos-finales.md`](_fuentes/D-36-manifiesto-repos-finales.md) — manifiesto medido que sustenta cada afirmación de este documento.
- **D-30** — [Documento de arquitectura](../D-30-documento-de-arquitectura/D-30-arquitectura-monorepo.md).
- **D-34** — [Especificación de API REST](../D-34-especificacion-de-api/D-34-especificacion-api-rest.md) y [`openapi.yaml`](../D-34-especificacion-de-api/D-34-openapi.yaml).
- **D-35** — [Prototipos de interfaz](../D-35-prototipos-de-interfaz/D-35-prototipos-interfaz.md).
- **D-38** — [Guía de instalación](../D-38-guia-de-instalacion/).
- **Nota histórica (no vigente):** `../SERVITEC-Monorepo/README.md` (auditoría 2026-12-10) y [`_fuentes/D-36-manifiesto-monorepo.md`](_fuentes/D-36-manifiesto-monorepo.md) — se conservan solo como procedencia histórica.

**Marco del criterio «URL + rama + SHA de entrega»** (investigación de formato, solo como justificación del criterio; ninguna de estas fuentes describe SERVITEC):

1. *Code Submission Guidelines* — CS3203, National University of Singapore — `https://nus-cs3203.github.io/course-website/contents/project-requirement-guidelines/csg.html`: la entrega universitaria es el repositorio con `README.md` y la versión a calificar fijada por commit/tag, verificable con la URL `…/tree/<commit hash>`.
2. *Term Project: GitHub Setup* — 15-112, Carnegie Mellon University in Qatar — `https://cs.cmu.edu/~112q/term_project/github.html`: un repositorio por proyecto; cada hito se entrega taggeando un commit; el `README.md` describe arranque exacto y recursos.
3. *Immutable releases* — GitHub Docs — `https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/immutable-releases`: una release inmutable ata el tag a un SHA concreto, que no puede moverse ni borrarse.
4. *About protected branches* — GitHub Docs — `https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches`: la rama importante se protege frente a force-push y borrado; protección ≠ rama de trabajo.
5. *Git Basics — Tagging* — Pro Git Book — `https://git-scm.com/book/en/v2/Git-Basics-Tagging`: un tag marca un punto importante del historial; el anotado guarda tagger, fecha y mensaje.

**Desvío declarado respecto de esa práctica.** La web sugiere entregar taggeando un commit en el propio repositorio de código. Aquí manda AGENTS.md: sobre los tres repositorios finales en `../repos-finales/` el trabajo es de **solo lectura**, sin crear tags ni integrar en `main`. Por eso la inmutabilidad se logra **documentalmente** —URL + rama + SHA completo + fecha y método de auditoría—; `main` ya es la rama de entrega en los tres repos y sus SHA quedan fijados en este documento.
