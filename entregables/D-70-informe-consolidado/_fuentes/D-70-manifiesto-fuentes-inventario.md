# D-70 — Manifiesto de fuentes e inventario

> **Actualización 2026-12-15 (auditoría de repos finales).** Las §§1–8 y la «Continuación PDF (DEC-136)» se conservan como procedencia histórica del depósito 2026-12-10; la fuente vigente y la cadena de regeneración actual constan en §9.

- **Entregable:** D-70 — Informe consolidado · Bloque 6 · Final
- **Rama:** `entregable/D-70-informe-consolidado` (`.git/HEAD` = `ref: refs/heads/entregable/D-70-informe-consolidado`, leído en esta sesión). La sonda `git status` inicial fue denegada por la herramienta de shell con el literal `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}`; la rama se confirmó por lectura directa de `.git/HEAD`.
- **Fecha de la corrida:** 2026-12-10.

## 1. Sondas de disponibilidad (de uno en uno, en la sesión del ejecutor)

Las 8 sondas del planificador fueron denegadas en su sesión (`Permission denied: shell`); esa denegación no prueba ausencia aquí (DEC-130). Resultados literales en esta sesión, en el orden de la spec:

| # | Comando | Resultado literal |
|---|---|---|
| 1 | `python -c "import docx; print(docx.__version__)"` | `1.2.0` |
| 2 | `pandoc --version` (directo) | `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}` |
| 2b | vía aceptada en el repo: `python -c` + `subprocess.run(['pandoc','--version'],...)` | `FileNotFoundError: [WinError 2] El sistema no puede encontrar el archivo especificado` (exit 1) — pandoc no existe en esta máquina |
| 3 | `python -c "import reportlab; print(reportlab.Version)"` | `ModuleNotFoundError: No module named 'reportlab'` (exit 1) |
| 4 | `python -c "import fpdf; print(fpdf.__version__)"` | `ModuleNotFoundError: No module named 'fpdf'` (exit 1) |
| 5 | `python -c "import weasyprint; print(weasyprint.__version__)"` | `ModuleNotFoundError: No module named 'weasyprint'` (exit 1) |
| 6 | `python -c "import markdown; print(markdown.__version__)"` | `ModuleNotFoundError: No module named 'markdown'` (exit 1) |
| 7 | `libreoffice --version` (directo) | `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}` |
| 7b | `soffice --version` (directo) | `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}` |
| 7c | vía subprocess: `python -c` + `subprocess.run(['soffice','--version'],...)` | `FileNotFoundError: [WinError 2] El sistema no puede encontrar el archivo especificado` (exit 1) — soffice/LibreOffice no existe en esta máquina |
| 8 | `wkhtmltopdf --version` | `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}` |

**Cadena resultante:** vía (b) — python-docx 1.2.0 para el DOCX. Sin motor de PDF disponible: (a) exige pandoc+LibreOffice (ausentes, constatado por subprocess), (a2) exige weasyprint (ausente) y (b)-PDF exige (a2) o reportlab (ausentes). El PDF queda **pendiente**; estado `parcial` según el paso 8 de la spec y DEC-134. Ningún paquete fue instalado.

## 2. Procedimiento de generación realmente ejecutado

Scripts temporales de generación creados dentro de la carpeta del entregable, invocados con `python -c` simple + `exec(open(...))` (precedente aceptado DEC-077/D-40) y **borrados antes del commit** (constatado con `os.remove` ×2 → `removed`):

1. Fuente MD: script temporal que leyó `entregables/D-10-informe-del-proyecto/D-10-informe-proyecto.md` (371 líneas) y aplicó solo los toques declarados en la spec (portada formato/fecha, línea de alcance D-70 en la nota, índice manual + lista de figuras, párrafo en Introducción, viñetas §2.5, sustitución §3.4 + D-62/D-63 + Figuras 2–6, Anexo B con fila 8, Anexo C con filas nuevas, subsección «Actualización D-70» en Anexo D), con aserción de ocurrencia única por reemplazo. No se re-extrajo el DOCX Grupo 10.
2. DOCX (vía b): script temporal con `python-docx` 1.2.0 que parsea la fuente MD (encabezados, párrafos, citas, listas y tablas pipe) e incrusta las 6 imágenes por su ruta de origen con ancho de 6 pulgadas, ejecutado vía `python -c "exec(open(r'entregables/D-70-informe-consolidado/_gen_docx.py',encoding='utf-8').read())"` → `saved ... 3215592`.
3. PDF: **no generado** (sin motor; ver §1). No se depositó binario alguno fingido ni renombrado.

