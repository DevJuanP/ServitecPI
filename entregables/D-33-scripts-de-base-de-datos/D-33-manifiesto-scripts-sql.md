# D-33 — Scripts de base de datos: manifiesto

## 1. Metadatos

- **Entregable:** D-33 Scripts de base de datos.
- **Destino:** `entregables/D-33-scripts-de-base-de-datos/`.
- **Fuente:** `../SERVITEC-Monorepo/db/migrations/` — repositorio https://github.com/DevJuanP/SERVITEC-Monorepo.
- **Rama/HEAD locales constatados en ejecución (método `.git`, sin fetch/pull/checkout):** `.git/HEAD` = `ref: refs/heads/feat/paul-cambios`; `refs/heads/feat/paul-cambios` = `824491c8c928f526c32a1a9c910139a267b8b7b9`; `refs/heads/main` = `ca7dafa26ae7246a4d416661e3f6025db5dbc209`; `packed-refs` registra `ca7dafa26ae7246a4d416661e3f6025db5dbc209 refs/remotes/origin/main`.
- **Discrepancia declarada:** D-36/D-34/D-38 auditaron `main@33a17d8fdd0e31fd5b47170ec436b8665210bcb3`. Ese hash **no** es el HEAD local constatado en esta ejecución ni el `main` local; no se afirma como HEAD local. La discrepancia persiste y queda registrada.
- **Rama de este repo:** `entregable/D-33-scripts-de-base-de-datos` (`.git/HEAD` y `git status`).
- **Fecha:** 2026-12-10 (fecha de ejecución).
- **Método:** inventario fuente por listado `db/migrations/` (9 entradas = 8 `.sql` + `README.md`; búsqueda `**/*.sql` en el monorepo: solo esos 8); medición mecánica con `python -c` (tamaño en bytes, nº de líneas por `splitlines()` y SHA-256) sobre fuente y sobre destino; copia binaria byte-idéntica con `shutil.copyfile` (sin abrir/guardar en editor, sin formatear, sin normalizar saltos de línea); re-grep de procedimientos/vistas y de basura en destino. No se escribió en el monorepo, no se hizo fetch/pull/checkout y no se abrió ningún `.env*`.

## 2. Inventario Flyway en orden de aplicación

| Orden | Archivo | Tipo | Bytes | Líneas | SHA-256 | Resumen |
|---|---|---|---|---|---|---|
| 1 | `V1__esquema_inicial.sql` | V | 645 | 17 | `fa7429c9070fd228111adb54a2fcc2a635edd78389ae7a6033f547ec6916281c` | Tabla `roles` y tabla `usuarios` con FK a roles e índice `idx_usuarios_rol`. |
| 2 | `V2__catalogo.sql` | V | 1252 | 31 | `c3c7b49997e0f6bdc1ba4941f8f1ff6edeba66a2dccb5a24bc01d4529f8f5242` | Catálogo: `categorias`, `subcategorias`, `productos` y `caracteristicas` con restricciones e índices. |
| 3 | `V3__citas.sql` | V | 987 | 25 | `f842410ad6b9036a46987a87ccbd9602e2997a923662383c4aa13533fc8436b4` | `tipos_cita` y `citas` con CHECK de estado, índices y regla anti-solape por índice único parcial. |
| 4 | `V4__contacto_notificaciones.sql` | V | 1181 | 26 | `42497cf3ff2e5c8fe3d86245740e8b22446dbb60b4c4a402403e044384554171` | ALTER de contacto en `usuarios` y `citas`, y tabla `notificaciones` con índices. |
| 5 | `R__01_seed_roles.sql` | R | 361 | 9 | `ccbec743f6d396c366efe89e085f3150886541de3ee54aac48d951961da5e54f` | Semilla repetible de 3 roles, idempotente. |
| 6 | `R__02_seed_usuarios.sql` | R | 1145 | 13 | `32b596bedafd2cb394956f23a03aafcf20f92b0e279e39a6e63ca3988d39c3f5` | Semilla repetible de 5 usuarios demo `@servitec.pe`, idempotente. |
| 7 | `R__03_seed_catalogo.sql` | R | 23301 | 399 | `d1244a6064ef2216685697f18904703cd34131b13ccd5ff2bb851d0498edced3` | Semilla repetible de catálogo y tipos de cita, idempotente. |
| 8 | `R__04_seed_citas.sql` | R | 3022 | 60 | `e52093c7011a37f7e7e79d2578d57ccd168caa2178e604947183ead9aec661ee` | Semilla repetible de 5 citas demo y 1 notificación de ejemplo. |

