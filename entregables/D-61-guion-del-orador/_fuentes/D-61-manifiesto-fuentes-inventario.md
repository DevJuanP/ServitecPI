# D-61 — Manifiesto de fuentes e inventario

## 1. Sondas literales (esta corrida)

- Rama constatada: `On branch entregable/D-61-guion-del-orador / nothing to commit, working tree clean` (comando simple `git status`, ejecutado en esta corrida).
- Denegación constatada: el comando simple `git branch --show-current` devolvió literalmente `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}`. No se afirma como ejecutado; la rama quedó constatada con `git status` (arriba), comando simple alternativo que sí se ejecutó. Esta denegación activa DEC-145 (§6 de la spec).
- Reapertura del PPTX en solo lectura: `python -c "import pptx; print(pptx.__version__)"` → literal `1.0.2`. Reapertura con `Presentation(r'entregables/D-60-ppt-de-sustentacion/D-60-ppt-de-sustentacion.pptx')` → literal `slides 15`. El PPTX **no** se modificó en esta corrida (sin guardado alguno sobre él).
- Títulos extraídos de las cajas de texto (las láminas usan layout en blanco sin placeholder de título, por eso `shapes.title` devuelve vacío; el título es la primera caja de texto): 1 SERVITEC — Plataforma web de comercio y asesoría técnica; 2 Problema: atención fragmentada, sin repositorio central; 3 Propuesta: tres piezas integradas; alcance hasta prototipo en pruebas; 4 Objetivos SMART: metas a la semana 7, aún no medidas; 5 Arquitectura en tres capas: portal, panel y API; 6 Datos y API: 9 entidades y 29 operaciones; 7 Planificación: 45 historias / 111 puntos en 4 sprints; 8 Estado real: código 106/111, Done estricto 0; 9 Portal público: catálogo documentado en captura estática; 10 Panel de administración: catálogo e inventario (captura estática); 11 Asistente IA: diseño integrado, sin afirmarlo en vivo; 12 Pruebas, seguridad y CI: bloqueos y residuales abiertos; 13 Conclusiones C1–C3: avance integrado, sin cierre verificado; 14 Recomendaciones R1–R3: cerrar esquema, secreto JWT y CI; 15 Cierre: prototipo documentado, pendientes declarados — preguntas. Coinciden con el mapa del manifiesto D-60 §3.
- Notas embebidas extraídas (literales de inicio): S1 `Tiempo: 20 s (inicio acum. 0:00)`, S2 `50 s (0:20)`, S3 `40 s (1:10)`, S4 `40 s (1:50)`, S5 `50 s (2:30)`, S6 `40 s (3:20)`, S7 `45 s (4:00)`, S8 `50 s (4:45)`, S9 `40 s (5:35)`, S10 `40 s (6:15)`, S11 `45 s (6:55)`, S12 `50 s (7:45)`, S13 `40 s (8:35)`, S14 `30 s (9:20)`, S15 `20 s (9:50)`.

### Inconsistencia de inicios de D-60 declarada (no se corrige el binario)

Los segundos por lámina de D-60 suman 600 s, pero los «inicio acum.» de las notas desde S12 **no** son la serie aritmética de esos segundos:

| Lámina | Inicio en la nota D-60 (reapertura literal) | Inicio aritmético según segundos D-60 (usado en D-61) | Diferencia |
|---|---|---|---|
| S12 | 7:45 | 7:40 | +5 s en la nota |
| S13 | 8:35 | 8:30 | +5 s en la nota |
| S14 | 9:20 | 9:10 | +10 s en la nota |
| S15 | 9:50 | 9:40 | +10 s en la nota |

Con los inicios de nota, el cierre sería 10:10, no 10:00. D-61 usa en todos sus encabezados la **serie aritmética** (0:00, 0:20, 1:10, 1:50, 2:30, 3:20, 4:00, 4:45, 5:35, 6:15, 6:55, 7:40, 8:30, 9:10, 9:40), cuyos tramos suman exactamente 600 s. El `.pptx` de D-60 no fue editado.

