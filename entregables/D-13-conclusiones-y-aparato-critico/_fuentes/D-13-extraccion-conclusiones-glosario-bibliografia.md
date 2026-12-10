# D-13 — Extracción literal de conclusiones, recomendaciones, glosario y bibliografía del informe Grupo 10

> **Insumo del entregable D-13 (Conclusiones y aparato crítico), bloque 1 · Final.**
> Volcado de solo lectura de `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` con el método P[]/T[] de D-30 (zipfile + `xml.etree.ElementTree` sobre `word/document.xml`, recorrido en orden de cuerpo del documento). Todo texto entrecomillado del documento principal `D-13-conclusiones-aparato-critico.md` procede de aquí; lo que aquí no consta no se inventa en el documento principal.

## §A. Metadatos, método real y conteos de control

| Campo | Valor |
| --- | --- |
| Archivo fuente | `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` |
| SHA-256 del DOCX | `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68` |
| Tamaño | 6.382.814 bytes |
| Coincidencia con D-30 §A | Sí: mismo SHA-256 y mismo tamaño declarados en `entregables/D-30-documento-de-arquitectura/_fuentes/D-30-extraccion-capitulo-4.md` §A |
| Método ejecutado en esta corrida | Python con `zipfile` (stdlib) + `xml.etree.ElementTree` sobre `word/document.xml`; recorrido de los hijos de `w:body` en orden: cada `w:p` de cuerpo recibe índice `P[i]` y cada `w:tbl` índice `T[i]`, ambos 0-based; el texto de cada párrafo/celda se colapsa a espacios simples (normalización solo de espacios: saltos y múltiples espacios → un espacio, `strip`), sin alterar palabras, orden ni puntuación (patrón D-12) |
| Respaldo complementario | Se listó el contenido del ZIP (18 partes XML/rels + 17 imágenes) y se buscaron los términos `conclusiones`, `glosario` y `bibliografía` en todos los XML: solo aparecen en `word/document.xml`. `word/footnotes.xml` y `word/endnotes.xml` contienen 0 textos `w:t`; `word/footer1.xml` solo el pie «SERVITEC · Grupo N.º 10 · Documento académico unificado» |
| Script | Ejecutado desde archivos temporales de la propia carpeta D-13 (`_tmp_extract.py`, `_tmp_check.py`, `_tmp_check2.py` y volcado `_tmp_dump.txt`) y **eliminados antes del commit**: ninguno se deposita |
| Errores de ejecución | Ninguno. La extracción directa se ejecutó en esta corrida (no se activa la contingencia de shell denegada de la spec) |
| Documento completo | 276 párrafos de cuerpo (`P[0]`–`P[275]`); 864 `w:p` en total en `document.xml` incluidos los de dentro de tablas; 23 tablas (`T[0]`–`T[22]`) |

**Barrido ejecutado (insensible a mayúsculas):** búsqueda de `conclusi*`, `recomendaci*`, `glosari*`, `bibliograf*` y `referencias` en todos los párrafos de cuerpo y en el texto plano de las 23 tablas; más lectura del entorno P[195]–P[211] (entre §3.2.4 y el capítulo 4) y del anexo desde P[238]. Resultados en §G. Ninguna sección titulada CONCLUSIONES, RECOMENDACIONES, GLOSARIO o BIBLIOGRAFÍA existe en el cuerpo del documento: solo constan esas cuatro palabras como entradas del índice de contenido (P[35]–P[38]) y la mención de P[45] («Finalmente, se incluyen conclusiones, recomendaciones, glosario, bibliografía y anexos de soporte.»).

## §B. Conclusiones

**Conteo real: 0 conclusiones finales en el cuerpo del DOCX.**

| # | Pieza | Ubicación exacta | Texto |
| --- | --- | --- | --- |
| — | Entrada de índice «CONCLUSIONES» | P[35] (índice de contenido) | «CONCLUSIONES» (solo el rótulo, sin contenido a continuación en el índice) |
| — | Mención en la introducción | P[45] | «Finalmente, se incluyen conclusiones, recomendaciones, glosario, bibliografía y anexos de soporte.» |