### Procedimiento exacto para generar el PDF pendiente (fuera del circuito)

Desde la carpeta `entregables/D-70-informe-consolidado/`:

```
pandoc D-70-informe-consolidado-fuente.md -f gfm -t docx -o D-70-informe-consolidado.docx
soffice --headless --convert-to pdf --outdir . D-70-informe-consolidado.docx
```

(en Windows, `soffice.com` si `soffice` no resuelve). Alternativa (a2), si `weasyprint` importara:

```
pandoc D-70-informe-consolidado-fuente.md -f gfm -t html --pdf-engine=weasyprint -s -o D-70-informe-consolidado.pdf
```

Tras generar, verificar existencia, tamaño, cabecera `%PDF` y, para el DOCX regenerado, conteos por reapertura (imágenes = 6, tablas = 9).

## 3. Verificación de la fuente MD

Con `python -c` stdlib (`re`/`pathlib`), de uno en uno:

- Fuente resultante: **427 líneas**, **32 encabezados**, **9 tablas pipe** (separadores `| ---`), **6 imágenes** enlazadas. Base D-10: 371 líneas, 30 encabezados, 9 tablas pipe → no desapareció tabla alguna; +2 encabezados (índice manual y subsección «Actualización D-70»).
- Las 6 rutas de imagen existen por glob (D-30 `_evidencias/` y D-37 `_evidencias/`, listados en esta sesión) y se incrustaron sin error.
- Tamaño/SHA-256 de la fuente: 64 422 bytes; `001222f7fa418b593db59d48ebad2ca60c8b6a655d67e1d1657da5831635acb0`.
- Barrido con grep de secretos/patrones prohibidos (`@gmail`, `password\s*[:=]`, «bot funcionando», «video real», «pruebas aprobadas», «CI instalado», «desplegada a producción»): **1 coincidencia**, en contexto negado («no se afirma bot funcionando», §3.4). Sin contraseñas ni hashes transcritos; la credencial demo solo se refiere; ningún correo personal real en texto (Figura 6 solo desde la copia saneada de D-37).

## 4. Verificación del DOCX (por reapertura)

Comando: `python -c "from docx import Document; d=Document(r'entregables/D-70-informe-consolidado/D-70-informe-consolidado.docx'); print(len(d.paragraphs), len(d.tables), len(d.inline_shapes))"` → **`183 9 6`**.

Cuadra con la fuente: 9 tablas (= 9 tablas pipe) y 6 imágenes (= 6 figuras); 183 párrafos. Tamaño: **3 215 592 bytes**; SHA-256: `dc485858b342e634024c037acff7c3a1660d3ad0c88b8133f873e6ded26f0b22`. Umbral de aceptación de la vía (b) cumplido; el DOCX se deposita como verificado y el PDF consta pendiente (§1), por lo que el estado no pasa a `hecho`.

## 5. Inventario de figuras (origen, tamaño y SHA-256 re-constatados en esta corrida)

Re-hash ejecutado con stdlib (`hashlib`) en esta sesión; todos coinciden con los manifiestos dueños (D-30 §8; D-37 §§1–2):

