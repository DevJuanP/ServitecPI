# D-36 — Manifiesto de los repositorios finales (refs, conteos y verificación)

| Campo | Valor |
| --- | --- |
| Entregable | D-36 — Aplicación desarrollada (bloque 3 · momento Final) |
| Objetos medidos | `../repos-finales/Fron-Servitec`, `../repos-finales/Servitec-admin-front`, `../repos-finales/Servitec-api` (solo lectura) |
| Destino de este manifiesto | `entregables/D-36-aplicacion-desarrollada/_fuentes/` |
| Documento que sustenta | [`../D-36-aplicacion-desarrollada-identificacion.md`](../D-36-aplicacion-desarrollada-identificacion.md) |
| Fecha de auditoría | 2026-12-15 |
| **Método usado** | Lectura directa de archivos de `.git`, listados y archivos de los tres clones en los HEADs congelados; contraste con `docs/repos-finales.md` §1–§3 (auditoría 2026-12-15). En la sesión de planificación el shell devolvió literalmente `Permission denied: shell`; las fechas, mensajes, 1 commit y conteos tracked se toman de `docs/repos-finales.md` §1. |
| Advertencia | **Sin fetch ni pull**: los clones son solo lectura en los HEADs congelados. |
| Regla de contenido | Solo rutas, nombres de variables, conteos y referencias a líneas. **No** se abre ningún `.env`, **no** se copia código ni SQL y **no** se reproducen valores de secretos ni hashes BCrypt. |

---

## 1. Método y límites declarados

1. **Compuerta de rama (ServitecPI).** Leído `.git/HEAD` → `ref: refs/heads/entregable/D-36-aplicacion-desarrollada`.
2. **Lectura de `.git` de los tres clones** (solo lectura): `.git/HEAD` (`ref: refs/heads/main`), `.git/refs/heads/main`, `.git/packed-refs`, `.git/logs/refs/heads/main`, `.git/refs/tags/` (vacío), `.git/config` (solo `[remote "origin"]` y `[branch "main"]`).
3. **Lectura de árbol y archivos selectos** (sin ejecutar código): listados de raíz y `package.json`, `pom.xml`, `Dockerfile`, `application.yml`, `application-test.yml`, `ChatController.java`, `ChatMessage.java`, `ChatRateLimitService.java`, `db/migrations/` (lista), `tools/chat-eval/README.md`, `tests/users.test.ts`, `App.jsx`, `Chatbot.jsx`, `chatBot.jsx`, `api.js`, READMEs.
4. **Shell:** el intento de ejecutar shell en la sesión de planificación devolvió literalmente `Permission denied: shell`. No se ejecutaron comandos `git` ni de hash. Fechas, mensajes, cantidad de commits (1) y conteos tracked (84/58/109) provienen de la auditoría registrada en `docs/repos-finales.md` §1; las refs y URLs se verificaron por lectura directa de `.git`. En la ejecución de esta actualización (2026-12-15) el shell devolvió literalmente `Permission denied: shell` en un primer intento; al reintentar con comandos simples se ejecutaron `python build.py` y `python entregables/generar-entregables.py`, se validó el JSON con Python y se recalculó el hash de V5 (coincide con el auditado). No se editó a mano la ficha ni `index.html`.
5. **Verificación posterior:** no hubo escrituras en los repos finales; no se hizo `fetch`, `pull`, `checkout`, `commit`, `merge`, `tag` ni `push`; no se abrió ningún `.env*`.

---

## 2. Referencias medidas

