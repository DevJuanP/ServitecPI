# D-05 — Transcripción literal de la Tabla 20

**Fuente:** `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` — informe final del Grupo 10 (SERVITEC, EFSRT V).

**Ubicación en el documento:** epígrafe «Tabla 20. Matriz de riesgos, mitigación y responsable», sección 3.2.7 «Matriz de riesgos del proyecto».

**Método de localización:** recorrido del cuerpo del documento en orden de lectura (`doc.element.body`), búsqueda del párrafo cuyo texto inicia con «Tabla 20» y toma de la primera tabla siguiente. Control cruzado con el método de respaldo (única tabla cuyo encabezado contiene «riesgo», «probabilidad» e «impacto» y que tiene 6 filas de datos): ambas rutas apuntan al mismo elemento; sin discrepancia.

**Fecha de extracción:** 2026-12-10.

**Normalización aplicada:** únicamente espacios — saltos de línea convertidos en un espacio, espacios múltiples (incluidos no separables) colapsados y `strip` en los extremos. No se alteraron palabras, orden, valores ni puntuación.

## Tabla 20 — transcripción

Se conserva el orden de columnas del original (*Riesgo, Impacto, Probabilidad, Mitigación y responsable*); en el libro `.xlsx` la hoja `Registro` reordena Probabilidad antes de Impacto según la estructura del entregable.

| Riesgo | Impacto | Probabilidad | Mitigación y responsable |
|---|---|---|---|
| Datos reales no disponibles | Alto | Media | Usar prototipo con datos ficticios y distinguir supuestos (coordinación/análisis) |
| Demora en la integración frontend–API | Alto | Media | Acordar rutas y contratos antes del desarrollo (frontend/backend) |
| Credenciales expuestas en el repositorio | Alto | Media | Variables de entorno y revisión de commits (backend) |
| Solapamiento de citas | Alto | Media | Restricciones y pruebas de concurrencia (backend/pruebas) |
| Entregas sin evidencias | Alto | Alta | Lista de comprobación obligatoria de capturas y resultados (todo el equipo) |
| Cambios de alcance | Medio | Media | Backlog priorizado y control de cambios (coordinación) |

**Conteo:** 1 fila de encabezado + 6 filas de riesgo (4 columnas). No existe fila final de nota.

## Notas de estructura

- **Celdas fusionadas:** ninguna. No hay `gridSpan` ni `vMerge` en la tabla, por lo que no hubo texto que propagar entre filas.
- **Columnas concatenadas en origen:** la cuarta columna, «Mitigación y responsable», reúne dos piezas en una sola celda: la mitigación (texto de la acción) y el responsable escrito entre paréntesis al final de la celda. En la hoja `Registro` la columna `Respuesta (mitigación en Tabla 20)` reproduce la celda completa tal cual, y la columna `Responsable` reproduce literalmente ese paréntesis final, con sus paréntesis, sin traducir el rol a una persona del equipo.
- **Roles literales observados en la columna «Responsable» (un rol por fila, en orden):** coordinación/análisis · frontend/backend · backend · backend/pruebas · todo el equipo · coordinación.
- **Escala:** el documento no define la escala de probabilidad ni de impacto en ningún párrafo (búsqueda realizada sobre todo el cuerpo del documento). Las etiquetas usadas por la tabla son la única evidencia disponible; su tratamiento se declara en la hoja `Metodologia`.
