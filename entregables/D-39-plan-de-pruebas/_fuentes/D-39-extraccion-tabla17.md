# D-39 — Extracción de la matriz de pruebas (Tabla 17 del JSON) y contraste con D-30

> **Método ejecutado en esta corrida (2026-12-10):** no se pudo ejecutar el barrido
> directo del DOCX. El shell denegó los scripts Python arbitrarios (`python
> entregables/D-39-plan-de-pruebas/_tmp_d39_scan.py` y `.../scan.py` →
> «Permission denied: shell»; `python -c …` → «Portable shell scanner cannot
> analyze command: dynamic-execution…»), aunque sí permitió los scripts del
> repo (`python build.py`, `python entregables/generar-entregables.py`). Por
> tanto **no se afirma un barrido directo del DOCX**: la transcripción literal
> procede de la extracción ya depositada de D-30, leída directamente en esta
> corrida (`entregables/D-30-documento-de-arquitectura/_fuentes/D-30-extraccion-capitulo-4.md`,
> §B.3, líneas 97–139, y §4.5 P[225]–P[227], líneas 71–75). Queda pendiente el
> barrido DOCX con `python-docx` (tabla de 7 filas, caption y párrafos
> contiguos) para confirmar en el binario si existe el rótulo «Tabla 17» o
> códigos P01–P07 literales junto a la tabla; si aparecieran, mandarían sobre
> esta transcripción.

## 1. Párrafos contiguos §4.5 (según D-30, líneas 71–75)

- **P[225] «4.5. Seguridad, pruebas y validación»** — encabezado de la sección.
- **P[226]** — inventario de seguridad (SecurityConfig, CorsConfig, TokenService,
  AuthContext, ProtectedRoute, RoleRoute) y lista de comprobaciones pendientes.
- **P[227]** — «Se identificaron ApiIntegrationTest.java, BootstrapContextTest.java
  y P07DatabaseFailureTest.java. Los nombres confirman la presencia de archivos
  de prueba, pero **sin reportes de ejecución no debe afirmarse que todos los
  escenarios aprobaron. La matriz siguiente se propone para la sustentación.**»

La matriz de pruebas **sigue a P[227]** y se propone para la sustentación: no es
un reporte de ejecución. Los nombres `P07DatabaseFailureTest` etc. son archivos
JUnit del monorepo (sistema de códigos distinto de P01–P07 de este plan; ver
D-30 §D / D-36) y **no** se usan aquí como evidencia de caso alguno.

## 2. Caption y códigos: lo que consta en la transcripción consultada

- D-30 §B.3 (línea 99, literal): «La fuente **no numera ni titula las tablas**
  del capítulo 4: ningún párrafo contiguo las encabeza con «Tabla N». Se
  identifican por su índice `T[]` y su fila de encabezado literal.»
- La tabla de pruebas es la **T[22] «Matriz de pruebas propuesta»** de D-30
  (8 filas: 1 encabezado + 7 de datos; 3 columnas), **sin rótulo «Tabla 17»**
  en la transcripción consultada.
- **No constan códigos P01–P07, objetivo, precondiciones, datos de prueba,
  pasos, tipo ni prioridad** en las columnas de la tabla (solo nombre,
  resultado esperado y estado documental).
- Los códigos **P01–P07 son una asignación posterior del repo** (campo
  `donde` del JSON de D-39: «Siete casos definidos (P01 a P07) en la Tabla 17»;
  D-26 HD2 remite a «P01–P07, Tabla 17»), asignada **por orden de fila** en
  este plan (DEC-065). Si el barrido DOCX pendiente mostrara códigos o caption
  literales, mandarían y deberían citarse aquí.

## 3. Tabla literal (D-30 T[22], líneas 127–139)

| # (asignación Pxx por orden de fila) | Prueba propuesta (literal) | Resultado esperado (literal) | Estado documental (literal) |
|---|---|---|---|
| P01 | Login de usuario | Ingreso válido y rechazo de credenciales incorrectas | Por verificar con logs |
| P02 | Control de roles | Cliente sin acceso a rutas de administrador | Por verificar |
| P03 | Catálogo | Consulta de productos y categorías | Pantalla evidenciada; API por verificar |
| P04 | Registro de cita | Guardar y consultar una cita | Captura de cita; persistencia por verificar |
| P05 | Cruce de horarios | Bloquear citas solapadas | Por verificar |
| P06 | Cancelación | Cambiar estado de cita consistentemente | Por verificar |
| P07 | Migraciones | Aplicación de V1–V4 y seeds | Por verificar con ejecución |

Encabezado literal de la tabla fuente: `Prueba propuesta | Resultado esperado | Estado documental`.

## 4. Contraste con el resto de fuentes de esta corrida

- **JSON D-39** (`data-entregables.json`, líneas 401–415): «Siete casos
  definidos (P01 a P07) en la Tabla 17»; falta «Añadir la matriz de trazabilidad
  y los criterios de salida». Coincide en número (7) y temas con T[22]; el
  rótulo «Tabla 17» y los códigos P01–P07 no constan en la transcripción.
- **D-26 §5.1 HD2** (línea 60): remite al «caso aplicable de D-39 (P01–P07,
  Tabla 17) si existe para esa función».
- **D-20** (XLSX, vía extracción directa depositada en D-21, líneas 15–59): las
  45 HU (HU-01..HU-45) conservan los identificadores a los que P01–P07 se
  referencian en la matriz.
- Ninguna fila de T[22] afirma ejecución ni aprobación: los estados literales
  son «Por verificar…» / «Pantalla evidenciada; API por verificar» /
  «Captura de cita; persistencia por verificar», coherentes con la cautela de
  P[227].