## 2. Fuentes usadas (sin copiar párrafos de D-70)

- Títulos, segundos, transiciones e imágenes: manifiesto D-60 (`entregables/D-60-ppt-de-sustentacion/_fuentes/D-60-manifiesto-fuentes-inventario.md` §3–§4) y reapertura del PPTX (§1 arriba).
- Contenido de lo que se dice: `entregables/D-70-informe-consolidado/D-70-informe-consolidado-fuente.md` por los rangos del mapa D-60: equipo `:11`, advertencia `:46`, intro `:65-75`, §1.1 `:85-99`, §2.1 `:132-150`, §2.2 `:156,160`, §2.3–2.4 `:162-176`, §2.5 `:182-188`, §3.1 `:194-216`, §3.2 `:218-236`, §3.3 `:238-243`, §3.4 `:245-270`, Cierre C1–C3 `:291-301` y R1–R3 `:303-311`. Todos los rangos se localizaron en el archivo leído; no hubo rango no localizado.
- Nombres y carriles: equipo literal de D-70 `:11` leído en esta corrida: `Juan Alonso Esteban Pajuelo Chipana · Oscar Eduardo Carrillo Bautista · Yaxon Paul Calle Castillo · Sebastian Francisco Egusquiza Jimenez · Sebastian Alejandro Alegria Quispe`; carriles y titular Oscar de `plan-de-accion.md:12-14,32-36,117`.
- Contingencia: D-62 §5.5 (`entregables/D-62-video-de-respaldo/D-62-guion-video-respaldo.md:76-81`), adaptada sin video (frase literal de la spec §4 en S11).
- Ritmo 130 ppm: fuentes web de la spec §2 (Estudio Express; TrainMyVoice; Titulema), presupuesto de planificación, no medición.

## 3. Mapa lámina → título / segundos / inicio / palabras / orador

| S# | Título exacto D-60 | Orador | Segundos (inicio aritmético) | Presupuesto palabras @130 ppm |
|---|---|---|---|---|
| S1 | SERVITEC — Plataforma web de comercio y asesoría técnica | Oscar Eduardo Carrillo Bautista | 20 (0:00) | ~43 |
| S2 | Problema: atención fragmentada, sin repositorio central | Oscar Eduardo Carrillo Bautista | 50 (0:20) | ~108 |
| S3 | Propuesta: tres piezas integradas; alcance hasta prototipo en pruebas | Oscar Eduardo Carrillo Bautista | 40 (1:10) | ~87 |
| S4 | Objetivos SMART: metas a la semana 7, aún no medidas | Juan Alonso Esteban Pajuelo Chipana | 40 (1:50) | ~87 |
| S5 | Arquitectura en tres capas: portal, panel y API | Juan Alonso Esteban Pajuelo Chipana | 50 (2:30) | ~108 |
| S6 | Datos y API: 9 entidades y 29 operaciones | Juan Alonso Esteban Pajuelo Chipana | 40 (3:20) | ~87 |
| S7 | Planificación: 45 historias / 111 puntos en 4 sprints | Sebastian Francisco Egusquiza Jimenez | 45 (4:00) | ~98 |
| S8 | Estado real: código 106/111, Done estricto 0 | Sebastian Francisco Egusquiza Jimenez | 50 (4:45) | ~108 |
| S9 | Portal público: catálogo documentado en captura estática | Sebastian Alejandro Alegria Quispe | 40 (5:35) | ~87 |
| S10 | Panel de administración: catálogo e inventario (captura estática) | Sebastian Alejandro Alegria Quispe | 40 (6:15) | ~87 |
| S11 | Asistente IA: diseño integrado, sin afirmarlo en vivo | Yaxon Paul Calle Castillo | 45 (6:55) | ~98 |
| S12 | Pruebas, seguridad y CI: bloqueos y residuales abiertos | Yaxon Paul Calle Castillo | 50 (7:40) | ~108 |
| S13 | Conclusiones C1–C3: avance integrado, sin cierre verificado | Oscar Eduardo Carrillo Bautista | 40 (8:30) | ~87 |
| S14 | Recomendaciones R1–R3: cerrar esquema, secreto JWT y CI | Oscar Eduardo Carrillo Bautista | 30 (9:10) | ~65 |
| S15 | Cierre: prototipo documentado, pendientes declarados — preguntas | Oscar Eduardo Carrillo Bautista | 20 (9:40) | ~43 |

