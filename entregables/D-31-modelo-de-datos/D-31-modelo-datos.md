# D-31 — Modelo de datos

## 1. Metadatos y alcance

- **Entregable:** D-31 — Modelo de datos (diagrama entidad-relación con cardinalidades y claves).
- **Destino:** `entregables/D-31-modelo-de-datos/`.
- **Dependencia:** D-33 — Scripts de base de datos (hecho). Este modelo se deriva de su DDL; es el insumo de esquema del que parte D-32 (diccionario de datos).
- **Fuentes exactas:** `entregables/D-33-scripts-de-base-de-datos/V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql` y `V5__chat_feedback.sql` (fuente primaria DDL V1–V5, líneas citadas en las Tablas 1 y 2), más el manifiesto `D-33-manifiesto-scripts-sql.md` de esa misma carpeta (§§2 y 4) para índices, orden y conteos. Los seeds `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql` y `R__04_seed_citas.sql` de D-33 se citan solo como evidencia de uso en las notas de ambigüedad (§5), nunca como fuente del esquema. Para `chat_messages` (entidad JPA, no Flyway) la fuente es `../repos-finales/Servitec-api` (https://github.com/Yax-CalleCas/Servitec-api, rama `main`, HEAD `8366a31d1f2f7a724b063dafbe0a296d41fbe152`, auditoría 2026-12-15): `src/main/java/com/servitec/model/ChatMessage.java:11-40`, `src/main/resources/application.yml:16-22`, `src/test/resources/application-test.yml:6-12` y `docs/repos-finales.md` §2.3. No se usa el DOCX del informe Grupo 10 (la fuente del DDL es D-33, verificada por hash en su manifiesto); el monorepo legado `../SERVITEC-Monorepo` (`DevJuanP/SERVITEC-Monorepo`, `main @ 33a17d8…`) queda como procedencia histórica y no se usa para describir el estado actual; no se copia código de los repos finales en `entregables/`.

**Qué es este modelo:** el modelo físico derivado del DDL V1–V4 y de la entidad JPA `ChatMessage` (Hibernate `ddl-auto=update`) más `V5__chat_feedback.sql`: 10 tablas y 57 campos en runtime —9 tablas de Flyway V1–V4 (49 campos) y `chat_messages` (8 campos) creada por Hibernate, no por Flyway; V5 solo hace `ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS` de `feedback`, `feedback_comentario` y `feedback_en`—. Se documentan columnas, PK, UQ, FK con nulabilidad y cardinalidades (mín,máx) derivadas de cada FK. En cada celda «sin cláusula» el DDL no escribe `ON DELETE` y este documento no afirma efecto alguno sobre borrados: solo consta que la cláusula no está. `chat_messages` no tiene FK declarada.

**Qué no es:** no es el diccionario de datos (D-32): los tipos y longitudes no son aquí la materia principal y no se documentan tabla a tabla con ese detalle. Tampoco ejecuta ninguna migración sobre una base de datos: es lectura del DDL ya verificado en D-33 y de la entidad `ChatMessage` del repo final.

**Cómo abrir el diagrama:** descargar o abrir `D-31-modelo-datos.drawio` (misma carpeta) en draw.io de escritorio o en https://app.diagrams.net (menú Archivo → Abrir desde → Dispositivo). El archivo es XML plano no comprimido (`mxfile` legible), auditable como texto sin abrir ninguna herramienta: cada tabla es una celda `t_*` (diez en total, incluida `t_chat_messages`), cada relación FK una arista `e_r01`…`e_r09` y cada cardinalidad una etiqueta extrema `e_rXX_src`/`e_rXX_tgt`; `t_chat_messages` no tiene arista porque `chat_messages` no tiene FK declarada.

**Archivos de este entregable:** `D-31-modelo-datos.drawio` (fuente editable) y este documento, `D-31-modelo-datos.md`. Sin PNG/SVG (ver §6), sin `_fuentes/` ni `_evidencias/` (DEC-051).

## 2. Tabla 1 — Esquema y claves por tabla

Convenciones: PK = `PRIMARY KEY`; UQ = restricción `UNIQUE`; NN = `NOT NULL` explícito en el DDL; NULL = sin `NOT NULL` (nulo permitido). Una PK implica NN y no se repite la marca. «Sin índices CREATE» significa que el DDL de esa tabla no crea índices secundarios más allá de los implícitos de PK/UNIQUE.

| Tabla | Fuente DDL | Columnas (orden del DDL, incluidas las altas de V4) | PK | UQ | CHECK | Índices |
|---|---|---|---|---|---|---|
| `roles` | V1:1-5 | `id` PK identity; `nombre` UQ·NN; `descripcion` NULL | `id` | `nombre` | — | Sin índices CREATE |
| `usuarios` | V1:7-15 + V4:5-6 | `id` PK identity; `nombre` NN; `correo` UQ·NN; `password` NN; `rol_id` FK→`roles.id`·NN; `activo` NN; `fecha_registro` NN; `apellido` NULL (V4:5); `telefono` NULL (V4:6) | `id` | `correo` | — | `idx_usuarios_rol(rol_id)` V1:17 |
| `categorias` | V2:1-4 | `id` PK sin identity; `name` UQ·NN | `id` | `name` | — | Sin índices CREATE |
| `subcategorias` | V2:6-11 | `id` PK sin identity; `name` NN; `categoria_id` FK→`categorias.id`·NN | `id` | Compuesta `(categoria_id, name)` V2:10 | — | `idx_subcategorias_categoria(categoria_id)` V2:30 |
| `productos` | V2:13-20 | `id` PK sin identity; `name` NN; `price` NN; `stock` NN; `img` NULL; `subcategoria_id` FK→`subcategorias.id`·NN | `id` | — | `price > 0` V2:16; `stock >= 0` V2:17 | `idx_productos_subcategoria(subcategoria_id)` V2:31 |
| `caracteristicas` | V2:22-28 | `id` PK identity; `producto_id` FK→`productos.id`·NN·CASCADE; `descripcion` NN; `orden` NN | `id` | `(producto_id, orden)` V2:27 | — | Sin índices CREATE |
| `tipos_cita` | V3:1-4 | `id` PK sin identity; `nombre` UQ·NN | `id` | `nombre` | — | Sin índices CREATE |
| `citas` | V3:6-17 + V4:9-12 | `id` PK identity; `cliente_id` FK→`usuarios.id`·NN; `asesor_id` FK→`usuarios.id`·NN; `tipo_cita_id` FK→`tipos_cita.id`·NN; `estado` NN; `fecha_creacion` NN; `fecha_cita` NN; `descripcion` NULL; `observacion` NULL; `contacto_nombre` NULL (V4:9); `contacto_apellido` NULL (V4:10); `contacto_correo` NULL (V4:11); `contacto_telefono` NULL (V4:12) | `id` | Parcial: `uq_citas_agenda(asesor_id, fecha_cita) WHERE estado <> 'Cancelada'` V3:23-25 | `estado IN ('Pendiente','Aprobada','Realizada','Cancelada')` V3:11-12 | `idx_citas_cliente(cliente_id)`, `idx_citas_asesor(asesor_id)`, `idx_citas_fecha(fecha_cita)` V3:19-21; más el único parcial citado |
| `notificaciones` | V4:15-23 | `id` PK identity; `usuario_id` FK→`usuarios.id`·NN·CASCADE; `cita_id` FK→`citas.id`·NULL·CASCADE; `tipo` NN; `mensaje` NN; `leida` NN; `fecha` NN | `id` | — | — | `idx_notificaciones_usuario(usuario_id, leida)`, `idx_notificaciones_cita(cita_id)` V4:25-26 |
| `chat_messages` | **No Flyway**: entidad `ChatMessage.java:11-40` (Hibernate `ddl-auto=update`, `application.yml:16-18`) + `V5:5-8` | `id` PK identity; `usuario_id` NN; `rol` NN; `contenido` TEXT NULL; `creado_en` NN; `feedback` NULL (V5:6); `feedback_comentario` NULL VARCHAR(300) (V5:7); `feedback_en` NULL TIMESTAMPTZ (V5:8) | `id` | — | — | `idx_chat_messages_usuario(usuario_id, creado_en)` declarado en `@Table(indexes=…)` `ChatMessage.java:12-14` (no en .sql) |

Total en runtime: 10 tablas y 57 campos (49 de las 9 tablas de Flyway V1–V4 + 8 de `chat_messages`). `chat_messages` no la crea Flyway: Hibernate la crea con `ddl-auto=update` al arrancar; V5 solo agrega condicionalmente las tres columnas de feedback si la tabla existe.

Destacado: `uq_citas_agenda` (V3:23-25) es el único índice único parcial del esquema — por `(asesor_id, fecha_cita)` exacta y solo mientras `estado <> 'Cancelada'`. No es una clave de la tabla en el sentido de una PK/UQ de columna, pero sí una unicidad real que acota el caso R-06 (ver §5, nota 3).

## 3. Tabla 2 — Relaciones R-01..R-09

Derivación: una FK `NOT NULL` sin UNIQUE sobre su columna implica que cada fila hija referencia exactamente 1 padre — (1,1) junto al padre — y que un padre puede no tener hijos o tener varios — (0,N) junto al hijo. El único FK NULL (`notificaciones.cita_id`) cambia su extremo a (0,1). «Sin cláusula» = el DDL no escribe `ON DELETE` para esa FK y no se afirma efecto alguno. Ninguna FK integra la PK de la tabla hija: las 9 relaciones son no identificadoras. No hay tabla puente, ni relaciones 1:1, ni M:N en el DDL.

| ID | Padre → Hijo (FK) | Cardinalidad padre → hijos | Cardinalidad hijo → padre | Columna FK y evidencia DDL | ON DELETE | Nota |
|---|---|---|---|---|---|---|
| R-01 | `roles` → `usuarios` (`rol_id`) | (1,1):(0,N) | Cada `usuarios.rol_id` → exactamente 1 `roles` | V1:12 `rol_id bigint NOT NULL REFERENCES roles (id)` | Sin cláusula | `idx_usuarios_rol(rol_id)` V1:17 |
| R-02 | `categorias` → `subcategorias` (`categoria_id`) | (1,1):(0,N) | Cada `subcategorias.categoria_id` → exactamente 1 `categorias` | V2:9 `categoria_id bigint NOT NULL REFERENCES categorias(id)` | Sin cláusula | La UQ compuesta `(categoria_id, name)` V2:10 permite muchas subcategorías por categoría |
| R-03 | `subcategorias` → `productos` (`subcategoria_id`) | (1,1):(0,N) | Cada `productos.subcategoria_id` → exactamente 1 `subcategorias` | V2:19 `subcategoria_id bigint NOT NULL REFERENCES subcategorias(id)` | Sin cláusula | Única FK de `productos` (ver nota 1, §5) |
| R-04 | `productos` → `caracteristicas` (`producto_id`) | (1,1):(0,N) | Cada `caracteristicas.producto_id` → exactamente 1 `productos` | V2:24 `producto_id bigint NOT NULL REFERENCES productos(id) ON DELETE CASCADE` | CASCADE | La UQ `(producto_id, orden)` V2:27 no limita a 1 característica por producto |
| R-05 | `usuarios` → `citas` como cliente (`cliente_id`) | (1,1):(0,N) | Cada `citas.cliente_id` → exactamente 1 `usuarios` | V3:8 `cliente_id bigint NOT NULL REFERENCES usuarios(id)` | Sin cláusula | Rol «cliente» = lectura de los nombres de columna; el DDL no impone rol (nota 2, §5). `idx_citas_cliente` V3:19 |
| R-06 | `usuarios` → `citas` como asesor (`asesor_id`) | (1,1):(0,N) | Cada `citas.asesor_id` → exactamente 1 `usuarios` | V3:9 `asesor_id bigint NOT NULL REFERENCES usuarios(id)` | Sin cláusula | El índice único parcial `uq_citas_agenda` acota por valor asesor+fecha (nota 3, §5), sin cambiar la cardinalidad general. `idx_citas_asesor` V3:20 |
| R-07 | `tipos_cita` → `citas` (`tipo_cita_id`) | (1,1):(0,N) | Cada `citas.tipo_cita_id` → exactamente 1 `tipos_cita` | V3:10 `tipo_cita_id bigint NOT NULL REFERENCES tipos_cita(id)` | Sin cláusula | — |
| R-08 | `usuarios` → `notificaciones` (`usuario_id`) | (1,1):(0,N) | Cada `notificaciones.usuario_id` → exactamente 1 `usuarios` | V4:17 `usuario_id bigint NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE` | CASCADE | Destinatario genérico en el DDL (nota 4, §5). `idx_notificaciones_usuario` V4:25 |
| R-09 | `citas` → `notificaciones` (`cita_id`) | Por cita: (1,1):(0,N) | Cada `notificaciones.cita_id` → 0 o 1 `citas`: (0,1) | V4:18 `cita_id bigint REFERENCES citas(id) ON DELETE CASCADE`, **sin NOT NULL** (único FK nulo del esquema) | CASCADE | Una notificación puede existir sin cita; al borrar la cita se borran sus notificaciones ligadas (nota 4, §5). `idx_notificaciones_cita` V4:26 |

`chat_messages` no tiene relación declarada (no hay R-10): `usuario_id` es una columna `Long` con `@Column(nullable = false)` en `ChatMessage.java:21-22`, sin `@ManyToOne`/`@JoinColumn` ni FK en DDL; el nombre de la columna sugiere una referencia lógica a `usuarios.id`, pero no está impuesta por la entidad ni por Flyway, y por eso no se dibuja arista. Tampoco hay CHECK de rol (es `String`, `ChatMessage.java:24-25`). No hay tabla puente, ni relaciones 1:1, ni M:N en el esquema; siguen siendo 9 relaciones FK y 10 tablas.

## 4. Figura de lectura (Mermaid) y equivalencia de notación

El bloque siguiente es solo una representación de lectura derivada de la Tabla 2: nueve líneas de relación, en el mismo orden R-01..R-09, todas no identificadoras (`..`). `chat_messages` no aparece como relación en el bloque porque no tiene FK declarada; su lectura está en la Tabla 1, en `t_chat_messages` del .drawio y en §5 nota 7. Si hubiera divergencia, mandan la Tabla 2 y el DDL/entidad.

```mermaid
erDiagram
    roles ||..o{ usuarios : "rol_id"
    categorias ||..o{ subcategorias : "categoria_id"
    subcategorias ||..o{ productos : "subcategoria_id"
    productos ||..o{ caracteristicas : "producto_id"
    usuarios ||..o{ citas : "cliente_id"
    usuarios ||..o{ citas : "asesor_id"
    tipos_cita ||..o{ citas : "tipo_cita_id"
    usuarios ||..o{ notificaciones : "usuario_id"
    notificaciones }o..o| citas : "cita_id"
```

Figura 1 — Mapa de lectura derivado de la Tabla 2; la fuente editable es [`D-31-modelo-datos.drawio`](D-31-modelo-datos.drawio). Si hubiera divergencia, mandan la Tabla 2 y el DDL.

**Equivalencia de tokens Crow's Foot (Mermaid) y pares (mín,máx) de este documento:**

| Par (mín,máx) | Significado | Token junto a la tabla |
|---|---|---|
| (1,1) | Exactamente uno | `\|\|` |
| (0,N) | Cero o varios | `o{` / `}o` según el extremo |
| (0,1) | Cero o uno (solo R-09, lado `notificaciones`) | `o\|` / `\|o` según el extremo |

En el `.drawio` no hay puntas de flecha: la cardinalidad de cada extremo va como etiqueta textual `(1,1)`, `(0,N)` o `(0,1)` junto a la tabla que toca (DEC-052). No se usa «1:N» sin paréntesis en ningún archivo de este entregable.

## 5. Notas y ambigüedades

1. **`productos` no referencia `categorias` directamente.** Su única FK es `subcategoria_id` (V2:19). La jerarquía producto → subcategoría → categoría está garantizada por la cadena de FK transitiva, sin riesgo de incoherencia entre dos FK porque la segunda no existe. La ruta categorias→productos es una derivación indirecta y **no** se dibuja como conector directo en el `.drawio` ni en el Mermaid.
2. **Doble FK de `citas` a `usuarios` (R-05/R-06).** Son dos aristas paralelas sobre la misma caja `usuarios`, diferenciadas solo por la etiqueta central (`citas.cliente_id → usuarios.id` / `citas.asesor_id → usuarios.id`); no se fusionan ni se dibujan como auto-relación. Que un extremo sea «el cliente» y el otro «el asesor» es una lectura derivada de los nombres de columna, respaldada por los seeds (R__01 siembra los roles admin/asesor/cliente y R__04 usa `cliente@servitec.pe` como cliente y cuentas de asesores como asesor), pero el DDL **no** la impone: no hay CHECK de rol sobre `cliente_id` ni sobre `asesor_id`, ni restricción `cliente_id <> asesor_id`. Por eso no existen cajas `clientes`/`asesores` separadas: serían entidades inventadas.
3. **`uq_citas_agenda` no cambia la cardinalidad general de R-06.** El índice único parcial (V3:23-25) garantiza a lo sumo 1 cita no cancelada por `(asesor_id, fecha_cita)` exacta. Es una unicidad parcial por valor, no una relación 1:1: la cardinalidad general de R-06 sigue siendo (1,1):(0,N).
4. **R-09 es nula y CASCADE; R-08 es genérica.** Como `cita_id` no tiene `NOT NULL` (V4:18), una notificación puede existir sin cita asociada; al borrar una cita se borran sus notificaciones ligadas. En R-08, `usuario_id` es genérico en el DDL: el seed R__04 (líneas 52-57) usa `usuario_id = cita.cliente_id` como ejemplo de uso, pero el DDL no obliga a que el destinatario sea el cliente de la cita.
5. **Las columnas `contacto_*` de `citas` (V4:9-12) son un snapshot sin FK.** Copian datos de contacto en la propia cita; no constituyen ninguna relación con `usuarios` ni con otra tabla y no se dibujan como arista.
6. **Sin cláusula `ON DELETE` donde no consta.** En R-01, R-02, R-03, R-05, R-06 y R-07 el DDL no escribe `ON DELETE`: este documento dice solo eso y no afirma qué ocurriría al borrar el padre. CASCADE consta únicamente en R-04 (V2:24), R-08 (V4:17) y R-09 (V4:18), y así se rotula en el `.drawio` y en la Tabla 2.
7. **`chat_messages` nace de Hibernate, no de Flyway; sin FK declarada.** `chat_messages` no está creada por ningún `.sql` de `db/migrations/` (los 9 scripts de Flyway sólo crean 9 tablas; ver D-33 §6). La crea/actualiza Hibernate al arrancar con `spring.jpa.hibernate.ddl-auto: update` (`application.yml:16-18`) a partir de la entidad `ChatMessage` (`ChatMessage.java:11-40`): 8 campos (`id`, `usuario_id`, `rol`, `contenido`, `creado_en`, `feedback`, `feedback_comentario`, `feedback_en`) e índice `idx_chat_messages_usuario` (`usuario_id`, `creado_en`) (`ChatMessage.java:12-14`). `V5__chat_feedback.sql:5-8` solo ejecuta `ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS …` para `feedback INTEGER`, `feedback_comentario VARCHAR(300)` y `feedback_en TIMESTAMPTZ`: en una base nueva no falla y no crea la tabla ni el índice; Hibernate la crea después con las 8 columnas. `usuario_id` es un `Long` con `@Column(nullable=false)` (`ChatMessage.java:21-22`), sin `@ManyToOne`/`@JoinColumn`: no hay FK declarada ni arista, solo un nombre que remite lógicamente a `usuarios.id`. En el perfil de test (`src/test/resources/application-test.yml:6-12`) `ddl-auto` es `validate` y Flyway V1–V5 tampoco crea `chat_messages`, por lo que en una BD de test limpia `validate` fallaría por lectura estática; no se ejecutó ninguna prueba ni migración para constatarlo.
8. **Divergencia documental de los README de la fuente.** `Servitec-api/db/migrations/README.md:13-22` y `Servitec-api/README.md:51,77` listan V1–V4 y no mencionan `V5__chat_feedback.sql`; es una inconsistencia documental de esos archivos, no el estado actual: la carpeta `Servitec-api/db/migrations/` contiene V5 y D-33 lo depositó. Prevalece la carpeta. No se copia ni se corrige el README de la fuente.

## 6. Verificación

- **Conteos del esquema (contra V1–V4 de D-33 y ChatMessage):** 9 tablas de Flyway (49 campos) con 9 columnas FK (las de R-01..R-09) y 9 `CREATE INDEX` (8 no únicos más el único parcial `uq_citas_agenda`); en runtime 10 tablas y 57 campos al sumar `chat_messages` (8 campos, creada por Hibernate `ddl-auto=update`) y su índice `idx_chat_messages_usuario (usuario_id, creado_en)` declarado en `@Table` de `ChatMessage.java:12-14` (no aparece en ningún `.sql`). `V5__chat_feedback.sql` no crea tablas ni índices: solo agrega condicionalmente 3 columnas. Coincide con `D-33-manifiesto-scripts-sql.md` §§2 y 4.
- **Verificación del `.drawio`:** el archivo se generó codificando una sola vez el inventario (10 tablas con campos/marcas/pies y 9 relaciones con posiciones, estilos y etiquetas) y se reverificó releyéndolo y parseándolo como XML antes de depositarlo: la raíz es `mxfile` con un único `diagram` (`id="d31-er"`); todos los `id` de celda son únicos; todo `parent`, `source` y `target` referencia una celda existente; hay exactamente 10 celdas-tabla (`t_roles`…`t_notificaciones` + `t_chat_messages`) y 9 aristas (`e_r01`…`e_r09`) con el mapeo padre→hijo de la Tabla 2 (sin arista para `chat_messages`); las 18 etiquetas de extremo conservan los valores esperados — `(1,1)`/`(0,N)` en R-01..R-08 y `(0,1)`/`(0,N)` en R-09 —; cada campo de la Tabla 1 (incluidos los 8 de `chat_messages`) aparece en el `value` de su tabla; `t_chat_messages` contiene la marca «sin FK declarada»; todos los `id` son únicos y todo `parent`/`source`/`target` referencia una celda existente. Cualquier fallo de parseo se corregiría antes de depositar: no se da por hecho ningún XML no verificado.
- **Cotejo del `.md`:** la Tabla 1 se cotejó línea a línea contra V1–V5 de D-33 y `ChatMessage.java`; la Tabla 2 contra las definiciones FK citadas; el bloque Mermaid contra la Tabla 2 (9 líneas, mismo orden); y las cajas del `.drawio` contra la Tabla 1.
- **Límite explícito:** no se ejecutaron migraciones, Flyway, Hibernate, consultas a BD ni tests; no se afirma que `chat_messages` exista en una BD limpia ni el resultado de la suite (17 métodos/4 clases, perfil test `validate` por lectura estática).
- **Por qué no hay PNG/SVG:** no se depositó imagen exportada en esta corrida porque no se garantiza un exportador real de draw.io en el entorno de generación, y un SVG/PNG dibujado a mano no es un export de draw.io ni debe rotularse como tal. La fuente editable pedida por la falta es el `.drawio`; el Mermaid de §4 cubre la lectura sin imagen. Si más adelante se dispone de la herramienta, el PNG/SVG puede exportarse desde el mismo `.drawio` con una decisión nueva (DEC-051).

## 7. Referencias

- D-33 — Scripts de base de datos (este repo, `entregables/D-33-scripts-de-base-de-datos/`): `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `V5__chat_feedback.sql` (fuente primaria del esquema Flyway) y `D-33-manifiesto-scripts-sql.md` (§§2 y 4: inventario, índices y conteos). Seeds citados solo en §5: `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__04_seed_citas.sql`.
- `../repos-finales/Servitec-api` (https://github.com/Yax-CalleCas/Servitec-api, rama `main`, HEAD `8366a31d1f2f7a724b063dafbe0a296d41fbe152`, auditoría 2026-12-15): `src/main/java/com/servitec/model/ChatMessage.java:11-40` (entidad, 8 campos, índice `idx_chat_messages_usuario`, sin FK), `src/main/resources/application.yml:16-22` (`ddl-auto: update`, Flyway), `src/test/resources/application-test.yml:6-12` (`validate`), `db/migrations/V5__chat_feedback.sql:1-8`, `db/migrations/README.md:13-22` y `README.md:51,77` (divergencia documental), y `docs/repos-finales.md` §2.3 y §5 (fila 4).
- Formato de archivo draw.io (XML `mxfile` plano): https://www.drawio.com/docs/reference/file-format
- Notación Crow's Foot y lectura de cardinalidades en ambos extremos: https://www.relationaldbdesign.com/database-design/module7/crows-foot-notation.php
- Diagramas entidad-relación de Mermaid (tokens Crow's Foot, PK/FK/UK, relaciones identificadoras `--` frente a no identificadoras `..`): https://mermaid.js.org/syntax/entityRelationshipDiagram.html

Las tres referencias web se usan solo como teoría de notación y de formato; ningún contenido del modelo proviene de ellas.
