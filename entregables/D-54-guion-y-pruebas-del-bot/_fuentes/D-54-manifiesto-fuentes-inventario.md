# D-54 — Manifiesto de fuentes e inventario

- **Entregable:** D-54 — Guión y pruebas del bot.
- **Destino:** `entregables/D-54-guion-y-pruebas-del-bot/`.
- **Archivo principal:** `D-54-guion-pruebas-bot.md` (slug reducido; la ficha generada homónima conserva el slug completo).
- **Dependencia formal:** D-50 (`hecho`, `data-entregables.json:461-476`). D-51, D-52, D-53 y D-33 son fuentes de contraste/oráculo ya depositadas.
- **Pin normativo N1 (solo remisión futura, sin checkout):** `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, remitido por D-51/D-53.
- **Fecha de la corrida:** 2026-12-10.
- **Método:** relectura de archivos depositados en ServitecPI por ruta:línea; sin checkout/fetch, sin levantar servicios, sin tests, sin copiar código/prompts/migraciones del monorepo.

## 1. Verificación inicial de rama y árbol

- Comando simple `git status --porcelain=v1 -b` → `## entregable/D-54-guion-y-pruebas-del-bot` (rama correcta, sin líneas de cambios: árbol limpio al inicio).
- Glob inicial de la carpeta: `entregables/D-54-guion-y-pruebas-del-bot/` contenía únicamente la ficha generada `D-54-guion-y-pruebas-del-bot.md`.
- Sin denegaciones de shell en esta corrida (ver §7-§8 tras la regeneración).

## 2. Inventario de fuentes por ruta:línea

