# D-31 — Modelo de datos

## 1. Metadatos y alcance

- **Entregable:** D-31 — Modelo de datos (diagrama entidad-relación con cardinalidades y claves).
- **Destino:** `entregables/D-31-modelo-de-datos/`.
- **Dependencia:** D-33 — Scripts de base de datos (hecho). Este modelo se deriva de su DDL; es el insumo de esquema del que parte D-32 (diccionario de datos).
- **Fuentes exactas:** `entregables/D-33-scripts-de-base-de-datos/V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql` y `V4__contacto_notificaciones.sql` (fuente primaria, líneas citadas en las Tablas 1 y 2), más el manifiesto `D-33-manifiesto-scripts-sql.md` de esa misma carpeta (§§2 y 4) para índices, orden y conteos. Los seeds `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql` y `R__04_seed_citas.sql` de D-33 se citan solo como evidencia de uso en las notas de ambigüedad (§5), nunca como fuente del esquema. No se usa el DOCX del informe Grupo 10 (la fuente del DDL es D-33, verificada por hash en su manifiesto) ni se copia código del monorepo.

**Qué es este modelo:** el modelo físico derivado del DDL V1–V4: 9 tablas, sus columnas en el orden del DDL (incluidas las altas de V4), claves primarias (PK), únicas (UQ), foráneas (FK) con su nulabilidad y cardinalidades (mín,máx) derivadas de cada FK. En cada celda «sin cláusula» el DDL no escribe `ON DELETE` y este documento no afirma efecto alguno sobre borrados: solo consta que la cláusula no está.

**Qué no es:** no es el diccionario de datos (D-32): los tipos y longitudes no son aquí la materia principal y no se documentan tabla a tabla con ese detalle. Tampoco ejecuta ninguna migración sobre una base de datos: es lectura del DDL ya verificado en D-33.

**Cómo abrir el diagrama:** descargar o abrir `D-31-modelo-datos.drawio` (misma carpeta) en draw.io de escritorio o en https://app.diagrams.net (menú Archivo → Abrir desde → Dispositivo). El archivo es XML plano no comprimido (`mxfile` legible), auditable como texto sin abrir ninguna herramienta: cada tabla es una celda `t_*`, cada relación FK una arista `e_r01`…`e_r09` y cada cardinalidad una etiqueta extrema `e_rXX_src`/`e_rXX_tgt`.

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

## 4. Figura de lectura (Mermaid) y equivalencia de notación

El bloque siguiente es solo una representación de lectura derivada de la Tabla 2: nueve líneas de relación, en el mismo orden R-01..R-09, todas no identificadoras (`..`).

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

## 6. Verificación

- **Conteos del esquema (contra V1–V4 de D-33):** 9 tablas, 9 columnas FK (las de R-01..R-09) y 9 `CREATE INDEX` (8 no únicos más el único parcial `uq_citas_agenda`; no se cuentan los índices implícitos de PK/UNIQUE). Coincide con el manifiesto de D-33 (§§2 y 4).
- **Verificación del `.drawio`:** el archivo se generó codificando una sola vez el inventario (9 tablas con campos/marcas/pies y 9 relaciones con posiciones, estilos y etiquetas) y se reverificó releyéndolo y parseándolo como XML antes de depositarlo: la raíz es `mxfile` con un único `diagram` (`id="d31-er"`); todos los `id` de celda son únicos; todo `parent`, `source` y `target` referencia una celda existente; hay exactamente 9 celdas-tabla (`t_roles`…`t_notificaciones`) y 9 aristas (`e_r01`…`e_r09`) con el mapeo padre→hijo de la Tabla 2; las 18 etiquetas de extremo llevan los valores esperados — `(1,1)`/`(0,N)` en R-01..R-08 y `(0,1)`/`(0,N)` en R-09 —; y cada campo de la Tabla 1 aparece en el `value` de su tabla. Cualquier fallo de parseo se corregiría antes de depositar: no se da por hecho ningún XML no verificado.
- **Cotejo del `.md`:** la Tabla 1 se cotejó línea a línea contra V1–V4, la Tabla 2 contra las definiciones FK citadas, el bloque Mermaid contra la Tabla 2 (9 líneas, mismo orden) y las cajas del `.drawio` contra la Tabla 1.
- **Por qué no hay PNG/SVG:** no se depositó imagen exportada en esta corrida porque no se garantiza un exportador real de draw.io en el entorno de generación, y un SVG/PNG dibujado a mano no es un export de draw.io ni debe rotularse como tal. La fuente editable pedida por la falta es el `.drawio`; el Mermaid de §4 cubre la lectura sin imagen. Si más adelante se dispone de la herramienta, el PNG/SVG puede exportarse desde el mismo `.drawio` con una decisión nueva (DEC-051).

## 7. Referencias

- D-33 — Scripts de base de datos (este repo, `entregables/D-33-scripts-de-base-de-datos/`): `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql` (fuente primaria del esquema) y `D-33-manifiesto-scripts-sql.md` (§§2 y 4: inventario, índices y conteos). Seeds citados solo en §5: `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__04_seed_citas.sql`.
- Formato de archivo draw.io (XML `mxfile` plano): https://www.drawio.com/docs/reference/file-format
- Notación Crow's Foot y lectura de cardinalidades en ambos extremos: https://www.relationaldbdesign.com/database-design/module7/crows-foot-notation.php
- Diagramas entidad-relación de Mermaid (tokens Crow's Foot, PK/FK/UK, relaciones identificadoras `--` frente a no identificadoras `..`): https://mermaid.js.org/syntax/entityRelationshipDiagram.html

Las tres referencias web se usan solo como teoría de notación y de formato; ningún contenido del modelo proviene de ellas.