| Ref | `Fron-Servitec` | `Servitec-admin-front` | `Servitec-api` | Origen de la lectura |
| --- | --- | --- | --- | --- |
| URL de `origin` | `https://github.com/Yax-CalleCas/Fron-Servitec.git` | `https://github.com/Yax-CalleCas/Servitec-admin-front.git` | `https://github.com/Yax-CalleCas/Servitec-api.git` | `.git/config`, sección `[remote "origin"]` (línea 9) |
| URL web derivada | `https://github.com/Yax-CalleCas/Fron-Servitec` | `https://github.com/Yax-CalleCas/Servitec-admin-front` | `https://github.com/Yax-CalleCas/Servitec-api` | Se deriva quitando `.git` |
| Rama en HEAD | `main` | `main` | `main` | `.git/HEAD:1` |
| **HEAD completo** | `163cf4e9d0d055ffaa932dc70186d17554291760` | `da7b5c28b94abc8a0e9afc4c48490ad95babf544` | `8366a31d1f2f7a724b063dafbe0a296d41fbe152` | `.git/refs/heads/main:1` |
| `origin/main` (foto local) | mismo SHA | mismo SHA | mismo SHA | `.git/packed-refs:2` |
| Log de `main` | clonado de `<URL>` (ceros → SHA) | ídem | ídem | `.git/logs/refs/heads/main:1` |
| Fecha del commit | `2026-12-10T07:36:47-05:00` | `2026-12-09T21:50:16-05:00` | `2026-12-10T07:34:28-05:00` | `docs/repos-finales.md` §1 (auditoría 2026-12-15) |
| Mensaje del commit | `feat(chat): agrega feedback util/no util en las respuestas` | `feat: sube el panel de administracion de SERVITEC` | `feat(chat): feedback de respuestas, analitica admin y migracion V5` | `docs/repos-finales.md` §1 |
| Commits en `main` | 1 | 1 | 1 | `docs/repos-finales.md` §1 (no ejecutado `git rev-list` por shell denegado) |
| Archivos tracked (`git ls-files`) | 84 | 58 | 109 | `docs/repos-finales.md` §1 (auditoría 2026-12-15) |
| Tags | 0 (`refs/tags` vacío) | 0 | 0 | `.git/refs/tags/` |

---

## 3. Estructura y conteos

| Repo | Entradas de raíz (sin `.git`) | Observación |
| --- | --- | --- |
| `Fron-Servitec` | `public/`, `src/`, `tests/`, `.env`, `.env.example`, `.gitignore`, `eslint.config.js`, `index.html`, `package-lock.json`, `package.json`, `README.md`, `README_PRESENTACION.md`, `vite.config.js` | Sin `apps/`; sin `.github/` |
| `Servitec-admin-front` | `public/`, `src/`, `.env`, `.env.example`, `.gitignore`, `.oxlintrc.json`, `index.html`, `package-lock.json`, `package.json`, `README.md`, `vite.config.js` | Sin `apps/`; sin `.github/`; sin tests |
| `Servitec-api` | `.mvn/`, `db/`, `src/`, `tools/`, `.dockerignore`, `.gitignore`, `Dockerfile`, `mvnw`, `mvnw.cmd`, `pom.xml`, `README.md` | Sin `apps/`, `render.yaml`, `tools/db-setup`, OpenAPI ni `.github/` |

