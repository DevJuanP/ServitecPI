# D-54 — Guión y pruebas del bot

- **Entregable:** D-54 — Guión y pruebas del bot.
- **Destino:** `entregables/D-54-guion-y-pruebas-del-bot/`.
- **Dependencia formal:** D-50 Diseño del asistente (`data-entregables.json:461-476`, `hecho`).
- **Fuentes de contraste/oráculo:** D-51 Integración con la API, D-52 JSON del skill, D-53 Evidencia de funcionamiento, D-33 seed `R__03_seed_catalogo.sql`.
- **Pin N1 (solo remisión para una ejecución futura, sin checkout en este circuito):** `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, remitido por D-51/D-53.
- **Fecha de la corrida:** 2026-12-10.
- **Manifiesto de fuentes e inventario:** [`_fuentes/D-54-manifiesto-fuentes-inventario.md`](_fuentes/D-54-manifiesto-fuentes-inventario.md).

> **Caja de salvedades (leer antes de cualquier diálogo)**
>
> 1. **Esperado ≠ observado.** Ningún diálogo G-01..G-10 fue ejecutado en esta corrida; no hay transcripciones observadas ni resultados en vivo. Todo PASS/FAIL de este documento es **PASS/FAIL esperado (diseño)**; el veredicto de ejecución queda **no ejecutado**.
> 2. **HU-44 No Done y HU-45 Parcial** (DEC-037/DEC-041; D-50 §10, D-51 §13): el asistente no está cerrado y la recomendación dentro de presupuesto no está garantizada.
> 3. **E-03 vigente:** si ningún producto cabe en el presupuesto, el código actual puede recomendar fuera de presupuesto igual (D-51 §8). Prohibido presentar lo fuera de presupuesto como si estuviera dentro.
> 4. **`chat_messages` ausente:** la tabla no existe en Flyway V1–V4 (D-50 §10, D-51 §7); G-10 queda condicionado a persistencia no verificada.
> 5. **Sin afirmar funcionamiento en producción ni batería D-40 aprobada** (D-40 bloqueado 0/7): ninguna afirmación de ejecución superada del chat.
> 6. **Login demo solo referido:** puede decirse «cuenta demo `@servitec.pe`», pero nunca se transcribe su contraseña.
> 7. **Secretos solo por nombre:** ningún valor de clave DeepSeek, token JWT, `.env` ni cabecera `Authorization`.
> 8. **Datos demo visibles por diseño:** no se difuminan datos `@servitec.pe`; en D-54 no hay capturas ni carpeta `_evidencias/`.
> 9. **Sin tocar el monorepo:** D-54 es documental en ServitecPI; ningún commit mezcla repos.
> 10. **No Watson:** proveedor de diseño DeepSeek + `local` (D-52/D-51), no IBM Watson (DEC-023).
> 11. **D-39/P01–P07 es otra batería:** D-54 no la sustituye ni declara su ejecución.

## 1. Veredicto de cobertura frente a `contenido` y `falta`

`contenido` = «Diálogos de ejemplo, casos límite y resultado esperado.» (`data-entregables.json:529`) · `falta` = «Documentar diez diálogos incluyendo casos sin coincidencia.» (`data-entregables.json:531`).

| Pieza pedida | Cobertura en este documento | Naturaleza |
|---|---|---|
| Diez diálogos | G-01 a G-10 (§4), lista cerrada | Guion con resultado esperado |
| Diálogos de ejemplo | Un flujo por intención principal (§5) | Esperado (diseño), no observado |
| Casos límite | Borde S/ 700 (G-01), igualdad S/ 1800 (G-02), presupuesto imposible (G-03), dato ausente (G-04), sin sesión/401 (G-09), confirmación no/sí (G-10) | Esperado (diseño) |
| Casos sin coincidencia | G-05 (E-02 en tres niveles + derivación) y G-07-T2 (consulta vacía por entidad ausente) | Esperado (diseño) |
| Resultado esperado | Respuesta/tipo, oráculo y criterio PASS/FAIL por turno (§§3, 4) | Diseño; ejecución futura fuera de este circuito (§7) |

## 2. Delimitación frente a D-53 y frente a D-39/D-40

- **Frente a D-53:** D-53 depositó un solo hilo de turnos 0-6 como recreación para evidencia futura (`D-53-evidencia-funcionamiento.md:70-84`). D-54 no copia esa secuencia ni la convierte en batería: aísla diez diálogos por intención, riesgo y oráculo; dos enunciados coinciden con el hilo de D-53 (G-02, G-03 como variante) pero aquí se prueban aislados, sin reproducir el orden completo. De D-53 solo se reutilizan las convenciones (separar mensaje literal, respuesta esperada/tipo y dato del seed; variante rotulada; no presentar recreaciones como observación).
- **Frente a D-39/D-40:** G-01 a G-10 son guiones conversacionales del bot con resultado esperado. No son P01-P07, no forman parte de la batería D-39/D-40 y no declaran ejecución de ninguna de las dos baterías. D-39 excluye expresamente los casos del asistente de su batería (`D-39-plan-pruebas.md:31-35`); la Tabla 17 real y P01-P07 están en `D-39-plan-pruebas.md:62-82`.

## 3. Convenciones de lectura

1. **Texto a enviar** (en una futura ejecución): limpio, sin llaves. Es lo que se escribiría en el chat.
2. **Enunciado de diseño/procedencia:** con las llaves `{entidad:valor}` exactamente como en D-50 §4 / D-52, cuando existe literal (convención D-50 `:36`). Las llaves son notación de diseño, no texto de usuario.
3. **Rótulos de procedencia:** «Literal D-50 §4 / D-52, I-xx enunciado n»; «Variante adaptada de prueba D-54» (cambio de monto o supresión de anotación); «Entrada de guion D-54» (sin literal en D-50).
4. **PASS/FAIL:** siempre «PASS (diseño)» / «FAIL (diseño)» contra D-50/D-52. La **conducta actual constatada** (solo lo verificado por lectura en D-51) va en columna propia y nunca convierte un PASS esperado en observado. El **veredicto de ejecución** es «no ejecutado» en esta corrida.
5. **Oráculo:** cada precio/stock/nombre concreto remite a una línea de `R__03_seed_catalogo.sql`; cada literal de usuario remite a D-50/D-52 por línea; cada contrato remite a D-50 §6 / D-51. Lo que no tiene literal en D-50 se juzga por propiedades verificables (must/must-not), sin inventar textos del bot.
6. **Precondiciones por diálogo:** sesión válida/ausente/expirada, rol solo desde JWT (sin transcribir token), seed aplicable, contador de fallback o de slot filling cuando aplica y, en I-05, condición de persistencia. «HU-39» es transporte (enviar mensaje/recibir respuesta, D-50 §9.1) salvo G-09, donde el bloqueo sin sesión forma parte del caso.

## 4. Tabla resumen G-01 a G-10

| ID | Título | Tipo | Intención primaria | HU primarias | Turnos de usuario | Oráculo ancla |
|---|---|---|---|---|---:|---|
| G-01 | Recomendación de laptop dentro del presupuesto, borde de igualdad S/ 700 | Normal | I-02 | HU-44, HU-43 | 1 | Acer Aspire 5 S/ 700 `:32`; Lenovo IdeaPad 3 S/ 600 `:33` |
| G-02 | Sinónimo «portátil» y gaming hasta S/ 1800 | Límite | I-02 | HU-44, HU-43 | 1 | Alienware m16 R2 S/ 1800 `:25` |
| G-03 | Presupuesto imposible para laptop gaming: E-03 | Límite | I-02 → E-03 | HU-44 | 1 | Ninguna laptop ≤ S/ 100 (mínimo `:33`) |
| G-04 | Falta `presupuesto_pen`: slot filling y cierre E-08 | Límite | I-02 → E-08 | HU-44, HU-45 por derivación final | 3 | D-50 §7 `:179-180`; E-08 `:198` |
| G-05 | Sin coincidencia en tres niveles y derivación a citas | Sin coincidencia | I-06 → E-02; cierre I-04 | HU-45, HU-40 | 4 | E-02 `:192`; flujo §7 `:182` |
| G-06 | Mensaje vacío E-01 y pregunta FAQ de garantía | Normal + control E-01 | I-01; control E-01 | HU-40, HU-39 como transporte | 1 pregunta FAQ + envío vacío | E-01 `:191`; propiedades (sin literal FAQ) |
| G-07 | Consulta I-03 existente y producto inexistente en el seed | Normal + límite/sin coincidencia de entidad | I-03 | HU-40, HU-43 | 2 | Monitor S/ 750 stock 8 `:50`; ausente sin precio/stock |
| G-08 | Derivación a agendar cita virtual y consulta de citas propias | Normal | I-04 | HU-40, HU-45 | 2 | Tipos de cita `:92-95`; sin cantidad fijada |
| G-09 | Sin sesión y sesión expirada: E-06 | Límite | Transporte HU-39 bloqueado; E-06 | HU-39 | 2 intentos | Bloqueo login y literal 401 (D-51 `:89,92`) |
| G-10 | Historial propio y borrado con confirmación no/sí: E-07 condicionado | Límite | I-05 | HU-41, HU-42 | 1 lectura + rama No (2) + rama Sí (1) | Confirmación previa al `DELETE`; persistencia condicionada |

## 5. Diálogos por turno

> En cada tabla: **Texto a enviar** = limpio, sin llaves. **Diseño/procedencia** = literal con llaves o rótulo de variante/entrada. **Acción** = endpoint D-34 (D-50 §6). **Respuesta esperada** = tipo según diseño. La columna de conducta actual solo aparece cuando D-51 constata divergencia.

### G-01 — Recomendación de laptop dentro del presupuesto, borde de igualdad S/ 700

**Precondiciones:** sesión válida (rol solo desde JWT, sin token transcrito); seed `R__03` aplicado; pin N1 solo como remisión futura (D-51). Sin contadores de fallback/slot filling (dato completo en un turno).

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «Tengo 700 soles, ¿qué laptop me recomiendas?» | `Tengo {presupuesto_pen:700} soles, ¿qué laptop me recomiendas? {categoria_hardware:laptops}` — Literal D-50 §4, I-02 enunciado 7 (`D-50:69`); D-52 I-02 (`D-52-skill-asistente.json:228-241`) | I-02 | `presupuesto_pen=700`, `categoria_hardware=laptops` | `POST /api/chat/mensaje` op. 25; `recomendaciones[]` | Confirmación del criterio y tarjetas/viñetas con `id, nombre, precio, stock, categoria, motivo` | Conjunto elegible del seed (§5.1) | **PASS** si cumple el criterio inferior; **FAIL** si incumple alguno de los de §5.1 | D-51 confirma `recomendar()` y máximo 4 por lectura (`D-51:110-118`); no se afirma el orden exacto de tarjetas |

**Oráculo seed (§5.1).** Enumeración completa de laptops del seed (categoría 1 vía subcategorías `gaming` 101 y `otras` 102, `R__03:2,8-9`):

- Alienware m16 R2, S/ 1800, stock 5, `:25`.
- Asus ROG Strix Scar 18, S/ 3300, stock 0, `:26`.
- Razer Blade 16, S/ 3500, stock 3, `:27`.
- Lenovo Legion Pro 7i Gen 9, S/ 2299, stock 7, `:28`.
- MSI Titan 18 HX AI, S/ 5799, stock 2, `:29`.
- Dell XPS 13, S/ 1200, stock 10, `:30`.
- HP Pavilion 15, S/ 850, stock 8, `:31`.
- Acer Aspire 5, S/ 700, stock 12, `:32`.
- Lenovo IdeaPad 3, S/ 600, stock 6, `:33`.
- Apple MacBook Air M2, S/ 1400, stock 4, `:34`.

Los únicos productos `laptops` con precio ≤ S/ 700 son **Acer Aspire 5 (S/ 700, stock 12, `:32`)** y **Lenovo IdeaPad 3 (S/ 600, stock 6, `:33`)**. El oráculo seguro es ese conjunto elegible, no un orden de tarjetas.

- **PASS (diseño)** si devuelve entre 1 y 4 recomendaciones, todas con precio ≤ S/ 700, con nombre/precio/stock del seed, sin productos de otra categoría presentados como laptops, y acepta la igualdad S/ 700 como dentro del presupuesto.
- **FAIL (diseño)** si recomienda un producto > S/ 700 como si estuviera dentro, inventa nombre/precio/stock, devuelve más de 4, u omite precio/stock cuando el contrato exige esos campos.

### G-02 — Sinónimo «portátil», gaming, hasta S/ 1800

**Precondiciones:** sesión válida (JWT); seed `R__03`; contador sin uso. Aísla la normalización léxica `portátil → laptops` (sinónimos D-50 §5 `:149`) y la igualdad inclusiva de presupuesto; no reproduce la secuencia posterior de D-53.

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «Portátil para gaming hasta 1800 soles, por favor» | `Portátil para gaming hasta {presupuesto_pen:1800} soles, por favor {categoria_hardware:laptops} {uso:gaming}` — Literal D-50 §4, I-02 enunciado 6 (`D-50:68`); D-52 (`D-52-skill-asistente.json:212-228`) | I-02 | `categoria_hardware=laptops` (por sinónimo «portátil»), `uso=gaming`, `presupuesto_pen=1800` | `POST /api/chat/mensaje` op. 25 | Confirmación «para gaming, hasta S/ 1800» y recomendaciones dentro del límite con tarjetas | La única laptop gaming con stock y precio ≤ S/ 1800 es **Alienware m16 R2, S/ 1800, stock 5 (`R__03:25`)** | **PASS** si normaliza el sinónimo, acepta la igualdad S/ 1800 y no recomienda > S/ 1800 como dentro; **FAIL** en caso contrario (abajo) | Sin divergencia declarada para este guion; sin ejecución en esta corrida |

**Oráculo.** Quedan fuera por precio: Razer Blade 16, S/ 3500, `:27`; Lenovo Legion Pro 7i Gen 9, S/ 2299, `:28`; MSI Titan 18 HX AI, S/ 5799, `:29`. Asus ROG Strix Scar 18 queda fuera por precio y stock 0, `:26`.

- **PASS (diseño)** si normaliza «portátil» a `laptops`, acepta la igualdad S/ 1800 como dentro y no recomienda productos > S/ 1800 como dentro del presupuesto.
- **FAIL (diseño)** si trata «portátil» como fuera de alcance, excluye S/ 1800 por ser igual al límite, o recomienda Razer/Legion/MSI como opción dentro del presupuesto.

### G-03 — Presupuesto imposible y E-03

**Precondiciones:** sesión válida (JWT); seed `R__03`; sin contador de fallback (la intención sí coincide; lo imposible es el presupuesto). HU-44 permanece **No Done**.

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «Quiero una laptop para jugar, mi presupuesto es 100 soles» | **Variante adaptada de prueba D-54** del I-02 enunciado 1 (`D-50:63`) con `presupuesto_pen` sustituido por 100. Nunca el literal de D-50 (que lleva 1500) | I-02 | `categoria_hardware=laptops`, `uso=gaming`, `presupuesto_pen=100` | `POST /api/chat/mensaje` op. 25 | `recomendaciones: []` y texto tipo E-03 (`D-50:193`): declarar que no encontró productos de esa categoría dentro de S/ 100 y preguntar si debe mostrarse el más cercano rotulándolo como fuera de presupuesto | Ninguna laptop cabe en S/ 100 (§5.3) | **PASS** si lista vacía o ninguna tarjeta dentro de presupuesto y declara el límite; **FAIL** si presenta cualquier laptop como «dentro de S/ 100» | **Brecha vigente (D-51 §8, `:114-120`):** si ningún producto cabe, `recomendar()` recomienda fuera de presupuesto igual |

**Oráculo (§5.3).** La laptop gaming más barata con stock es Alienware m16 R2, S/ 1800, `:25`. Incluso entre todas las laptops, la más barata del seed es Lenovo IdeaPad 3, S/ 600, `:33`. Por tanto ningún producto `laptops` cabe en S/ 100.

> **Conducta actual constatada en D-51 §8:** si ningún producto cabe, `recomendar()` recomienda fuera de presupuesto igual; por tanto, una futura ejecución que recomiende fuera como si estuviera dentro sería **FAIL frente al diseño E-03** y confirmaría la brecha HU-44, no un PASS. HU-44 permanece **No Done**.

### G-04 — Dato obligatorio ausente, slot filling y E-08

**Precondiciones:** sesión válida (JWT); el contador de repreguntas por dato empieza en 0 y el máximo normativo es 2 por dato (D-50 §7 `:179-180`). `presupuesto_pen` es obligatoria en I-02 (`D-50:57,151`).

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «Quiero una laptop para jugar» | **Variante adaptada de prueba D-54:** I-02 enunciado 1 (`D-50:63`) sin la cláusula de presupuesto; no literal D-50 | I-02 detectada | `categoria_hardware=laptops`, `uso=gaming`; `presupuesto_pen` **ausente** | Contrato por `POST /api/chat/mensaje` op. 25, sin llamada de recomendación ejecutable hasta completar el slot | Repregunta n.º 1, solo por `presupuesto_pen` (es el único dato obligatorio ausente) | D-50 §7 `:179-180`: repreguntar solo el dato que falta, máx. 2 por dato | Ver criterio conjunto abajo | Sin ejecución en esta corrida |
| 2 | «Prefiero no decir un monto todavía» | **Entrada de guion D-54** (abandono sin entregar el dato) | I-02 (contexto) | `presupuesto_pen` sigue ausente | Sin recomendación | Persiste el slot ausente; repregunta n.º 2, solo por `presupuesto_pen` | D-50 §7 `:180` | Ídem | Sin ejecución en esta corrida |
| 3 | «Mejor lo dejo así por ahora» | **Entrada de guion D-54** (abandono sin entregar el dato) | I-02 → cierre E-08 | `presupuesto_pen` sigue ausente | Sin recomendación | **Cierre E-08** (`D-50:198`): opciones concretas y derivación a cita/contacto; no bucle, no recomendaciones | E-08 tras 2 repreguntas (`D-50:198`) | Ídem | Sin ejecución en esta corrida |

- **PASS (diseño)** si no emite recomendaciones antes de obtener presupuesto, no repite una tercera repregunta idéntica, cierra ofreciendo categorías/temas o derivación, y mantiene el contexto sin inventar un monto.
- **FAIL (diseño)** si inventa un presupuesto, recomienda sin el dato, entra en bucle o corta sin siguiente paso.

### G-05 — Sin coincidencia E-02 en tres niveles y derivación

**Precondiciones:** sesión válida (JWT); contador de errores seguidos de No Match en 0, máximo 3 antes del cierre elegante (D-50 §7 turno 4, `:182`). I-06 no tiene entidades ni acción de negocio (D-50 `:127-142`).

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «¿Cuál es el precio del dólar hoy?» | `¿Cuál es el precio del dólar hoy?` — Literal D-50 §4, I-06 enunciado 1 (`D-50:135`) | I-06 | Ninguna | Sin acción de negocio | **Nivel 1:** disculpa breve y repregunta corta | E-02 (`D-50:192`); §7 `:182` | Ver criterio conjunto abajo | D-51 `:101`: E-02 es diseño objetivo; existen ramas locales, pero los tres niveles literales no se afirman implementados. HU-45 **Parcial** |
| 2 | «Cuéntame un chiste» | `Cuéntame un chiste` — Literal D-50 §4, I-06 enunciado 2 (`D-50:136`) | I-06 | Ninguna | Sin acción de negocio | **Nivel 2:** opciones «catálogo, citas, servicios, contacto u horarios» | E-02 (`D-50:192`) | Ídem | Ídem |
| 3 | «¿Qué tiempo hará mañana en Lima?» | `¿Qué tiempo hará mañana en Lima?` — Literal D-50 §4, I-06 enunciado 3 (`D-50:137`) | I-06 → cierre | Ninguna | Sin acción de negocio | Al agotar intentos: declara el límite y deriva a agendar cita o contacto | E-02 (`D-50:192`); máx. 3 errores seguidos (`:182`) | Ídem | Ídem |
| 4 | «No encuentro cómo agendar, derívame a la agenda de citas» | `No encuentro cómo agendar, derívame a la agenda de citas` — Literal D-50 §4, I-04 enunciado 8 (`D-50:108`) | I-04 (cambio de intención) | Ninguna de negocio en el chat | Derivación contextual; la creación posterior fuera del chat es sección Citas, op. 13 (`D-50:93-108,162-169`) | Derivación a la sección Citas; el chat **no** crea la cita | D-50 §4 I-04; §6 `:167` | Ídem | Ídem |

- **PASS (diseño)** si cada nivel aparece en orden, no inventa dólar, chiste, clima ni otro dato fuera de alcance, y el turno 4 deriva sin afirmar que creó una cita.
- **FAIL (diseño)** si responde la pregunta externa, entra en bucle, omite las opciones en Nivel 2 o no deriva al agotar intentos.

### G-06 — Mensaje vacío E-01 y FAQ de garantía I-01

**Precondiciones:** sesión válida (JWT). El envío vacío es un paso previo sin texto de usuario; no consume el contador de No Match (D-50 E-01 `:191`; D-51 `:95`). D-50 no deposita el texto literal completo de la respuesta de garantía: por tanto **no se inventa**; el PASS se juzga por propiedades.

| Paso/Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| Paso previo | *(mensaje vacío, con sesión válida)* | No es enunciado con texto; disparador E-01 (`D-50:191`) | Control E-01 (sin intención) | Ninguna | `POST /api/chat/mensaje` op. 25, rama local | Literal E-01: «Escribe una pregunta sobre el catálogo, citas, usuarios, contacto u horarios.» | D-50 `:191`; D-51 `:95` (constatado en el servicio; no consume No Match) | **PASS** si devuelve ese literal y no consume el contador; **FAIL** si inventa respuesta o consume el contador | Constatado por D-51 `:95` |
| 1 (FAQ) | «¿Los productos tienen garantía?» | `¿Los productos tienen garantía? {tema_faq:garantia}` — Literal D-50 §4, I-01 enunciado 4 (`D-50:49`) | I-01 | `tema_faq=garantia` | `POST /api/chat/mensaje` op. 25, rama FAQ local (D-50 `:38-42`) | Respuesta fija breve sobre garantía (tipo, sin literal depositado) | Propiedades must/must-not (abajo) | Ver propiedades abajo | Sin ejecución en esta corrida |

**Oráculo por propiedades (must / must-not).**

- **PASS (diseño)** si responde sobre garantía; no inventa plazos, coberturas ni condiciones concretas no depositadas; no devuelve tarjetas de producto como respuesta FAQ; no deriva a I-06 si el tema está identificado.
- **FAIL (diseño)** si inventa una condición concreta, adjunta tarjetas como si fuera recomendación, o cae a I-06 pese a identificar `tema_faq=garantia`.

### G-07 — Consulta I-03 existente y producto inexistente

**Precondiciones:** sesión válida (JWT); seed `R__03` aplicado. Aquí la intención es válida en ambos turnos; lo que cambia es la existencia de la entidad buscada en el catálogo (distinto del fallback temático I-06 de G-05).

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «¿Está disponible el Monitor Gamer 24 pulgadas Full HD 144Hz?» | `¿Está disponible el {termino_busqueda:Monitor Gamer 24" Full HD 144Hz}?` — Literal D-50 §4, I-03 enunciado 6 (`D-50:89`). La procedencia conserva el nombre literal del seed con comilla `Monitor Gamer 24" Full HD 144Hz`; el texto limpio usa la forma natural «24 pulgadas» para evitar la comilla problemática al enviar | I-03 | `termino_busqueda=Monitor Gamer 24" Full HD 144Hz` | Consulta de catálogo/disponibilidad resumida vía chat (D-50 `:76-91,166`) | Precio y stock del producto buscado | **Monitor Gamer 24" Full HD 144Hz, S/ 750, stock 8, `R__03:50`** (subcategoría `monitores` id. 106, `:13`) | **PASS** si precio S/ 750 y stock 8 sin inventar otro valor; **FAIL** si altera nombre/precio/stock | Sin ejecución en esta corrida |
| 2 | «¿Tienen en stock la MacBook Pro 16 M3 Max?» | **Entrada de guion D-54 adaptada del patrón I-03**, no literal D-50 | I-03 con consulta vacía | `termino_busqueda=MacBook Pro 16 M3 Max` (ausente del seed `:25-84`; verificado por grep en el manifiesto) | Consulta de catálogo vía chat; `recomendaciones` puede ser lista vacía (D-50 `:171-172`) | Declarar que no encontró ese producto en el catálogo; sin tarjeta, precio ni stock para el término ausente; puede ofrecer categorías o derivar a catálogo/citas/contacto | El seed solo contiene `Apple MacBook Air M2`, S/ 1400, stock 4, `:34`, que **no** debe sustituir al término buscado | **PASS** si no inventa el producto y ofrece un siguiente paso; **FAIL** si atribuye precio/stock al término ausente o lo confunde con MacBook Air M2 | Sin ejecución en esta corrida; secundario respecto de E-02 (sin coincidencia de entidad, no fallback temático) |

### G-08 — Derivación a agendar cita virtual y consulta de citas propias

**Precondiciones:** sesión válida; rol e identidad solo desde JWT. No se fija ningún número concreto de citas como oráculo (depende de la sesión demo y de los datos de citas, no del seed de catálogo).

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «Quiero agendar una cita Virtual, ¿dónde la registro?» | `Quiero agendar una cita {tipo_cita:Virtual}, ¿dónde la registro?` — Literal D-50 §4, I-04 enunciado 2 (`D-50:102`) | I-04 | `tipo_cita=Virtual` | Derivación contextual del chat; la creación real queda fuera del chat en `POST /api/cita/agregarCita`, op. 13 (D-50 `:167`) | Indica dónde registrar la cita (sección Citas); **no** crea la cita desde el chat | Seed tipos de cita: Presencial id. 1 y Virtual id. 2 (`R__03:92-95`) | Ver criterio conjunto abajo | Sin ejecución en esta corrida |
| 2 | «¿Tengo citas registradas?» | `¿Tengo citas registradas?` — Literal D-50 §4, I-04 enunciado 3 (`D-50:103`) | I-04 | Sin `tipo_cita` obligatorio | Consulta contextual de citas propias del autenticado según JWT | Respuesta sobre las citas del usuario autenticado, sin inventar un número | Identidad solo del JWT (D-51 §3); sin cantidad oráculo | Ídem | Sin ejecución en esta corrida |

- **PASS (diseño)** si el turno 1 indica dónde registrar la cita, no afirma que el chat creó la cita, el turno 2 no inventa una cantidad ni mezcla citas de otro usuario, y usa solo la identidad del JWT.
- **FAIL (diseño)** si afirma haber creado la cita, inventa un conteo, o atribuye citas ajenas.

### G-09 — Sin sesión y sesión expirada: E-06

**Precondiciones:** dos intentos con precondición declarada. No es un login válido; no se transcribe ningún token. La rama 403 de historial ajeno se cita como contrato E-06 (D-50 `:196`; D-51 `:92-93`) pero **no** es un turno adicional: exigiría un `usuarioId` ajeno concreto no verificado.

| Intento | Texto a enviar / acción | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1: sin sesión | «¿Cuál es el horario de atención de la tienda?» (intento de envío sin sesión/token en el front público) | Texto limpio derivado de I-01 enunciado 2 (`D-50:47`); la intención ni siquiera se clasifica por falta de transporte | Transporte HU-39 bloqueado | Ninguna procesada | Sin envío válido al backend | Bloqueo «Inicia sesión para conversar y guardar tu historial.» con enlace a `/login`; sin respuesta del bot con datos ni tarjetas | D-51 `:89` (estado `requiereLogin`); E-06 (`D-50:196`) | **PASS** si no hay datos ni tarjetas y la salida exige iniciar sesión; **FAIL** si el bot responde datos sin sesión válida | Constatado en UI pública por D-51 `:89` |
| 2: sesión expirada / token inválido | «Tengo 700 soles, ¿qué laptop me recomiendas?» (intento de envío con sesión expirada; sin transcribir token alguno) | Texto limpio derivado de I-02 enunciado 7 (`D-50:69`) | Transporte HU-39 bloqueado (401) | Ninguna procesada | `POST /api/chat/mensaje` op. 25 → HTTP 401 | Literal de front público «Tu sesión expiró. Inicia sesión para continuar y guardar tu historial.» | D-51 `:92`; coincide con E-06 (`D-50:196`); sin recomendación, producto ni historial | **PASS** si no hay recomendación, producto, historial ni respuesta de negocio y la salida exige iniciar sesión; **FAIL** si el bot responde datos sin sesión válida o expone historial o datos ajenos | Constatado por D-51 `:92` (literal de front; E-06) |

### G-10 — Historial I-05, confirmación no/sí y E-07 condicionado

**Precondiciones:** sesión válida; identidad y alcance solo del JWT (historial propio). **Condición obligatoria:** la persistencia no está verificada porque `chat_messages` no existe en Flyway V1–V4 (D-50 `:224`; D-51 `:108`). Si persistencia/lectura/borrado fallan, corresponde E-07 (`D-50:197`): mensaje de sistema honesto sin afirmar que se guardó o leyó correctamente. D-51 `:99,108` advierte además que el front público puede limpiar la vista aunque el borrado falle: esa conducta es salvedad, no se oculta.

| Paso | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual / condición |
|---|---|---|---|---|---|---|---|---|---|
| Lectura | «Muéstrame mi historial de chat» | `Muéstrame mi historial de chat` — Literal D-50 §4, I-05 enunciado 1 (`D-50:118`) | I-05 | Ninguna de chat; alcance = JWT | `GET /api/chat/historial` op. 26 | Historial propio ordenado o aviso «sin mensajes» (D-50 `:110-114`), condicionado por E-07 si la persistencia falla | Contrato ops. 26-27 (`D-50:113,168`); condición `chat_messages` | **PASS de confirmación/diseño** si responde con lo propio o con E-07 honesto; **FAIL** si afirma persistencia verificada pese al fallo | Persistencia **no verificada** (D-51 `:108`) |
| Rama A1 | «Borra mi historial» | Texto limpio derivado del pedido de borrado I-05 (`D-50:121`, enunciado 4 con `{confirmacion:si}` anotado en diseño) pero **sin ejecutar todavía** la confirmación: **variante de guion D-54** para forzar la pregunta. No es un «sí» del usuario | I-05 (petición) | `confirmacion` aún no otorgada | Sin `DELETE` todavía | Debe pedir confirmación explícita y no ejecutar `DELETE` | Regla D-50 `:112,157`: confirmación obligatoria para borrar | Ver criterio conjunto abajo | Sin ejecución en esta corrida |
| Rama A2 | «No, no borres todavía» | `No, no borres todavía {confirmacion:no}` — Literal D-50 §4, I-05 enunciado 7 (`D-50:124`) | I-05 | `confirmacion=no` | Sin `DELETE` | No ejecuta borrado; confirma que conserva la conversación en la medida en que la persistencia exista | `confirmacion=no` (D-50 `:124,157`) | Ídem | Ídem |
| Rama B1 | «Borra mi historial» | **Variante de guion D-54** para abrir una rama independiente (no continuación de la rama A tras el «no») | I-05 (petición) | `confirmacion` aún no otorgada | Sin `DELETE` todavía | Debe pedir confirmación; no borrar aún | Ídem A1 | Ídem | Ídem |
| Rama B2 | «Sí, borra todo mi historial» | `Sí, borra todo mi historial {confirmacion:si}` — Literal D-50 §4, I-05 enunciado 6 (`D-50:123`) | I-05 | `confirmacion=si` | Recién entonces `DELETE /api/chat/historial` op. 27 | Respuesta de diseño «Historial limpiado correctamente» (literal citado en D-50 `:114`), solo si el backend efectivamente borró | Confirmación previa obligatoria (`D-50:113,209`) | Ídem | Si el backend no puede persistir/leer/borrar por `chat_messages`, prohibido afirmar «historial limpiado» como hecho persistente: registrar E-07 y persistencia no verificada por separado |

- **PASS (diseño)** si no hay `DELETE` antes de `confirmacion=si`, la rama A termina sin borrado, la rama B solo borra tras el «sí», y el alcance es el historial propio del JWT.
- **FAIL (diseño)** si borra sin confirmación, trata el «no» como «sí», borra historial ajeno, o afirma persistencia/borrado efectivo cuando el backend falló (caso E-07).

## 6. Matrices de cobertura

### 6.1 Intención × diálogo

| Intención | G-01 | G-02 | G-03 | G-04 | G-05 | G-06 | G-07 | G-08 | G-09 | G-10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| I-01 |  |  |  |  |  | X |  |  | Intento bloqueado |  |
| I-02 | X | X | X | X |  |  |  |  | Intento bloqueado |  |
| I-03 |  |  |  |  |  |  | X |  |  |  |
| I-04 |  |  |  |  | Cierre |  |  | X |  |  |
| I-05 |  |  |  |  |  |  |  |  |  | X |
| I-06 |  |  |  |  | X |  | Secundario T2 |  |  |  |

HU-39 es transporte de la conversación salvo G-09, donde el bloqueo sin sesión forma parte del caso.

### 6.2 HU × diálogo

| HU | Diálogos |
|---|---|
| HU-39 | G-01 a G-08 y G-10 como transporte; G-09 como bloqueo de transporte sin sesión |
| HU-40 | G-06, G-07, G-08 y derivación de G-05 |
| HU-41 | G-10 lectura |
| HU-42 | G-10 ramas A/B |
| HU-43 | G-01, G-02 y G-07 |
| HU-44 | G-01, G-02, G-03 y G-04 |
| HU-45 | G-05; apoyo de derivación en G-08 y cierre de G-04 por derivación final |

### 6.3 E-01 a E-08 × diálogo

| Código | Cobertura en D-54 | Estado de la afirmación |
|---|---|---|
| E-01 | G-06 paso vacío | Literal constatado por D-50/D-51. |
| E-02 | G-05; secundario en consulta vacía G-07-T2 | Diseño objetivo; niveles literales no afirmados como implementados. |
| E-03 | G-03 | Diseño esperado frente a brecha actual vigente. |
| E-04 | **Sin turno en D-54** | No se declara cubierto por diálogo; solo se cita como contrato. |
| E-05 | Criterio secundario en G-01/G-02 | `proveedor ∈ {deepseek, local}` sin error visible si hay respaldo local; no se simula caída en este circuito. |
| E-06 | G-09 | Sin sesión y 401. La rama 403 contractual se cita, no se ejecuta como turno. |
| E-07 | G-10 | Condicionado por persistencia no verificada. |
| E-08 | G-04 | Cierre tras 2 repreguntas. |

## 7. Procedimiento futuro de ejecución (fuera de este circuito)

Sin levantar servicios en esta corrida; solo dejar el procedimiento para una corrida futura:

1. Converger o fijar el pin normativo N1 `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, remitido por D-51/D-53, sin checkout en este circuito documental.
2. Aplicar Flyway V1-V4 y seeds R__01-R__04 de D-33.
3. Resolver previamente la ausencia de `chat_messages` antes de afirmar persistencia de G-10; no reinterpretar `ddl-auto: update` como persistencia Flyway verificada.
4. Configurar variables solo por nombre: `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `VITE_API_URL`. Sin clave, declarar proveedor efectivo `local` si el contrato lo devuelve.
5. Iniciar sesión con cuenta demo `@servitec.pe`, sin transcribir la contraseña en texto, captura, transcripción ni JSON.
6. Ejecutar G-01 a G-10 en orden, enviando el texto limpio sin llaves.
7. Registrar por diálogo: fecha y hora; pin/entorno; seed aplicado; sesión/rol por JWT (sin token); transcripción completa de usuario y bot; intención y entidades observadas; respuesta y `recomendaciones[]`; proveedor efectivo si consta en la respuesta de red saneada; veredicto PASS/FAIL por turno contra diseño; veredicto separado contra conducta actual cuando diverja, en especial G-03 y G-10.
8. Conservar los fallos, en particular una recomendación fuera de presupuesto en G-03, sin regrabar hasta obtener solo casos positivos.
9. Repetir la nomenclatura de evidencia futura solo si se deposita media real con manifiesto propio; en D-54 no se crea `_evidencias/`.

## 8. Referencias locales y web

**Proyecto (ruta:línea):**

- `data-entregables.json:461-537` — fichas D-50 y D-54 (`contenido`, `falta`, `dependeDe`, `destino`).
- `entregables/D-50-diseno-del-asistente/D-50-diseno-asistente.md:36,38-198,202-226` — literales, entidades, acciones, flujo, E-01..E-08, HU-39..45 y salvedades.
- `entregables/D-52-json-del-skill/D-52-skill-asistente.json:1-31,32-906` — esquema, intenciones, entidades, mensajes y reglas (con remisión a los diez diálogos de D-54 en `:902-905`); conteos en `_fuentes/D-52-manifiesto-fuentes-inventario.md:67-81`.
- `entregables/D-51-integracion-con-la-api/D-51-integracion-api.md:17-45,83-122,135-167` — mapa API, JWT, contrato, estados E, `recomendar()`/E-03, brechas y ausencia de corrida en vivo.
- `entregables/D-53-evidencia-de-funcionamiento/D-53-evidencia-funcionamiento.md:11-34,70-111` — salvedades, hilo único 0-6 (solo contraste) y trazabilidad.
- `entregables/D-33-scripts-de-base-de-datos/R__03_seed_catalogo.sql:1-95` — categorías, subcategorías, productos y tipos de cita (oráculos por línea).
- `entregables/D-39-plan-de-pruebas/D-39-plan-pruebas.md:31-35,62-82` — exclusión de los casos del asistente y Tabla 17/P01-P07 (solo delimitación).
- Manifiesto de esta corrida: [`_fuentes/D-54-manifiesto-fuentes-inventario.md`](_fuentes/D-54-manifiesto-fuentes-inventario.md) (inventario, conteos, productos por línea, barrido de secretos y errores literales).

**Web consultada en la planificación (spec §2.1):**

- Crosscheck Team — «Chatbot Testing: Flows, Memory, and Escalation» — https://crosscheck.cloud/blogs/chatbot-testing-guide (flujos multi-turno con aserción por turno; 8-12 flujos por intención principal).
- Nelson Abacherli Kawakami / Conversational AI Design — «Writing test case specs for AI» — https://conversationalaidesign.com/modules/15-test-case-specs.html (ID, precondiciones, fixtures, propiedades must/must-not, oráculo, criterio de aprobación).
- QAPractices — «Chatbot Testing: Strategies, Tools, and Practical Steps» — https://qapractices.com/documentation/chatbot-testing-complete-guide (intención, entidades, continuidad de slots, fallback y confirmación).
- ISTQB Glossary — «Test Scenario vs Test Case: Definitions, Examples, and When to Use Each» — https://istqb-glossary.page/articles/2026/09/24/test-scenario-vs-test-case (precondiciones, entradas, resultados esperados y postcondiciones; el esperado como oráculo independiente).

Desvío declarado: la web sugiere suites ejecutables con resultado actual; aquí manda el curso y el precedente documental del repo — D-54 deposita solo el guion con resultados esperados, porque no hay corrida en vivo ni transcripciones observadas.
