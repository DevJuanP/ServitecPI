# D-63 — Datos de demostración: manifiesto de fuentes e inventario

- **Entregable:** D-63 — Datos de demostración.
- **Destino:** `entregables/D-63-datos-de-demostracion/`.
- **Rama de esta corrida:** `entregable/D-63-datos-de-demostracion` (confirmada leyendo `.git/HEAD` de este repo: `ref: refs/heads/entregable/D-63-datos-de-demostracion`; sin crear ni cambiar de rama).
- **Fecha de ejecución:** 2026-12-10.
- **Precedencia ante divergencia:** SQL > tablas del MD > manifiesto. El SQL (`D-63-carga-demo.sql`) es la fuente ejecutable de las filas; el MD (`D-63-relato-demo.md`) copia C-01…C-05/N-01 fila a fila desde el SQL.

## 1. Método y lecturas con línea (re-leídas antes de escribir)

Re-lectura con línea, en esta corrida, de:

| Fuente | Líneas leídas | Qué se constató |
|---|---|---|
| `entregables/D-63-datos-de-demostracion/D-63-datos-de-demostracion.md` (ficha generada) | 1-56 | Estado `falta`; `donde` con basura `holaaa, aaaaa, asdasd` (:25); `falta` «Limpiar la base y cargar un relato de demo consistente» (:29); depende de D-36, desbloquea a D-62. No se edita a mano. |
| `data-entregables.json` D-63 | 586-599 | `contenido` = «Conjunto coherente que reemplace los registros de prueba actuales» (:591); `donde` (:592); `falta` (:593); `dependeDe: [D-36]` (:595-597); `destino` (:598). |
| `data-entregables.json` D-36 / D-62 | 358-370 / 570-583 | D-36 `hecho`; D-62 `falta`, `dependeDe: [D-36, D-63]`; esta corrida no invade D-62. |
| `entregables/D-33-scripts-de-base-de-datos/D-33-manifiesto-scripts-sql.md` | 8-9, 37, 41-42, 44-53, 59-64, 66-84 | Esquema de 9 tablas (:37); V3 CHECK + `uq_citas_agenda` (:41); V4 contacto/notificaciones (:42); conteos e idempotencia de R__01–R__04 (:48-53); hash BCrypt solo dentro del `.sql` de R__02, no reproducido (:62); grep de basura/`gmail` en los 8 SQL = 0 (:64). |
| `R__01_seed_roles.sql` (D-33) | 1-9 | 3 roles: 1 `admin`, 2 `asesor`, 3 `cliente`; `ON CONFLICT (id) DO UPDATE` + `setval`. |
| `R__02_seed_usuarios.sql` (D-33) | 1-13 | 5 usuarios demo del dominio del proyecto en :2-6 (1 admin, 3 asesores, 1 cliente); `ON CONFLICT (correo) DO UPDATE`. **Su hash y su credencial no se transcriben en ningún archivo nuevo de D-63.** |
| `R__03_seed_catalogo.sql` (D-33) | 1-5, 7-22, 24-90, 92-95 | 3 categorías; 12 subcategorías 101–112; 60 productos 1–60 (`Alienware m16 R2` S/ 1800 stock 5 en :25; `Acer Aspire 5` S/ 700 stock 12 en :32); 2 tipos de cita 1 `Presencial` / 2 `Virtual` en :92-95; 300 características (:97-399 según D-33 :50). No se re-listan los 60 productos. |
| `R__04_seed_citas.sql` (D-33) | 1-60 | 5 citas C-01…C-05 y 1 notificación N-01; patrón `INSERT ... SELECT ... WHERE NOT EXISTS` por correo y `fecha_cita`; sus fechas son literales fijos de julio de 2026 (cita histórica: ver §5). |
| `V3__citas.sql` (D-33) | 11-25 | `estado varchar(20)` DEFAULT `'Pendiente'`, CHECK IN (`'Pendiente','Aprobada','Realizada','Cancelada'`) (:11-12); índice único parcial `uq_citas_agenda` (:23-25). |
| `V4__contacto_notificaciones.sql` (D-33) | 5-26 | Contacto snapshot en `citas` (:9-12); `notificaciones` con `ON DELETE CASCADE` (:17-18); `tipo varchar(30)` (:19), `mensaje varchar(300)` (:20). |
| `entregables/D-32-diccionario-de-datos/D-32-diccionario-datos.md` | 51-67 (`usuarios.password varchar(100)` :62), 126-162 | `usuarios.password` (:62); `citas.estado` CHECK + DEFAULT (:138), `uq_citas_agenda` (:136,140); contacto snapshot NULL (:143-146); `notificaciones.tipo/mensaje/leida/fecha` (:159-162). |
| `plan-de-accion.md` | 34-35, 58-64, 78, 117 | Carril backend/datos Juan (:34); titular D-63 Sebastian A. (:35); criterio de datos demo/personal y basura (:58-64, sin transcribir valores); D-63 en Fase 1 (:78); D-62 se graba «sobre los datos demo ya limpios de D-63» (:117). |
| `entregables/D-35-prototipos-de-interfaz/D-35-prototipos-interfaz.md` | 127, 240-244 | P-05: fila con correo personal real, sin transcribirlo (:127, :240); P-04 «registros con texto sin sentido» remitidos a D-63 (:242); regla de no transcripción (:244). |
| `entregables/D-37-manual-de-usuario/D-37-manual-usuario.md` | 13, 19, 379 | Roles de sesión ADMINISTRADOR/ASESOR/CLIENTE (:13); copia P-05 saneada en una celda, sin reproducir el valor (:19, :379). |
| `entregables/D-38-guia-de-instalacion/D-38-guia-instalacion.md` | 113-124, 169 | Flyway V1–V4 + R__01–R__04 (:123); «Las migraciones siempre pasan por Flyway» (:169). |
| `entregables/D-53-evidencia-de-funcionamiento/D-53-evidencia-funcionamiento.md` | 7, 19, 32, 79-89 | Pin N1 (:7); credencial demo sin transcribir y P-05 remitida a D-63 (:19); catálogo seed como contexto (:32); oráculos `Alienware m16 R2` S/ 1800 stock 5 (`R__03:25`) y `Acer Aspire 5` S/ 700 stock 12 (`R__03:32`) en :79-81; procedimiento con pin/Flyway en :88-89. |
| `entregables/D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada-identificacion.md` | 11-13, 75-83 | Rama `main`, HEAD/SHA normativo N1 (:12, :75-77). |
| `entregables/D-51-integracion-con-la-api/D-51-integracion-api.md` | 6 | Pin normativo N1 y divergencias locales L1/L2 declaradas. |
| `docs/decisiones.md` | 1366-1375 | Último correlativo previo: DEC-119 (:1366); no existe DEC-120 antes de esta corrida. |