No hay epígrafe de conclusiones posterior al capítulo 3 (§3.2.8, P[208]–P[209]) ni entre P[210] (vacío) y el capítulo 4 (P[211], estilo `716`). El anexo (P[238], estilo `716`) es «ANEXO COMPLEMENTARIO — EVIDENCIAS VISUALES DEL SISTEMA» y solo lista evidencias visuales 1–15 (P[241]–P[275], con pies de captura a dos espacios de distancia); no contiene conclusiones. Por tanto **no existe ninguna conclusión de la fuente que transcribir**: el conteo-compuerta no es 3.

## §C. Recomendaciones

### C.1 Recomendaciones finales

**Conteo real: 0 recomendaciones en una sección final de recomendaciones.**

| # | Pieza | Ubicación exacta | Texto |
| --- | --- | --- | --- |
| — | Entrada de índice «RECOMENDACIONES» | P[36] (índice de contenido) | «RECOMENDACIONES» (solo el rótulo) |
| — | Mención en la introducción | P[45] | La misma frase de §B |
| — | Mención incidental | P[42] | «…y recomendaciones sesgadas hacia el mayor beneficio económico inmediato…» (descripción del mercado, no una recomendación del proyecto) |
| — | Mención incidental | P[68] | «Implicancia para el proyecto: incorporar categorías, subcategorías y fichas técnicas que faciliten la comparación objetiva de componentes y sustenten la recomendación técnica.» (§1.3.2, aspecto económico) |
| — | Uso en tabla | T[0], fila «Información técnica» | «Recomendaciones informales no documentadas» (situación actual/línea base del diagnóstico, T[0]) |

### C.2 Conjunto distinto: §4.8 «Recomendaciones para el cierre del proyecto» (capítulo 4)

Es el **único** conjunto de recomendaciones redactadas del documento. Pertenece al capítulo 4 («CAPÍTULO 4 — IMPLEMENTACIÓN TÉCNICA Y ESTADO ACTUAL DEL PROTOTIPO», P[211]), no a la sección final anunciada en el índice; por ello se deposita aquí separado y en el documento principal se transcribe rotulado como §4.8, sin presentarlo como las recomendaciones finales. Coincide pieza a pieza con `D-30-extraccion-capitulo-4.md` §B.2 (P[232]–P[237]).

| # | Ubicación | Texto literal (normalización solo de espacios) |
| --- | --- | --- |
| SR-1 | P[232] (epígrafe, estilo `717`) | «4.8. Recomendaciones para el cierre del proyecto» |
| SR-2 | P[233] | «• Agregar una matriz de trazabilidad entre cada objetivo SMART, requisito, prueba y evidencia.» |
| SR-3 | P[234] | «• Adjuntar capturas de ejecución y resultados de las pruebas automáticas, API y persistencia PostgreSQL.» |
| SR-4 | P[235] | «• Mantener pagos, reparto y facturación electrónica como fases posteriores hasta contar con integraciones verificables.» |
| SR-5 | P[236] | «• Documentar instalación reproducible, versiones del stack, estructura SQL, endpoints y control de accesos.» |
| SR-6 | P[237] | «• Completar mediciones de eficiencia, usabilidad y rendimiento antes de declarar el cumplimiento de metas SMART.» |

## §D. Glosario

**Conteo real: 0 términos definidos en un glosario de la fuente.**

| # | Pieza | Ubicación exacta | Texto |
| --- | --- | --- | --- |
| — | Entrada de índice «GLOSARIO» | P[37] (índice de contenido) | «GLOSARIO» (solo el rótulo) |
| — | Mención en la introducción | P[45] | La misma frase de §B |

Ninguna tabla de las 23 (T[0]–T[22]) es un glosario: son, en orden, contraste de situación (T[0]), adversidades (T[1]), matriz SEPTE (T[2]), aporte por actor (T[3]), stack (T[4]), verificación SMART (T[5]), benchmarking (T[6]), Canvas (T[7]), ubicación tecnológica (T[8]), roles (T[9]), beneficiarios (T[10]), plan por etapas (T[11]), Gantt (T[12]), planificación semanal (T[13]), matriz de productos (T[14]), historias de usuario (T[15]), plan de pruebas P01–P07 (T[16]), recursos (T[17]), trazabilidad de entregables (T[18]), riesgos (T[19]) y las tres del capítulo 4 (T[20]–T[22], ya volcadas en D-30 §B.3). Términos usados en el cuerpo (p. ej. «Done», «JWT», «REST») no reciben definición de glosario en la fuente.