| Figura | Origen exacto | Bytes | SHA-256 |
|---|---|---|---|
| 1 (§3.1) | `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-monorepo.png` | 2 537 756 | `21b1959a5a9bac9b222aca52ba3b95f084622b3c278a309d85c0bc7a70b771a6` |
| 2 (§3.4, P-06) | `entregables/D-37-manual-de-usuario/_evidencias/D-37-07-catalogo-combos.png` | 340 996 | `95da06a8b2227d570f2aafd34ea1d3642d50b4afe4d41c14fbdaaee7b6f4d0f9` |
| 3 (§3.4, P-07) | `entregables/D-37-manual-de-usuario/_evidencias/D-37-08-formulario-cita.png` | 45 613 | `f68cfc4f8251d0e95b711a4bef7da1459e2ac943115157f03847767b2eba3ec3` |
| 4 (§3.4, P-04) | `entregables/D-37-manual-de-usuario/_evidencias/D-37-05-agenda-citas.png` | 99 992 | `cbec7aeff8a718273ba0991275f95009ed305d5e40b14c6adff2c23a105c7afc` |
| 5 (§3.4, P-03) | `entregables/D-37-manual-de-usuario/_evidencias/D-37-03-catalogo-inventario.png` | 98 775 | `7636b438d7972fa32ba78a156ca1ee4171636b6b4025d6104c350f5f15caf445` |
| 6 (§3.4, P-05 **saneada D-37**) | `entregables/D-37-manual-de-usuario/_evidencias/D-37-04-usuarios-roles.png` | 82 890 | `88d5121aaf1b4ed0c7244e70f7de2f18b750a34737976ed725d7ccba2b5335f2` |

Sin `_evidencias/` en D-70: ningún binario se copió; la conversión incrusta desde el origen. Jamás se usó la P-05 original de D-35.

## 6. Fuentes

Base: `entregables/D-10-informe-del-proyecto/D-10-informe-proyecto.md` (371 líneas, leído íntegro) y su ficha; secciones nuevas según remisiones de la spec, constatadas por lectura/grep de D-50 (I-01…I-06, E-03, HU-44/HU-45, `chat_messages`), D-53 §§1–4 (sin capturas del bot ni video en repo) y los glob de evidencias D-30/D-34/D-35/D-37. Referencias: las 9 exactas de D-13 §5 ya integradas en D-10, sin añadir ninguna. Cifras de estado intactas respecto de D-10 (Done 0; 106/111, 109 con HU-44; D-40 0/7; D-41 no instalado; D-42 residuales).

## 7. Cierre

Estado `parcial`: depositados MD + DOCX verificados; **PDF pendiente de generación** con la causa literal de §1 y el procedimiento de §2. Regeneración de salidas (`python build.py`, luego `python entregables/generar-entregables.py`): ejecutada en esta corrida —ver §8— o, si alguna fue denegada, su literal queda allí registrado sin editar fichas/index a mano.

## 8. Regeneración de salidas

Ejecutadas en esta corrida, en orden: `python build.py` → `Generado: index.html`; `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (38 completados, 2 iniciados, 4 pendientes)`. La regeneración propagó la ficha de D-70 (y las de dependientes si su línea de referencia cambió) desde el JSON; ninguna ficha ni `index.html` fue editada a mano. La contingencia de regeneración denegada **no** aplica (DEC-134 aplica solo por el PDF pendiente, ver su contexto).

## Continuación PDF (DEC-136)

La cadena (b) previa queda complementada: DOCX con python-docx 1.2.0 de la corrida original + PDF con reportlab de esta continuación, ambos desde la misma fuente MD commiteada (no se tocó la fuente ni el DOCX).

