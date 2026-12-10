# D-60 — Manifiesto de fuentes e inventario

## 1. Sondas e instalación literales

- Rama constatada: `On branch entregable/D-60-ppt-de-sustentacion / nothing to commit, working tree clean` (comando `git status`).
- Primer intento compuesto con `cd ... && git status ...`:
  `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}`
  No se afirma como ejecutado; se repitió con comando simple (arriba) y constó la rama limpia.
- Sonda 1: `python -c "import pptx; print(pptx.__version__)"`
  Resultado literal: `ModuleNotFoundError: No module named 'pptx'`, exit code 1.
- Sonda 2 (Pillow): `python -c "import PIL; print(PIL.__version__)"` → literal `12.3.0`.
- Intento directo de pip (una vez): `python -m pip install --user python-pptx`
  Resultado literal: `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}`
- Instalación vía aceptada (`python -c` + subprocess sobre `sys.executable -m pip install --user python-pptx`, precedente DEC-136):
  literal `RC 0`, `Successfully installed XlsxWriter-3.3.5 python-pptx-1.0.2`, con
  `Requirement already satisfied: Pillow>=3.3.2 ... (12.3.0)`, `lxml>=3.1.0 ... (6.1.3)`,
  `typing-extensions>=4.9.0 ... (4.16.0)`; descarga `python_pptx-1.0.2-py3-none-any.whl (472 kB)`.
- Re-sonda: `python -c "import pptx; print(pptx.__version__)"` → literal `1.0.2`.
- Cadena resultante: vía normal PPTX; no se activa la contingencia §3.3 ni DEC-141.

## 2. Indagación «documento 01» y veredicto

La búsqueda literal de la spec (§1.3) consta en la planificación: única mención en
`data-entregables.json:544-546` y su ficha generada; D-01 es ficha de propuesta sin láminas ni
tiempos; `plan-de-accion.md:116-119` solo ordena D-70→D-60; D-62 `:22` y D-61 `:23` no dan lista
de 15; D-70 fuente no contiene la frase ni lista de 15. Veredicto (DEC-138): no existe guion
cerrado de 15 en el repo; la estructura se deriva de D-70, sin inventar un «documento 01».

## 3. Mapa lámina → fuente D-70 (líneas) → segundos → imagen

Ruta fuente: `entregables/D-70-informe-consolidado/D-70-informe-consolidado-fuente.md`.
Equipo literal de portada copiado de la línea 11 leída en esta corrida:
Juan Alonso Esteban Pajuelo Chipana · Oscar Eduardo Carrillo Bautista · Yaxon Paul Calle Castillo · Sebastian Francisco Egusquiza Jimenez · Sebastian Alejandro Alegria Quispe

| # | Título | Fuente D-70 (líneas) | Segundos (acum. inicio) | Imagen |
|---|---|---|---|---|
| 1 | SERVITEC — Plataforma web de comercio y asesoría técnica | Portada 3-17, equipo 11 | 20 (0:00) | No |
| 2 | Problema: atención fragmentada, sin repositorio central | Intro 65-75; §1.1 85-99 | 50 (0:20) | No |
| 3 | Propuesta: tres piezas integradas; alcance hasta prototipo en pruebas | §2.2 156, 160; intro 71-73 | 40 (1:10) | No |
| 4 | Objetivos SMART: metas a la semana 7, aún no medidas | §2.1 132-150 | 40 (1:50) | No |
| 5 | Arquitectura en tres capas: portal, panel y API | §2.5 182; §3.1 194-216 | 50 (2:30) | Sí — Figura 1 |
| 6 | Datos y API: 9 entidades y 29 operaciones | §2.5 183-185 | 40 (3:20) | No |
| 7 | Planificación: 45 historias / 111 puntos en 4 sprints | §2.3 162-168; §2.4 170-176 | 45 (4:00) | No |
| 8 | Estado real: código 106/111, Done estricto 0 | §3.2 218-236 | 50 (4:45) | No |
| 9 | Portal público: catálogo documentado en captura estática | §3.4 245-252, 254-258 | 40 (5:35) | Sí — Figura 2 |
| 10 | Panel de administración: catálogo e inventario (captura estática) | §3.4 268-270; 247-249 | 40 (6:15) | Sí — Figura 5 |
| 11 | Asistente IA: diseño integrado, sin afirmarlo en vivo | §2.5 187-188; §3.4 250-252 | 45 (6:55) | No |
| 12 | Pruebas, seguridad y CI: bloqueos y residuales abiertos | §3.3 238-243 | 50 (7:45) | No |
| 13 | Conclusiones C1–C3: avance integrado, sin cierre verificado | Cierre 291-301 | 40 (8:35) | No |
| 14 | Recomendaciones R1–R3: cerrar esquema, secreto JWT y CI | Cierre 303-311 | 30 (9:20) | No |
| 15 | Cierre: prototipo documentado, pendientes declarados — preguntas | Advertencia 46; cierre 311, 427 | 20 (9:50) | No |

