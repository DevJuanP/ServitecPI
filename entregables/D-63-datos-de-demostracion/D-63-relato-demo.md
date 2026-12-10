# D-63 — Datos de demostración: relato demo

- **Entregable:** D-63 — Datos de demostración.
- **Destino:** `entregables/D-63-datos-de-demostracion/`.
- **Pin normativo del monorepo:** N1 `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` (`main`; D-36 :11-13,75-83; D-51 :6). Divergencias locales declaradas: L1 `824491c8c928f526c32a1a9c910139a267b8b7b9` (`feat/paul-cambios`) y L2 `ca7dafa26ae7246a4d416661e3f6025db5dbc209` (`main` local). Detalle y contraste crudo en `_fuentes/D-63-manifiesto-fuentes-inventario.md` §2.
- **Artefacto aplicable:** `D-63-carga-demo.sql` (SQL autoral de este repo, no migración Flyway del monorepo; el código y las migraciones viven en `../SERVITEC-Monorepo`). Este MD describe ese SQL fila a fila; ante divergencia manda el SQL.
- **Fecha del relato:** 2026-12-10.

> **Caja de salvedades (leer antes que cualquier otra sección)**
>
> 1. **Aplicación fuera de esta corrida:** el SQL de D-63 **no se ha ejecutado contra ninguna base de datos**; lo aplicará el carril backend/datos en el entorno demo del monorepo (plan :34; titular D-63 Sebastian A. :35) tras converger al pin N1 y con Flyway V1–V4 + R__01–R__04 ya aplicados según D-38 (`D-38-guia-instalacion.md:123,169`).
> 2. **Seeds vigentes no re-cuestionados:** roles, usuarios y catálogo de R__01–R__03 se remiten tal cual a D-33; D-63 solo rehace la agenda con fechas relativas.
> 3. **Credencial demo referida, no transcripta; cero hashes ni secretos inventados:** el SQL no toca la tabla de identidad ni su columna de contraseña; la credencial se referencia a su documentación en D-37/D-38 (DEC-062).
> 4. **Cero datos personales reales nuevos:** las personas del relato son las cuentas demo del seed; el correo personal de la captura P-05 se describe sin reproducirlo.
> 5. **Sin afirmar demo funcionando, persistencia ni video:** D-62 grabará después sobre la BD ya aplicada; las capturas históricas D-35/D-37 no se recapturan ni se editan en esta corrida.
> 6. **Pin citado con divergencia:** normativo N1 `33a17d8…`; origen local de D-33 L1 `824491c…` y L2 `ca7dafa…` declarados (ver manifiesto §2).

## 1. Veredicto frente a `contenido` / `falta`

`contenido` (JSON D-63) = «Conjunto coherente que reemplace los registros de prueba actuales». `falta` = «Limpiar la base y cargar un relato de demo consistente».

| Pieza | Cobertura en esta corrida | Naturaleza |
|---|---|---|
| Conjunto coherente de datos demo | Cubierto como **relato depositado**: seeds vigentes R__01–R__04 remitidos a D-33 + SQL autoral `D-63-carga-demo.sql` que rehace la agenda con fechas relativas y una limpieza acotada | Documental + artefacto aplicable, **no aplicado** |
| Limpiar la base (registros basura de la agenda) | Cubierto como **procedimiento acotado especificado en SQL** (coincidencia exacta, solo `citas`/`notificaciones`); la aplicación al entorno queda para el carril backend | Pendiente de aplicación fuera de esta corrida |
| «Hoy la agenda muestra registros basura: holaaa, aaaaa, asdasd» (`donde`) | Tratada en §7 con criterio exacto y verificable; constatación vs declaración en el manifiesto §4 | Declarado en JSON/plan; constatado como existencia en D-35 :242 |
| Aplicación a una BD real, recaptura de pantallas, video D-62 | **Fuera de esta corrida** (ver salvedad 5) | No afirmado en ningún texto |

## 2. Inventario remitido (resumen; detalle en el manifiesto)

Esquema de 9 tablas V1–V4 (`D-33-manifiesto-scripts-sql.md:37,41-42`). Seeds vigentes, **remitidos, no duplicados**:

| Pieza | Conteo | Fuente |
|---|---|---|
| Roles | 3 (1 `admin`, 2 `asesor`, 3 `cliente`) | `R__01_seed_roles.sql:1-9` |
| Usuarios demo | 5 (1 admin, 3 asesores, 1 cliente) | `R__02_seed_usuarios.sql:2-6` |
| Categorías / subcategorías | 3 / 12 (IDs 101–112) | `R__03_seed_catalogo.sql:1-5,7-22` |
| Productos | 60 (IDs 1–60); `precio > 0`, `stock >= 0` (V2) | `R__03:24-90`; `D-33…:40,50` |
| Características | 300 (5 por producto) | `R__03:97-399`; `D-33…:50` |
| Tipos de cita | 2 (1 `Presencial`, 2 `Virtual`) | `R__03:92-95` |
| Citas del seed R__04 | 5, con 1 notificación | `R__04:1-60` — rehechas en §5 con fechas relativas |

No se re-listan los 60 productos: viven una sola vez, en D-33.

## 3. Usuarios demo por rol

Cuentas del seed `R__02:2-6`; rol según `R__01:2-4` (1 `admin`, 2 `asesor`, 3 `cliente`). Sin teléfonos ni contraseñas.

| Correo | Rol | Línea en `R__02_seed_usuarios.sql` | Acceso |
|---|---|---|---|
| `admin@servitec.pe` | `admin` | :2 | credencial demo documentada en D-37/D-38; valor y hash no transcritos |
| `asesor@servitec.pe` | `asesor` | :3 | credencial demo documentada en D-37/D-38; valor y hash no transcritos |
| `asesor2@servitec.pe` | `asesor` | :4 | credencial demo documentada en D-37/D-38; valor y hash no transcritos |
| `asesor3@servitec.pe` | `asesor` | :5 | credencial demo documentada en D-37/D-38; valor y hash no transcritos |
| `cliente@servitec.pe` | `cliente` | :6 | credencial demo documentada en D-37/D-38; valor y hash no transcritos |

Roles de sesión ADMINISTRADOR/ASESOR/CLIENTE en `D-37-manual-usuario.md:13`. El SQL de D-63 solo lee esta tabla por correo para resolver ids; no inserta usuarios.

## 4. Catálogo remitido

Conteos en §2. Ejemplos del recorrido (mismos oráculos que D-53 :79-81):

| Producto | Precio | Stock | Fuente |
|---|---|---|---|
| `Alienware m16 R2` | S/ 1800 | 5 | `R__03_seed_catalogo.sql:25` |
| `Acer Aspire 5` | S/ 700 | 12 | `R__03_seed_catalogo.sql:32` |

Tipos de cita del recorrido: 1 `Presencial`, 2 `Virtual` (`R__03:92-95`).

## 5. Agenda demo (copiada fila a fila desde `D-63-carga-demo.sql`)

Dominio de estados: solo `Pendiente`, `Aprobada`, `Realizada`, `Cancelada` — `citas.estado varchar(20)`, CHECK y DEFAULT `'Pendiente'` (`V3__citas.sql:11-12`; `D-32-diccionario-datos.md:138`). Columnas de contacto snapshot de V4 (`D-32…:143-146`) omitidas en las cargas: quedan `NULL`, como en R__04. `fecha_creacion = now()`. Sin solapamientos: ningún asesor repite fecha exacta entre citas no canceladas (`uq_citas_agenda`, `V3:23-25`; `D-32…:136,140`).

Problema que se corrige: R__04 fija las `fecha_cita` en julio de 2026 (`R__04:2,12,22,32,42`); a diciembre sería pasado para Pendiente/Aprobada. Se conservan cliente, asesor, tipo, estado, descripción y observación de R__04; cambia solo la fecha, ahora relativa al día de aplicación, con las horas originales.