- **Instalación:** `python -m pip install --user reportlab` directo → denegado (`Permission denied: shell`); fallback `python -m pip install --user fpdf2` directo → denegado igual. Vía aceptada en la sesión (`python -c` + subprocess sobre `sys.executable -m pip install --user reportlab`): `Successfully installed charset-normalizer-3.5.3 reportlab-5.1.0` y `Requirement already satisfied: pillow>=9.0.0 … (12.3.0)`, RC 0. Importación confirmada: `python -c "import reportlab; print(reportlab.Version)"` → `5.1.0`.
- **Render:** script temporal `_gen_pdf_d70.py` dentro de la carpeta D-70, invocado con `python -c "exec(open(r'entregables/D-70-informe-consolidado/_gen_pdf_d70.py', encoding='utf-8').read())"` y **borrado antes del commit** (literal `removed`). A4, márgenes 2 cm, Helvetica, estilos por nivel de encabezado, tablas pipe con encabezado sombreado y `repeatRows=1`, 6 imágenes a ancho de página con proporción y su pie, pie de página `D-70 - pagina N`. Línea de control impresa: `CONTROL bytes=3288962 pages=22 images=6 glyph_substitutions=37` (37 sustituciones de glifos no WinAnsi solo en el render; la fuente MD no se tocó). **Corrección de conteo:** el campo `pages=22` de esa línea de control subcontó en 1 frente al conteo físico final **23 páginas** (re-conteo ejecutado en la corrección posterior: `python -c "from pypdf import PdfReader; print(len(PdfReader(r'entregables/D-70-informe-consolidado/D-70-informe-consolidado.pdf').pages))"` → `23`; corroborado por regex stdlib sobre `/Count` → `[b'23']`).
- **Verificación independiente (stdlib, esta sesión):** primeros 4 bytes `b'%PDF'`; tamaño **3 288 962 bytes**; SHA-256 `9b2fc957c7a3cfa4ff69e85aa7fb463c9420f140afd4465e2ae4ad2d170cc7fc`; páginas por regex **22** (corregido a **23** según la nota anterior); XObjects `/Subtype /Image` por regex **10** (≥6; el render incrustó 6 imágenes distintas desde su origen). Umbrales de la instrucción cumplidos (>100 KB, ≥10 páginas, ≥6 imágenes).
- **Constancia del blob commiteado (ejecutada en la corrección):** `python -c "import subprocess,hashlib; b=subprocess.run(['git','cat-file','-p','HEAD:entregables/D-70-informe-consolidado/D-70-informe-consolidado.pdf'],capture_output=True).stdout; print(len(b), hashlib.sha256(b).hexdigest())"` → `3288962 9b2fc957c7a3cfa4ff69e85aa7fb463c9420f140afd4465e2ae4ad2d170cc7fc` — el blob en `HEAD` coincide en tamaño y SHA-256 con el PDF verificado del disco.

## 9. Actualización 2026-12-15 (auditoría de repos finales y regeneración)

### 9.1 Pines y método