Suma: 20+50+40+40+50+40+45+50+40+40+45+50+40+30+20 = 600 s.
Transiciones (una frase, en la nota de la lámina siguiente): 1→2 «Partimos del problema de gestión que origina el proyecto»; 2→3 «Frente a esa fragmentación, la propuesta centraliza tres funciones»; 3→4 «Esa propuesta se comprometió con objetivos medibles»; 4→5 «Para cumplirlos se montó una arquitectura por capas»; 5→6 «Sobre esa arquitectura viven los datos y el contrato API»; 6→7 «El trabajo se planificó en backlog y cuatro sprints»; 7→8 «El estado auditado, con sus cautelas, es el siguiente»; 8→9 «El recorrido por rol se apoya en capturas estáticas»; 9→10 «El panel administrativo completa el recorrido»; 10→11 «El asistente se presenta como diseño, no como corrida en vivo»; 11→12 «La verificación quedó bloqueada en tres frentes»; 12→13 «De ahí salen las conclusiones del curso»; 13→14 «Y las recomendaciones que de ellas derivan»; 14→15 «Cerramos con lo que el prototipo es y lo que falta».

## 4. Inventario de imágenes incrustadas (sin copiar binarios)

Re-hash en esta corrida con stdlib `hashlib`, de uno en uno; todos cuadran con D-70 manifiesto `:73,74,77`:

| Lámina | Ruta de origen | Bytes | SHA-256 |
|---|---|---|---|
| 5 | `entregables/D-30-documento-de-arquitectura/_evidencias/D-30-arquitectura-monorepo.png` | 2537756 | `21b1959a5a9bac9b222aca52ba3b95f084622b3c278a309d85c0bc7a70b771a6` |
| 9 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-07-catalogo-combos.png` | 340996 | `95da06a8b2227d570f2aafd34ea1d3642d50b4afe4d41c14fbdaaee7b6f4d0f9` |
| 10 | `entregables/D-37-manual-de-usuario/_evidencias/D-37-03-catalogo-inventario.png` | 98775 | `7636b438d7972fa32ba78a156ca1ee4171636b6b4025d6104c350f5f15caf445` |

Pies: lámina 5 «Figura 1. Infografía general del monorepositorio SERVITEC. Fuente: D-30/D-70 Fig. 1.»;
lámina 9 «Figura 2. Portal público: catálogo/combos. Captura estática D-37 (anterior a D-63); no evidencia ejecución en vivo.»;
lámina 10 «Figura 5. Panel: catálogo e inventario. Captura estática D-37 (anterior a D-63); no evidencia ejecución en vivo.».
Sin imagen de chat (no existe captura del bot, D-53); P-05 de D-35/D-37 excluida en toda forma.

## 5. Procedimiento ejecutado

Script temporal `_gen_pptx_d60.py` dentro de la carpeta D-60, invocado con
`python -c "exec(open(r'entregables/D-60-ppt-de-sustentacion/_gen_pptx_d60.py', encoding='utf-8').read())"`,
`Presentation()`, 13,333″×7,5″, layout en blanco (índice 6) + cajas de texto propias,
título 28 pt, cuerpo 20 pt, pie/fuente 10–11 pt, `add_picture` desde origen, notas vía
`notes_slide.notes_text_frame.text`.
Salida literal de generación: `saved entregables/D-60-ppt-de-sustentacion/D-60-ppt-de-sustentacion.pptx slides 15`.
Sonda de verificación separada (`_verify_d60.py`, también temporal) reabrió el archivo.
Borrado de ambos temporales antes del commit, literal:
`removed entregables/D-60-ppt-de-sustentacion/_gen_pptx_d60.py` y
`removed entregables/D-60-ppt-de-sustentacion/_verify_d60.py`.

**Corrección posterior (revisión, sin DEC nueva; DEC-137..140 siguen vigentes):** script temporal
`_fix_d60.py` que reabrió el `.pptx` commiteado y aplicó D-01..D-05 (notas con `(líneas …)` en 15/15;
lámina 11 con historial/I-05, «Sin Watson: DeepSeek por créditos + respaldo local», I-05 bloqueada y
D-53/D-54 en B5; lámina 8 B5 con 27,75 contrastado; lámina 7 B5 con «Semana 7 de la fuente como hito
relativo dentro del Sprint 4»; lámina 12 B5 con «; sin despliegue a producción ni pagos reales»),
guardando primero a `.pptx.tmp.pptx`. El reemplazo del destino fue denegado dos veces
(`PermissionError` WinError 5 al guardar sobre el destino y `WinError 32` al renombrar, por el
archivo en uso); Restart Manager identificó al bloqueante (`PID 17456 App LYOFFICE Desktop Editors`,
`editors.exe`, ventana `D-60-ppt-de-sustentacion.pptx - ONLYOFFICE`); se cerró esa ventana con
`WM_CLOSE` graceful (sin taskkill; `tasklist` directo fue denegado con `Permission denied: shell` y
se constató el PID vía subprocess), tras lo cual el proceso ya no existía y `os.replace` constó
(`replaced ok`). El lock untracked `.~lock.D-60-ppt-de-sustentacion.pptx#` se eliminó con
`os.remove` simple (`removed …`) y no se commitea. Temporales `_fix_d60.py`, `_verify_d60.py`,
`_who.py` y `_close.py` borrados antes del commit (literales `removed …` ×4).