Tramos: Oscar S1–S3 = 110 s (0:00–1:50); Juan S4–S6 = 130 s (1:50–4:00); Sebastian F. S7–S8 = 95 s (4:00–5:35); Sebastian A. S9–S10 = 80 s (5:35–6:55); Yaxon S11–S12 = 95 s (6:55–8:30); Oscar S13–S15 = 90 s (8:30–10:00). Total 600 s.

## 4. Método de conteo (declarado)

Conteo ejecutado con script simple de un comando (`python -c`): por bloque S1…S15 se suman las palabras (tokens separados por espacios) del párrafo tras `**Texto a decir:**` y de la línea tras `**Transición:**`. Excluidos: encabezados, línea de responsable, marcas de pausa, señalamiento/cautela como campos, notas al pie `> Fuente:` y el recuadro de contingencia de S11. Las cautelas obligatorias están integradas dentro del «Texto a decir» (en voz alta), no solo en el campo Cautela. Tolerancia: ±10 % por lámina frente al presupuesto @130 ppm y total entre 1.200 y 1.400 palabras.

## 5. Conteos ejecutados

Conteo ejecutado con script simple `python -c` (método §4) sobre el guion depositado. Salida literal por lámina (palabras habladas = Texto a decir + Transición):

`1 41 · 2 101 · 3 92 · 4 88 · 5 106 · 6 83 · 7 96 · 8 98 · 9 94 · 10 92 · 11 106 · 12 104 · 13 80 · 14 60 · 15 45`

| S# | Presupuesto @130 ppm | Contadas | ¿Dentro de ±10 %? |
|---|---|---|---|
| S1 | 43 | 41 | Sí (38,7–47,3) |
| S2 | 108 | 101 | Sí (97,2–118,8) |
| S3 | 87 | 92 | Sí (78,3–95,7) |
| S4 | 87 | 88 | Sí |
| S5 | 108 | 106 | Sí |
| S6 | 87 | 83 | Sí |
| S7 | 98 | 96 | Sí (88,2–107,8) |
| S8 | 108 | 98 | Sí (97,2–118,8) tras ajuste de su texto |
| S9 | 87 | 94 | Sí (78,3–95,7) tras ajuste de su texto |
| S10 | 87 | 92 | Sí |
| S11 | 98 | 106 | Sí (88,2–107,8) tras ajuste de su texto |
| S12 | 108 | 104 | Sí |
| S13 | 87 | 80 | Sí |
| S14 | 65 | 60 | Sí (58,5–71,5) |
| S15 | 43 | 45 | Sí |

Total literal del script: `total 1286` (dentro de 1.200–1.400). Por orador: Oscar Eduardo Carrillo Bautista 41+101+92+80+60+45 = **419**; Juan Alonso Esteban Pajuelo Chipana 88+106+83 = **277**; Sebastian Francisco Egusquiza Jimenez 96+98 = **194**; Sebastian Alejandro Alegria Quispe 94+92 = **186**; Yaxon Paul Calle Castillo 106+104 = **210**. Suma: 419+277+194+186+210 = 1.286.

## 6. Barridos ejecutados

Barrido ejecutado con `python -c` (conteos por subcadena y por palabra `\b`, más contextos de 40 caracteres) sobre `D-61-guion-orador.md`:

- (a) Segundos: por orador Oscar 110+90 = 200, Juan 130, Sebastian F. 95, Sebastian A. 80, Yaxon 95; total 200+130+95+80+95 = **600 s**. Por tramo según §3 del manifiesto; ningún orador >240 s ni <80 s.
- (b) Términos sensibles (conteos literales, todos en negación/cautela, ninguno en afirmativo): `en vivo ×10` (intro «no se afirma bot ni demo en vivo», S9 «no evidencia ejecución en vivo», S10 «tampoco prueba ejecución en vivo», transiciones S10/S11 «no como corrida en vivo», título S11 «sin afirmarlo en vivo», S11 «no hay capturas del bot ni video» / «no ejecutado en vivo» y contingencia condicional «si… no respondiera»); `video ×3` («no existe video del recorrido», «ni video» en S11 texto y cautela); `\bCI\b ×4` (títulos S12/S14, «CI propuesto no instalado», «instalar CI» en futuro en la cautela de S14); `pruebas ×8` sin «verdes» ni «aprobadas» en afirmativo; `conforme ×0`, `conformidad ×3` («sin conformidad afirmada», «≠ conformidad», «ni conformidad que la evidencia… no sostiene»); `producción ×4` («ni en producción», «sin despliegue a producción ni pagos reales»); `Done ×5` (título S8, «Done estricto es 0», «HU-44 consta No Done», «≠ Done»); `SMART ×1` solo en el título S4 con «aún no medidas». Secretos: `password ×0`, `contraseña ×0`, `@gmail ×0`, `@servitec.pe ×0` (sin correos ni credenciales en el guion). Ninguna frase afirma acuerdo de equipo ni ensayos realizados: la intro dice «propuesta de reparto para ensayar… no un acuerdo constatado ni un ensayo realizado».
- (c) Cifras (conteos de subcadena en todo el guion, incluidos títulos/notas): `0/7 ×2` (S12 texto y título-cautela), `27,75 ×2` (S7 texto y cautela), `9 entidades ×3` y `29 operaciones ×3` (título S6, texto S6 y cautela), `106/111 ×1` en título S8 más `106 ×2` y `111 ×5` totales. Sin cifras ajenas a D-70/D-60 en el texto a decir.
- (d) Responsables: los 5 nombres exactos presentes (conteos: Oscar Eduardo Carrillo Bautista ×7, Juan Alonso Esteban Pajuelo Chipana ×4, Sebastian Francisco Egusquiza Jimenez ×3, Sebastian Alejandro Alegria Quispe ×3, Yaxon Paul Calle Castillo ×3, incluidos intro/equipo y líneas de responsable); cada bloque S1…S15 con un único responsable. Pausas `[Pausa — cambio de orador]` ×5 (S4, S7, S9, S11, S13). Señalamiento ×3, solo S5 (Figura 1), S9 (Figura 2) y S10 (Figura 5).
- (e) Cautelas en voz alta dentro del «Texto a decir»: S2 hipótesis/no medición; S4 «aún no medidas»; S7 referencia supuesta y hito relativo; S8 106/111 con Done estricto 0 y ceremonias como registro; S11 HU-44 No Done, HU-45 Parcial, E-03 vigente, `chat_messages` ausente bloquea I-05, D-53 sin capturas ni video (recreada, no observada) y D-54 no ejecutado en vivo; S12 0/7 sin veredictos, seguridad solo por lectura con residuales, CI propuesto no instalado, sin producción ni pagos reales; S13 C1–C3 sin cierre verificado. Contingencia S11 literal de la spec §4, sin prometer video.

## 7. Cierre y regeneración

- JSON: solo la entrada D-61 (`estado`→`hecho`, `falta`→`""`, `donde` con alcance real y corrección del «cuatro» a 5 integrantes); `contenido`, `dependeDe` y `destino` intactos.
- Regeneración en orden, comandos simples separados: `python build.py` → literal `Generado: index.html`; después `python entregables/generar-entregables.py` → literal `OK: 44 fichas + README.md (41 completados, 1 iniciados, 2 pendientes)`. Ficha e `index.html` nunca editados a mano.
- Decisiones anexadas al final de `docs/decisiones.md` tras DEC-140, sin reescribir historial (DEC-001..140 intactas): DEC-141, DEC-142, DEC-143, DEC-144 y DEC-145 (condicional aplicada por la denegación literal de §1).