Los 8 `.sql` se depositan en la raíz de esta carpeta con sus nombres Flyway originales, sin prefijo `D-33-` (rompería su validez Flyway), sin `_fuentes/` ni `_evidencias/` y sin duplicados. El `README.md` de `db/migrations/` **no** se copia como noveno archivo: su inventario, orden y conteos se resumen en este manifiesto (§§2–5 y 8).

## 3. Orden de aplicación

- **Versiones V1→V4:** Flyway las aplica una sola vez, en orden de versión, con checksum registrado. No son re-ejecutables a mano: usan `CREATE` sin `IF NOT EXISTS`, lo cual es correcto para migraciones versionadas que corren una vez.
- **Repetibles R__ después:** Flyway las aplica después de las versionadas, ordenadas alfabéticamente por descripción. El prefijo `01`–`04` en los nombres fija el orden `01_roles → 02_usuarios → 03_catalogo → 04_citas`, porque el orden alfabético por descripción no garantizaría por sí solo ese encadenamiento semántico (así lo declara el README de migraciones de la fuente).
- **Porqué por FK:** los roles van antes que los usuarios (los usuarios referencian roles por FK); el catálogo (categorías → subcategorías → productos → características) debe existir antes de cualquier referencia; las citas van al final porque referencian usuarios y tipos de cita. Las repetibles son re-aplicables si cambia su checksum, y su idempotencia (§5) permite re-ejecutarlas sin duplicar datos.

## 4. Esquema por archivo

Esquema total: **9 tablas** — `roles`, `usuarios`, `categorias`, `subcategorias`, `productos`, `caracteristicas`, `tipos_cita`, `citas`, `notificaciones` — y **9 índices** en total, incluido el único parcial.

- **`V1__esquema_inicial.sql`:** crea `roles` y `usuarios` (con FK a `roles`) e índice `idx_usuarios_rol`.
- **`V2__catalogo.sql`:** crea `categorias`; `subcategorias` con UNIQUE compuesta sobre su clave natural; `productos` con CHECK `precio > 0` y CHECK `stock >= 0`; `caracteristicas` con FK con `ON DELETE CASCADE` hacia `productos` y UNIQUE sobre producto + orden; 2 índices.
- **`V3__citas.sql`:** crea `tipos_cita` y `citas` con CHECK de estado (`Pendiente`/`Aprobada`/`Realizada`/`Cancelada`); 3 índices más el índice único parcial `uq_citas_agenda` con `WHERE estado <> 'Cancelada'`, que impide el solape de agenda entre citas no canceladas.
- **`V4__contacto_notificaciones.sql`:** `ALTER TABLE usuarios` (+apellido, +teléfono), `ALTER TABLE citas` (+4 columnas de contacto) y tabla `notificaciones`; 2 índices. Un comentario de este archivo remite a una ruta `docs/specs/...` verificada como ausente en D-36: queda literal en el `.sql` exportado y no se afirma que esa ruta exista.

## 5. Datos de prueba por seed e idempotencia

| Seed | Conteos cargados | Idempotencia |
|---|---|---|
| `R__01_seed_roles.sql` | 3 roles | `ON CONFLICT (id) DO UPDATE`, más `setval` para dejar la secuencia coherente. |
| `R__02_seed_usuarios.sql` | 5 usuarios demo `@servitec.pe` | `ON CONFLICT (correo) DO UPDATE`. |
| `R__03_seed_catalogo.sql` | 3 categorías, 12 subcategorías (IDs 101–112), 60 productos (IDs 1–60), 300 características (5 por producto), 2 tipos de cita | `ON CONFLICT DO UPDATE` en todas las inserciones. |
| `R__04_seed_citas.sql` | 5 citas demo (Pendiente ×2, Aprobada, Realizada, Cancelada) y 1 notificación de ejemplo | `INSERT ... SELECT ... WHERE NOT EXISTS` por correo del usuario, sin duplicar al re-ejecutar. |

Total de datos de prueba: 3 roles, 5 usuarios, 3 categorías, 12 subcategorías, 60 productos, 300 características, 2 tipos de cita, 5 citas y 1 notificación semilla.

## 6. Procedimientos, funciones, triggers y vistas