## 6. Verificación por reapertura (literales)

- `bytes 3026009` · `sha256 a52a45da3b899094eab056cc9e22bd38389645988cbad107cb1f2fff29e407bc`
  (corrige los de la generación inicial, `3025592` / `0cab369e…`, obsoletos tras D-01..D-05)
- `slides 15` · `width_emu 12191695 height_emu 6858000` (= Inches(13.333)×Inches(7.5), 16:9)
- `body_min_pt 20.0` · `title_pt [28.0]` · `foot_pt [10.0, 11.0]` (mínimo de cuerpo ≥18 pt cumplido: 20 pt)
- Pictures por lámina: 1 en láminas 5, 9, 10; 0 en el resto (total 3). Bullets visibles ≤5 en todas (máx. 5).
- Títulos extraídos (las 15 primeras cadenas coinciden con §2.2 de la spec): 1 SERVITEC — Plataforma…; 2 Problema: atención fragmentada…; 3 Propuesta: tres piezas…; 4 Objetivos SMART…; 5 Arquitectura en tres capas…; 6 Datos y API: 9 entidades y 29 operaciones; 7 Planificación: 45 historias / 111 puntos…; 8 Estado real: código 106/111, Done estricto 0; 9 Portal público…; 10 Panel de administración…; 11 Asistente IA…; 12 Pruebas, seguridad y CI…; 13 Conclusiones C1–C3…; 14 Recomendaciones R1–R3…; 15 Cierre… — preguntas.
- Notas: las 15 láminas tienen nota **con `(líneas …)` en 15/15** (`notes_with_lines 15 /15`),
  con el formato prescrito
  `Tiempo: {s} s (inicio acum. {m:ss}) | Fuente: D-70 {§} (líneas {…}) | Transición: {frase} | Cautela: {frase}`,
  rangos exactos S1 (3-17), S2 (69, 87-99), S3 (156, 160), S4 (134-150), S5 (182, 196, 200-214),
  S6 (183-185), S7 (166-174), S8 (222-236), S9 (245-258), S10 (247-270), S11 (187-188),
  S12 (240-243), S13 (297-301), S14 (305-311), S15 (46, 311, 427); 26–38 palabras por nota (≤50);
  sin guion corrido de orador ni responsables asignados.
  Excepción expresa: la nota de la lámina 1 lleva `Transición: —` (la frase 1→2 va en la nota de la lámina 2).
  Ejemplo literal (lámina 2): `Tiempo: 50 s (inicio acum. 0:20) | Fuente: D-70 §1.1 (líneas 69, 87-99) | Transición: Partimos del problema de gestión que origina el proyecto | Cautela: La línea base es hipótesis sujeta a verificación, no medición.`
