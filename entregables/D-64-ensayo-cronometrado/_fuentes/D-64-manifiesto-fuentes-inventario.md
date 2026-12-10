# D-64 — Manifiesto de fuentes e inventario

## 1. Sondas literales (esta corrida)

- Rama constatada: `git status` → literal `On branch entregable/D-64-ensayo-cronometrado / nothing to commit, working tree clean` (comando simple, ejecutado en esta corrida).
- Denegación de shell constatada: el comando compuesto inicial y, en particular, `python entregables/D-64-ensayo-cronometrado/_sim_temporal.py` y `python --version` devolvieron literalmente `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}`. No se afirma como ejecutado nada de ello; la contingencia prevista (DEC-150) se aplicó: comando simple alternativo donde fue posible (`git status`), simulación ejecutada con script simple en el runtime de código disponible y corroborada por `python -c` (§3), y regeneración por comandos simples sí ejecutados (§6), sin inventar literales ni editar a mano ficha o `index.html`.
- Script temporal de simulación: se creó `_sim_temporal.py` en la carpeta D-64 para la corrida por ruta de archivo; esa ruta fue denegada con el mismo literal, pero la contingencia `python -c` sí se ejecutó (§3) y el temporal se borró con `python -c` + `os.remove` → literal `removed entregables/D-64-ensayo-cronometrado/_sim_temporal.py`. La regeneración (§6) sí corrió con comandos simples (`python build.py`, `python entregables/generar-entregables.py`); la denegación constatada en esta corrida (ruta de script/Python directo) es la que activa DEC-150.
- Grep de confirmación (sin ensayo realizado constatado en el repo): la búsqueda `ensayo|cronometr*` devuelve solo la prescripción del plan (`plan-de-accion.md:118`), el `contenido` de D-64 (JSON `:606`), el guion D-61 «propuesta para ensayar» y el ensayo controlado OBJ1 de 10 solicitudes de D-12/D-13 (otra cosa). Ningún registro de ensayo de sustentación realizado.

## 2. Fuentes usadas por pieza (exactas)

| Pieza | Fuente exacta leída en esta corrida |
|---|---|
| Entrada D-64 y no-dependencia de D-71 | `data-entregables.json:601-616` (D-64) y `:643-647` (D-71 depende de D-70/D-36/D-60); ficha generada `D-64-ensayo-cronometrado.md:11,13-14,45` |
| Segundos/inicios, reparto, pausas | Manifiesto D-61 §3 (`:34-52`) y `D-61-guion-orador.md:3,9-190` (cabeceras por lámina; pausas en `:46,83,108,133,160`; contingencia S11 `:141-143`) |
| Conteos de palabras y método | Manifiesto D-61 §4 `:56` (método), §5 `:62` (por lámina: 41·101·92·88·106·83·96·98·94·92·106·104·80·60·45, total 1286) y `:82` (por orador: Oscar 419, Juan 277, Sebastian F. 194, Sebastian A. 186, Yaxon 210) |
| Discrepancia de inicios D-60 | Manifiesto D-61 §1 `:13-22` (notas desde S12: 7:45/8:35/9:20/9:50, cierre 10:10); el PPTX de D-60 no se toca |
| Cautelas obligatorias (no recortables) | Manifiesto D-61 §6e `:92`; texto en voz alta S2/S4/S7/S8/S11/S12/S13 de `D-61-guion-orador.md` |
| Contingencia demo ≤30 s, dos copias, versión corta 8:00 | D-61 S11 `:141-143` (DEC-144); `D-62-guion-video-respaldo.md:12,24,61,76-81` (0 videos, versión corta 8:00 solo como analogía de magnitud) |
| Cronometrista titular y carriles | `plan-de-accion.md:32-36` (titular D-64 = Sebastian F., `:33`) y `:118` («Sebastian F. lleva el cronómetro»); corrección frente a la hipótesis Sebastian A. |
| Semanas relativas | `plan-de-accion.md:9-10`; DEC-013 vía spec; cautela D-61 S7 `:85-89` |
| Honestidad de alcance (sin capturas ni video del bot) | `D-53-evidencia-funcionamiento.md:11-35` (caja `:13-21`) |
| Datos demo / credencial referida | `AGENTS.md:36-37` (visibles por diseño, sin difuminar; credencial solo referida, sin valor) |
| Ritmo y margen (web abierta por el planificador, spec §2) | RAE «La velocidad de habla» §§28-30 (130-200 ppm normal); NOXI (margen 90 % del slot); U. Chile «Ensayar la presentación oral» (ensayo en voz alta por intervalos). Desvío declarado en el MD §11 |

## 3. Simulación de escritorio ejecutada (estimación, no medición)

Método (spec §3.6): proyección `segundos = palabras × 60 / ppm` para 120, 130 y 150 ppm sobre los conteos del manifiesto D-61 §5. La corrida por Python fue denegada (§1), así que el script simple se ejecutó en el runtime de código disponible (JavaScript), con los conteos §5 `:62` y el reparto §3 como entrada; no hubo reconteo independiente del texto por Python en esta corrida, así que mandan los conteos de D-61 §5 y se declara la discrepancia de vía. Salida literal completa:

```text
conteos por lamina (D-61 s5 :62): 1 41 · 2 101 · 3 92 · 4 88 · 5 106 · 6 83 · 7 96 · 8 98 · 9 94 · 10 92 · 11 106 · 12 104 · 13 80 · 14 60 · 15 45
total palabras: 1286
@120 total 643.0 s
@120 Oscar Eduardo Carrillo Bautista: 209.5 s
@120 Juan Alonso Esteban Pajuelo Chipana: 138.5 s
@120 Sebastian Francisco Egusquiza Jimenez: 97.0 s
@120 Sebastian Alejandro Alegria Quispe: 93.0 s
@120 Yaxon Paul Calle Castillo: 105.0 s
@120 S2 (101 palabras): 50.5 s
@120 S11 (106 palabras): 53.0 s
@120 S15 (45 palabras): 22.5 s
@130 total 593.5 s
@130 Oscar Eduardo Carrillo Bautista: 193.4 s
@130 Juan Alonso Esteban Pajuelo Chipana: 127.8 s
@130 Sebastian Francisco Egusquiza Jimenez: 89.5 s
@130 Sebastian Alejandro Alegria Quispe: 85.8 s
@130 Yaxon Paul Calle Castillo: 96.9 s
@130 S2 (101 palabras): 46.6 s
@130 S11 (106 palabras): 48.9 s
@130 S15 (45 palabras): 20.8 s
@150 total 514.4 s
@150 Oscar Eduardo Carrillo Bautista: 167.6 s
@150 Juan Alonso Esteban Pajuelo Chipana: 110.8 s
@150 Sebastian Francisco Egusquiza Jimenez: 77.6 s
@150 Sebastian Alejandro Alegria Quispe: 74.4 s
@150 Yaxon Paul Calle Castillo: 84.0 s
@150 S2 (101 palabras): 40.4 s
@150 S11 (106 palabras): 42.4 s
@150 S15 (45 palabras): 18.0 s
```

Coincide con las anclas de la spec §3.6 dentro de ±0,1 s: totales **643,0 / 593,5 / 514,4 s**; controles S2 (50,5/46,6/40,4), S11 @130 = 48,9, S15 @130 = 20,8. Lectura: estimación solo de palabras, excluye pausas; a 130 ppm quedan 6,5 s antes de pausas. Nunca es medición.

## 4. Barridos sobre el documento principal (conteos)

Barridos ejecutados con búsqueda literal (grep) sobre `D-64-plan-ensayos-cronometrados.md` en esta corrida (sin shell para Python, §1), tras depositar el MD:

- Cifras ancla presentes: `1286` y los tres totales `643,0` / `593,5` / `514,4` en §8 (y 1286 en §§2/10); la serie presupuesta suma 600 s en §4.2 y en ambas hojas (§5).
- Nombres de los 5 presentes en forma completa (p. ej. Oscar Eduardo Carrillo Bautista ×25 líneas, por las dos hojas de registro); cada lámina con un único orador y pausas S4/S7/S9/S11/S13 declaradas.
- Cautelas obligatorias presentes solo en contexto de cautela/no-recorte (§§4.3, 7, 9.3, 10): hipótesis S2, «aún no medidas» S4, 27,75 supuesta S7, 106/111 y Done 0 S8, HU-44/HU-45/E-03/`chat_messages` S11, 0/7 y residuales S12, C1–C3 S13.
- Afirmaciones prohibidas: `se ensayó ×0`, `video existe ×0`, `PDF depositado ×0`, `demo en vivo funcionando ×0`, `bot en vivo ×0` (se usa «asistente en vivo» solo negado: «Sin afirmar asistente en vivo»); `ensayo realizado ×1` solo negado («No se afirma ningún ensayo realizado en esta corrida»).
- Secretos ×0: la búsqueda de términos de credencial, de correo personal y del valor demo en el MD principal devolvió sin coincidencias; la credencial solo se refiere, sin valor.

## 5. Fuentes por pieza — qué se hizo si faltaba algo

Sin faltantes: D-61, D-62, D-60 (manifiesto y JSON) y el plan de acción existen y se leyeron. La única vía sustituida es la de ejecución (§1/§3). El PPTX de D-60 no se abrió ni se modificó por shell en esta corrida (denegado); se remitió al manifiesto D-61 §1 para la discrepancia.

## 6. Cierre y regeneración (literales)

- JSON: solo la entrada D-64 (`estado`→`hecho`, `falta`→`""`, `donde` honesto del §6.6 de la spec); `contenido`, `dependeDe` y `destino` intactos; D-71 sin tocar.
- Regeneración en orden, comandos simples separados: `python build.py` → literal `Generado: index.html`; después `python entregables/generar-entregables.py` → literal `OK: 44 fichas + README.md (42 completados, 1 iniciados, 1 pendientes)`. Ficha e `index.html` nunca editados a mano. Corroboración de la simulación por la vía de contingencia `python -c` → literal `1286` / `120 643.0` / `130 593.5` / `150 514.4`. DEC-150 se anexa solo por las denegaciones de ruta/Python directo de §1, ejecutada la contingencia sin afirmar lo denegado como ejecutado en esa vía.
- Decisiones anexadas al final de `docs/decisiones.md` sin reescribir DEC-001..145: DEC-146, DEC-147, DEC-148, DEC-149 y DEC-150 (condicional aplicada por la denegación literal de §1).
