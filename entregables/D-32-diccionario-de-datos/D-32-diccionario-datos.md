# D-32 — Diccionario de datos

## 1. Metadatos y alcance

- **Entregable:** D-32 — Diccionario de datos (10 tablas en runtime: 9 Flyway V1–V4 + `chat_messages` por Hibernate; 57 campos con campo, tipo, longitud/precisión, nulabilidad, DEFAULT si consta y regla de validación derivada del DDL/entidad).
- **Destino:** `entregables/D-32-diccionario-de-datos/`.
- **Dependencias:** D-31 — Modelo de datos (hecho) y D-33 — Scripts de base de datos (hecho).
- **Fuentes exactas:** `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql` y `V5__chat_feedback.sql` en `entregables/D-33-scripts-de-base-de-datos/` (línea citada por campo en el apartado 3), más `D-33-manifiesto-scripts-sql.md` apartados 2 y 4 de esa carpeta solo como índice de orden/conteos (si hubiera divergencia, manda el `.sql`). Para `chat_messages`: `../repos-finales/Servitec-api/src/main/java/com/servitec/model/ChatMessage.java:11-40` (entidad JPA), `../repos-finales/Servitec-api/db/migrations/V5__chat_feedback.sql:1-8`, `../repos-finales/Servitec-api/src/main/resources/application.yml:16-22` (`ddl-auto: update` y Flyway), `../repos-finales/Servitec-api/src/test/resources/application-test.yml:6-12` (`validate`, perfil test) y `docs/repos-finales.md` §2.3. Contraste: Tabla 1 de `entregables/D-31-modelo-de-datos/D-31-modelo-datos.md` (apartado 2, líneas 22-35, incluida la fila `chat_messages`) y su apartado 5 (nota 7, línea 94) y apartado 6. La fuente actual es `../repos-finales/Servitec-api` (https://github.com/Yax-CalleCas/Servitec-api, rama `main`, HEAD `8366a31d1f2f7a724b063dafbe0a296d41fbe152`, auditoría 2026-12-15). El monorepo `../SERVITEC-Monorepo` (`DevJuanP/SERVITEC-Monorepo`, `main @ 33a17d8…` / `feat/paul-cambios @ 824491c…`) se declara **solo como procedencia histórica** y no es fuente actual; los seeds, DOCX y capturas **no** son fuente de este diccionario. No se copia código ni `.sql`.
- **Qué es:** el diccionario físico de las 10 tablas en runtime: las 9 tablas creadas/alteradas en V1-V4, tabla por tabla en orden Flyway, con tipos literales sin normalizar, y `chat_messages` (entidad `ChatMessage`, Hibernate `ddl-auto=update`; `V5__chat_feedback.sql` solo agrega condicionalmente 3 columnas), con tipos/nulabilidad derivados de la entidad JPA.
- **Qué no es:** no contiene descripciones de negocio, ejemplos ni propietarios (el DDL no tiene COMMENT ni definiciones); no añade validaciones de aplicación; no ejecuta migraciones ni consulta una BD viva. `chat_messages` no tiene DDL de tabla en Flyway y sus tipos/nulabilidad se derivan de la entidad JPA. Las reglas de validación de la columna «Regla derivada» se derivan mecánicamente solo de tipo/longitud, NN/NULL, PK, FK, UQ, el índice único parcial, los CHECK y los DEFAULT declarados (o de las anotaciones de la entidad para `chat_messages`).
- **Precedencia ante divergencia:** DDL/entidad > hoja Diccionario del XLSX > este MD. Si este MD divergiera, se corrige/regenera desde el XLSX/inventario; nunca al revés.
- **Generación:** ambos archivos se generaron desde un único inventario de 57 campos codificado una sola vez en un script temporal no depositado (patrón DEC-051); actualización 2026-12-15 con `chat_messages` (8 campos) y apertura/verificación del XLSX con openpyxl conservando estilos y fórmulas.
- **Archivos de este entregable:** `D-32-diccionario-de-datos.xlsx` (registro canónico: hojas Diccionario, Resumen con fórmulas vivas y Metodologia) y este documento, `D-32-diccionario-datos.md` (slug reducido para no colisionar con la ficha generada de la carpeta). Sin `_fuentes/` ni `_evidencias/` y sin copiar los `.sql` ni código (el DDL canónico vive en D-33).

## 2. Resumen y conteos

Valores reconteados contra las fórmulas vivas de la hoja Resumen del XLSX (COUNTIF/COUNTIFS/SUM sobre la hoja Diccionario); en caso de divergencia mandan el DDL y el XLSX. La equivalencia declarada PK = «NN (por PK)» vale porque cada tabla tiene exactamente una PK y ningún `id` lleva `NOT NULL` literal.

| Tabla | Fuente DDL | Nº campos | NN explícito | NN (por PK) | NULL | PK | FK |
|---|---|---|---|---|---|---|---|
| `roles` | V1__esquema_inicial.sql:1-5 | 3 | 1 | 1 | 1 | 1 | 0 |
| `usuarios` | V1__esquema_inicial.sql:7-17 + V4__contacto_notificaciones.sql:5-6 | 9 | 6 | 1 | 2 | 1 | 1 |
| `categorias` | V2__catalogo.sql:1-4 | 2 | 1 | 1 | 0 | 1 | 0 |
| `subcategorias` | V2__catalogo.sql:6-11,30 | 3 | 2 | 1 | 0 | 1 | 1 |
| `productos` | V2__catalogo.sql:13-20,31 | 6 | 4 | 1 | 1 | 1 | 1 |
| `caracteristicas` | V2__catalogo.sql:22-28 | 4 | 3 | 1 | 0 | 1 | 1 |
| `tipos_cita` | V3__citas.sql:1-4 | 2 | 1 | 1 | 0 | 1 | 0 |
| `citas` | V3__citas.sql:6-25 + V4__contacto_notificaciones.sql:9-12 | 13 | 6 | 1 | 6 | 1 | 3 |
| `notificaciones` | V4__contacto_notificaciones.sql:15-26 | 7 | 5 | 1 | 1 | 1 | 2 |
| `chat_messages` | ChatMessage.java:11-40 + V5__chat_feedback.sql:5-8 (no Flyway; Hibernate ddl-auto=update) | 8 | 3 | 1 | 4 | 1 | 0 |
| **TOTAL** | 10 tablas | **57** | **32** | **10** | **15** | **10** | **9** |

NN efectivo = 42 (32 NN explícitos + 10 NN por PK).

**Inventario de restricciones a nivel esquema** (conteo verificado contra el DDL/entidad, no fórmula por filas): 4 UQ simples (roles.nombre, usuarios.correo, categorias.name, tipos_cita.nombre); 2 UQ compuestas con constraint (`uq_subcategorias_categoria_name`, `uq_caracteristicas_producto_orden`); 1 índice único parcial (`uq_citas_agenda`, no UQ de tabla); 3 CHECK (`productos.price > 0`, `productos.stock >= 0`, `citas.estado IN (...)`); 9 sentencias CREATE INDEX de Flyway (8 no únicos + el único parcial) más 1 índice no único `idx_chat_messages_usuario(usuario_id, creado_en)` declarado en `@Table` (`ChatMessage.java:12-14`, no en `.sql`) = 10 índices en runtime; 6 PK con identity en runtime (5 Flyway: roles, usuarios, caracteristicas, citas, notificaciones; + 1 Hibernate: `chat_messages.id` por `GenerationType.IDENTITY`) y 4 PK `bigint` planas sin identity; 8 DEFAULT explícitos de V1–V4 (chat_messages no declara DEFAULT SQL).

## 3. Diccionario tabla por tabla

Orden Flyway V1→V4 y luego `chat_messages` (entidad Hibernate, no Flyway); dentro de cada tabla, orden del DDL/entidad. Las altas de V4 se marcan † junto al campo. Columnas: replican la hoja Diccionario del XLSX sin la columna Tabla (va en el encabezado de cada subsección).

### 3.1 `roles`

Fuente DDL: V1__esquema_inicial.sql:1-5
Claves a nivel de tabla: PK: id · UQ: nombre · CHECK: — · Índices CREATE: sin índices CREATE

| Campo | Tipo (DDL literal) | Longitud/precisión | Nulo | Default si consta | Claves/restricciones | Regla derivada | Fuente DDL |
|---|---|---|---|---|---|---|---|
| id | bigint GENERATED BY DEFAULT AS IDENTITY | sin longitud en el DDL | NN (por PK) | — (identity; ver Tipo) | PK | sin longitud declarada en el DDL; PK: único y no nulo por PK; PK; GENERATED BY DEFAULT: genera si se omite y admite valor explícito | V1__esquema_inicial.sql:2 |
| nombre | varchar(20) | 20 | NN explícito | — | UQ nombre | máx. 20 caracteres declarados; no admite NULL; UQ nombre: sin duplicados | V1__esquema_inicial.sql:3 |
| descripcion | varchar(120) | 120 | NULL | — | — | máx. 120 caracteres declarados; admite NULL | V1__esquema_inicial.sql:4 |

### 3.2 `usuarios`

Fuente DDL: V1__esquema_inicial.sql:7-17 + V4__contacto_notificaciones.sql:5-6
Altas V4 marcadas †: `apellido`† (V4:5) y `telefono`† (V4:6).
Claves a nivel de tabla: PK: id · UQ: correo · CHECK: — · Índices CREATE: idx_usuarios_rol(rol_id)

| Campo | Tipo (DDL literal) | Longitud/precisión | Nulo | Default si consta | Claves/restricciones | Regla derivada | Fuente DDL |
|---|---|---|---|---|---|---|---|
| id | bigint GENERATED BY DEFAULT AS IDENTITY | sin longitud en el DDL | NN (por PK) | — (identity; ver Tipo) | PK | sin longitud declarada en el DDL; PK: único y no nulo por PK; PK; GENERATED BY DEFAULT: genera si se omite y admite valor explícito | V1__esquema_inicial.sql:8 |
| nombre | varchar(120) | 120 | NN explícito | — | — | máx. 120 caracteres declarados; no admite NULL | V1__esquema_inicial.sql:9 |
| correo | varchar(150) | 150 | NN explícito | — | UQ correo | máx. 150 caracteres declarados; no admite NULL; UQ correo: sin duplicados | V1__esquema_inicial.sql:10 |
| password | varchar(100) | 100 | NN explícito | — | — | máx. 100 caracteres declarados; no admite NULL | V1__esquema_inicial.sql:11 |
| rol_id | bigint | sin longitud en el DDL | NN explícito | — | FK → roles.id sin cláusula ON DELETE · IDX idx_usuarios_rol(rol_id) | sin longitud declarada en el DDL; no admite NULL; FK: debe existir fila en roles.id; sin cláusula ON DELETE en el DDL | V1__esquema_inicial.sql:12 |
| activo | boolean | sin longitud en el DDL | NN explícito | true | — | sin longitud declarada en el DDL; no admite NULL; si se omite, DEFAULT true | V1__esquema_inicial.sql:13 |
| fecha_registro | timestamptz | sin longitud en el DDL | NN explícito | now() | — | sin longitud declarada en el DDL; no admite NULL; si se omite, DEFAULT now() | V1__esquema_inicial.sql:14 |
| apellido† | varchar(120) | 120 | NULL | — | — | máx. 120 caracteres declarados; admite NULL | V4__contacto_notificaciones.sql:5 |
| telefono† | varchar(30) | 30 | NULL | — | — | máx. 30 caracteres declarados; admite NULL | V4__contacto_notificaciones.sql:6 |

### 3.3 `categorias`

Fuente DDL: V2__catalogo.sql:1-4
Claves a nivel de tabla: PK: id · UQ: name · CHECK: — · Índices CREATE: sin índices CREATE

| Campo | Tipo (DDL literal) | Longitud/precisión | Nulo | Default si consta | Claves/restricciones | Regla derivada | Fuente DDL |
|---|---|---|---|---|---|---|---|
| id | bigint | sin longitud en el DDL | NN (por PK) | — | PK | sin longitud declarada en el DDL; PK: único y no nulo por PK; PK; sin identity ni DEFAULT declarados en el DDL | V2__catalogo.sql:2 |
| name | varchar(60) | 60 | NN explícito | — | UQ name | máx. 60 caracteres declarados; no admite NULL; UQ name: sin duplicados | V2__catalogo.sql:3 |

### 3.4 `subcategorias`

Fuente DDL: V2__catalogo.sql:6-11,30
Claves a nivel de tabla: PK: id · UQ: compuesta (categoria_id, name) uq_subcategorias_categoria_name · CHECK: — · Índices CREATE: idx_subcategorias_categoria(categoria_id)

| Campo | Tipo (DDL literal) | Longitud/precisión | Nulo | Default si consta | Claves/restricciones | Regla derivada | Fuente DDL |
|---|---|---|---|---|---|---|---|
| id | bigint | sin longitud en el DDL | NN (por PK) | — | PK | sin longitud declarada en el DDL; PK: único y no nulo por PK; PK; sin identity ni DEFAULT declarados en el DDL | V2__catalogo.sql:7 |
| name | varchar(60) | 60 | NN explícito | — | UQ compuesta (categoria_id, name) uq_subcategorias_categoria_name | máx. 60 caracteres declarados; no admite NULL; UQ compuesta (categoria_id, name) uq_subcategorias_categoria_name: sin duplicados en la combinación | V2__catalogo.sql:8 |
| categoria_id | bigint | sin longitud en el DDL | NN explícito | — | FK → categorias.id sin cláusula ON DELETE · UQ compuesta (categoria_id, name) uq_subcategorias_categoria_name · IDX idx_subcategorias_categoria(categoria_id) | sin longitud declarada en el DDL; no admite NULL; UQ compuesta (categoria_id, name) uq_subcategorias_categoria_name: sin duplicados en la combinación; FK: debe existir fila en categorias.id; sin cláusula ON DELETE en el DDL | V2__catalogo.sql:9 |

### 3.5 `productos`

Fuente DDL: V2__catalogo.sql:13-20,31
Claves a nivel de tabla: PK: id · UQ: — · CHECK: price > 0; stock >= 0 · Índices CREATE: idx_productos_subcategoria(subcategoria_id)

| Campo | Tipo (DDL literal) | Longitud/precisión | Nulo | Default si consta | Claves/restricciones | Regla derivada | Fuente DDL |
|---|---|---|---|---|---|---|---|
| id | bigint | sin longitud en el DDL | NN (por PK) | — | PK | sin longitud declarada en el DDL; PK: único y no nulo por PK; PK; sin identity ni DEFAULT declarados en el DDL | V2__catalogo.sql:14 |
| name | varchar(150) | 150 | NN explícito | — | — | máx. 150 caracteres declarados; no admite NULL | V2__catalogo.sql:15 |
| price | numeric(10, 2) | precisión 10, escala 2 | NN explícito | — | CHECK (price > 0) | precisión 10, escala 2 declaradas; no admite NULL; CHECK (price > 0) | V2__catalogo.sql:16 |
| stock | int | sin longitud en el DDL | NN explícito | 0 | CHECK (stock >= 0) | sin longitud declarada en el DDL; no admite NULL; CHECK (stock >= 0); si se omite, DEFAULT 0 | V2__catalogo.sql:17 |
| img | varchar(500) | 500 | NULL | — | — | máx. 500 caracteres declarados; admite NULL | V2__catalogo.sql:18 |
| subcategoria_id | bigint | sin longitud en el DDL | NN explícito | — | FK → subcategorias.id sin cláusula ON DELETE · IDX idx_productos_subcategoria(subcategoria_id) | sin longitud declarada en el DDL; no admite NULL; FK: debe existir fila en subcategorias.id; sin cláusula ON DELETE en el DDL | V2__catalogo.sql:19 |

### 3.6 `caracteristicas`

Fuente DDL: V2__catalogo.sql:22-28
Claves a nivel de tabla: PK: id · UQ: compuesta (producto_id, orden) uq_caracteristicas_producto_orden · CHECK: — · Índices CREATE: sin índices CREATE

| Campo | Tipo (DDL literal) | Longitud/precisión | Nulo | Default si consta | Claves/restricciones | Regla derivada | Fuente DDL |
|---|---|---|---|---|---|---|---|
| id | bigint GENERATED BY DEFAULT AS IDENTITY | sin longitud en el DDL | NN (por PK) | — (identity; ver Tipo) | PK | sin longitud declarada en el DDL; PK: único y no nulo por PK; PK; GENERATED BY DEFAULT: genera si se omite y admite valor explícito | V2__catalogo.sql:23 |
| producto_id | bigint | sin longitud en el DDL | NN explícito | — | FK → productos.id ON DELETE CASCADE · UQ compuesta (producto_id, orden) uq_caracteristicas_producto_orden | sin longitud declarada en el DDL; no admite NULL; UQ compuesta (producto_id, orden) uq_caracteristicas_producto_orden: sin duplicados en la combinación; FK: debe existir fila en productos.id; ON DELETE CASCADE | V2__catalogo.sql:24 |
| descripcion | varchar(300) | 300 | NN explícito | — | — | máx. 300 caracteres declarados; no admite NULL | V2__catalogo.sql:25 |
| orden | int | sin longitud en el DDL | NN explícito | 0 | UQ compuesta (producto_id, orden) uq_caracteristicas_producto_orden | sin longitud declarada en el DDL; no admite NULL; UQ compuesta (producto_id, orden) uq_caracteristicas_producto_orden: sin duplicados en la combinación; si se omite, DEFAULT 0 | V2__catalogo.sql:26 |

### 3.7 `tipos_cita`

Fuente DDL: V3__citas.sql:1-4
Claves a nivel de tabla: PK: id · UQ: nombre · CHECK: — · Índices CREATE: sin índices CREATE

| Campo | Tipo (DDL literal) | Longitud/precisión | Nulo | Default si consta | Claves/restricciones | Regla derivada | Fuente DDL |
|---|---|---|---|---|---|---|---|
| id | bigint | sin longitud en el DDL | NN (por PK) | — | PK | sin longitud declarada en el DDL; PK: único y no nulo por PK; PK; sin identity ni DEFAULT declarados en el DDL | V3__citas.sql:2 |
| nombre | varchar(30) | 30 | NN explícito | — | UQ nombre | máx. 30 caracteres declarados; no admite NULL; UQ nombre: sin duplicados | V3__citas.sql:3 |

### 3.8 `citas`

Fuente DDL: V3__citas.sql:6-25 + V4__contacto_notificaciones.sql:9-12
Altas V4 marcadas †: `contacto_nombre`†, `contacto_apellido`†, `contacto_correo`† y `contacto_telefono`† (V4:9-12).
Claves a nivel de tabla: PK: id · UQ: parcial (índice) uq_citas_agenda(asesor_id, fecha_cita) WHERE estado <> 'Cancelada' · CHECK: estado IN ('Pendiente','Aprobada','Realizada','Cancelada') · Índices CREATE: idx_citas_cliente(cliente_id), idx_citas_asesor(asesor_id), idx_citas_fecha(fecha_cita), uq_citas_agenda (único parcial)

| Campo | Tipo (DDL literal) | Longitud/precisión | Nulo | Default si consta | Claves/restricciones | Regla derivada | Fuente DDL |
|---|---|---|---|---|---|---|---|
| id | bigint GENERATED BY DEFAULT AS IDENTITY | sin longitud en el DDL | NN (por PK) | — (identity; ver Tipo) | PK | sin longitud declarada en el DDL; PK: único y no nulo por PK; PK; GENERATED BY DEFAULT: genera si se omite y admite valor explícito | V3__citas.sql:7 |
| cliente_id | bigint | sin longitud en el DDL | NN explícito | — | FK → usuarios.id sin cláusula ON DELETE · IDX idx_citas_cliente(cliente_id) | sin longitud declarada en el DDL; no admite NULL; FK: debe existir fila en usuarios.id; sin cláusula ON DELETE en el DDL | V3__citas.sql:8 |
| asesor_id | bigint | sin longitud en el DDL | NN explícito | — | FK → usuarios.id sin cláusula ON DELETE · UQ parcial (índice) uq_citas_agenda(asesor_id, fecha_cita) WHERE estado <> 'Cancelada' · IDX idx_citas_asesor(asesor_id) | sin longitud declarada en el DDL; no admite NULL; FK: debe existir fila en usuarios.id; sin cláusula ON DELETE en el DDL; como máximo una fila con estado <> 'Cancelada' por (asesor_id, fecha_cita) exacta | V3__citas.sql:9 |
| tipo_cita_id | bigint | sin longitud en el DDL | NN explícito | — | FK → tipos_cita.id sin cláusula ON DELETE | sin longitud declarada en el DDL; no admite NULL; FK: debe existir fila en tipos_cita.id; sin cláusula ON DELETE en el DDL | V3__citas.sql:10 |
| estado | varchar(20) | 20 | NN explícito | 'Pendiente' | CHECK (estado IN ('Pendiente', 'Aprobada', 'Realizada', 'Cancelada')) | máx. 20 caracteres declarados; no admite NULL; CHECK (estado IN ('Pendiente', 'Aprobada', 'Realizada', 'Cancelada')); si se omite, DEFAULT 'Pendiente' | V3__citas.sql:11-12 |
| fecha_creacion | timestamptz | sin longitud en el DDL | NN explícito | now() | — | sin longitud declarada en el DDL; no admite NULL; si se omite, DEFAULT now() | V3__citas.sql:13 |
| fecha_cita | timestamptz | sin longitud en el DDL | NN explícito | — | UQ parcial (índice) uq_citas_agenda(asesor_id, fecha_cita) WHERE estado <> 'Cancelada' · IDX idx_citas_fecha(fecha_cita) | sin longitud declarada en el DDL; no admite NULL; como máximo una fila con estado <> 'Cancelada' por (asesor_id, fecha_cita) exacta | V3__citas.sql:14 |
| descripcion | text | sin longitud en el DDL | NULL | — | — | sin longitud declarada en el DDL; admite NULL | V3__citas.sql:15 |
| observacion | text | sin longitud en el DDL | NULL | — | — | sin longitud declarada en el DDL; admite NULL | V3__citas.sql:16 |
| contacto_nombre† | varchar(120) | 120 | NULL | — | — | máx. 120 caracteres declarados; admite NULL | V4__contacto_notificaciones.sql:9 |
| contacto_apellido† | varchar(120) | 120 | NULL | — | — | máx. 120 caracteres declarados; admite NULL | V4__contacto_notificaciones.sql:10 |
| contacto_correo† | varchar(150) | 150 | NULL | — | — | máx. 150 caracteres declarados; admite NULL | V4__contacto_notificaciones.sql:11 |
| contacto_telefono† | varchar(30) | 30 | NULL | — | — | máx. 30 caracteres declarados; admite NULL | V4__contacto_notificaciones.sql:12 |

### 3.9 `notificaciones`

Fuente DDL: V4__contacto_notificaciones.sql:15-26
Tabla creada en V4.
Claves a nivel de tabla: PK: id · UQ: — · CHECK: — · Índices CREATE: idx_notificaciones_usuario(usuario_id, leida), idx_notificaciones_cita(cita_id)

| Campo | Tipo (DDL literal) | Longitud/precisión | Nulo | Default si consta | Claves/restricciones | Regla derivada | Fuente DDL |
|---|---|---|---|---|---|---|---|
| id | bigint GENERATED BY DEFAULT AS IDENTITY | sin longitud en el DDL | NN (por PK) | — (identity; ver Tipo) | PK | sin longitud declarada en el DDL; PK: único y no nulo por PK; PK; GENERATED BY DEFAULT: genera si se omite y admite valor explícito | V4__contacto_notificaciones.sql:16 |
| usuario_id | bigint | sin longitud en el DDL | NN explícito | — | FK → usuarios.id ON DELETE CASCADE · IDX idx_notificaciones_usuario(usuario_id, leida) | sin longitud declarada en el DDL; no admite NULL; FK: debe existir fila en usuarios.id; ON DELETE CASCADE | V4__contacto_notificaciones.sql:17 |
| cita_id | bigint | sin longitud en el DDL | NULL | — | FK → citas.id ON DELETE CASCADE · IDX idx_notificaciones_cita(cita_id) | sin longitud declarada en el DDL; admite NULL; FK: debe existir fila en citas.id; ON DELETE CASCADE | V4__contacto_notificaciones.sql:18 |
| tipo | varchar(30) | 30 | NN explícito | — | — | máx. 30 caracteres declarados; no admite NULL | V4__contacto_notificaciones.sql:19 |
| mensaje | varchar(300) | 300 | NN explícito | — | — | máx. 300 caracteres declarados; no admite NULL | V4__contacto_notificaciones.sql:20 |
| leida | boolean | sin longitud en el DDL | NN explícito | false | IDX idx_notificaciones_usuario(usuario_id, leida) | sin longitud declarada en el DDL; no admite NULL; si se omite, DEFAULT false | V4__contacto_notificaciones.sql:21 |
| fecha | timestamptz | sin longitud en el DDL | NN explícito | now() | — | sin longitud declarada en el DDL; no admite NULL; si se omite, DEFAULT now() | V4__contacto_notificaciones.sql:22 |

### 3.10 `chat_messages`

Fuente: `ChatMessage.java:11-40` (Hibernate `ddl-auto=update`; `application.yml:16-18`) + `V5__chat_feedback.sql:5-8` (ALTER condicional; no crea la tabla).
Claves a nivel de tabla: PK: id · UQ: — · CHECK: — · Índices: idx_chat_messages_usuario(usuario_id, creado_en) declarado en @Table (`ChatMessage.java:12-14`); sin FK declarada.

| Campo | Tipo (DDL literal) | Longitud/precisión | Nulo | Default si consta | Claves/restricciones | Regla derivada | Fuente DDL |
|---|---|---|---|---|---|---|---|
| id | bigint (Long; GenerationType.IDENTITY) | sin longitud declarada (no hay DDL Flyway) | NN (por PK) | — (identity; ver Tipo) | PK | PK: único y no nulo por PK; identity generada por Hibernate (GenerationType.IDENTITY); tipo y nulabilidad derivados de la entidad JPA, no de un CREATE TABLE de Flyway | ChatMessage.java:17-19 |
| usuario_id | bigint (Long) | sin longitud declarada (no hay DDL Flyway) | NN explícito | — | — (sin FK declarada) · IDX idx_chat_messages_usuario(usuario_id, creado_en) | no admite NULL (@Column(nullable=false)); sin FK declarada (no hay @ManyToOne/@JoinColumn ni REFERENCES); índice no único declarado en @Table | ChatMessage.java:21-22,12-14 |
| rol | varchar (String; @Column sin length) | sin longitud declarada en la entidad | NN explícito | — | — | no admite NULL (@Column(nullable=false)); sin longitud declarada en la anotación; sin CHECK ni vocabulario fijado en la entidad | ChatMessage.java:24-25 |
| contenido | text (@Column(columnDefinition = "TEXT")) | sin longitud declarada (TEXT literal en columnDefinition) | NULL | — | — | admite NULL (sin nullable=false); TEXT declarado en columnDefinition | ChatMessage.java:27-28 |
| creado_en | timestamptz (Instant; mapeo Hibernate) | sin longitud declarada (no hay DDL Flyway) | NN explícito | — (sin DEFAULT en la entidad; inicialización en Java Instant.now()) | IDX idx_chat_messages_usuario(usuario_id, creado_en) | no admite NULL (@Column(nullable=false)); sin DEFAULT SQL declarado; la entidad inicializa Instant.now() en Java; índice no único declarado en @Table | ChatMessage.java:30-31,12-14 |
| feedback | integer (Integer) | sin longitud declarada (no hay DDL Flyway) | NULL | — | — | admite NULL (@Column sin nullable=false); sin CHECK en la entidad; V5:6 solo ejecuta ADD COLUMN IF NOT EXISTS feedback INTEGER | ChatMessage.java:33-34; V5__chat_feedback.sql:6 |
| feedback_comentario | varchar(300) | 300 | NULL | — | — | máx. 300 caracteres declarados (@Column(length=300); V5 VARCHAR(300)); admite NULL | ChatMessage.java:36-37; V5__chat_feedback.sql:7 |
| feedback_en | timestamptz (Instant; mapeo Hibernate) | sin longitud declarada (no hay DDL Flyway) | NULL | — | — | admite NULL (@Column sin nullable=false); sin DEFAULT declarado; V5:8 ejecuta ADD COLUMN IF NOT EXISTS feedback_en TIMESTAMPTZ | ChatMessage.java:39-40; V5__chat_feedback.sql:8 |

Nota: `chat_messages` no tiene `CREATE TABLE` en Flyway; Hibernate la crea con `ddl-auto=update` (`application.yml:16-18`); `usuario_id` es `Long` con `@Column(nullable=false)` sin `@ManyToOne`, por lo que no hay FK ni arista; V5 solo agrega condicionalmente `feedback`, `feedback_comentario` y `feedback_en` si la tabla existe; no hay CHECK de rol ni longitud declarada para `rol`.

## 4. Discrepancias D-31 vs DDL y ambigüedades cerradas

**Resultado del contraste (relectura completa V1–V4 y V5 más `ChatMessage.java` contra D-31 actualizado —DEC-172—, Tabla 1 de su apartado 2, líneas 22-35, incluida la fila `chat_messages`, y su apartado 5, nota 7, línea 94): sin contradicciones.** D-31 ya documenta 10 tablas en runtime y 57 campos, incluida `chat_messages`. Coinciden las 9 tablas de Flyway V1–V4, el orden de columnas con las altas de V4, identity/sin identity, nulabilidad, destinos FK, UQ simples/compuestas/parcial, los 3 CHECK y los 9 CREATE INDEX; `chat_messages` coincide con `ChatMessage.java:11-40`, `V5:5-8` y la nota 7 de D-31. D-31 declara en su apartado 1 que no registra tipos, longitudes ni defaults (no es el diccionario): este entregable los expande sin contradecirlo. El manifiesto de D-33 (apartado 4) traduce resumidamente `price` como «precio»; manda el literal `price` del DDL. Si en una relectura futura apareciera un choque real, ganaría el DDL/entidad, se anotaría aquí y **no** se editaría D-31 en esta corrida.

**Ambigüedades cerradas (verificadas campo a campo en el DDL y, para `chat_messages`, en la entidad JPA):**

1. Hay 6 PK con identity en runtime: 5 PK con `bigint GENERATED BY DEFAULT AS IDENTITY` literal de Flyway (roles, usuarios, caracteristicas, citas, notificaciones) más `chat_messages.id`, cuya identity proviene de la entidad (`@GeneratedValue(strategy = GenerationType.IDENTITY)`, `ChatMessage.java:18-19`) y no de un DDL SQL literal. Se conservan 4 PK `bigint` planas sin identity (categorias, subcategorias, productos, tipos_cita). No hay ningún `BIGSERIAL`/`SERIAL` en V1-V4 ni se afirma que Hibernate cree exactamente `bigserial` para `chat_messages`; no se normaliza: el tipo se cita tal cual o como tipo derivado de la entidad. La identity no es una cláusula DEFAULT: va en Tipo y la columna Default lleva «— (identity; ver Tipo)».
2. Ningún `id` lleva `NOT NULL` literal: los 10 se rotulan «NN (por PK)» (9 `id` de Flyway sin NOT NULL literal y `chat_messages.id` sin DDL de tabla, con PK derivada de la entidad). En las 5 identity de Flyway, además, PostgreSQL marca la columna como NOT NULL por la propia generación identity; en `chat_messages.id` la nulabilidad deriva de la PK de la entidad; la unicidad la dan la PK/UQ, no la identity.
3. La longitud solo consta en 20 `varchar(n)` y en `numeric(10, 2)` (precisión 10, escala 2) de V1–V4. En `chat_messages` solo `feedback_comentario` declara `varchar(300)` (`@Column(length=300)` y V5 `VARCHAR(300)`); `rol` es `varchar` sin longitud declarada en la entidad; `contenido` es `TEXT` literal en `columnDefinition`; el resto sin longitud en DDL/entidad. Los 2 `text`, 2 `boolean`, 4 `timestamptz`, 2 `int` de V1–V4 y los `bigint` restantes llevan «sin longitud en el DDL», nunca una longitud típica.
4. `timestamptz` se cita literal en V1–V4 (4 columnas) sin reescribir su forma larga como si fuera el literal del DDL; `int` se cita literal en V1–V4 (2 columnas), no `integer`. En `chat_messages`, `feedback` es `Integer` (entidad) y `creado_en`/`feedback_en` son `timestamptz` (Instant, mapeo Hibernate), `contenido` es `TEXT`; no se normalizan ni se inventan longitudes.
5. Solo 8 columnas de V1–V4 tienen DEFAULT explícito; las 49 restantes llevan «—» (incluidas las 8 de `chat_messages`: `chat_messages` no declara DEFAULT SQL, solo inicialización en Java `Instant.now()` en `creado_en`). En las 4 PK planas sin identity no se afirma quién aporta el valor si se omite, porque el DDL no lo declara.
6. 6 de las 9 FK de Flyway no tienen cláusula ON DELETE: solo consta su ausencia y no se afirma efecto alguno al borrar el padre. `ON DELETE CASCADE` consta únicamente en caracteristicas.producto_id (V2:24), notificaciones.usuario_id (V4:17) y notificaciones.cita_id (V4:18). `chat_messages` no declara FK (ni ON DELETE): `usuario_id` es `Long` con `@Column(nullable=false)` sin `@ManyToOne`/`@JoinColumn`.
7. Las UQ compuestas y el índice `idx_notificaciones_usuario` se marcan en todas sus columnas. `uq_citas_agenda` es un índice único parcial, no una UQ de tabla: se marca en asesor_id y fecha_cita y en el encabezado de nivel tabla; los conteos de restricciones se dan a nivel tabla/esquema. Se añade `idx_chat_messages_usuario(usuario_id, creado_en)` marcado en `usuario_id` y `creado_en`, declarado en `@Table` (`ChatMessage.java:12-14`), no en `.sql`.
8. No hay COMMENT, enums ni dominios en el DDL. `citas.estado` es `varchar(20)` con CHECK y DEFAULT 'Pendiente' incluidos en la misma definición. En `chat_messages` no hay CHECK de `rol` ni FK de `usuario_id`.
9. Prohibiciones aplicadas (nada de esto consta en el DDL/entidad y por tanto no se afirma en ninguna regla): sin regex de correo, sin `cliente_id <> asesor_id`, sin rol forzado para cliente/asesor, sin formato de teléfono ni de password más allá de su `varchar(n)`, y sin obligación de fecha de cita futura. Tampoco se documentan reglas de servicio (feedback 1/-1, propiedad del mensaje) porque no están en DDL/entidad; no se afirma que Hibernate cree exactamente `bigserial` u otro literal no presente.
10. **Flyway vs Hibernate, perfil test y divergencia documental.** `V5__chat_feedback.sql:1-8` no crea tabla (solo `ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS …`, líneas 5-8); `ChatMessage.java:11-40` + `application.yml:16-18` (`ddl-auto: update`) definen la creación de `chat_messages` por Hibernate. `application-test.yml:6-12` usa `validate` con Flyway en las mismas locations: en una BD de test limpia Flyway V1–V5 no crea `chat_messages`, por lo que `validate` fallaría por lectura estática; no se ejecutó ninguna prueba ni migración para constatarlo. Los README de la fuente (`db/migrations/README.md:13-22` y `README.md:51,77`) aún listan V1–V4 y no mencionan V5: es una divergencia documental declarada; prevalece la carpeta de migraciones y no se corrigen esos README (son de solo lectura).

## 5. Verificación

- Método: relectura completa línea a línea de V1-V4 y V5 más `ChatMessage.java:11-40`; contraste contra la Tabla 1 de D-31 actualizado (incluida la fila `chat_messages`) y su nota 7; reconteo de las 57 filas de la hoja Diccionario del XLSX y de las filas de campos de este MD por entidad (3/9/2/3/6/4/2/13/7/8 = 57); inspección de las cadenas de fórmula de la hoja Resumen (rangos ampliados a la fila 58; sin afirmar valores calculados por Excel, que no se recalcularon: los totales se recontearon por script desde los tokens de las columnas E y G/A); conteos de restricciones e índices contra sus líneas DDL/entidad.
- Edición real del XLSX: apertura previa con `openpyxl.load_workbook(data_only=False)` (3 hojas, Diccionario 50 filas × 9 columnas, encabezados A–I, auto_filtro A1:I50, congelado A2, fila 50 = `notificaciones.fecha`); se añadieron las 8 filas 51–58 en el orden de §3.10 copiando por celda el estilo de la fila 50 (font/fill/border/alignment/number_format); se amplió `auto_filter.ref` a `A1:I58`; en Resumen se insertó la fila 13 (`chat_messages`, estilo de `notificaciones`), TOTAL pasó a la fila 14 con `10 tablas` y `SUM` hasta la fila 13, todas las fórmulas `COUNTIF`/`COUNTIFS` apuntan a `$2:$58` y el patrón de FK es `FK →*` para no contar el rótulo «sin FK declarada»; se activó `wb.calculation.fullCalcOnLoad = True`; Metodologia se actualizó y se añadió el apartado 8. Verificación por relectura: 3 hojas, 58 filas en Diccionario, encabezados intactos, filas 2–50 idénticas a la versión previa (0 diferencias de valores), 8 filas nuevas exactas, tokens de columna E = 32 NN explícito / 10 NN (por PK) / 15 NULL, 9 filas con FK (`FK →`), 8 filas `chat_messages`.
- Barridos negativos en ambos archivos: sin `BIGSERIAL`/`bigserial` afirmado como tipo, sin longitudes inventadas (no `varchar(255)` para `rol`), sin validaciones de aplicación (regex de correo, `cliente_id <> asesor_id`, rol forzado) y sin tipos normalizados (la forma larga entera donde el DDL dice `int`, ni la forma larga idiomática de `timestamptz` como literal). No se afirma ejecución de migraciones, Flyway, Hibernate, pruebas ni estado de BD; el perfil test `validate` se cita por lectura estática (`application-test.yml:6-12`).
- Precedencia aplicada en la generación: un único inventario alimenta XLSX y MD, así que ambos coinciden por construcción; cualquier divergencia futura se resuelve DDL/entidad > XLSX > MD.

## 6. Referencias

**Del repo:**
- D-33 — Scripts de base de datos (`entregables/D-33-scripts-de-base-de-datos/`): `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql` y `V5__chat_feedback.sql` (fuente primaria, citada por línea) y `D-33-manifiesto-scripts-sql.md` apartados 2 y 4 (índice de orden/conteos).
- D-31 — Modelo de datos actualizado (`entregables/D-31-modelo-de-datos/D-31-modelo-datos.md`): Tabla 1 (10 tablas, 57 campos, con fila `chat_messages`), apartado 5 nota 7 y apartado 6, contraste de esquema.
- `../repos-finales/Servitec-api` (https://github.com/Yax-CalleCas/Servitec-api, rama `main`, HEAD `8366a31d1f2f7a724b063dafbe0a296d41fbe152`, auditoría 2026-12-15): `src/main/java/com/servitec/model/ChatMessage.java:11-40` (entidad JPA, 8 campos, índice `idx_chat_messages_usuario`, sin FK), `src/main/resources/application.yml:16-22` (`ddl-auto: update`; Flyway), `src/test/resources/application-test.yml:6-12` (`validate`), `db/migrations/V5__chat_feedback.sql:1-8` (ALTER condicional; no crea la tabla), `db/migrations/README.md:13-22` y `README.md:51,77` (divergencia documental declarada), y `docs/repos-finales.md` §2.3 y §5 (fila 5 de la cola).

**Web (solo teoría de formato/tipos; ningún contenido del diccionario proviene de ellas):**
- ErdDocs — plantilla de diccionario de datos (Excel, fila por campo; tipo tal cual declarado y nulabilidad del DDL): https://docs.erddocs.com/
- datos.gob.es — metadatos de datos abiertos (tipo, longitud, valores, reglas): https://datos.gob.es/
- Decube — metadatos (tipo, longitud, relaciones): https://decube.com/
- PostgreSQL Documentation — tipos character: `varchar(n)` limita caracteres, `text` sin límite: https://www.postgresql.org/docs/current/datatype-char.html
- PostgreSQL Documentation — tipos numeric: `numeric(p, s)` con precisión p y escala s: https://www.postgresql.org/docs/current/datatype-numeric.html
- PostgreSQL Documentation — columnas identity (`GENERATED BY DEFAULT` admite valor explícito; se marcan NOT NULL; la unicidad exige PK/UQ): https://www.postgresql.org/docs/current/sql-createtable.html