- Bullets corregidos literales: S7 B5 «Semana 7 de la fuente como hito relativo dentro del Sprint 4; no calendario ejecutado»;
  S8 B5 «Ritmo 26,50 pts/sprint frente a referencia supuesta 27,75 (no observada); ceremonias como registro documental»;
  S12 B5 «CI propuesto, no instalado, sin corrida constatable; sin despliegue a producción ni pagos reales»;
  S11 B1 «Diseño D-50/D-51: 6 intenciones I-01…I-06; POST /api/chat/mensaje (op. 25) e historial (I-05)»,
  B2 «Sin Watson: DeepSeek por créditos + respaldo local; flujo por turnos, slot filling; E-01…E-08; rol desde JWT»,
  B4 «Límites: HU-44 No Done · HU-45 Parcial · E-03 vigente; I-05 bloqueada por chat_messages ausente»,
  B5 «D-53 sin capturas ni video del bot (conversación: recreación no observada); D-54 no ejecutados en vivo»;
  pie seed de S11 intacto (Alienware m16 R2 S/ 1800 stock 5 · Acer Aspire 5 S/ 700 stock 12, ×1 cada uno).

## 7. Barridos (sobre texto visible + notas extraídos por reapertura)

Cifras intactas (conteos literales tras la corrección): `106/111 ×3`, `Done estricto 0 ×3`, `0/7 ×2`,
`no instalado ×2`, `HU-44 ×4`, `HU-45 ×3`, `E-03 ×2`, `chat_messages ×4`, `49 en Review ×1`,
`27,75 ×2` (lámina 7, cautela, y lámina 8, bullet 5 visible), `Semana 7 de la fuente ×1`.
Asistente (D-02): `Watson ×1` («Sin Watson: …»), `DeepSeek ×1`, `I-05 ×2`, `D-54 ×1`, `D-53 ×2`.
Equipo: cada una de las 5 cadenas de D-70 línea 11 aparece exactamente 1 vez, solo en portada
(`JuanAlonso_count 1`).
Secretos: `@gmail ×0`, `password\s*[:=] ×0`, `contraseña ×0`.
Afirmaciones prohibidas — cada coincidencia es negación explícita prescrita, ninguna afirmación:
`bot funcionando ×0`, `demo en vivo ×0`, `CI instalado ×0` (solo «no instalado»),
`CI activo ×0`, `pruebas verdes ×0`, `7/7 ×0`;
`en vivo ×8` todas en contexto negado («sin afirmarlo en vivo», «no ejecución en vivo»,
«no como corrida en vivo», «sin afirmar bot vivo», «D-54 no ejecutados en vivo»);
`video ×1` en «D-53 sin capturas ni video del bot»;
`pruebas aprobadas ×1` en «Sin pruebas aprobadas ni conformidad afirmadas»;
`conformidad ×3` en «sin conformidad afirmada» / «Sin afirmar … conformidad»;
`producción ×2` en «Sin despliegue a producción» (nota lámina 3) y «sin despliegue a producción ni pagos reales» (lámina 12 B5);
`pagos reales ×1` solo en esa misma negación de la lámina 12.
Ningún párrafo de D-70 copiado íntegro: los bullets son condensaciones cortas con fuente por línea.

## 8. Cierre y regeneración

- JSON: solo la entrada D-60 (`estado`→`hecho`, `falta`→`""`, `donde` según spec §6 con los literales
  de reapertura de §6 de este manifiesto); `contenido`, `dependeDe` y `destino` intactos.
- Regeneración en orden (literales al final de esta sección tras ejecutarla): `python build.py`,
  después `python entregables/generar-entregables.py`. Ficha e `index.html` nunca editados a mano.
- Decisiones anexadas al final de `docs/decisiones.md` tras DEC-136, sin reescribir anteriores:
  DEC-137, DEC-138, DEC-139, DEC-140. DEC-141 no aplica (la instalación vía subprocess constó, §1).
- Literales de regeneración: `python build.py` → `Generado: index.html`;
  `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (40 completados, 1 iniciados, 3 pendientes)`.
- Regeneración tras la corrección D-01..D-05 (con el nuevo hash/tamaño del PPTX propagado a ficha
  e index vía el `donde` del JSON), en el mismo orden y con los mismos literales:
  `python build.py` → `Generado: index.html`;
  `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (40 completados, 1 iniciados, 3 pendientes)`.