| Fuente | Piezas usadas | Uso en D-54 |
|---|---|---|
| `data-entregables.json:523-537` | D-54: `contenido` «Diálogos de ejemplo, casos límite y resultado esperado.», `donde` «No existe.», `falta` «Documentar diez diálogos incluyendo casos sin coincidencia.», `dependeDe: [D-50]` | Veredicto de cobertura y cierre |
| `data-entregables.json:461-476` | D-50 `hecho` | Dependencia satisfecha |
| `AGENTS.md:7-16,20-25,33-37` | Carpeta por entregable, JSON primero, regeneración, no Watson, datos demo | Formato y cierre |
| `entregables/D-50-diseno-del-asistente/D-50-diseno-asistente.md:36` | Convención `{entidad:valor}` | Texto limpio vs. literal con llaves |
| `D-50-diseno-asistente.md:38-53` | I-01 y 8 enunciados | G-06, G-09 intento 1 |
| `D-50-diseno-asistente.md:55-74` | I-02 y 12 enunciados | G-01 a G-04, G-09 intento 2 |
| `D-50-diseno-asistente.md:63,68,69` | I-02 enunciados 1, 6 y 7 | G-03 (variante), G-02, G-01 |
| `D-50-diseno-asistente.md:76-91` | I-03 y 8 enunciados; `:89` Monitor | G-07 |
| `D-50-diseno-asistente.md:93-108` | I-04 y 8 enunciados; `:102,103,108` | G-08, cierre G-05 |
| `D-50-diseno-asistente.md:110-125` | I-05 y 8 enunciados; `:118,121,123,124` | G-10 |
| `D-50-diseno-asistente.md:127-142` | I-06 y 8 enunciados; `:135-137` | G-05 |
| `D-50-diseno-asistente.md:144-158` | Tabla global de 11 entidades | Columnas de entidades |
| `D-50-diseno-asistente.md:160-172` | Acciones/ops. D-34 | Endpoint por turno |
| `D-50-diseno-asistente.md:174-185` | Flujo por turnos, slot filling, máx. 2 repreguntas, máx. 3 errores | G-04, G-05 |
| `D-50-diseno-asistente.md:187-198` | E-01 a E-08 | Matrices y oráculos |
| `D-50-diseno-asistente.md:202-212` | HU-39 a HU-45 | Matrices HU |
| `D-50-diseno-asistente.md:214-218` | Interfaces; `:218` D-54 reutiliza enunciados y E-02 | Procedencia de literales |
| `D-50-diseno-asistente.md:220-226` | HU-44 No Done, HU-45 Parcial, `chat_messages` ausente, no operación real | Salvedades |
| `entregables/D-52-json-del-skill/D-52-skill-asistente.json:1-31,32-906` | Esquema `servitec.skill/v1`; intenciones `:32-653`; entidades `:655-806`; E-01..E-08 `:807-864`; reglas `:865-906` (remisión D-54 `:902-905`) | Contraste de literales; no se copia el JSON íntegro |
| `entregables/D-52-json-del-skill/_fuentes/D-52-manifiesto-fuentes-inventario.md:67-81` | Conteos 8/12/8/8/8/8 = 52 por lectura | Conteos constatados |
| `D-52-manifiesto…md:83-87` | `python -m json.tool` denegado en aquella corrida; validación mecánica no ejecutada | No se afirma en D-54 que ese comando corriera sobre D-52 |
| `entregables/D-51-integracion-con-la-api/D-51-integracion-api.md:17-28` | Mapa front↔API, ops. 25-27, sin ruta dedicada de recomendación | Acciones |
| `D-51-integracion-api.md:30-36` | JWT única autoridad (`sub`/`rol`), nunca del cuerpo | Precondiciones de sesión |
| `D-51-integracion-api.md:38-44` | `POST /api/chat/mensaje`, `recomendaciones[]` puede ir vacía | Contrato |
| `D-51-integracion-api.md:69-81` | Tarjetas y estados UI | Respuesta tipo |
| `D-51-integracion-api.md:83-101` | Sin sesión, 401, 403, E-01 `:95`, E-02 diseño objetivo `:101` | G-06, G-09, G-05 |
| `D-51-integracion-api.md:103-108` | Historial; `chat_messages` ausente, persistencia no verificada | G-10 |
| `D-51-integracion-api.md:110-122` | `recomendar()` máx. 4; E-03 no aplicado `:114-120` | G-01 a G-03 |
| `D-51-integracion-api.md:135-145` | Brechas remitidas al monorepo | Procedimiento futuro |
| `D-51-integracion-api.md:147-151,157-167` | Ausencia de corrida en vivo; salvedades | Naturaleza no ejecutada |
| `entregables/D-53-evidencia-de-funcionamiento/D-53-evidencia-funcionamiento.md:11-21` | Salvedades y rótulos | Delimitación |
| `D-53-evidencia-funcionamiento.md:23-34` | Cobertura/naturaleza | Delimitación |
| `D-53-evidencia-funcionamiento.md:70-84` | Hilo único turnos 0-6 | Solo contraste; no se copia la secuencia |
| `D-53-evidencia-funcionamiento.md:86-96` | Procedimiento futuro | Procedimiento §9 de D-54 |
| `D-53-evidencia-funcionamiento.md:98-111` | Trazabilidad | Matrices |
| `entregables/D-53-evidencia-de-funcionamiento/_fuentes/D-53-manifiesto-fuentes-inventario.md:83-84` | DEC-116 libre al cierre de D-53 | Correlativo de decisiones |
| `entregables/D-33-scripts-de-base-de-datos/R__03_seed_catalogo.sql:1-5` | Categorías `laptops`/`pc`/`componentes` | Oráculos |
| `R__03_seed_catalogo.sql:7-22` | Subcategorías (gaming 101, otras 102, monitores 106) | Oráculos |
| `R__03_seed_catalogo.sql:24-90` | Productos | Oráculos por línea |
| `R__03_seed_catalogo.sql:92-95` | Tipos de cita Presencial 1 / Virtual 2 | G-08 |
| `entregables/D-39-plan-de-pruebas/D-39-plan-pruebas.md:31-35` | Casos del asistente fuera de P01-P07 | Delimitación D-39 |
| `D-39-plan-pruebas.md:62-82` | Tabla 17 real y P01-P07 | Delimitación D-39/D-40 |
| `data-entregables.json:417-430` (según spec) | D-40 bloqueado 0/7 | Salvedad |
| `docs/decisiones.md` (DEC-001..115) | Historial; DEC-115 última; DEC-116 libre constatado por grep `DEC-11[3-6]` = solo 113/114/115 | Anexo DEC-116..119 (+120 condicional) |