Migraciones (`Servitec-api/db/migrations/`): `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `V5__chat_feedback.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql`, `README.md` (10 archivos).

**SHA-256 de fuente auditada (sin copia binaria):**

| Archivo | SHA-256 | Procedencia |
| --- | --- | --- |
| `Servitec-api/db/migrations/V5__chat_feedback.sql` | `c00db92d186d7acc3a84c2baf1924205d533a06c66e8b8a19cdb40ff3518dc76` | `docs/repos-finales.md` §2.3 (auditoría 2026-12-15) |

No se copian binarios a `entregables/`, por lo que no hay pares fuente=destino que hashear. Si el ejecutor dispone de Python, puede reconfirmar el hash de V5 con `hashlib.sha256`; si difiere, se detiene y se reporta al orquestador sin reemplazarlo en silencio; si no puede, se conserva el valor con la procedencia auditada. (En un primer intento el shell devolvió `Permission denied: shell`; tras reintentar con comandos simples, el hash se recalculó con `hashlib.sha256` y coincide exactamente con el valor auditado.)

---

## 4. Constataciones verificadas (archivo:línea)

| Hecho | Evidencia |
| --- | --- |
| `Fron-Servitec` sin script `test`; lint ESLint; Playwright en devDependencies | `package.json:6-11,27,33` |
| Stack `Fron-Servitec`: React 19.1.1, Vite 7.1.2, axios 1.18, react-router-dom 7.8.1 | `package.json:15,18,21,39` |
| `Fron-Servitec` chat consume historial, mensaje, borrado y feedback | `src/componentes/bot/chatBot.jsx:58,136,180,195` |
| `Fron-Servitec` baseURL y Bearer | `src/servicios/api.js:8,12-18` |
| `Fron-Servitec` test Playwright sin config | `tests/users.test.ts:1-32`; sin `playwright.config.*` |
| `Servitec-admin-front` sin script `test`; lint `oxlint` | `package.json:6-11,23` |
| Stack admin: React 19.2.8, Vite 8.3.0, axios 1.20, react-router-dom 7.18.4 | `package.json:13,14,16,24` |
| Rutas y roles del admin | `src/App.jsx:32-75` |
| Chatbot admin consume `/api/chat/mensaje` e historial en `localStorage` | `src/components/Chatbot.jsx:89,103,151` |
| API Spring Boot 4.1.0; `java.version=17` | `pom.xml:10,22` |
| Dockerfile Java 21, copia migraciones, puerto `${PORT:-8080}` | `Dockerfile:5,16,20,23,28` |
| 32 operaciones en 6 controladores | mapeos en `AuthController.java:28,34`; `ProductoController.java:31,36,43,49,55,60`; `CitaController.java:38,43,48,54,63,70,76,82,88`; `UserController.java:34,41,46,51,56`; `ChatController.java:44,71,80,94,103,109,124,133`; `NotificacionController.java:28,33` |
| Chat responde `respuesta, recomendaciones, proveedor, mensajeId, usuarioId` | `ChatController.java:56-61`; `RespuestaChatDto.java:9-10` |
| Rate limit 20/min y 300/día → 429 | `application.yml:24-28`; `ChatRateLimitService.java:27,42-70` |
| `ddl-auto=update` principal y `validate` test | `application.yml:18`; `application-test.yml:8` |
| Flyway `filesystem:db/migrations` | `application.yml:22`; `Dockerfile:23` |
| `chat_messages` creada por Hibernate, no Flyway; 8 campos e índice | `V5__chat_feedback.sql:1-8`; `ChatMessage.java:12-13,17-40` |
| 17 métodos en 4 clases de test | `ApiIntegrationTest.java` (12 `@Test`), `BootstrapContextTest.java` (1), `P07DatabaseFailureTest.java` (1), `service/ChatRateLimitServiceTest.java` (3) |
| `chat-eval` 7 casos; URL Render por defecto no verificada | `tools/chat-eval/README.md:8,18,37-45,50` |
| READMEs con V1–V4 sin V5 (divergencia de fuente) | `README.md:51,77`; `db/migrations/README.md:15-22` |
| `.env` de fronts no abiertos; claves VITE_* según auditoría | listado de raíz; `docs/repos-finales.md:25,33` |

---

## 5. Ausencias y divergencias

- Sin `.github/workflows` en los tres repos (0 coincidencias de `**/.github/**` en `../repos-finales`).
- Sin OpenAPI, Springdoc, `render.yaml` ni `tools/db-setup` en `Servitec-api`.
- Tests no ejecutados en la auditoría; no se afirma resultado.
- URL de Render de `chat-eval` no verificada.
- Licencia y visibilidad: no consta.
- `README.md` de API y `db/migrations/README.md` desactualizados respecto de la carpeta (existe V5); `db/migrations/README.md:5` conserva ruta heredada `../../db/migrations`.
- En la ejecución de esta actualización, un primer intento de shell devolvió `Permission denied: shell`; tras reintentar con comandos simples se ejecutaron `python build.py`, `python entregables/generar-entregables.py` y la validación del JSON con Python, y el hash de V5 se recalculó coincidiendo con el auditado. No se editó a mano ninguna salida generada.

---

## 6. Reproducibilidad

Si hay git CLI disponible, repetir en cada repo:

1. `git -C ../repos-finales/<repo> rev-parse HEAD` → SHA de §2.
2. `git -C ../repos-finales/<repo> branch --show-current` → `main`.
3. `git -C ../repos-finales/<repo> remote get-url origin` → URL de §2.
4. `git -C ../repos-finales/<repo> rev-parse origin/main` → mismo SHA de §2.
5. `git -C ../repos-finales/<repo> rev-list --count HEAD` → `1`.
6. `git -C ../repos-finales/<repo> ls-files | wc -l` → 84 / 58 / 109 respectivamente.
7. `git -C ../repos-finales/<repo> tag -l` → salida vacía esperada.

---

## 7. Procedencia histórica

El monorepo legado `../SERVITEC-Monorepo` (`DevJuanP/SERVITEC-Monorepo`, `main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`) y el manifiesto previo [`D-36-manifiesto-monorepo.md`](D-36-manifiesto-monorepo.md) (auditoría 2026-12-10) se conservan solo como registro histórico; no describen el estado actual.