Fuentes web consultadas por el planificador (Redgate Flyway — migraciones repetibles; AppMaster — seeding demo sin PII; The Carpentries — README/diccionario de dataset; PostgreSQL — `INSERT ... ON CONFLICT`): ninguna fila de D-63 sale de la web; solo dan el marco (determinismo, tiempo anclado, idempotencia, documentación del dataset).

## 2. Pin del monorepo: normativo N1 vs clones locales (contraste solo lectura)

| Pin | Valor | Estado en esta corrida |
|---|---|---|
| N1 (normativo remoto) | `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` en `main` | Citado como normativo (D-36 :11-13,75-83; D-51 :6). **Contraste crudo intentado y logrado en esta corrida:** lectura por URL cruda de GitHub del pin `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, archivo `db/migrations/R__04_seed_citas.sql`, sin checkout/fetch/pull. El contenido crudo coincide línea a línea (1-60) con el `R__04` depositado en D-33 y con el del clon local: mismas 5 citas (tipos, estados, textos, asignaciones, fechas fijas históricas de julio de 2026) y misma notificación (tipo `Cancelada`, mensaje «Tu cita fue cancelada», `leida=false`). |
| L1 (clon local) | `824491c8c928f526c32a1a9c910139a267b8b7b9` en `feat/paul-cambios` | Constatado por lectura: `../SERVITEC-Monorepo/.git/HEAD` → `ref: refs/heads/feat/paul-cambios`; `.git/refs/heads/feat/paul-cambios` = `824491c8c928f526c32a1a9c910139a267b8b7b9`. Es el origen constatado de la exportación D-33 (`D-33-manifiesto…:8-9`). |
| L2 (clon local) | `ca7dafa26ae7246a4d416661e3f6025db5dbc209` en `main` local | Constatado por lectura: `../SERVITEC-Monorepo/.git/refs/heads/main` = `ca7dafa26ae7246a4d416661e3f6025db5dbc209`. Declarado, no adoptado. |

Contraste local adicional (solo lectura, sin checkout/fetch/pull en el monorepo): `../SERVITEC-Monorepo/db/migrations/R__04_seed_citas.sql:1-60` es idéntico línea a línea al depositado en D-33. No se copió código ni seeds del monorepo dentro de `entregables/`; el SQL de D-63 es autoral y no es una migración Flyway del monorepo.

## 3. Inventario constatado (seeds vigentes remitidos, no duplicados)

Esquema de 9 tablas V1–V4 (`D-33-manifiesto…:37,41-42`): `roles`, `usuarios` (V1); `categorias`, `subcategorias`, `productos`, `caracteristicas` (V2); `tipos_cita`, `citas` (V3); contacto en `usuarios`/`citas` y `notificaciones` (V4).

| Pieza | Conteo | Fuente línea |
|---|---|---|
| roles | 3 (1 `admin`, 2 `asesor`, 3 `cliente`) | `R__01:1-9`; `D-33…:48` |
| usuarios demo | 5 (1 admin, 3 asesores, 1 cliente) | `R__02:2-6`; `D-33…:49` |
| categorías / subcategorías | 3 / 12 (101–112) | `R__03:1-5,7-22`; `D-33…:50` |
| productos | 60 (IDs 1–60), `precio > 0`, `stock >= 0` (V2) | `R__03:24-90`; `D-33…:40,50` |
| características | 300 (5 por producto), FK `→productos ON DELETE CASCADE` | `R__03:97-399`; `D-33…:40,50` |
| tipos de cita | 2 (1 `Presencial`, 2 `Virtual`) | `R__03:92-95` |
| citas del seed R__04 | 5 (Pendiente ×2, Aprobada, Realizada, Cancelada) | `R__04:1-49`; `D-33…:51` |
| notificación del seed R__04 | 1 (para la cancelada) | `R__04:51-60`; `D-33…:51` |

Problema constatado que D-63 rehace: las `fecha_cita` de `R__04` son literales fijos de julio de 2026 (`R__04:2,12,22,32,42`); a 2026-12-10 sus Pendiente/Aprobada serían pasadas. D-63 conserva textos, tipos, asignaciones y estados, y sustituye solo la fecha por expresiones relativas al día de aplicación (§5.2 de la spec / tabla del MD).

## 4. Basura y dato personal: constatado vs declarado

| Pieza | Declarado | Constatado | No consta (no inventado) |
|---|---|---|---|
| Registros basura `holaaa`, `aaaaa`, `asdasd` en la agenda | JSON D-63 (:592), ficha (:25), plan (:62, :78) | Existencia como «texto sin sentido» en P-04: `D-35…:242` (y :109) | IDs, conteo, columna exacta y filas completas en ningún archivo depositado. Los seeds están limpios: grep de D-33 = 0 en los 8 SQL (`D-33…:64`). |
| Correo personal real en P-05, fila «oscar» | Plan :60-62 | Sin transcribirlo: `D-35…:127,240,244`; D-37 saneó su copia (`D-37…:19,379`, DEC-060); D-53 lo excluyó remitiendo a D-63 (`D-53…:19`) | Que ese usuario exista en los seeds: `R__02` solo trae cuentas del dominio del proyecto. Su retirada en una BD viva es acción del entorno, sin reproducir el dato; no entra en el SQL de D-63 ni como literal de borrado. |
| Cuentas/roles demo | — | 5 cuentas del seed `R__02:2-6` por rol `R__01:2-4`; roles de sesión en `D-37…:13`; credencial demo referida sin transcribir su valor (DEC-062; `D-53…:19`) | Valor de la credencial y hash: no se copian a ningún archivo nuevo. |

## 5. Barridos sobre los tres archivos nuevos (patrón y conteo)

Barridos ejecutados tras escribir SQL y MD, sobre `D-63-relato-demo.md`, `D-63-carga-demo.sql` y este manifiesto. Resultado esperado: 0 en todos, salvo menciones históricas expresas y acotadas de las fechas fijas de R__04.

| # | Patrón buscado | Resultado |
|---|---|---|
| 1 | Hash BCrypt: regex `\$2[aby]\$` | 0 coincidencias en los 3 archivos. |
| 2 | Correo con dominio personal habitual: `@` seguido de `gmail` (contiguo) | 0 coincidencias en los 3 archivos. |
| 3 | Credencial demo documentada (su valor no se copia a ningún archivo, ni siquiera para describir el patrón) | 0 apariciones por construcción y por lectura: MD, SQL, manifiesto, JSON D-63 y DEC anexadas solo la refieren como «credencial demo documentada en D-37/D-38». |
| 4 | Inserción en tablas de identidad/catálogo: `INSERT INTO (usuarios\|productos)` (y, por extensión del alcance, roles) | 0 en el SQL (solo lee `usuarios` por correo; inserta solo en `citas` y `notificaciones`). En MD/manifiesto la mención es descriptiva con paréntesis, no un `INSERT` ejecutable contra esas tablas. |
| 5 | Fechas fijas con prefijo de julio de 2026 fuera de citas históricas expresas | 0 coincidencias del prefijo fechado de julio de 2026 en los tres archivos. La referencia histórica a R__04 se escribe «julio de 2026» (§§1,3 de este manifiesto y §5 del MD), sin el prefijo fechado. Ninguna fecha fija alimenta fila alguna nueva; todas las filas usan expresiones relativas. |
| 6 | Estados fuera del dominio de 4 (`Pendiente|Aprobada|Realizada|Cancelada`, `V3:11-12`) | 0: todo `estado` en MD y SQL pertenece a ese dominio. |

Nota de método del barrido 3: el valor de la credencial demo no se escribió en ningún comando ni archivo de esta corrida; la verificación es por construcción (ningún archivo nuevo lo contiene) más lectura de los tres archivos.

## 6. Salvedades (idénticas en el MD)

1. **Aplicación fuera de esta corrida:** el SQL de D-63 no se ha ejecutado contra ninguna base de datos; lo aplicará el carril backend/datos en el entorno demo del monorepo tras converger al pin N1 y con Flyway V1–V4 + R__01–R__04 ya aplicados según D-38 (`D-38…:123,169`).
2. **Seeds vigentes no re-cuestionados:** roles, usuarios y catálogo de R__01–R__03 se remiten tal cual; D-63 solo rehace la agenda con fechas relativas.
3. **Credencial demo referida, no transcripta; cero hashes ni secretos inventados:** el SQL no toca `usuarios` ni la columna `password`.
4. **Cero datos personales reales nuevos:** las personas del relato son las cuentas demo del seed; el correo personal de P-05 se describe sin reproducirlo.
5. **Sin afirmar demo funcionando, persistencia ni video:** D-62 grabará después sobre la BD ya aplicada; las capturas históricas D-35/D-37 no se recapturan ni se editan en esta corrida.
6. **Pin citado con divergencia:** normativo N1 `33a17d8…`; origen local de D-33 L1 `824491c…` y L2 `ca7dafa…` declarados (§2).

## 7. Errores literales de herramientas y regeneración

- Contraste N1 por URL cruda: **logrado** (ver §2); sin error.
- Regeneración (comandos simples, de uno en uno y en orden): `python build.py` → `Generado: index.html`. Después `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (37 completados, 2 iniciados, 5 pendientes)`. Sin denegaciones en esta corrida: no aplica DEC-126.
- Commit: único commit de cierre en esta rama, sin push (hash en el reporte al orquestador).

## 8. Archivos depositados en esta corrida

- `entregables/D-63-datos-de-demostracion/D-63-relato-demo.md` (nuevo).
- `entregables/D-63-datos-de-demostracion/D-63-carga-demo.sql` (nuevo).
- `entregables/D-63-datos-de-demostracion/_fuentes/D-63-manifiesto-fuentes-inventario.md` (nuevo, este archivo).
- Ficha generada `D-63-datos-de-demostracion.md`: no editada a mano; solo cambia por regeneración.
- Sin `_evidencias/`, sin XLSX/DOCX/PDF/JSON nuevos. Sin archivos copiados desde `../SERVITEC-Monorepo`.