Web consultada en la planificación (spec §2.1): Crosscheck Team, Conversational AI Design, QAPractices e ISTQB Glossary. Influye en: aserción por turno, propiedades must/must-not cuando no hay literal, oráculo independiente y separación esperado/observado. Desvío declarado en la spec §2.6: sin suite ejecutable ni corridas; aquí solo guion con resultados esperados.

## 3. Conteos constatados

| Conteo | Valor | Fuente |
|---|---:|---|
| Intenciones | **6** (I-01..I-06) | D-50 §4 `:38-142`; D-52 |
| Enunciados D-50/D-52 | **52** (8/12/8/8/8/8) | D-52 manifiesto `:67-81`, recontado por lectura de D-50 §4 en esta corrida |
| Entidades | **11** | D-50 §5 `:144-158` |
| Mensajes de error | **E-01..E-08** (8) | D-50 §8 `:187-198` |
| Diálogos D-54 | **10** (G-01..G-10) | Lista cerrada de la spec §4 |

## 4. Productos del seed usados por diálogo (verificados línea a línea en esta corrida)

Fuente: `R__03_seed_catalogo.sql`. Relectura completa de `:1-95` en esta corrida.

| Diálogo | Producto / dato | Precio (S/) | Stock | Línea `R__03` |
|---|---|---:|---:|---|
| G-01 (elegible ≤700) | Acer Aspire 5 | 700 | 12 | `:32` |
| G-01 (elegible ≤700) | Lenovo IdeaPad 3 | 600 | 6 | `:33` |
| G-01 (enumeración, fuera >700) | Alienware m16 R2 | 1800 | 5 | `:25` |
| G-01 (enumeración, fuera >700) | Asus ROG Strix Scar 18 | 3300 | 0 | `:26` |
| G-01 (enumeración, fuera >700) | Razer Blade 16 | 3500 | 3 | `:27` |
| G-01 (enumeración, fuera >700) | Lenovo Legion Pro 7i Gen 9 | 2299 | 7 | `:28` |
| G-01 (enumeración, fuera >700) | MSI Titan 18 HX AI | 5799 | 2 | `:29` |
| G-01 (enumeración, fuera >700) | Dell XPS 13 | 1200 | 10 | `:30` |
| G-01 (enumeración, fuera >700) | HP Pavilion 15 | 850 | 8 | `:31` |
| G-01 (enumeración, fuera >700) | Apple MacBook Air M2 | 1400 | 4 | `:34` |
| G-02 (único gaming ≤1800) | Alienware m16 R2 | 1800 | 5 | `:25` |
| G-02 (fuera por precio) | Razer Blade 16 | 3500 | 3 | `:27` |
| G-02 (fuera por precio) | Lenovo Legion Pro 7i Gen 9 | 2299 | 7 | `:28` |
| G-02 (fuera por precio) | MSI Titan 18 HX AI | 5799 | 2 | `:29` |
| G-02 (fuera por precio/stock) | Asus ROG Strix Scar 18 | 3300 | 0 | `:26` |
| G-03 (mínimo gaming; ninguna laptop ≤100) | Alienware m16 R2 | 1800 | 5 | `:25` |
| G-03 (mínimo entre todas las laptops) | Lenovo IdeaPad 3 | 600 | 6 | `:33` |
| G-07-T1 (existente) | `Monitor Gamer 24" Full HD 144Hz` | 750 | 8 | `:50` (subcategoría `monitores` id. 106, `:13`) |
| G-07-T2 (presente en seed; no sustituye al ausente) | Apple MacBook Air M2 | 1400 | 4 | `:34` |
| §5.6 de la spec (contexto, no oráculo de diálogo) | Combo Gamer Intel i3 + GTX 1660 | 950 | 9 | `:35` |
| §5.6 de la spec (contexto, no oráculo de diálogo) | PC Oficina Intel i3 | 1200 | 15 | `:45` |
| G-08 (tipos de cita) | Presencial id. 1 / Virtual id. 2 | — | — | `:92-95` |