| Clave | Cliente → Asesor (por correo del seed) | Tipo | Estado | Fecha relativa (día de aplicación) | `descripcion` literal | `observacion` | Origen |
|---|---|---|---|---|---|---|---|
| C-01 | `cliente@servitec.pe` → `asesor@servitec.pe` | 1 Presencial | Pendiente | `CURRENT_DATE + 1 day` 14:00 | `Diagnóstico por lentitud del equipo` | NULL | R__04:1-9; fecha nueva D-63 |
| C-02 | `cliente@servitec.pe` → `asesor@servitec.pe` | 2 Virtual | Aprobada | `CURRENT_DATE + 2 days` 15:00 | `Asesoría virtual para compra de componentes` | NULL | R__04:11-19; fecha nueva D-63 |
| C-03 | `cliente@servitec.pe` → `asesor2@servitec.pe` | 1 Presencial | Realizada | `CURRENT_DATE − 7 days` 16:00 | `Mantenimiento y limpieza de PC` | `Cambio de pasta térmica y limpieza interna` | R__04:21-29; fecha nueva D-63 |
| C-04 | `cliente@servitec.pe` → `asesor2@servitec.pe` | 2 Virtual | Cancelada | `CURRENT_DATE − 7 days` 18:00 | `Revisión de conectividad de red` | NULL | R__04:31-39; fecha nueva D-63 |
| C-05 | `cliente@servitec.pe` → `asesor3@servitec.pe` | 1 Presencial | Pendiente | `CURRENT_DATE + 3 days` 14:00 | `Instalación de sistema operativo` | NULL | R__04:41-49; fecha nueva D-63 |

Expresiones exactas del SQL: C-01 `((CURRENT_DATE + INTERVAL '1 day')::timestamptz + INTERVAL '14 hours')`; C-02 `+2 days / 15 hours`; C-03 `−7 days / 16 hours`; C-04 `−7 days / 18 hours`; C-05 `+3 days / 14 hours`. Guarda `NOT EXISTS` por clave natural demo cliente+descripción; sin `ON CONFLICT` (no hay árbitro simple para citas; ver §9).

### Notificación

| Clave | `usuario_id` | `cita_id` | `tipo` ≤30 | `mensaje` ≤300 | `leida` | `fecha` | Origen |
|---|---|---|---|---|---|---|---|
| N-01 | cliente demo | C-04 | `Cancelada` | `Tu cita fue cancelada` | `false` | `fecha_creacion` de C-04 | R__04:52-60; tipos/longitudes `V4__contacto_notificaciones.sql:19-21`, `D-32…:159-162` |

## 6. Limpieza acotada: qué se retira y qué jamás

El SQL borra **solo** en `citas` (previa baja de sus `notificaciones` ligadas, orden hijo→padre) y solo por coincidencia exacta:

1. **Basura enumerada:** `descripcion`, `contacto_nombre` o `contacto_apellido` exactamente iguales a `holaaa`, `aaaaa` o `asdasd`. Se enumeran las tres columnas porque el repo constata el texto en la agenda pero no la columna (manifiesto §4); la verificación previa a la aplicación (§8) confirmará dónde aparecen en el entorno. Ningún dato demo válido usa esos literales.
2. **Refresco demo:** citas del cliente demo (resuelto por correo `cliente@servitec.pe`) cuya `descripcion` sea uno de los cinco literales de C-01…C-05. Mecánica: primero `DELETE` de sus `notificaciones`, después `DELETE` de las `citas` (la FK `ON DELETE CASCADE` de V4 :17-18 existe, pero el borrado explícito deja el orden auditable).
3. **Jamás:** ninguna fila de identidad, roles, tipos de cita ni catálogo (categorías, subcategorías, productos, características); ninguna cita válida fuera de los dos criterios; ningún vaciado total de tabla.

El usuario personal real de la captura P-05 **no entra en el SQL** —incluir su dirección reproduciría el dato que se retira—. Acción previa del carril backend en el entorno: localizar la fila de identidad que no sea del dominio del proyecto, verificar que no es cuenta demo y retirarla/sanearla antes de cualquier recaptura, sin transcribirla. Su hilo documental ya quedó saneado en D-37 (DEC-060); la captura histórica de D-35 no se edita en esta corrida.

## 7. Procedimiento de aplicación en el monorepo (para el carril backend/datos)

