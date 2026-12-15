# D-33 — Scripts de base de datos: manifiesto

## 1. Metadatos

- **Entregable:** D-33 Scripts de base de datos.
- **Destino:** `entregables/D-33-scripts-de-base-de-datos/`.
- **Fuente actual:** `../repos-finales/Servitec-api/db/migrations/` — repositorio https://github.com/Yax-CalleCas/Servitec-api, rama `main`, HEAD `8366a31d1f2f7a724b063dafbe0a296d41fbe152` (leído de `.git/HEAD` y `.git/refs/heads/main`; sin fetch/pull/checkout; auditoría 2026-12-15).
- **Procedencia histórica:** export 2026-12-10 desde `../SERVITEC-Monorepo/db/migrations/` (https://github.com/DevJuanP/SERVITEC-Monorepo, rama local `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`, `refs/heads/main` = `ca7dafa26ae7246a4d416661e3f6025db5dbc209`, discrepancia con `main @ 33a17d8…` ya declarada). Los 8 scripts de ese export son byte-idénticos a los de `Servitec-api` (SHA-256 2026-12-15; `docs/repos-finales.md` §2.3/§3). El monorepo legado no tiene V5.
- **Rama de este repo:** `entregable/D-33-scripts-de-base-de-datos` (`.git/HEAD` y `git status`).
- **Fecha:** export 2026-12-10; actualización 2026-12-15.
- **Método:** inventario fuente por listado de `db/migrations/` (10 entradas = 9 `.sql` + `README.md` en `Servitec-api`; 9 entradas = 8 `.sql` + `README.md` en el monorepo legado); medición mecánica con `python -c` (tamaño en bytes, nº de líneas por `splitlines()` y SHA-256) sobre fuente y sobre destino; copia binaria byte-idéntica con `shutil.copyfile` (sin abrir/guardar en editor, sin formatear, sin normalizar saltos de línea); re-grep de procedimientos/vistas y de basura en destino sobre los 9 `.sql`. No se escribió en `../repos-finales/` ni en el monorepo, no se hizo fetch/pull/checkout y no se abrió ningún `.env*`.

## 2. Inventario Flyway en orden de aplicación

| Orden | Archivo | Tipo | Bytes | Líneas | SHA-256 | Resumen |
|---|---|---|---|---|---|---|
| 1 | `V1__esquema_inicial.sql` | V | 645 | 17 | `fa7429c9070fd228111adb54a2fcc2a635edd78389ae7a6033f547ec6916281c` | Tabla `roles` y tabla `usuarios` con FK a roles e índice `idx_usuarios_rol`. |
| 2 | `V2__catalogo.sql` | V | 1252 | 31 | `c3c7b49997e0f6bdc1ba4941f8f1ff6edeba66a2dccb5a24bc01d4529f8f5242` | Catálogo: `categorias`, `subcategorias`, `productos` y `caracteristicas` con restricciones e índices. |
| 3 | `V3__citas.sql` | V | 987 | 25 | `f842410ad6b9036a46987a87ccbd9602e2997a923662383c4aa13533fc8436b4` | `tipos_cita` y `citas` con CHECK de estado, índices y regla anti-solape por índice único parcial. |
| 4 | `V4__contacto_notificaciones.sql` | V | 1181 | 26 | `42497cf3ff2e5c8fe3d86245740e8b22446dbb60b4c4a402403e044384554171` | ALTER de contacto en `usuarios` y `citas`, y tabla `notificaciones` con índices. |
| 5 | `V5__chat_feedback.sql` | V | 470 | 8 | `c00db92d186d7acc3a84c2baf1924205d533a06c66e8b8a19cdb40ff3518dc76` | ALTER condicional sobre `chat_messages` existente (+`feedback`, +`feedback_comentario`, +`feedback_en`); `chat_messages` no la crea Flyway sino Hibernate (`ddl-auto=update`); sin `CREATE TABLE` ni índice. |
| 6 | `R__01_seed_roles.sql` | R | 361 | 9 | `ccbec743f6d396c366efe89e085f3150886541de3ee54aac48d951961da5e54f` | Semilla repetible de 3 roles, idempotente. |
| 7 | `R__02_seed_usuarios.sql` | R | 1145 | 13 | `32b596bedafd2cb394956f23a03aafcf20f92b0e279e39a6e63ca3988d39c3f5` | Semilla repetible de 5 usuarios demo `@servitec.pe`, idempotente. |
| 8 | `R__03_seed_catalogo.sql` | R | 23301 | 399 | `d1244a6064ef2216685697f18904703cd34131b13ccd5ff2bb851d0498edced3` | Semilla repetible de catálogo y tipos de cita, idempotente. |
| 9 | `R__04_seed_citas.sql` | R | 3022 | 60 | `e52093c7011a37f7e7e79d2578d57ccd168caa2178e604947183ead9aec661ee` | Semilla repetible de 5 citas demo y 1 notificación de ejemplo. |

Los 9 `.sql` se depositan en la raíz de esta carpeta con sus nombres Flyway originales, sin prefijo `D-33-` (rompería su validez Flyway), sin `_fuentes/` ni `_evidencias/` y sin duplicados. El `README.md` de `db/migrations/` **no** se copia como décimo archivo: su inventario, orden y conteos se resumen en este manifiesto (§§2–5 y 8). La tabla del `README.md` de la fuente aún lista `V1`–`V4` y no menciona `V5` (`Servitec-api/db/migrations/README.md:13-22`); el `README.md` de la API repite `V1`–`V4` (`Servitec-api/README.md:51,77`); prevalece la carpeta (existe `V5`).

## 3. Orden de aplicación

- **Versiones V1→V5:** Flyway las aplica una sola vez, en orden de versión, con checksum registrado. No son re-ejecutables a mano: usan `CREATE` sin `IF NOT EXISTS` (V1–V4) o un `ALTER` condicional idempotente (V5), lo cual es correcto para migraciones versionadas que corren una vez.
- **`V5__chat_feedback.sql`:** se aplica tras `V4`. Ejecuta `ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS feedback INTEGER, feedback_comentario VARCHAR(300), feedback_en TIMESTAMPTZ` porque `chat_messages` la crea Hibernate por `ddl-auto=update` al arrancar (`application.yml:16-18`), no Flyway. En una base nueva sin la tabla, V5 no falla ni la crea; Hibernate la crea después con los 8 campos de la entidad `ChatMessage` (`model/ChatMessage.java:17-40`). En perfil test (`application-test.yml:6-8`, `validate`), Flyway V1–V5 tampoco crea `chat_messages`; por lectura estática, `validate` fallaría si falta la tabla — no ejecutado.
- **Repetibles R__ después:** Flyway las aplica después de las versionadas, ordenadas alfabéticamente por descripción. El prefijo `01`–`04` en los nombres fija el orden `01_roles → 02_usuarios → 03_catalogo → 04_citas`, porque el orden alfabético por descripción no garantizaría por sí solo ese encadenamiento semántico (así lo declara el README de migraciones de la fuente).
- **Porqué por FK:** los roles van antes que los usuarios (los usuarios referencian roles por FK); el catálogo (categorías → subcategorías → productos → características) debe existir antes de cualquier referencia; las citas van al final porque referencian usuarios y tipos de cita. Las repetibles son re-aplicables si cambia su checksum, y su idempotencia (§5) permite re-ejecutarlas sin duplicar datos.

## 4. Esquema por archivo

Esquema creado por Flyway: **9 tablas** — `roles`, `usuarios`, `categorias`, `subcategorias`, `productos`, `caracteristicas`, `tipos_cita`, `citas`, `notificaciones` — y **9 índices**, incluido el índice único parcial `uq_citas_agenda`. En ejecución (runtime) son **10 tablas** y **57 campos**: a las 9 tablas de Flyway (49 campos) se suma `chat_messages`, creada por Hibernate con `ddl-auto: update` (8 campos: `id`, `usuario_id`, `rol`, `contenido`, `creado_en`, `feedback`, `feedback_comentario`, `feedback_en`; índice `idx_chat_messages_usuario (usuario_id, creado_en)` en `@Table` de `ChatMessage.java:11-14`; sin FK declarada).

- **`V1__esquema_inicial.sql`:** crea `roles` y `usuarios` (con FK a `roles`) e índice `idx_usuarios_rol`.
- **`V2__catalogo.sql`:** crea `categorias`; `subcategorias` con UNIQUE compuesta sobre su clave natural; `productos` con CHECK `precio > 0` y CHECK `stock >= 0`; `caracteristicas` con FK con `ON DELETE CASCADE` hacia `productos` y UNIQUE sobre producto + orden; 2 índices.
- **`V3__citas.sql`:** crea `tipos_cita` y `citas` con CHECK de estado (`Pendiente`/`Aprobada`/`Realizada`/`Cancelada`); 3 índices más el índice único parcial `uq_citas_agenda` con `WHERE estado <> 'Cancelada'`, que impide el solape de agenda entre citas no canceladas.
- **`V4__contacto_notificaciones.sql`:** `ALTER TABLE usuarios` (+apellido, +teléfono), `ALTER TABLE citas` (+4 columnas de contacto) y tabla `notificaciones`; 2 índices. Un comentario de este archivo remite a una ruta `docs/specs/...` verificada como ausente en D-36: queda literal en el `.sql` exportado y no se afirma que esa ruta exista.
- **`V5__chat_feedback.sql`:** no crea ninguna tabla; agrega condicionalmente `feedback INTEGER`, `feedback_comentario VARCHAR(300)` y `feedback_en TIMESTAMPTZ` a `chat_messages` si existe (`V5:5-8`).

## 5. Datos de prueba por seed e idempotencia

Los conteos de esta sección provienen de la fuente (`R__01`–`R__04`) y `R__01`–`R__04` no cambiaron (byte-idénticos al export previo).

| Seed | Conteos cargados | Idempotencia |
|---|---|---|
| `R__01_seed_roles.sql` | 3 roles | `ON CONFLICT (id) DO UPDATE`, más `setval` para dejar la secuencia coherente. |
| `R__02_seed_usuarios.sql` | 5 usuarios demo `@servitec.pe` | `ON CONFLICT (correo) DO UPDATE`. |
| `R__03_seed_catalogo.sql` | 3 categorías, 12 subcategorías (IDs 101–112), 60 productos (IDs 1–60), 300 características (5 por producto), 2 tipos de cita | `ON CONFLICT DO UPDATE` en todas las inserciones. |
| `R__04_seed_citas.sql` | 5 citas demo (Pendiente ×2, Aprobada, Realizada, Cancelada) y 1 notificación de ejemplo | `INSERT ... SELECT ... WHERE NOT EXISTS` por correo del usuario, sin duplicar al re-ejecutar. |

Total de datos de prueba: 3 roles, 5 usuarios, 3 categorías, 12 subcategorías, 60 productos, 300 características, 2 tipos de cita, 5 citas y 1 notificación semilla.

## 6. Procedimientos, funciones, triggers y vistas

**Ninguno.** Declaración expresa: en los 9 `.sql` exportados no existe ningún procedimiento almacenado, función, trigger ni vista. Método: lectura completa de los archivos más grep sobre el destino de `CREATE PROCEDURE|FUNCTION|TRIGGER|VIEW` y `CALL`, con resultado 0 coincidencias. `chat_messages` y su índice `idx_chat_messages_usuario` no aparecen en los `.sql`: los aporta Hibernate desde la entidad `ChatMessage`. No se inventa ningún procedimiento para cumplir la palabra «procedimientos» del campo `contenido` del JSON. La regla anti-solape de agenda no es un procedimiento: es el índice único parcial `uq_citas_agenda` definido en `V3__citas.sql` (§4).

## 7. Datos demo y seguridad

- Los datos demo (`@servitec.pe` y demás datos visibles a propósito para la sustentación, según `AGENTS.md`) se exportan **sin difuminar**: la regla del repo es no difuminar datos demo visibles por diseño.
- `R__02_seed_usuarios.sql` contiene un hash BCrypt de la credencial demo, idéntico en las 5 filas. Ese hash viaja **solo dentro del `.sql`** exportado byte-idéntico; no se reproduce en este manifiesto, ni en el JSON, ni en las DEC, y tampoco se reproduce la credencial demo en texto plano en ningún texto.
- **Sin secretos de infraestructura** en los 9 `.sql` (lectura completa): no hay contraseñas de bases de datos, tokens ni claves de servicios en los scripts exportados. `V5__chat_feedback.sql` no contiene datos ni secretos.
- **Sin basura en los seeds:** el grep de patrones `holaaa`, `aaaaa`, `asdasd` y `gmail` sobre el destino no halló coincidencias. La basura registrada en D-63 (agenda: holaaa, aaaaa, asdasd) vive, si acaso, en la base de datos viva; D-33 no limpia nada ni afirma el estado de ninguna base de datos. La limpieza corresponde a D-63.

## 8. Verificación ejecutada y límites

- **Hashes fuente = destino (PASS por archivo):** se midieron tamaño, nº de líneas y SHA-256 antes de copiar (fuente) y después de copiar (destino) con el mismo comando `python -c`. Los 9 archivos coinciden en tamaño y SHA-256:

| Archivo | Bytes | SHA-256 fuente = destino | Resultado |
|---|---|---|---|
| `V1__esquema_inicial.sql` | 645 | `fa7429c9070fd228111adb54a2fcc2a635edd78389ae7a6033f547ec6916281c` | PASS |
| `V2__catalogo.sql` | 1252 | `c3c7b49997e0f6bdc1ba4941f8f1ff6edeba66a2dccb5a24bc01d4529f8f5242` | PASS |
| `V3__citas.sql` | 987 | `f842410ad6b9036a46987a87ccbd9602e2997a923662383c4aa13533fc8436b4` | PASS |
| `V4__contacto_notificaciones.sql` | 1181 | `42497cf3ff2e5c8fe3d86245740e8b22446dbb60b4c4a402403e044384554171` | PASS |
| `V5__chat_feedback.sql` | 470 | `c00db92d186d7acc3a84c2baf1924205d533a06c66e8b8a19cdb40ff3518dc76` | PASS |
| `R__01_seed_roles.sql` | 361 | `ccbec743f6d396c366efe89e085f3150886541de3ee54aac48d951961da5e54f` | PASS |
| `R__02_seed_usuarios.sql` | 1145 | `32b596bedafd2cb394956f23a03aafcf20f92b0e279e39a6e63ca3988d39c3f5` | PASS |
| `R__03_seed_catalogo.sql` | 23301 | `d1244a6064ef2216685697f18904703cd34131b13ccd5ff2bb851d0498edced3` | PASS |
| `R__04_seed_citas.sql` | 3022 | `e52093c7011a37f7e7e79d2578d57ccd168caa2178e604947183ead9aec661ee` | PASS |

- **Verificación 2026-12-15:** los 8 archivos previos son byte-idénticos entre D-33, `Servitec-api/db/migrations` y el monorepo legado (SHA-256); `V5__chat_feedback.sql` solo existe en `Servitec-api` y se deposita byte-idéntico (8 líneas, 470 bytes, SHA-256 `c00db92d…` confirmado por medición). Re-grep en destino sobre los 9 `.sql`: procedimientos/funciones/triggers/vistas = 0; basura = 0.
- **Cotejo con el README de la fuente:** la sección de verificación del README de migraciones espera productos = 60, características = 300 y citas = 5. Esos conteos coinciden con los declarados en §5, como declaración de la **fuente**; este entregable no ejecutó las migraciones ni consultó ninguna base de datos. La tabla del `README.md` de migraciones (`Servitec-api/db/migrations/README.md:13-22`) no incluye `V5` (divergencia documental declarada en §2); prevalece la carpeta de migraciones.
- **Denegación de shell:** en esta ejecución (2026-12-15) un comando compuesto devolvió literalmente `Permission denied: shell`; los pasos mecánicos (copia, medición de bytes/SHA-256, validación del JSON y regeneración) se ejecutaron con comandos simples y `python -c` con resultado real (DEC-171).
- **Límites:** D-33 **no** ejecuta las migraciones ni Flyway contra PostgreSQL ni consulta ninguna base de datos; no afirma que `chat_messages` exista en una base limpia ni que los tests corran (la creación por Hibernate y el bloqueo de `validate` en test son lectura de código). No afirma el estado de ninguna BD viva ni limpia datos (D-63).
- **Remisiones:** D-31 (10 entidades con `chat_messages`), D-32 (57 campos), D-34 (32 operaciones), D-36 (3 repositorios finales), D-38 (instalación y aplicación de migraciones V1–V5), D-63 (datos demo de la BD viva).