**Verificación Dell/HP (nota de orquestación):** `:30` = `(6, 'Dell XPS 13', 1200, 10, …, 102)` y `:31` = `(7, 'HP Pavilion 15', 850, 8, …, 102)` — coinciden carácter a carácter con lo previsto; sin discrepancia. Ambas son laptops (categoría 1 vía subcategoría 102 `otras`) fuera del presupuesto de G-01.

**Ausencia verificada:** grep `MacBook Pro 16 M3 Max` en `R__03_seed_catalogo.sql` → sin coincidencias; el término está ausente en `:25-84` (bloque de productos `:24-90`). G-07-T2 lo usa solo como término de prueba ausente, rotulado «entrada de guion D-54», sin precio/stock atribuido.

## 5. Diferencias de alcance (no confundir)

- **D-53:** un solo hilo de turnos 0-6 como recreación para evidencia futura; D-54 no copia su secuencia ni la convierte en batería.
- **D-39/D-40:** batería técnica P01-P07 (login, citas, catálogo, API); D-39 excluye los casos del asistente de su batería (`D-39-plan-pruebas.md:31-35`); D-40 bloqueado 0/7. Nada de eso se afirma ejecutado.
- **D-54:** diez guiones conversacionales G-01..G-10 por intención/riesgo, con resultado **esperado de diseño**; ningún diálogo ejecutado en esta corrida.

## 6. Barrido de secretos y contraseñas

- El manifiesto y el documento principal **no transcriben** la contraseña demo, ningún valor de `DEEPSEEK_API_KEY`/`DEEPSEEK_MODEL`/`DEEPSEEK_URL`/`VITE_API_URL`, ningún JWT ni cabecera `Authorization`: solo nombres de variable/propiedad, según la spec §9.
- Se admite «cuenta demo `@servitec.pe`» como referencia (dato demo visible por diseño, `AGENTS.md`); no aparece correo personal real alguno.
- No se copia código, prompt ni migración del monorepo; no hay `_evidencias/` en D-54.

## 7. Errores literales de herramientas y regeneración

- **Sin denegaciones en esta corrida.** Comandos simples ejecutados uno por uno: `git status --porcelain=v1 -b`, `git diff --stat`, lecturas/grep de fuentes y barridos con `python -c …`, y la regeneración de §8. Ningún comando devolvió denegación ni error que impidiera el inventario.
- DEC-120: **no aplica** (sin contingencia de shell denegada en esta corrida); no se anexa.

## 8. Regeneración de salidas (resultado literal)

Ejecutados en orden, uno por uno, sin denegación:

1. `python build.py` → salida literal: `Generado: index.html`
2. `python entregables/generar-entregables.py` → salida literal: `OK: 44 fichas + README.md (36 completados, 2 iniciados, 6 pendientes)`

La ficha `D-54-guion-y-pruebas-del-bot.md` y `index.html` nunca se editaron a mano; solo se regeneraron. La actualización de este §8 (manifiesto) no altera el JSON D-54 ya cerrado, por lo que no exige una regeneración adicional; las fichas propagadas por la regeneración (si las hay) provienen solo de los scripts.

## 9. Declaración de no ejecución en vivo

Ningún diálogo G-01..G-10 fue ejecutado, observado ni grabado en esta corrida. Todo PASS/FAIL del documento principal es **PASS/FAIL esperado (diseño)**; el veredicto de ejecución queda «no ejecutado». La conducta actual citada proviene solo de la verificación por lectura de D-51.