1. **Converger el clon a N1** `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` (sin checkout en esta corrida; divergencias L1/L2 en el manifiesto §2).
2. **BD demo con Flyway aplicado** — V1–V4 + R__01–R__04 según D-38 (`D-38…:123,169`: las migraciones siempre pasan por Flyway).
3. **SELECT previo de control:** conteo de citas demo por descripción (las cinco de §5) y conteo de coincidencias exactas con los literales basura en `descripcion`, `contacto_nombre` y `contacto_apellido`. Ese conteo confirma en el entorno la columna que el repo no constata.
4. **Ejecutar `D-63-carga-demo.sql`** en el entorno demo (transacción `BEGIN`/`COMMIT`: si algo falla, revierte todo y no se aplica nada parcial).
5. **SELECT posterior:** 5 citas demo (una por descripción C-01…C-05), 1 notificación ligada a la cancelada C-04, 0 coincidencias exactas con los literales basura.
6. **Reversión:** re-ejecutar el propio SQL solo refresca el relato (borra y recarga las cinco citas demo); volver al estado R__04 exige re-aplicar los seeds en el monorepo — fuera de esta corrida.
7. **Manejo de colisión:** si otra cita válida ocupara la misma `(asesor_id, fecha_cita)`, la violación de `uq_citas_agenda` debe aflorar y abortar la transacción, no omitirse en silencio.

## 8. Recorrido que D-62 grabará (sin afirmar grabación alguna)

Sobre la BD ya aplicada por el carril backend: (1) login demo referido (sin transcribir credencial); (2) catálogo con los dos productos oráculo —`Alienware m16 R2` S/ 1800 stock 5 (`R__03:25`) y `Acer Aspire 5` S/ 700 stock 12 (`R__03:32`)—; (3) agenda con los cuatro estados del dominio en C-01…C-05 (Pendiente, Aprobada, Realizada, Cancelada); (4) notificación N-01 de la cancelación. D-62 es un entregable posterior (`data-entregables.json:570-583`); esta corrida no afirma video, demo funcionando ni persistencia.

## 9. Trazabilidad y referencias

- Seeds y esquema: D-33 (`D-33-manifiesto-scripts-sql.md:37,41-42,48-53,62,64`); `R__01:1-9`, `R__02:2-6`, `R__03:25,32,92-95`, `R__04:1-60`; `V3__citas.sql:11-12,23-25`; `V4__contacto_notificaciones.sql:17-21`.
- Diccionario: `D-32-diccionario-datos.md:62` (password), `:136-146` (citas), `:159-162` (notificaciones).
- Basura y dato personal: `D-35-prototipos-interfaz.md:127,240-244`; `D-37-manual-usuario.md:13,19,379`; `plan-de-accion.md:34-35,58-64,78,117`; `D-53-evidencia-funcionamiento.md:19,79-81`.
- Instalación/aplicación: `D-38-guia-instalacion.md:123,169`. Pin: `D-36-aplicacion-desarrollada-identificacion.md:11-13,75-83`; `D-51-integracion-api.md:6`.
- Inventario auditable, pin vs clones y barridos: `_fuentes/D-63-manifiesto-fuentes-inventario.md`.
- Fuentes web del marco (ninguna fila sale de ellas): Redgate Flyway, «Repeatable migrations» — https://documentation.red-gate.com/flyway/flyway-concepts/migrations/repeatable-migrations (reaplicación por checksum, tras las versionadas, responsabilidad de idempotencia del autor); AppMaster, «Database seeding for demos and QA without leaking PII» — https://appmaster.io/blog/database-seeding-demos-qa-pii-safe (dataset determinista, tiempo anclado, upserts y limpieza acotada, por escenarios); The Carpentries, «Dataset README and Data Dictionary» — https://carpentries-incubator.github.io/Data-Management-Training/02-dataset-readme-data-dictionary.html (README + diccionario del dataset); PostgreSQL Documentation, «INSERT» — https://www.postgresql.org/docs/current/sql-insert.html (`ON CONFLICT` exige árbitro único; para `citas` solo existe el índice parcial `uq_citas_agenda`, de ahí el patrón `WHERE NOT EXISTS` de R__04).