## §E. Bibliografía actual de la fuente: relevamiento y clasificación

**Conteo real: 0 entradas bibliográficas en el cuerpo del DOCX.**

| # | Pieza | Ubicación exacta | Texto |
| --- | --- | --- | --- |
| — | Entrada de índice «BIBLIOGRAFÍA» | P[38] (índice de contenido) | «BIBLIOGRAFÍA» (solo el rótulo) |
| — | Mención en la introducción | P[45] | La misma frase de §B |

Lista numerada/clasificada de la bibliografía actual: **vacía por ausencia en la fuente**. No hay epígrafe bibliográfico, ni tabla de referencias, ni lista de fuentes al final de ningún capítulo (el barrido de tablas de §D lo confirma título por título). En consecuencia:

- Referencias académicas/de estándar en la fuente: **0**.
- Documentación técnica oficial en la fuente: **0**.
- Documentación de librería/framework en la fuente: **0**.
- Entradas retiradas por la regla de conservación de la spec: **0** (no hay nada que retirar ni conservar; la bibliografía del documento principal es redacción nueva del curso, construida con la lista cerrada verificada de la spec).

Menciones nominales a normas en el cuerpo que **no** son entradas bibliográficas (no se convierten en referencia sin verificación): Ley N.° 29733 y D.S. N.° 016-2024-JUS en P[70] y T[2]; la metodología SMART en §2.1 (P[92]–P[119]) sin cita bibliográfica identificable en el párrafo.

## §F. Verificación condicional de documentos técnicos (PostgreSQL / Spring Security)

**No conservados.** La regla de la spec exige triple condición para admitir como máximo dos entradas de documentación técnica: (a) aparecer en la bibliografía actual transcrita, (b) necesidad de glosario/nota, (c) cita en prosa. La condición (a) **falla**: según §E, la bibliografía actual de la fuente está vacía, luego ninguna de las dos entra en la lista del documento principal y ambas quedan declaradas como retiradas/no conservadas en su §6.4. Por el mismo motivo no se re-verificó en vivo ninguna versión de esas páginas en esta corrida: no hay versión que constatar para una entrada que no se incluye.

## §G. Conteo-compuerta y resultado del barrido

| Pieza | Esperado (contenido del JSON) | Real hallado en el DOCX | Resultado |
| --- | --- | --- | --- |
| Conclusiones finales | 3 | **0** (solo índice P[35] y mención P[45]) | ✗ Desvío |
| Recomendaciones finales | 3 | **0** (solo índice P[36] y mención P[45]) | ✗ Desvío |
| Recomendaciones de §4.8 (conjunto distinto, capítulo 4) | — | **5** viñetas (P[233]–P[237] bajo epígrafe P[232]) | Transcritas rotuladas, sin mezclar con las finales |
| Términos de glosario de la fuente | (completo) | **0** (solo índice P[37]) | ✗ Desvío |
| Entradas de la bibliografía actual | (completa) | **0** (solo índice P[38]) | ✗ Desvío; bibliografía rehecha como redacción del curso |

Barrido completo de términos (párrafos de cuerpo): `conclusi*` → P[35], P[45]; `recomendaci*` → P[36], P[42], P[45], P[68], P[232]; `glosari*` → P[37], P[45]; `bibliograf*` → P[38], P[45]; `referencias` → sin coincidencias en párrafos de cuerpo. Barrido de tablas: solo T[0] contiene «Recomendaciones» (indicado en §C.1). Entorno leído: P[195]–P[211] (§3.2.4 en P[195]; P[198] «Estado de validación: los casos están definidos para ejecución futura; no se asigna la condición de "aprobado"…»; §3.2.8 P[208]–P[209]; P[210] vacío; P[211] capítulo 4) y anexo P[238]–P[275] (solo evidencias visuales).

**Conclusión del paso-compuerta:** el conteo real (0+0) no es 3+3 → contingencia de conteo de la spec (paso 3): se deposita este volcado completo y un documento principal con las piezas reales (las cinco de §4.8, rotuladas como capítulo 4 y no como finales), se declara el desvío en sus §§1/6.5, se anexa DEC-090 y el JSON queda en la variante B (parcial, desvío frente al contenido declarado como falta). Prohibido cuadrar el 3+3 inventando conclusiones, recomendaciones, términos o referencias de la fuente.