**Ninguno.** Declaración expresa: en los 8 `.sql` exportados no existe ningún procedimiento almacenado, función, trigger ni vista. Método: lectura completa de los 8 archivos más grep sobre el destino de `CREATE PROCEDURE|FUNCTION|TRIGGER|VIEW` y `CALL`, con resultado 0 coincidencias. No se inventa ningún procedimiento para cumplir la palabra «procedimientos» del campo `contenido` del JSON. La regla anti-solape de agenda no es un procedimiento: es el índice único parcial `uq_citas_agenda` definido en `V3__citas.sql` (§4).

## 7. Datos demo y seguridad

- Los datos demo (`@servitec.pe` y demás datos visibles a propósito para la sustentación, según `AGENTS.md`) se exportan **sin difuminar**: la regla del repo es no difuminar datos demo visibles por diseño.
- `R__02_seed_usuarios.sql` contiene un hash BCrypt de la credencial demo, idéntico en las 5 filas. Ese hash viaja **solo dentro del `.sql`** exportado byte-idéntico; no se reproduce en este manifiesto, ni en el JSON, ni en las DEC, y tampoco se reproduce la credencial demo en texto plano en ningún texto.
- **Sin secretos de infraestructura** en los 8 `.sql` (lectura completa): no hay contraseñas de bases de datos, tokens ni claves de servicios en los scripts exportados.
- **Sin basura en los seeds:** el grep de patrones `holaaa`, `aaaaa`, `asdasd` y `gmail` sobre el destino no halló coincidencias. La basura registrada en D-63 (agenda: holaaa, aaaaa, asdasd) vive, si acaso, en la base de datos viva; D-33 no limpia nada ni afirma el estado de ninguna base de datos. La limpieza corresponde a D-63.

## 8. Verificación ejecutada y límites

- **Hashes fuente = destino (PASS por archivo):** se midieron tamaño, nº de líneas y SHA-256 antes de copiar (fuente) y después de copiar (destino) con el mismo comando `python -c`. Los 8 archivos coinciden en tamaño y SHA-256:

| Archivo | Bytes | SHA-256 fuente = destino | Resultado |
|---|---|---|---|
| `V1__esquema_inicial.sql` | 645 | `fa7429c9070fd228111adb54a2fcc2a635edd78389ae7a6033f547ec6916281c` | PASS |
| `V2__catalogo.sql` | 1252 | `c3c7b49997e0f6bdc1ba4941f8f1ff6edeba66a2dccb5a24bc01d4529f8f5242` | PASS |
| `V3__citas.sql` | 987 | `f842410ad6b9036a46987a87ccbd9602e2997a923662383c4aa13533fc8436b4` | PASS |
| `V4__contacto_notificaciones.sql` | 1181 | `42497cf3ff2e5c8fe3d86245740e8b22446dbb60b4c4a402403e044384554171` | PASS |
| `R__01_seed_roles.sql` | 361 | `ccbec743f6d396c366efe89e085f3150886541de3ee54aac48d951961da5e54f` | PASS |
| `R__02_seed_usuarios.sql` | 1145 | `32b596bedafd2cb394956f23a03aafcf20f92b0e279e39a6e63ca3988d39c3f5` | PASS |
| `R__03_seed_catalogo.sql` | 23301 | `d1244a6064ef2216685697f18904703cd34131b13ccd5ff2bb851d0498edced3` | PASS |
| `R__04_seed_citas.sql` | 3022 | `e52093c7011a37f7e7e79d2578d57ccd168caa2178e604947183ead9aec661ee` | PASS |

- **Re-grep en destino:** procedimientos/funciones/triggers/vistas = 0 coincidencias; patrones de basura = 0 coincidencias (§§6–7).
- **Cotejo con el README de la fuente:** la sección de verificación del README de migraciones espera productos = 60, características = 300 y citas = 5. Esos conteos coinciden con los declarados en §5, como declaración de la **fuente**; este entregable no ejecutó las migraciones ni consultó ninguna base de datos.
- **Límites:** D-33 **no** ejecuta las migraciones contra PostgreSQL ni afirma el arranque de Flyway (eso corresponde a D-38 / `tools/db-setup`). No afirma el estado de ninguna BD viva ni limpia datos (D-63).
- **Remisiones:** D-31 (diagrama entidad-relación, desbloqueado por este D-33), D-32 (diccionario de datos), D-36 (identificación del monorepo, URL/rama/HEAD auditados), D-38 (guía de instalación y aplicación de migraciones), D-63 (limpieza y datos de demostración de la BD viva).