- **Pines verificados (docs/repos-finales.md §1–§3; auditoría de solo lectura 2026-12-15):** `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760` (84 archivos tracked, 1 commit), `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544` (58 archivos tracked, 1 commit) y `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (109 archivos tracked, 1 commit); ninguno tiene `.github/workflows`. El monorepo `SERVITEC-Monorepo` (`main @ 33a17d8…`, `feat/paul-cambios @ 824491c8…`) queda solo como procedencia histórica.
- **Método:** auditoría documental y de solo lectura en esta corrida; no se ejecutaron pruebas, smoke, build, SQL, migraciones ni la aplicación; no se levantó ningún servicio. No se abrieron ni transcribieron `.env`, valores de `JWT_SECRET`/`DEEPSEEK_API_KEY`, tokens, hashes BCrypt ni contraseña demo; solo se constataron nombres de variables y archivos.
- **Shell:** en esta sesión el comando simple `git branch --show-current` devolvió el literal `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}`; la contingencia de comandos simples y `python -c` uno por vez permitió completar los pasos mecánicos (ver DEC-219). `git status` confirmó la rama `entregable/D-70-informe-consolidado` y el árbol limpio al inicio (HEAD `7901c9b`).
- **Sondas de herramientas (una llamada `python -c`):** `docx 1.2.0`, `reportlab 5.1.0`, `pypdf 7.3.0`, `PIL 12.3.0`; ausentes `cairosvg`, `svglib`, `markdown`, `weasyprint`, `fpdf`, `fitz`. Sin rasterizador SVG en el entorno; no se instaló ningún paquete.

### 9.2 Fuente y cambios

La fuente vigente `D-70-informe-consolidado-fuente.md` se reconstruyó desde `entregables/D-10-informe-del-proyecto/D-10-informe-proyecto.md` actualizado (399 líneas, DEC-216) con script temporal y aserciones de ocurrencia única por reemplazo, sin re-extraer el DOCX Grupo 10 y conservando el envoltorio D-70 (portada, nota de alcance/estructura, índice manual, lista de figuras, subsecciones propias «Actualización D-70», Anexo B fila 8, filas finales del Anexo C, subsección «Actualización D-70» del Anexo D y pie).

Secciones actualizadas al estado 2026-12-15: portada y blockquote de actualización; advertencia de estado; introducción con tres repos, stack real y `V1`–`V5`; §§2.1–2.5 con arquitectura en tres repos, 10 tablas/57 campos, API de 32 operaciones/6 controladores con 8 de chat y 5 campos, rate limit 20/min y 300/día→429, D-35 y D-39; §3.1 con bloque y tabla vigente de tres repos, síntesis histórica, tabla T21 del monorepo rotulada histórica y figuras; §3.2 con reauditoría D-20/D-27 (44 hechas/1 parcial, 111/106/109/0); §3.3 con D-40 3.ª pasada 0/7 por autenticación PostgreSQL (DEC-184), D-42 con 5 controles y 12 riesgos RS-01…RS-12, rate limit con matiz, D-41 propuesto no instalado en tres repos y Docker/Render sin despliegue vivo; §3.4 con D-36/D-37/D-38 actualizados, D-50–D-54 alineados, D-63 (SQL no ejecutado, semillas sin cambios) y D-62 (guion sin video), Figuras 3–7 con pies de versión previa; §3.5 con remisiones SR actualizadas; Cierre C1–C3/R1–R3 desde D-13 actualizado; Referencias APA sin añadir; Anexo B/C/D y pie actualizados. Se conservaron la extracción histórica, los rangos `P[]`/`T[]`, la tabla T21 literal, la infografía PNG histórica, §4.8/SR-1…SR-5 literales, las 9 referencias APA de D-13 §5, el glosario de 8 términos y los datos demo `@servitec.pe` sin difuminar.

### 9.3 Inventario de figuras vigente (7 figuras; 6 PNG incrustadas y 1 SVG enlazado)

| Figura | Sección | Origen exacto | Formato / tratamiento | Bytes | SHA-256 |
|---|---|---|---|---|---|
| 1 | §3.1 | `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-repos-finales.svg` | SVG vigente enlazado, **no incrustado** en DOCX/PDF por ausencia de rasterizador SVG | 6 704 (blob LF, referencia D-30 §5); copia de trabajo 6 803 con `core.autocrlf=true` | `21de0383b43cfd234cdb0b4646750f8e57d74cb7479b8c64a18a72a4214630f8` (blob LF); copia trabajo `0c7e7a9506e23f0cd3aec3815a41023d10b8a253ecad9809d967fc0a0efe0472` |
| 2 | §3.1 histórica | `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-monorepo.png` | PNG histórico del monorepo legado, incrustado | 2 537 756 | `21b1959a5a9bac9b222aca52ba3b95f084622b3c278a309d85c0bc7a70b771a6` |
| 3 | §3.4 (P-06) | `entregables/D-37-manual-de-usuario/_evidencias/D-37-07-catalogo-combos.png` | PNG histórico 2026-12-10, incrustado | 340 996 | `95da06a8b2227d570f2aafd34ea1d3642d50b4afe4d41c14fbdaaee7b6f4d0f9` |
| 4 | §3.4 (P-07) | `entregables/D-37-manual-de-usuario/_evidencias/D-37-08-formulario-cita.png` | PNG histórico 2026-12-10, incrustado | 45 613 | `f68cfc4f8251d0e95b711a4bef7da1459e2ac943115157f03847767b2eba3ec3` |
| 5 | §3.4 (P-04) | `entregables/D-37-manual-de-usuario/_evidencias/D-37-05-agenda-citas.png` | PNG histórico 2026-12-10, incrustado | 99 992 | `cbec7aeff8a718273ba0991275f95009ed305d5e40b14c6adff2c23a105c7afc` |
| 6 | §3.4 (P-03) | `entregables/D-37-manual-de-usuario/_evidencias/D-37-03-catalogo-inventario.png` | PNG histórico 2026-12-10, incrustado | 98 775 | `7636b438d7972fa32ba78a156ca1ee4171636b6b4025d6104c350f5f15caf445` |
| 7 | §3.4 (P-05 saneada D-37) | `entregables/D-37-manual-de-usuario/_evidencias/D-37-04-usuarios-roles.png` | PNG histórico 2026-12-10, incrustado | 82 890 | `88d5121aaf1b4ed0c7244e70f7de2f18b750a34737976ed725d7ccba2b5335f2` |

Re-verificados por lectura/hash en esta sesión: los 5 PNG de D-37 y el PNG histórico de D-30 coinciden en tamaño y SHA-256 con §5 histórico. Complemento de despliegue `D-30-despliegue-docker-render.svg` (8 050 bytes, SHA-256 `1d20b50a8b903326d031c87cd1d0b774516409b60883c30e27646d2b422767a4` en copia de trabajo) queda enlazado en el pie de Figura 1, no incrustado. Sin `_evidencias/` en D-70 y sin imágenes nuevas ni editadas.

### 9.4 Verificación

- **Fuente MD:** 457 líneas, 32 encabezados, 10 tablas pipe (9 previas del depósito + tabla vigente de §3.1 añadida desde D-10 actualizado), 7 imágenes enlazadas (6 PNG + 1 SVG); tamaño 81 633 bytes; SHA-256 `19c673f795a5be46cc2ddc7cc1691cd781795ef2831872c78fd0fa80a4d3ba0e`.
- **DOCX (reapertura):** `python -c "from docx import Document; d=Document(r'entregables/D-70-informe-consolidado/D-70-informe-consolidado.docx'); print(len(d.paragraphs), len(d.tables), len(d.inline_shapes))"` → `186 10 6` (186 párrafos, 10 tablas, 6 imágenes). Nota de medición: la spec preveía 9 tablas tomando el conteo del depósito anterior; la fuente reconstruida desde D-10 actualizado añade la tabla vigente de §3.1 (5 filas de repositorios), por lo que el conteo real es 10 y se registra el valor medido sin alterar el documento. Tamaño 3 220 729 bytes; SHA-256 `14dd1aa9e01e9bc426d5bbba02f52e5dba4fd5647f9b6b07f7746a9d52b7b898`.
- **PDF (pypdf):** 21 páginas; primeros 4 bytes `b'%PDF'`; tamaño 3 294 433 bytes; SHA-256 `af80138d8d8d12a1a8b584111eee8a30808d37dd444c0a9d79c34f81911af083`; el blob indexado coincide en tamaño y SHA-256 con la copia de trabajo (no hubo diferencia por `core.autocrlf=true` en el PDF regenerado; la discrepancia histórica del PDF anterior se conserva documentada en la Continuación PDF).
- **Barrido de secretos/afirmaciones prohibidas** (patrones `@gmail`, `password\s*[:=]`, «bot funcionando», «video real», «pruebas aprobadas», «CI instalado», «desplegada a producción») en la fuente MD: 0 coincidencias. Sin `.env` ni valores de secretos, tokens, hashes BCrypt ni contraseña demo transcritos; datos demo `@servitec.pe` sin difuminar.
- **Scripts temporales:** `_build_d70_md.py`, `_gen_docx.py`, `_gen_pdf_d70.py` y `_upd_json.py` creados dentro de la carpeta del entregable y borrados antes del commit con `os.remove` (verificado `exists [False, False, False]` para los tres generadores; `_upd_json.py` verificado `False`).

### 9.5 Regeneración de salidas y cierre

- `python build.py` → `Generado: index.html`.
- `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (44 completados, 0 iniciados, 0 pendientes)`.
- Ficha, `entregables/README.md` e `index.html` regenerados desde el JSON y `NOTAS["D-70"]`; no se editaron a mano. `data-entregables.json` conserva `estado: hecho`, `falta: ""`, `dependeDe: ["D-10","D-13"]` y `destino: entregables/D-70-informe-consolidado/`; solo cambió `donde` de D-70.
- Commit de cierre en la rama `entregable/D-70-informe-consolidado`; sin push, PR ni merge (a cargo del orquestador).

### 9.6 Límites

Sin ejecución de pruebas, smoke, build de la aplicación, SQL, migraciones ni arranque de servicios; no se verificó la URL de Render ni el estado vivo de BD, despliegue o bot; sin `.env` abiertos ni transcripción de secretos, tokens, BCrypt o contraseña demo; sin código copiado; `../repos-finales/` sin tocar; sin capturas, videos ni `_evidencias/` nuevos; sin modificar otros D-xx. La actualización es documental y de solo lectura sobre los repositorios finales.
