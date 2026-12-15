# D-39 — Extracción de la Tabla 17 real (§3.2.4) y contraste con la T[22] de §4.5

## 1. Método real de esta corrida (corrección 2026-12-10)

**Barrido directo del DOCX ejecutado en esta sesión** con `python-docx` vía
patrón `python -c "exec(open('<script temporal>').read())"` (script temporal
no depositado, borrado tras ejecutarlo): se abrió
`servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` (23 tablas, 276
párrafos), se leyó la tabla de índice 16 y los párrafos P[193]–P[199], y se
calculó la posición de las tablas en `w:body` recorriendo los hijos del body.
Salida del barrido propio (verbatim):

- Tabla índice **16**: 8 filas × 4 columnas; encabezado
  `Código | Escenario | Resultado esperado | Evidencia`; posición en
  `w:body` = **213**.
- **P[195]** «3.2.4.- Plan mínimo de pruebas técnicas»;
  **P[196]** «Tabla 17. Plan de pruebas técnicas (casos y evidencia)»;
  **P[198]** «Estado de validación: los casos están definidos para ejecución
  futura; no se asigna la condición de "aprobado" ni métricas de rendimiento
  sin pruebas realizadas.»
- Tabla índice **22** (la de §4.5): 8 filas × 3 columnas; posición en
  `w:body` = **250** (transcripción en el §3 de esta extracción).

El resultado coincide verbatim con el barrido de revisión de solo lectura
re-ejecutado por el revisor (2026-12-10), que fue quien lo detectó. En la
corrida original de depósito el shell denegó los scripts Python arbitrarios y
esta tabla no se había barrido: por eso el entregable inicial usó la T[22].
Conforme a la spec («si el caption/códigos aparecen en el DOCX, mandan y se
citan»), **esta Tabla 17 real prevalece** (DEC-069).

## 2. Tabla 17 real — §3.2.4 (fuente primaria de los casos P01–P07)

Procedencia: CAPÍTULO 3 → 3.2 (P[185]) → 3.2.4 «Plan mínimo de pruebas
técnicas» (P[195]); caption literal P[196] «Tabla 17. Plan de pruebas técnicas
(casos y evidencia)»; tabla índice 16 de 23 (`python-docx`), posición 213 en
`w:body`. **8 filas (1 encabezado + 7 datos) × 4 columnas.** Sin pasos, datos
de prueba, precondiciones, tipo, prioridad ni responsable en la fuente.

| Código | Escenario (literal) | Resultado esperado (literal) | Evidencia (literal) |
|---|---|---|---|
| P01 | Inicio de sesión con credenciales válidas | Acceso según rol | Captura / log por adjuntar |
| P02 | Intento de acceso no autorizado | Rechazo de acceso | Captura / log por adjuntar |
| P03 | Crear cita disponible | Registro en BD y confirmación en interfaz | Captura / log por adjuntar |
| P04 | Conflicto de horario | Evitar duplicidad de citas | Captura / log por adjuntar |
| P05 | Cancelar una cita | Estado actualizado en BD | Captura / log por adjuntar |
| P06 | Consultar catálogo por categoría | Listado coherente con BD | Captura / log por adjuntar |
| P07 | API sin conexión a BD | Error controlado y registrado | Log por adjuntar |

**P[198] (literal, estado de validación general):** «Estado de validación: los
casos están definidos para ejecución futura; no se asigna la condición de
"aprobado" ni métricas de rendimiento sin pruebas realizadas.» No hay columna
de «estado documental» en esta tabla: la evidencia literal por fila es la de
la columna Evidencia, y el estado general es P[198].

## 3. Contraste secundario: T[22] de §4.5 — tabla DISTINTA (solo contexto)

La tabla usada en el depósito inicial es **otra tabla del mismo DOCX**, no la
Tabla 17: índice 22, posición 250 en `w:body`, bajo §4.5 «Seguridad, pruebas y
validación» (P[225]), **sin caption** (D-30 §B.3, línea 99: la fuente no
numera ni titula las tablas de §4.5), 8 filas × 3 columnas
(`Prueba propuesta | Resultado esperado | Estado documental`), precedida de la
cautela de P[227] («sin reportes de ejecución no debe afirmarse que todos los
escenarios aprobaron; la matriz siguiente se propone para la sustentación»).
Transcripción literal (confirmada en el barrido propio de esta corrida):

| Prueba propuesta | Resultado esperado | Estado documental |
|---|---|---|
| Login de usuario | Ingreso válido y rechazo de credenciales incorrectas | Por verificar con logs |
| Control de roles | Cliente sin acceso a rutas de administrador | Por verificar |
| Catálogo | Consulta de productos y categorías | Pantalla evidenciada; API por verificar |
| Registro de cita | Guardar y consultar una cita | Captura de cita; persistencia por verificar |
| Cruce de horarios | Bloquear citas solapadas | Por verificar |
| Cancelación | Cambiar estado de cita consistentemente | Por verificar |
| Migraciones | Aplicación de V1–V4 y seeds | Por verificar con ejecución |

Esta T[22] se conserva únicamente como **contraste/contexto** (es la «matriz de
pruebas propuesta» de §4.5). Ya **no** es la fuente de los casos P01–P07 ni de
sus literales: los códigos P01–P07 de la Tabla 17 real (§3.2.4) son literales
de la fuente y designan escenarios distintos (en particular, su P07 es «API sin
conexión a BD», no migraciones). Los nombres de archivos JUnit citados en
P[227] (`ApiIntegrationTest`, `BootstrapContextTest`, `P07DatabaseFailureTest`)
existen en `Servitec-api/src/test/java/com/servitec/` (auditoría 2026-12-15;
suite real de 17 métodos en 4 clases, junto con `ChatRateLimitServiceTest`),
pero se conservan solo como referencia histórica de la tabla y no se usan como
evidencia de caso alguno en la Tabla 17: su existencia no equivale a prueba
ejecutada.
