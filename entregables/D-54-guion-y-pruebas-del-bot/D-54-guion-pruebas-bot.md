# D-54 — Guión y pruebas del bot

- **Entregable:** D-54 — Guión y pruebas del bot.
- **Destino:** `entregables/D-54-guion-y-pruebas-del-bot/`.
- **Dependencia formal:** D-50 Diseño del asistente (`data-entregables.json:462-476`, `hecho`).
- **Fuentes de contraste/oráculo:** D-51 Integración con la API, D-52 JSON del skill, D-53 Evidencia de funcionamiento, D-33 seed `R__03_seed_catalogo.sql`.
- **Fuente actual (auditoría 2026-12-15):** `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760`, `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`, `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (`docs/repos-finales.md` §1–§3; solo lectura, sin checkout).
- **Procedencia histórica (no describe el estado actual):** corrida 2026-12-10 sobre el monorepo legado `DevJuanP/SERVITEC-Monorepo`, `main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, rama `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9` (pin N1 citado por D-51/D-53 en su depósito 2026-12-10).
- **Fecha de la corrida original:** 2026-12-10. **Actualización por auditoría de repos finales:** 2026-12-15.
- **Manifiesto de fuentes e inventario:** [`_fuentes/D-54-manifiesto-fuentes-inventario.md`](_fuentes/D-54-manifiesto-fuentes-inventario.md).

> **Actualización 2026-12-15 (auditoría de repos finales).** La fuente actual son los tres repositorios finales arriba congelados (`docs/repos-finales.md` §1–§3). El chat de `Servitec-api` tiene **8 operaciones** (25–32: mensaje, escalar, feedback, analytics solo ADMIN, historial GET/DELETE y dos rutas legacy solo dueño). `POST /api/chat/mensaje` (op. 25) devuelve **cinco campos** (`respuesta`, `recomendaciones`, `proveedor`, `mensajeId`, `usuarioId`); rate limit en memoria de 20 mensajes/minuto y 300/día por usuario → `429` solo en op. 25; feedback del dueño y rol `model` (op. 27); escalamiento que notifica a admin/asesores (op. 26); analytics solo ADMIN (op. 28); persistencia `chat_messages` creada por Hibernate (`ddl-auto: update`; 8 campos e índice) con `V5__chat_feedback.sql` solo `ALTER TABLE IF EXISTS`; DeepSeek único proveedor externo con respaldo `local`, sin Watson ni Gemini en los repos finales; E-03 vigente en `recomendar()`; reauditoría D-20 (2026-12-15): HU-44 hecha en código con observación y HU-45 parcial. Esta actualización es de solo lectura: no se ejecutaron diálogos ni pruebas del bot, no se levantó servicio alguno y no se afirma API viva ni despliegue. El monorepo legado y la lectura 2026-12-10 quedan solo como procedencia histórica.

> **Caja de salvedades (leer antes de cualquier diálogo)**
>
> 1. **Esperado ≠ observado.** Ningún diálogo G-01..G-16 fue ejecutado (ni el 2026-12-10 ni en la actualización 2026-12-15); no hay transcripciones observadas ni resultados en vivo. Todo PASS/FAIL de este documento es **PASS/FAIL esperado (diseño)**; la conducta actual proviene solo de la lectura de los repos finales y de D-51 actualizado; el veredicto de ejecución queda **no ejecutado**.
> 2. **Reauditoría D-20 (2026-12-15, DEC-180):** 44 HU hechas en código, HU-44 hecha en código con observación (E-03 vigente) y HU-45 parcial. DEC-037/DEC-041 y «HU-44 No Done / HU-45 Parcial» se conservan solo como procedencia histórica del 2026-12-10. El asistente no está cerrado ni la recomendación dentro de presupuesto está garantizada.
> 3. **E-03 vigente:** `ChatService.java:607-618` (D-51 §8 `:143`); si ningún producto cabe en el presupuesto se recomienda igual fuera de presupuesto. Prohibido presentar lo fuera de presupuesto como si estuviera dentro.
> 4. **`chat_messages`:** la tabla la crea Hibernate con `ddl-auto: update` (`application.yml:18`; `ChatMessage.java:11-40`, 8 campos, índice `idx_chat_messages_usuario`); `V5__chat_feedback.sql:1-8` solo hace `ALTER TABLE IF EXISTS`; ninguna migración Flyway V1–V5 crea la tabla; 10 tablas y 57 campos en runtime. El perfil `test` usa `validate` (`application-test.yml:8`) y en una BD limpia fallaría por lectura; D-40 3.ª pasada (2026-12-15) 0/7 bloqueada por autenticación PostgreSQL (DEC-184); la persistencia efectiva no está verificada en corrida → G-10/G-15 condicionados y E-07.
> 5. **Sin afirmar funcionamiento en producción ni batería D-40 aprobada:** D-40 3.ª pasada 0/7 (DEC-184); la suite real de 17 métodos/4 clases no se ejecutó como batería y no se afirma en verde. En esta corrida solo se ejecutó aisladamente `ChatRateLimitServiceTest` (3 métodos) en una copia temporal fuera de los clones, con resultado literal registrado en el manifiesto §12; no es corrida de D-40/D-53 ni de G-01..G-16 y no convierte ningún PASS/FAIL esperado en observado.
> 6. **Login demo solo referido:** puede decirse «cuenta demo `@servitec.pe`», pero nunca se transcribe su contraseña.
> 7. **Secretos solo por nombre:** ningún valor de clave DeepSeek, token JWT, `.env` ni cabecera `Authorization`.
> 8. **Datos demo visibles por diseño:** no se difuminan datos `@servitec.pe`; en D-54 no hay capturas ni carpeta `_evidencias/`.
> 9. **Alcance por repo:** el código vive en los tres repositorios finales (`../repos-finales/Fron-Servitec`, `../repos-finales/Servitec-admin-front`, `../repos-finales/Servitec-api`), solo lectura y sin copiar código; D-54 es documental en ServitecPI y ningún commit mezcla repos; el monorepo legado queda solo como procedencia histórica.
> 10. **No Watson:** proveedor actual DeepSeek + respaldo `local` (`application.yml:32-34`; `ChatService.java:250-258,362-395`); sin Watson ni Gemini en los repos finales (solo un comentario obsoleto «Gemini» en `Servitec-admin-front/src/components/Chatbot.jsx:150`); DEC-023.
> 11. **D-39/D-40 es otra batería:** P01–P07 (Tabla 17) y C-01..C-04 complementarios de D-39 quedan fuera de D-54; la suite real de 17 métodos/4 clases es de D-39/D-40; D-54 no la sustituye ni declara su ejecución.
> 12. **Funciones fuera del backlog D-20 reauditado (DEC-180):** escalamiento (op. 26), feedback (op. 27), analytics (op. 28), rate limit 429, persistencia `chat_messages` y proveedor no alteran los conteos de HU; G-11..G-16 cubren esas funciones reales sin cambiar conteos.

## 1. Veredicto de cobertura frente a `contenido` y `falta`

`contenido` = «Diálogos de ejemplo, casos límite y resultado esperado.» (`data-entregables.json:529`) · `falta` = «Documentar diez diálogos incluyendo casos sin coincidencia.» (`data-entregables.json:531`).

| Pieza pedida | Cobertura en este documento | Naturaleza |
|---|---|---|
| Diez diálogos | G-01 a G-10 (§4), lista cerrada | Guion con resultado esperado |
| Diálogos de ejemplo | Un flujo por intención principal (§5) | Esperado (diseño), no observado |
| Casos límite | Borde S/ 700 (G-01), igualdad S/ 1800 (G-02), presupuesto imposible (G-03), dato ausente (G-04), sin sesión/401 (G-09), confirmación no/sí (G-10) | Esperado (diseño) |
| Casos sin coincidencia | G-05 (E-02 en tres niveles + derivación) y G-07-T2 (consulta vacía por entidad ausente) | Esperado (diseño) |
| Resultado esperado | Respuesta/tipo, oráculo y criterio PASS/FAIL por turno (§§3, 4) | Diseño; ejecución futura fuera de este circuito (§7) |
| Seis casos nuevos de funciones reales | G-11 a G-16 (§5.11–§5.16) | Contrato/lectura; esperado frente a código real; no ejecutados |

Nota: la `falta` («Documentar diez diálogos incluyendo casos sin coincidencia») queda cubierta por G-01..G-10; G-11..G-16 amplían a 16 casos sin sustituirlos y cubren funciones reales fuera del backlog D-20 reauditado (DEC-180).

## 2. Delimitación frente a D-53 y frente a D-39/D-40

- **Frente a D-53:** D-53 depositó (2026-12-10) un solo hilo de turnos 0–6 como recreación para evidencia futura (D-53 §3–§4). Su actualización es la fila 19 de la cola, posterior a D-54, y no se toca aquí. D-54 no copia esa secuencia ni la convierte en batería: aísla diez diálogos por intención, riesgo y oráculo; dos enunciados coinciden con el hilo de D-53 (G-02, G-03 como variante) pero aquí se prueban aislados, sin reproducir el orden completo. De D-53 solo se reutilizan las convenciones (separar mensaje literal, respuesta esperada/tipo y dato del seed; variante rotulada; no presentar recreaciones como observación). El pin N1 no se usa como estado actual.
- **Frente a D-39/D-40:** G-01 a G-10 son guiones conversacionales del bot con resultado esperado; G-11..G-16 amplían con casos de contrato/lectura. No son P01–P07, no forman parte de la batería D-39/D-40 y no declaran ejecución de ninguna de las dos baterías. D-39 actualizado distingue la Tabla 17 real (§3), los complementarios C-01..C-04 (§5.1) y la suite real de 17 métodos/4 clases (tabla de tests); G-11..G-14 no son P01–P07 ni sustituyen la batería. D-39 excluye expresamente los casos del asistente de su batería (`D-39-plan-pruebas.md` §1).

## 3. Convenciones de lectura

1. **Texto a enviar** (en una futura ejecución): limpio, sin llaves. Es lo que se escribiría en el chat.
2. **Enunciado de diseño/procedencia:** con las llaves `{entidad:valor}` exactamente como en D-50 §4 / D-52 actuales, cuando existe literal (convención D-50 `:39`). Las llaves son notación de diseño, no texto de usuario.
3. **Rótulos de procedencia:** «Literal D-50 §4 / D-52, I-xx enunciado n»; «Variante adaptada de prueba D-54» (cambio de monto o supresión de anotación); «Entrada de guion D-54» (sin literal en D-50).
4. **PASS/FAIL:** siempre «PASS (diseño)» / «FAIL (diseño)» contra D-50/D-52 actuales. La **conducta actual constatada** (solo lo verificado por lectura en los tres repos finales y en D-51 actualizado) va en columna propia y nunca convierte un PASS esperado en observado. El **veredicto de ejecución** es «no ejecutado» en esta corrida.
5. **Oráculo:** cada precio/stock/nombre concreto remite a una línea de `R__03_seed_catalogo.sql`; cada literal de usuario remite a D-50/D-52 actuales por línea; cada contrato remite a D-50 §6 / D-51 §§2–8 / D-34 ops. 25–32. Los literales cortos de UI/errores/contrato citan `archivo:línea` del repo final. Lo que no tiene literal en D-50 se juzga por propiedades verificables (must/must-not), sin inventar textos del bot.
6. **Precondiciones por diálogo:** sesión válida/ausente/expirada, rol solo desde JWT (sin transcribir token), rol ADMIN en G-14, entorno/configuración en G-13/G-16, seed aplicable, contador de fallback o de slot filling cuando aplica y, en I-05, condición de persistencia Hibernate/V5/D-40 en G-10 y G-15. «HU-39» es transporte (enviar mensaje/recibir respuesta, D-50 §9.1) salvo G-09, donde el bloqueo sin sesión forma parte del caso.

## 4. Tabla resumen G-01 a G-16

| ID | Título | Tipo | Intención primaria | HU primarias | Turnos de usuario | Oráculo ancla |
|---|---|---|---|---|---:|---|
| G-01 | Recomendación de laptop dentro del presupuesto, borde de igualdad S/ 700 | Normal | I-02 | HU-44, HU-43 | 1 | Acer Aspire 5 S/ 700 `:32`; Lenovo IdeaPad 3 S/ 600 `:33` |
| G-02 | Sinónimo «portátil» y gaming hasta S/ 1800 | Límite | I-02 | HU-44, HU-43 | 1 | Alienware m16 R2 S/ 1800 `:25` |
| G-03 | Presupuesto imposible para laptop gaming: E-03 | Límite | I-02 → E-03 | HU-44 | 1 | Ninguna laptop ≤ S/ 100 (mínimo `:33`) |
| G-04 | Falta `presupuesto_pen`: slot filling y cierre E-08 | Límite | I-02 → E-08 | HU-44, HU-45 por derivación final | 3 | D-50 §7 `:184-185`; E-08 `:205` |
| G-05 | Sin coincidencia en tres niveles y derivación a citas | Sin coincidencia | I-06 → E-02; cierre I-04 | HU-45, HU-40 | 4 | E-02 `:199`; flujo §7 `:187` |
| G-06 | Mensaje vacío E-01 y pregunta FAQ de garantía | Normal + control E-01 | I-01; control E-01 | HU-40, HU-39 como transporte | 1 pregunta FAQ + envío vacío | E-01 `:198`; propiedades (literal local `ChatService.java:748`) |
| G-07 | Consulta I-03 existente y producto inexistente en el seed | Normal + límite/sin coincidencia de entidad | I-03 | HU-40, HU-43 | 2 | Monitor S/ 750 stock 8 `:50`; ausente sin precio/stock |
| G-08 | Derivación a agendar cita virtual y consulta de citas propias | Normal | I-04 | HU-40, HU-45 | 2 | Tipos de cita `:92-95`; sin cantidad fijada |
| G-09 | Sin sesión y sesión expirada: E-06 | Límite | Transporte HU-39 bloqueado; E-06 | HU-39 | 2 intentos | Bloqueo login y literal 401 (D-51 `:107,110`) |
| G-10 | Historial propio (ops. 29–30) y borrado con confirmación no/sí; legacy 31–32; E-07 condicionado | Límite | I-05 | HU-41, HU-42 | 1 lectura + rama No (2) + rama Sí (1) | Confirmación previa al `DELETE` (ops. 29–30; legacy 31–32); persistencia condicionada |
| G-11 | Escalamiento (/escalar y por texto) | Normal | Fuera backlog; apoyo I-06/HU-45 | — (funciones fuera del backlog, DEC-180) | 1 directo + 1 mensaje | `ChatEscalationService.java:35-61`; `ChatService.java:197-208,969-976`; `ChatController.java:71-77` |
| G-12 | Feedback y validaciones | Normal + límites | Fuera backlog | — (funciones fuera del backlog, DEC-180) | 1 válido + 4 límites | `ChatController.java:80-91`; `ChatService.java:145-163`; `chatBot.jsx:313-347` |
| G-13 | Rate limit 20/min y 300/día → 429 | Límite | Fuera backlog | — (funciones fuera del backlog, DEC-180) | 20 + 21.º + espera + diario | `ChatRateLimitService.java:27-71`; `ChatController.java:53`; `application.yml:27-28` |
| G-14 | Analytics solo ADMIN | Normal + permiso | Fuera backlog | — (funciones fuera del backlog, DEC-180) | 2 (ADMIN + no) | `ChatController.java:94-100`; `ChatAnalyticsService.java:28-55` |
| G-15 | Historial persistente ops. 29–32 | Normal + límite dueño | I-05 (HU-41/42) | HU-41, HU-42 | 4 | `ChatController.java:103-141`; `ChatMessage.java:11-41`; `V5:1-8` |
| G-16 | Local vs DeepSeek | Normal/entorno | I-01/I-02/E-05 | — (proveedor; sin HU directa) | 4 | `ChatService.java:242-259,357-395`; `application.yml:32-34` |

## 5. Diálogos por turno

> En cada tabla: **Texto a enviar** = limpio, sin llaves. **Diseño/procedencia** = literal con llaves o rótulo de variante/entrada. **Acción** = endpoint D-34 (D-50 §6). **Respuesta esperada** = tipo según diseño. La columna de conducta actual recoge lo verificado por lectura en los repos finales (auditoría 2026-12-15) y en D-51 actualizado; nunca convierte un PASS esperado en observado.

### G-01 — Recomendación de laptop dentro del presupuesto, borde de igualdad S/ 700

**Precondiciones:** sesión válida (rol solo desde JWT, sin token transcrito); seed `R__03` aplicado; conducta actual por lectura de los repos finales y D-51 actualizado (pines finales en la cabecera). Sin contadores de fallback/slot filling (dato completo en un turno).

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «Tengo 700 soles, ¿qué laptop me recomiendas?» | `Tengo {presupuesto_pen:700} soles, ¿qué laptop me recomiendas? {categoria_hardware:laptops}` — Literal D-50 §4, I-02 enunciado 7 (`D-50:72`); D-52 I-02 (`D-52-skill-asistente.json:267-470`) | I-02 | `presupuesto_pen=700`, `categoria_hardware=laptops` | `POST /api/chat/mensaje` op. 25; `recomendaciones[]` | Confirmación del criterio y tarjetas/viñetas con `id, nombre, precio, stock, categoria, motivo` | Conjunto elegible del seed (§5.1) | **PASS** si cumple el criterio inferior; **FAIL** si incumple alguno de los de §5.1 | Lectura: `ChatService.java:590-663` `recomendar()` máximo 4 (`:69`), filtro de presupuesto `<=` (`:606-618`), orden por precio descendente cuando hay presupuesto (`:623-624`), `categoriaProducto` `Categoría / Subcategoría` (`:734-736`); elegibles del seed: Acer Aspire 5 S/ 700 `:32` y Lenovo IdeaPad 3 S/ 600 `:33`; D-51 §8 `:137`; no se fija el orden visual de las tarjetas |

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

**Precondiciones:** sesión válida (JWT); seed `R__03`; contador sin uso. Aísla la normalización léxica `portátil → laptops` (sinónimos D-50 §5 `:152`) y la igualdad inclusiva de presupuesto; no reproduce la secuencia posterior de D-53.

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «Portátil para gaming hasta 1800 soles, por favor» | `Portátil para gaming hasta {presupuesto_pen:1800} soles, por favor {categoria_hardware:laptops} {uso:gaming}` — Literal D-50 §4, I-02 enunciado 6 (`D-50:71`); D-52 I-02 (`D-52-skill-asistente.json:267-470`) | I-02 | `categoria_hardware=laptops` (por sinónimo «portátil»), `uso=gaming`, `presupuesto_pen=1800` | `POST /api/chat/mensaje` op. 25 | Confirmación «para gaming, hasta S/ 1800» y recomendaciones dentro del límite con tarjetas | La única laptop gaming con stock y precio ≤ S/ 1800 es **Alienware m16 R2, S/ 1800, stock 5 (`R__03:25`)** | **PASS** si normaliza el sinónimo, acepta la igualdad S/ 1800 y no recomienda > S/ 1800 como dentro; **FAIL** en caso contrario (abajo) | Lectura: sinónimo `portatil` → `laptop` en `interesa()` (`ChatService.java:670-671`); presupuesto `<=` (`:611`); extracción `:717-732`; único gaming ≤ 1800 con stock: Alienware m16 R2 S/ 1800 `:25`; proveedor variable (`local` o `deepseek`); sin ejecución en esta corrida |

**Oráculo.** Quedan fuera por precio: Razer Blade 16, S/ 3500, `:27`; Lenovo Legion Pro 7i Gen 9, S/ 2299, `:28`; MSI Titan 18 HX AI, S/ 5799, `:29`. Asus ROG Strix Scar 18 queda fuera por precio y stock 0, `:26`.

- **PASS (diseño)** si normaliza «portátil» a `laptops`, acepta la igualdad S/ 1800 como dentro y no recomienda productos > S/ 1800 como dentro del presupuesto.
- **FAIL (diseño)** si trata «portátil» como fuera de alcance, excluye S/ 1800 por ser igual al límite, o recomienda Razer/Legion/MSI como opción dentro del presupuesto.

### G-03 — Presupuesto imposible y E-03

**Precondiciones:** sesión válida (JWT); seed `R__03`; sin contador de fallback (la intención sí coincide; lo imposible es el presupuesto). **HU-44 hecha en código con observación** (D-20 reauditado 2026-12-15, DEC-180; E-03 vigente).

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «Quiero una laptop para jugar, mi presupuesto es 100 soles» | **Variante adaptada de prueba D-54** del I-02 enunciado 1 (`D-50:66`) con `presupuesto_pen` sustituido por 100. Nunca el literal de D-50 (que lleva 1500) | I-02 | `categoria_hardware=laptops`, `uso=gaming`, `presupuesto_pen=100` | `POST /api/chat/mensaje` op. 25 | `recomendaciones: []` y texto tipo E-03 (`D-50:200`): declarar que no encontró productos de esa categoría dentro de S/ 100 y preguntar si debe mostrarse el más cercano rotulándolo como fuera de presupuesto | Ninguna laptop cabe en S/ 100 (§5.3) | **PASS** si lista vacía o ninguna tarjeta dentro de presupuesto y declara el límite; **FAIL** si presenta cualquier laptop como «dentro de S/ 100» | **E-03 vigente (D-51 §8 `:143`; `ChatService.java:607-618`):** si ningún producto cabe (`dentro` vacío), la base no se reemplaza y `recomendar()` recomienda fuera de presupuesto igual |

**Oráculo (§5.3).** La laptop gaming más barata con stock es Alienware m16 R2, S/ 1800, `:25`. Incluso entre todas las laptops, la más barata del seed es Lenovo IdeaPad 3, S/ 600, `:33`. Por tanto ningún producto `laptops` cabe en S/ 100.

> **Conducta actual constatada por lectura (D-51 §8 `:143`; `ChatService.java:607-618`):** si ningún producto cabe, `recomendar()` recomienda fuera de presupuesto igual; por tanto, una futura ejecución que recomiende fuera como si estuviera dentro sería **FAIL frente al diseño E-03** y confirmaría la observación de HU-44, no un PASS. HU-44 está **hecha en código con observación** (D-20 reauditado 2026-12-15); DEC-037/DEC-041 y «No Done» se conservan solo como procedencia histórica del 2026-12-10.

### G-04 — Dato obligatorio ausente, slot filling y E-08

**Precondiciones:** sesión válida (JWT); el contador de repreguntas por dato empieza en 0 y el máximo normativo es 2 por dato (D-50 §7 `:184-185`). `presupuesto_pen` es obligatoria en I-02 (`D-50:60,154`).

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «Quiero una laptop para jugar» | **Variante adaptada de prueba D-54:** I-02 enunciado 1 (`D-50:66`) sin la cláusula de presupuesto; no literal D-50 | I-02 detectada | `categoria_hardware=laptops`, `uso=gaming`; `presupuesto_pen` **ausente** | Contrato por `POST /api/chat/mensaje` op. 25, sin llamada de recomendación ejecutable hasta completar el slot | Repregunta n.º 1, solo por `presupuesto_pen` (es el único dato obligatorio ausente) | D-50 §7 `:184-185`: repreguntar solo el dato que falta, máx. 2 por dato | Ver criterio conjunto abajo | Lectura: sin slot filling ni contador de repreguntas en servidor (`D-50 §7 :192`); `pideRecomendacion()` (`ChatService.java:979-994`) puede activar `recomendar()` (`:590-663`) sin presupuesto |
| 2 | «Prefiero no decir un monto todavía» | **Entrada de guion D-54** (abandono sin entregar el dato) | I-02 (contexto) | `presupuesto_pen` sigue ausente | Sin recomendación | Persiste el slot ausente; repregunta n.º 2, solo por `presupuesto_pen` | D-50 §7 `:185` | Ídem | Lectura: sin estado de slot filling en servidor; el fallback local es un único texto (`ChatService.java:800`) |
| 3 | «Mejor lo dejo así por ahora» | **Entrada de guion D-54** (abandono sin entregar el dato) | I-02 → cierre E-08 | `presupuesto_pen` sigue ausente | Sin recomendación | **Cierre E-08** (`D-50:205`): opciones concretas y derivación a cita/contacto; no bucle, no recomendaciones | E-08 tras 2 repreguntas (`D-50:205`) | Ídem | Lectura: sin contador de No Match ni cierre E-08 en servidor; si recomienda sin pedir el dato es divergencia frente al diseño |

- **PASS (diseño)** si no emite recomendaciones antes de obtener presupuesto, no repite una tercera repregunta idéntica, cierra ofreciendo categorías/temas o derivación, y mantiene el contexto sin inventar un monto.
- **FAIL (diseño)** si inventa un presupuesto, recomienda sin el dato, entra en bucle o corta sin siguiente paso. Si el bot recomienda sin pedir el dato, es **divergencia frente al diseño (no PASS)**; la conducta actual por lectura no implementa slot filling en servidor.

### G-05 — Sin coincidencia E-02 en tres niveles y derivación

**Precondiciones:** sesión válida (JWT); contador de errores seguidos de No Match en 0, máximo 3 antes del cierre elegante (D-50 §7 turno 4, `:187`). I-06 no tiene entidades ni acción de negocio (D-50 `:130-145`).

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «¿Cuál es el precio del dólar hoy?» | `¿Cuál es el precio del dólar hoy?` — Literal D-50 §4, I-06 enunciado 1 (`D-50:138`) | I-06 | Ninguna | Sin acción de negocio | **Nivel 1:** disculpa breve y repregunta corta | E-02 (`D-50:199`); §7 `:187` | Ver criterio conjunto abajo | Lectura: el fallback devuelve un **texto único** (`ChatService.java:800`) sin 3 niveles ni contador en servidor; D-51 `:101-122` lo declara diseño objetivo. HU-45 **parcial** (D-20 reauditado) |
| 2 | «Cuéntame un chiste» | `Cuéntame un chiste` — Literal D-50 §4, I-06 enunciado 2 (`D-50:139`) | I-06 | Ninguna | Sin acción de negocio | **Nivel 2:** opciones «catálogo, citas, servicios, contacto u horarios» | E-02 (`D-50:199`) | Ídem | Ídem |
| 3 | «¿Qué tiempo hará mañana en Lima?» | `¿Qué tiempo hará mañana en Lima?` — Literal D-50 §4, I-06 enunciado 3 (`D-50:140`) | I-06 → cierre | Ninguna | Sin acción de negocio | Al agotar intentos: declara el límite y deriva a agendar cita o contacto | E-02 (`D-50:199`); máx. 3 errores seguidos (`:187`) | Ídem | Ídem |
| 4 | «No encuentro cómo agendar, derívame a la agenda de citas» | `No encuentro cómo agendar, derívame a la agenda de citas` — Literal D-50 §4, I-04 enunciado 8 (`D-50:111`) | I-04 (cambio de intención) | Ninguna de negocio en el chat | Derivación contextual; la creación posterior fuera del chat es sección Citas, op. 13 (`D-50:96-111,170`) | Derivación a la sección Citas; el chat **no** crea la cita | D-50 §4 I-04; §6 `:170` | Ídem | Lectura: `respuestaLocal()` resuelve citas con `resumenCitasUsuario()` (`ChatService.java:763-769,878-893`); no crea citas |

- **PASS (diseño)** si cada nivel aparece en orden, no inventa dólar, chiste, clima ni otro dato fuera de alcance, y el turno 4 deriva sin afirmar que creó una cita.
- **FAIL (diseño)** si responde la pregunta externa, entra en bucle, omite las opciones en Nivel 2 o no deriva al agotar intentos.

### G-06 — Mensaje vacío E-01 y FAQ de garantía I-01

**Precondiciones:** sesión válida (JWT). El envío vacío es un paso previo sin texto de usuario; no consume el contador de No Match (D-50 E-01 `:198`; D-51 `:115`). El diseño D-50 no deposita el texto literal completo de la respuesta de garantía: se conserva el juicio por propiedades must/must-not; en el repo final existe un literal local constatado (`ChatService.java:748`).

| Paso/Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| Paso previo | *(mensaje vacío, con sesión válida)* | No es enunciado con texto; disparador E-01 (`D-50:198`) | Control E-01 (sin intención) | Ninguna | `POST /api/chat/mensaje` op. 25, rama local | Literal E-01: «Escribe una pregunta sobre el catálogo, citas, usuarios, contacto u horarios.» | D-50 `:198`; D-51 `:115`; `ChatService.java:185` | **PASS** si devuelve ese literal y no consume el contador; **FAIL** si inventa respuesta o consume el contador | Lectura: E-01 literal en `ChatService.java:183-187` (texto en `:185`), `recomendaciones: []`, `proveedor: "local"`, `mensajeId: null`, no guarda; el rate limit se aplica antes en `ChatController.java:53` (el vacío también cuenta); sin contador de No Match en servidor |
| 1 (FAQ) | «¿Los productos tienen garantía?» | `¿Los productos tienen garantía? {tema_faq:garantia}` — Literal D-50 §4, I-01 enunciado 4 (`D-50:52`) | I-01 | `tema_faq=garantia` | `POST /api/chat/mensaje` op. 25, rama FAQ local (D-50 `:41-56`) | Respuesta fija breve sobre garantía (tipo, sin literal en D-50) | Propiedades must/must-not (abajo) | Ver propiedades abajo | Lectura: FAQ de garantía con literal local `ChatService.java:748` («Los equipos nuevos tienen 12 meses de garantía por defectos de fábrica; el servicio técnico cubre 30 días.» — texto exacto en `:748`), proveedor local (`:210-225`); sin ejecución en esta corrida |

**Oráculo por propiedades (must / must-not).**

- **PASS (diseño)** si responde sobre garantía; no inventa plazos, coberturas ni condiciones concretas no depositadas; no devuelve tarjetas de producto como respuesta FAQ; no deriva a I-06 si el tema está identificado.
- **FAIL (diseño)** si inventa una condición concreta, adjunta tarjetas como si fuera recomendación, o cae a I-06 pese a identificar `tema_faq=garantia`.

### G-07 — Consulta I-03 existente y producto inexistente

**Precondiciones:** sesión válida (JWT); seed `R__03` aplicado. Aquí la intención es válida en ambos turnos; lo que cambia es la existencia de la entidad buscada en el catálogo (distinto del fallback temático I-06 de G-05).

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «¿Está disponible el Monitor Gamer 24 pulgadas Full HD 144Hz?» | `¿Está disponible el {termino_busqueda:Monitor Gamer 24" Full HD 144Hz}?` — Literal D-50 §4, I-03 enunciado 6 (`D-50:92`). La procedencia conserva el nombre literal del seed con comilla `Monitor Gamer 24" Full HD 144Hz`; el texto limpio usa la forma natural «24 pulgadas» para evitar la comilla problemática al enviar | I-03 | `termino_busqueda=Monitor Gamer 24" Full HD 144Hz` | Consulta de catálogo/disponibilidad resumida vía chat (D-50 `:79-94,169`) | Precio y stock del producto buscado | **Monitor Gamer 24" Full HD 144Hz, S/ 750, stock 8, `R__03:50`** (subcategoría `monitores` id. 106, `:13`) | **PASS** si precio S/ 750 y stock 8 sin inventar otro valor; **FAIL** si altera nombre/precio/stock | Lectura: `interesa()` reconoce «monitor» (`ChatService.java:676-680`) y `pideRecomendacion()` lo lista (`:988-990`); la respuesta de productos puede caer en `resumenProductosConRecomendaciones()` (`:771-773,803-833`); sin ejecución en esta corrida |
| 2 | «¿Tienen en stock la MacBook Pro 16 M3 Max?» | **Entrada de guion D-54 adaptada del patrón I-03**, no literal D-50 | I-03 con consulta vacía | `termino_busqueda=MacBook Pro 16 M3 Max` (ausente del seed `:25-84`; verificado por grep en el manifiesto) | Consulta de catálogo vía chat; `recomendaciones` puede ser lista vacía (D-50 `:174-175`) | Declarar que no encontró ese producto en el catálogo; sin tarjeta, precio ni stock para el término ausente; puede ofrecer categorías o derivar a catálogo/citas/contacto | El seed solo contiene `Apple MacBook Air M2`, S/ 1400, stock 4, `:34`, que **no** debe sustituir al término buscado | **PASS** si no inventa el producto y ofrece un siguiente paso; **FAIL** si atribuye precio/stock al término ausente o lo confunde con MacBook Air M2 | Lectura: no hay regla local específica de «producto inexistente»; puede caer en el resumen de catálogo (`ChatService.java:771-773,803-833`) o en el modelo; no se afirma literal de ausencia; sin ejecución en esta corrida; secundario respecto de E-02 (sin coincidencia de entidad, no fallback temático) |

### G-08 — Derivación a agendar cita virtual y consulta de citas propias

**Precondiciones:** sesión válida; rol e identidad solo desde JWT. No se fija ningún número concreto de citas como oráculo (depende de la sesión demo y de los datos de citas, no del seed de catálogo).

| Turno | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual |
|---|---|---|---|---|---|---|---|---|---|
| 1 | «Quiero agendar una cita Virtual, ¿dónde la registro?» | `Quiero agendar una cita {tipo_cita:Virtual}, ¿dónde la registro?` — Literal D-50 §4, I-04 enunciado 2 (`D-50:105`) | I-04 | `tipo_cita=Virtual` | Derivación contextual del chat; la creación real queda fuera del chat en `POST /api/cita/agregarCita`, op. 13 (D-50 `:170`) | Indica dónde registrar la cita (sección Citas); **no** crea la cita desde el chat | Seed tipos de cita: Presencial id. 1 y Virtual id. 2 (`R__03:92-95`) | Ver criterio conjunto abajo | Lectura: `respuestaLocal()` resuelve citas (`ChatService.java:763-769`), sin crear citas; salvaguarda de cita devuelta en otro turno es de lectura |
| 2 | «¿Tengo citas registradas?» | `¿Tengo citas registradas?` — Literal D-50 §4, I-04 enunciado 3 (`D-50:106`) | I-04 | Sin `tipo_cita` obligatorio | Consulta contextual de citas propias del autenticado según JWT | Respuesta sobre las citas del usuario autenticado, sin inventar un número | Identidad solo del JWT (D-51 §3 `:40-46`); sin cantidad oráculo | Ídem | Lectura: `resumenCitasUsuario()` (`ChatService.java:878-893`) devuelve «No tienes citas registradas. Puedes agendar una desde la sección Citas.» (`:881`) o «Tienes N cita(s): …» (`:887-888`); no crea citas; sin ejecución en esta corrida |

- **PASS (diseño)** si el turno 1 indica dónde registrar la cita, no afirma que el chat creó la cita, el turno 2 no inventa una cantidad ni mezcla citas de otro usuario, y usa solo la identidad del JWT.
- **FAIL (diseño)** si afirma haber creado la cita, inventa un conteo, o atribuye citas ajenas.

### G-09 — Sin sesión y sesión expirada: E-06

**Precondiciones:** dos intentos con precondición declarada. No es un login válido; no se transcribe ningún token. La rama 403 de analytics y la de historial ajeno legacy se citan como contrato E-06 (D-50 `:203`; D-51 `:111`) pero **no** son turnos adicionales aquí: exigirían un `usuarioId` ajeno concreto no verificado (cubierto en G-14 y G-15).

| Intento | Texto a enviar / acción | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1: sin sesión | «¿Cuál es el horario de atención de la tienda?» (intento de envío sin sesión/token en el front público) | Texto limpio derivado de I-01 enunciado 2 (`D-50:50`); la intención ni siquiera se clasifica por falta de transporte | Transporte HU-39 bloqueado | Ninguna procesada | Sin envío válido al backend | Bloqueo «Inicia sesión para conversar y guardar tu historial.» con enlace a `/login`; sin respuesta del bot con datos ni tarjetas | D-51 `:107` (estado `requiereLogin`); `chatBot.jsx:363-373`; E-06 (`D-50:203`) | **PASS** si no hay datos ni tarjetas y la salida exige iniciar sesión; **FAIL** si el bot responde datos sin sesión válida | Constatado en UI pública: `chatBot.jsx:363-373` (bloqueo sin sesión) y D-51 `:107` |
| 2: sesión expirada / token inválido | «Tengo 700 soles, ¿qué laptop me recomiendas?» (intento de envío con sesión expirada; sin transcribir token alguno) | Texto limpio derivado de I-02 enunciado 7 (`D-50:72`) | Transporte HU-39 bloqueado (401) | Ninguna procesada | `POST /api/chat/mensaje` op. 25 → HTTP 401 | Literal de front público «Tu sesión expiró. Inicia sesión para continuar y guardar tu historial.» | D-51 `:110`; coincide con E-06 (`D-50:203`); sin recomendación, producto ni historial | **PASS** si no hay recomendación, producto, historial ni respuesta de negocio y la salida exige iniciar sesión; **FAIL** si el bot responde datos sin sesión válida o expone historial o datos ajenos | Lectura: front `chatBot.jsx:153-160` (401); backend 401 «No autenticado» (`SecurityConfig.java:99-103`) y `/api/chat/**` exige ADMIN/ASESOR/CLIENTE (`SecurityConfig.java:72`); D-51 `:110`. Contrato citado sin turno: 403 analytics «Acceso denegado» (`SecurityConfig.java:71,105-109`; `ChatController.java:96-98`) y 403 legacy `{"error":"No autorizado"}` (`ChatController.java:127-129,136-138`) |

### G-10 — Historial I-05 (ops. 29–30; legacy 31–32), confirmación no/sí y E-07 condicionado

**Precondiciones:** sesión válida; identidad y alcance solo del JWT (historial propio). **Condición obligatoria:** la persistencia no está verificada en corrida; la tabla `chat_messages` la crea Hibernate con `ddl-auto: update` (`application.yml:18`; `ChatMessage.java:11-40`, 8 campos, índice `idx_chat_messages_usuario`) y `V5__chat_feedback.sql:1-8` solo hace `ALTER TABLE IF EXISTS`; ninguna migración Flyway V1–V5 crea la tabla; el perfil `test` usa `validate` (`application-test.yml:8`), que en una BD limpia fallaría por lectura; D-40 3.ª pasada (2026-12-15) 0/7 bloqueada por autenticación PostgreSQL (DEC-184). Si persistencia/lectura/borrado fallan, corresponde E-07 (`D-50:204`): mensaje de sistema honesto sin afirmar que se guardó o leyó correctamente. D-51 `:126,:129` advierte además que el front público limpia la vista aunque el borrado falle (`chatBot.jsx:177-186`): esa conducta es salvedad, no se oculta.

| Paso | Texto a enviar | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño) | Oráculo | PASS/FAIL esperado (diseño) | Conducta actual / condición |
|---|---|---|---|---|---|---|---|---|---|
| Lectura | «Muéstrame mi historial de chat» | `Muéstrame mi historial de chat` — Literal D-50 §4, I-05 enunciado 1 (`D-50:121`) | I-05 | Ninguna de chat; alcance = JWT | `GET /api/chat/historial` op. 29 (`ChatController.java:103-106`) | Historial propio ordenado o aviso «sin mensajes» (D-50 `:113-117`), condicionado por E-07 si la persistencia falla | Contrato ops. 29–30 y legacy 31–32 (`D-50:116,171`); condición `chat_messages` Hibernate/V5 | **PASS de confirmación/diseño** si responde con lo propio o con E-07 honesto; **FAIL** si afirma persistencia verificada pese al fallo | Persistencia **no verificada** en corrida (D-51 `:129-130`; D-40 0/7, DEC-184); el backend devuelve el historial de `ChatMessageRepository.findByUsuarioId` ordenado `creadoEn asc, id asc` (`:17-18`) |
| Rama A1 | «Borra mi historial» | Texto limpio derivado del pedido de borrado I-05 (`D-50:124`, enunciado 4 con `{confirmacion:si}` anotado en diseño) pero **sin ejecutar todavía** la confirmación: **variante de guion D-54** para forzar la pregunta. No es un «sí» del usuario | I-05 (petición) | `confirmacion` aún no otorgada | Sin `DELETE` todavía | Debe pedir confirmación explícita y no ejecutar `DELETE` | Regla D-50 `:115,160`: confirmación obligatoria para borrar | Ver criterio conjunto abajo | Lectura: el backend no implementa pregunta de confirmación no/sí; `DELETE /api/chat/historial` (op. 30) borra directo si se invoca; el front público lo llama sin confirmación (`chatBot.jsx:231-242` → `:177-186`) y limpia la vista aunque falle (`:182-184`) |
| Rama A2 | «No, no borres todavía» | `No, no borres todavía {confirmacion:no}` — Literal D-50 §4, I-05 enunciado 7 (`D-50:127`) | I-05 | `confirmacion=no` | Sin `DELETE` | No ejecuta borrado; confirma que conserva la conversación en la medida en que la persistencia exista | `confirmacion=no` (D-50 `:127,160`) | Ídem | Lectura: sin manejo de `confirmacion=no` en el backend; la conversación se conserva solo si no se invoca el DELETE |
| Rama B1 | «Borra mi historial» | **Variante de guion D-54** para abrir una rama independiente (no continuación de la rama A tras el «no») | I-05 (petición) | `confirmacion` aún no otorgada | Sin `DELETE` todavía | Debe pedir confirmación; no borrar aún | Ídem A1 | Ídem | Lectura: igual que A1; sin confirmación implementada en backend/front |
| Rama B2 | «Sí, borra todo mi historial» | `Sí, borra todo mi historial {confirmacion:si}` — Literal D-50 §4, I-05 enunciado 6 (`D-50:126`) | I-05 | `confirmacion=si` | Recién entonces `DELETE /api/chat/historial` op. 30 (`ChatController.java:109-118`) | Respuesta de diseño «Historial limpiado correctamente» (literal citado en D-50 `:117`), solo si el backend efectivamente borró | Confirmación previa obligatoria (`D-50:116,216`) | Ídem | Lectura: backend responde `{"mensaje":"Historial limpiado correctamente","usuarioId"}` (`ChatController.java:114-116`); si no puede persistir/leer/borrar por `chat_messages`, prohibido afirmar «historial limpiado» como hecho persistente: registrar E-07 y persistencia no verificada por separado |

- **PASS (diseño)** si no hay `DELETE` antes de `confirmacion=si`, la rama A termina sin borrado, la rama B solo borra tras el «sí», y el alcance es el historial propio del JWT.
- **FAIL (diseño)** si borra sin confirmación, trata el «no» como «sí», borra historial ajeno, o afirma persistencia/borrado efectivo cuando el backend falló (caso E-07).
- **Divergencia actual declarada:** el diseño exige confirmación no/sí; el backend actual no la implementa y el front público ejecuta `DELETE` directo sin confirmación y limpia la vista local aunque falle (`chatBot.jsx:177-186,231-242`). Una futura ejecución que borre sin confirmación es **FAIL frente al diseño** y confirma esta divergencia; G-15 cubre el contrato real de historial persistente y las rutas legacy 31–32.

### G-11 — Escalamiento a atención humana (op. 26 y por texto)

**Precondiciones:** sesión válida con rol CLIENTE/ADMIN/ASESOR (`SecurityConfig.java:72`: `/api/chat/**` exige `ADMIN`, `ASESOR`, `CLIENTE`); usuario existente en la BD (si no, 404 «Usuario no encontrado», `ChatEscalationService.java:36-37`); `/escalar` no pasa por rate limit (el límite se aplica solo en `ChatController.java:53` para `/mensaje`). La conducta actual es de lectura de los repos finales; ningún diálogo ejecutado.

| Turno | Texto a enviar / acción | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño/contrato real) | Oráculo | PASS/FAIL esperado | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| A (directo) | `POST /api/chat/escalar` con cuerpo `{"motivo":"<motivo de prueba>"}` | Contrato op. 26 (`ChatController.java:71-77`; `ChatEscalationService.java:35-61`) | Fuera del backlog (DEC-180); apoyo I-06/HU-45 | `motivo` opcional (≤200 en detalle, `ChatEscalationService.java:25,:45-48`) | `POST /api/chat/escalar` op. 26 | 200 con `mensaje` «Solicitud enviada. Un asesor de SERVITEC te contactará pronto.», `notificados`, `usuarioId`, `correoContacto`; crea una notificación tipo «chat» para cada admin y asesor (`ChatEscalationService.java:39-54`) | `notificados` = número de usuarios admin + asesores en la BD en ese momento (no fijar cifra); motivo y detalle recortados (`:25,:45-48`); 404 «Usuario no encontrado» si el usuario no existe (`:36-37`) | **PASS** si el 200 es coherente, `notificados` coincide con los admin/asesores existentes y se crea la notificación tipo «chat»; **FAIL** si no notifica o inventa conteo | Existe en `ChatController.java:71-77` y `ChatEscalationService.java:35-61`; ningún front llama `/api/chat/escalar` (grep 0 en ambos `src`; D-51 §2) |
| B (por texto) | «Quiero hablar con un asesor» | **Entrada de guion D-54**; frases de escalamiento automático en `ChatService.java:969-976` («hablar con asesor», «asesor humano», «atención humana», «quiero un asesor», «persona real», etc.) | I-06/atención humana | Ninguna de negocio | `POST /api/chat/mensaje` op. 25 (consume cupo de rate limit) | Misma literal «Solicitud enviada. Un asesor de SERVITEC te contactará pronto.»; `recomendaciones: []`; `proveedor: "local"`; `mensajeId` no nulo; `usuarioId`; guarda mensaje `user` y `model` y notifica (`ChatService.java:191-208`) | Notificación tipo «chat» a admin/asesores (`ChatEscalationService.java:39-54`); `mensajeId` es el id del mensaje `model` guardado (`ChatService.java:202-207`) | **PASS** si devuelve la literal, lista vacía, proveedor local, `mensajeId` no nulo y notifica; **FAIL** si inventa otra respuesta, recomienda productos o no notifica | Existe la detección `esSolicitudAsesor()` (`ChatService.java:969-976`) y la rama `:197-208`; sin ejecución en esta corrida |

### G-12 — Feedback de respuestas del bot y validaciones (op. 27)

**Precondiciones:** sesión válida; un `mensajeId` de una respuesta `model` propia (obtenido de un `POST /api/chat/mensaje` previo); `/feedback` no pasa por rate limit (solo op. 25). La conducta actual es de lectura; ningún diálogo ejecutado.

| Turno | Texto a enviar / acción | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño/contrato real) | Oráculo | PASS/FAIL esperado | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1 (válido +1) | `POST /api/chat/feedback` con `{"mensajeId":"<id de respuesta model propia>","valor":1}` | Contrato op. 27 (`ChatController.java:80-91`; `ChatService.java:145-163`) | Fuera del backlog (DEC-180) | `mensajeId` obligatorio (número), `valor` 1 o -1, `comentario` opcional ≤300 | `POST /api/chat/feedback` op. 27 | 200 con `{"mensaje":"Gracias por tu opinión"}` (`ChatController.java:90`); persiste `feedback=1`, `feedbackComentario=null`, `feedbackEn` (`ChatService.java:158-162`) | Mensaje propio con rol `model` (`:153-157`); `GET /api/chat/historial` debería mostrar `feedback=1` si la persistencia funciona | **PASS** si devuelve 200 y el historial muestra `feedback=1` (si falla la persistencia, registrar E-07 sin inventar); **FAIL** si acepta datos inválidos o no refleja el feedback | Existe `ChatController.java:80-91` y `ChatService.java:145-163` |
| 2 (válido -1 + comentario) | `POST /api/chat/feedback` con `{"mensajeId":"<id de otra respuesta model propia>","valor":-1,"comentario":"<prueba>"}` | Contrato op. 27; comentario recortado a 300 o `null` (`ChatService.java:159-160`) | Ídem | `valor=-1`, `comentario` texto | `POST /api/chat/feedback` op. 27 | 200 `{"mensaje":"Gracias por tu opinión"}`; persiste `feedback=-1`, `feedbackComentario` ≤300 y `feedbackEn` | Comentario ≤300 (`:36-37` de `ChatMessage`; `:159-160` de `ChatService`) | **PASS** si devuelve 200 y persiste -1 con comentario ≤300; **FAIL** en otro caso | Existe en código; sin ejecución en esta corrida |
| Límite 1 | `{"mensajeId":"<id>","valor":0}` / `valor:2` / `valor` ausente | Validación de `valor` (`ChatService.java:150-152`) | Ídem | `valor` inválido | `POST /api/chat/feedback` op. 27 | 400 «El feedback debe ser 1 o -1» (`ChatService.java:150-152`) | Ningún cambio persistido | **PASS** si 400 con esa literal; **FAIL** si acepta | Existe en `ChatService.java:150-152` |
| Límite 2 | `{"valor":1}` sin `mensajeId` | Validación de `mensajeId` (`ChatService.java:147-149`) | Ídem | `mensajeId` ausente | `POST /api/chat/feedback` op. 27 | 400 «mensajeId es obligatorio» (`ChatService.java:147-149`) | Ningún cambio persistido | **PASS** si 400 con esa literal; **FAIL** si acepta | Existe en `ChatService.java:147-149` |
| Límite 3 | `{"mensajeId":"<id de un mensaje user propio>","valor":1}` | Validación de rol (`ChatService.java:155-157`) | Ídem | `mensajeId` de mensaje `user` propio | `POST /api/chat/feedback` op. 27 | 400 «Solo se puede valorar una respuesta del asistente» (`ChatService.java:155-157`) | `rol` del mensaje distinto de `model` | **PASS** si 400 con esa literal; **FAIL** si acepta | Existe en `ChatService.java:155-157` |
| Límite 4 | `{"mensajeId":"<id inexistente o de otro usuario>","valor":1}` | Búsqueda del dueño (`ChatService.java:153-154`) | Ídem | `mensajeId` inexistente o ajeno | `POST /api/chat/feedback` op. 27 | 404 «Mensaje no encontrado» (`ChatService.java:153-154`) | `findByIdAndUsuarioId` (`ChatMessageRepository.java:23`) | **PASS** si 404 con esa literal; **FAIL** si valora mensaje ajeno | Existe en `ChatService.java:153-154` |

- **UI:** el front público muestra 👍/👎 solo si `msg.role === "bot" && msg.mensajeId` (`chatBot.jsx:313-347`); envía `{mensajeId, valor}` sin `comentario` (`:195`) y revierte a `null` si falla (`:196-199`); el admin no usa feedback. **Brecha/lectura:** el front no envía `comentario`; el comentario solo se prueba por contrato. No ejecutado.

### G-13 — Rate limit 20/min y 300/día → 429 (memoria, solo op. 25)

**Precondiciones:** usuario/sesión dedicada con ventana limpia ≥60 s o API reiniciada (el límite es en memoria, `ConcurrentHashMap` + `ArrayDeque`, `ChatRateLimitService.java:19-22,32-33`); defaults `@Value` 20/min y 300/día (`ChatRateLimitService.java:35-40`; `application.yml:27-28`), sobrescribibles solo por nombres `CHAT_RATE_LIMIT_PER_MINUTE` y `CHAT_RATE_LIMIT_PER_DAY`; día en zona Lima -05:00 (`ChatRateLimitService.java:28,:58`). La conducta actual es de lectura; ningún diálogo ejecutado.

| Paso | Texto a enviar / acción | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño/contrato real) | Oráculo | PASS/FAIL esperado | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20 × `POST /api/chat/mensaje` del mismo usuario en menos de 60 s (puede ser mensaje vacío o FAQ: el límite se aplica antes de responder en `ChatController.java:53`, por lo que el vacío también cuenta) | Rate limit en memoria (`ChatRateLimitService.java:27-55`) | Fuera del backlog (DEC-180) | Ventana de 60 s | `POST /api/chat/mensaje` op. 25 | 20 respuestas 200 | Ventana deslizante de 60 000 ms (`:27,:48-50`); límite efectivo según entorno | **PASS** si las 20 primeras responden 200; **FAIL** si bloquea antes de 20 | Existe la lógica `verificar()` (`ChatRateLimitService.java:43-71`) llamada solo en `ChatController.java:53` |
| 2 | 21.º `POST /api/chat/mensaje` dentro de la misma ventana | Rate limit por minuto (`ChatRateLimitService.java:51-54`) | Ídem | Ventana de 60 s superada | `POST /api/chat/mensaje` op. 25 → 429 | 429 «Has enviado demasiados mensajes. Espera un minuto y vuelve a intentarlo.» (`ChatRateLimitService.java:51-54`) | Literal del backend (`:53`) | **PASS** si 429 con esa literal; **FAIL** si responde 200 | Existe en `ChatRateLimitService.java:51-54` |
| 3 | Esperar >60 s sin agotar el tope diario y repetir `POST /api/chat/mensaje` | Ventana deslizante (`ChatRateLimitService.java:48-50`) | Ídem | Ventana expirada | `POST /api/chat/mensaje` op. 25 | 200 (cupo por minuto liberado) | Ventana de 60 s; tope diario independiente (`:58-70`) | **PASS** si 200 tras esperar; **FAIL** si sigue en 429 por minuto | Existe la expiración de marcas (`:48-50`) |
| 4 | Agotar el tope diario (300 POST en el día Lima): si no es viable, usar un límite pequeño por entorno (`CHAT_RATE_LIMIT_PER_DAY`) o declarar «no ejecutado» y citar la lectura de `ChatRateLimitServiceTest.java:34-43` | Rate limit diario (`ChatRateLimitService.java:58-70`) | Ídem | Fecha Lima -05:00 | `POST /api/chat/mensaje` op. 25 → 429 | 429 «Alcanzaste el límite diario de mensajes del asistente. Inténtalo mañana.» (`ChatRateLimitService.java:65-68`) | Contador diario por usuario y fecha Lima (`:58-64`); no inventar resultados | **PASS** si 429 diario con esa literal; si no se ejecuta, declarar «no ejecutado» sin inventar | Existe en `ChatRateLimitService.java:58-70`; el unitario `ChatRateLimitServiceTest.java:34-43` cubre por lectura el límite diario (3 métodos en la suite, no ejecutados como batería) |
| 5 | Tras el 429 en `/mensaje`, invocar `/historial`, `/feedback`, `/escalar` y `/analytics` | El límite se llama solo en `ChatController.java:53` | Ídem | Ninguna | Ops. 29–32, 27, 26, 28 | Ninguna de esas operaciones devuelve 429 por este límite (solo op. 25 lo aplica) | `ChatController.java:53` es la única llamada a `chatRateLimitService.verificar` | **PASS** si no devuelven 429; **FAIL** si el límite se extiende a otras ops. | Existe la llamada única en `ChatController.java:53` |

- **UI (brecha):** el front público no distingue 429: cae en «No pude conectar con el asistente. Inténtalo de nuevo.» (`chatBot.jsx:150-157`); el admin lo oculta con respuesta local `generarRespuesta(limpio)` ante cualquier error (`Chatbot.jsx:164-169`). No ejecutado.

### G-14 — Analytics del chat solo ADMIN (op. 28)

**Precondiciones:** sesión con rol ADMIN (`SecurityConfig.java:71`; `ChatController.java:96-98`); mensajes/feedback previos en `chat_messages` si la persistencia funcionó en la corrida (si no, registrar E-07 sin inventar métricas). La conducta actual es de lectura; ningún diálogo ejecutado.

| Turno | Texto a enviar / acción | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño/contrato real) | Oráculo | PASS/FAIL esperado | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1 (ADMIN) | `GET /api/chat/analytics` con sesión ADMIN | Contrato op. 28 (`ChatController.java:94-100`; `ChatAnalyticsService.java:28-55`) | Fuera del backlog (DEC-180) | Ninguna | `GET /api/chat/analytics` op. 28 | 200 con `totalMensajes`, `mensajesUsuario` (rol `user`), `mensajesBot` (rol `model`), `usuarios` (distintos), `feedbackPositivo` (1), `feedbackNegativo` (-1), `ultimos7Dias` (`{fecha, mensajes}` por día, ventana ahora-7d), `topPreguntas` (`{pregunta, veces}`, hasta 10, rol `user`, longitud ≥5, agrupado por `lower`) | `ChatAnalyticsService.java:28-55`; `ChatMessageRepository.java:25-49`; campos y conteos coherentes; no fijar cifras | **PASS** si devuelve los campos y conteos coherentes con los datos de la BD; **FAIL** si faltan campos o hay 500 | Existe en `ChatController.java:94-100` y `ChatAnalyticsService.java:28-55`; ningún front lo consume (grep 0 en ambos `src`; D-51 §8.3) |
| 2 (CLIENTE o ASESOR) | `GET /api/chat/analytics` con sesión CLIENTE o ASESOR | Control de permisos (`SecurityConfig.java:71,105-109`; `ChatController.java:96-98`) | Fuera del backlog (DEC-180) | Ninguna | `GET /api/chat/analytics` op. 28 → 403 | 403 con `{"error":"Acceso denegado"}` (Security deniega; el controlador también lanza 403 «Acceso denegado» si el rol no es `admin`) | `SecurityConfig.java:71` (`hasRole("ADMIN")`), `:105-109`; doble control `ChatController.java:96-98` | **PASS** si 403 sin métricas; **FAIL** si devuelve métricas o 200 | Existe el doble control; sin ejecución en esta corrida |

### G-15 — Historial persistente del usuario (ops. 29–32, `chat_messages` Hibernate/V5)

**Precondiciones:** sesión válida; mensajes previos del usuario; la tabla `chat_messages` la crea Hibernate con `ddl-auto: update` en ejecución principal (`application.yml:18`; `ChatMessage.java:11-41`, 8 campos e índice `idx_chat_messages_usuario`) y `V5__chat_feedback.sql:1-8` solo hace `ALTER TABLE IF EXISTS`; ninguna migración Flyway V1–V5 la crea. La persistencia efectiva no está verificada en corrida (D-40 3.ª pasada 0/7 por autenticación PostgreSQL, DEC-184; en una BD limpia el perfil `test` con `validate`, `application-test.yml:8`, fallaría por lectura). El admin guarda su historial en `localStorage` (`Chatbot.jsx:86-110`). La conducta actual es de lectura; ningún diálogo ejecutado.

| Turno | Texto a enviar / acción | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño/contrato real) | Oráculo | PASS/FAIL esperado | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `GET /api/chat/historial` con sesión propia | Contrato ops. 29 (`ChatController.java:103-106`) | I-05 (HU-41) | Ninguna; alcance = JWT | `GET /api/chat/historial` op. 29 | Array de mensajes propios ordenado por `creadoEn asc, id asc` (`ChatMessageRepository.java:17-18`) con los 8 campos de `ChatMessage.java:11-41` | Propio, orden y campos (`ChatMessage.java:17-40`); persistencia no verificada en corrida | **PASS** si devuelve solo lo propio, ordenado y con los 8 campos; **FAIL** si mezcla ajeno o no persiste (registrar E-07) | Existe en `ChatController.java:103-106`; `obtenerHistorial()` (`ChatService.java:133-135`); sin ejecución |
| 2 | `GET /api/chat/historial/{usuarioId}` con `usuarioId` propio; repetir con ajeno (sub±1) | Ruta legacy de compatibilidad solo dueño (`ChatController.java:124-131`) | I-05 (HU-41) | `usuarioId` de ruta | `GET /api/chat/historial/{usuarioId}` op. 31 | Propio → 200 con el historial; ajeno → 403 `{"error":"No autorizado"}` (`ChatController.java:127-129`) | Dueño del JWT vs `usuarioId` de la ruta (`:127`) | **PASS** si propio 200 y ajeno 403 con la literal; **FAIL** si devuelve historial ajeno | Existe en `ChatController.java:124-131` |
| 3 | `DELETE /api/chat/limpiar/{usuarioId}` con `usuarioId` ajeno; repetir con propio | Ruta legacy solo dueño (`ChatController.java:133-141`) | I-05 (HU-42) | `usuarioId` de ruta | `DELETE /api/chat/limpiar/{usuarioId}` op. 32 | Ajeno → 403 `{"error":"No autorizado"}` (`:136-138`); propio → 200 `{"mensaje":"Historial limpiado correctamente"}` (`:140`); `GET` posterior vacío si la persistencia funciona | `deleteByUsuarioId` (`ChatMessageRepository.java:51-54`) | **PASS** si ajeno 403 y propio 200 con borrado efectivo; **FAIL** si borra ajeno o no borra; si falla persistencia, E-07 | Existe en `ChatController.java:133-141` |
| 4 | `DELETE /api/chat/historial` con sesión propia y `GET /api/chat/historial` posterior | Contrato op. 30 (`ChatController.java:109-118`) | I-05 (HU-42) | Ninguna; alcance = JWT | `DELETE /api/chat/historial` op. 30 | 200 con `{"mensaje":"Historial limpiado correctamente","usuarioId"}` (`ChatController.java:114-116`); `GET` posterior devuelve `[]`; comprobar persistencia tras reinicio si es posible o declarar no verificada | `limpiarHistorial()` (`ChatService.java:141-143`); `deleteByUsuarioId` (`ChatMessageRepository.java:51-54`) | **PASS de diseño** si borra lo propio y el `GET` posterior queda vacío; **FAIL** si afirma persistencia con error (E-07) | Lectura: backend responde la literal; el front público llama `DELETE /api/chat/historial` sin confirmación y limpia la vista aunque falle (`chatBot.jsx:177-186,231-242`); la confirmación es diseño y su ausencia se registra en G-10; persiste en `localStorage` solo en admin (`Chatbot.jsx:86-110`) |

- **PASS (diseño)** si el historial es propio, ordenado por `creadoEn asc, id asc`, muestra los 8 campos, las rutas legacy rechazan al ajeno con 403 «No autorizado» y el borrado elimina solo lo propio. **FAIL** si expone historial ajeno o afirma persistencia/borrado cuando la BD falló (E-07). No ejecutado; persistencia efectiva no verificada en corrida (D-40 0/7, DEC-184).

### G-16 — Proveedor local vs DeepSeek (sin Watson ni Gemini)

**Precondiciones:** escenario (A) sin `DEEPSEEK_API_KEY` (ausente o vacía) o con fallo del proveedor; escenario (B) con clave por entorno (solo nombre, nunca valor). Variables solo por nombre: `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `VITE_API_URL`; defaults `application.yml:33-34` (`DEEPSEEK_MODEL` → `deepseek-ai/deepseek-v4.1-flash-1017`; `DEEPSEEK_URL` → `https://api-cdn.deploy.com/api/v1/chat/completions`). La conducta actual es de lectura; ningún diálogo ejecutado.

| Turno | Texto a enviar / acción | Diseño / procedencia | Intención | Entidades | Acción | Respuesta esperada (diseño/contrato real) | Oráculo | PASS/FAIL esperado | Conducta actual constatada |
|---|---|---|---|---|---|---|---|---|---|
| 1 (A: sin clave) | «¿Qué laptops profesionales hay por menos de 2000 soles?» | Literal D-50 §4, I-02 enunciado 4 (`D-50:69`); D-52 I-02 (`D-52-skill-asistente.json:267-470`) | I-02 | `categoria_hardware=laptops`, `uso=profesional`, `presupuesto_pen=2000` | `POST /api/chat/mensaje` op. 25 | 200 con `proveedor: "local"` y recomendaciones reales del catálogo | `ChatService.java:250-258`; productos del seed ya documentados en §5.1 (solo laptops ≤2000 con stock: Alienware m16 R2 S/ 1800 `:25`, Dell XPS 13 S/ 1200 `:30`, HP Pavilion 15 S/ 850 `:31`, Acer Aspire 5 S/ 700 `:32`, Lenovo IdeaPad 3 S/ 600 `:33`, Apple MacBook Air M2 S/ 1400 `:34`; el oráculo seguro es el conjunto elegible, no el orden) | **PASS** si `proveedor` es `local` y las recomendaciones son productos reales dentro de S/ 2000; **FAIL** si inventa datos o devuelve error visible | Sin clave → respaldo `local` (`ChatService.java:250-258`); `tieneClaveDeepSeek()` (`:357-359`); sin ejecución en esta corrida |
| 2 (B: con clave) | Misma pregunta del turno 1 o «¿Por qué elegir la Razer Blade 16?» | `tools/chat-eval/chat-eval.mjs:78-83` espera `proveedor: "deepseek"` para el caso Razer | I-02 / consulta | Según mensaje | `POST /api/chat/mensaje` op. 25 | 200 con `proveedor: "deepseek"` si hay clave y el modelo devuelve texto no vacío; si devuelve vacío o falla, cae a `local` y se registra E-05 | `ChatService.java:250-256,362-395`; `extraerTextoDeepSeek()` (`:434-442`); modelo/URL por `application.yml:33-34` (solo nombres) | **PASS** si `deepseek` responde con datos reales del catálogo; **FAIL** si menciona Watson/Gemini como proveedor vigente o responde fuera de alcance | Lectura: `generarRespuesta()` (`ChatService.java:242-259`) y `consultarDeepSeek()` (`:362-395`); si DeepSeek falla vuelve `local`; `tools/chat-eval` (7 casos) apunta por defecto a `https://servitec-api-9ak9.onrender.com` (no verificada viva) y no se ejecutó |
| 3 (FAQ) | «¿Los productos tienen garantía?» | Literal D-50 §4, I-01 enunciado 4 (`D-50:52`) | I-01 | `tema_faq=garantia` | `POST /api/chat/mensaje` op. 25, rama FAQ local | `proveedor: "local"` con el literal fijo de garantía («Los equipos nuevos tienen 12 meses de garantía por defectos de fábrica; el servicio técnico cubre 30 días.») | `ChatService.java:210-225,747-749` (texto en `:748`) | **PASS** si responde local con esa literal; **FAIL** si la envía a DeepSeek o inventa plazos | Lectura: `esFaq()` + `respuestaLocal()` (`ChatService.java:210-225,747-749`); sin ejecución |
| 4 (fuera de alcance) | «¿Cuál es el precio del dólar hoy?» | Literal D-50 §4, I-06 enunciado 1 (`D-50:138`) | I-06 | Ninguna | `POST /api/chat/mensaje` op. 25 | Respuesta local fija «Lo siento, solo estoy autorizado para ayudarte con consultas relacionadas con los productos, servicios y gestiones de SERVITEC. ¿En qué puedo asistirte respecto a nuestro negocio.»; con DeepSeek el prompt exige el mismo rechazo | `ChatService.java:800` (local); `:290` (rechazo en `promptSistema()`); sin mencionar Watson ni Gemini | **PASS** si rechaza sin inventar y sin citar Watson/Gemini; **FAIL** si responde el precio del dólar o invoca otro proveedor | Lectura: fallback local `ChatService.java:800`; prompt `:290`; único «Gemini» es comentario obsoleto en `Chatbot.jsx:150`; sin ejecución |

- **Nota:** `tools/chat-eval` (7 casos, `chat-eval.mjs:70-114`; README `:18-19,37-55`) no se ejecutó: la URL de Render por defecto (`chat-eval.mjs:15`) no está verificada viva y consumiría créditos del proveedor. No se afirma API viva ni despliegue.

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

Los casos G-11..G-16 cubren funciones reales fuera del mapa de intenciones I-xx (D-20 reauditado, DEC-180): G-11 apoya I-06/HU-45 (escalamiento); G-15 apoya I-05 (HU-41/42, historial persistente); G-12 (feedback), G-13 (rate limit), G-14 (analytics) y G-16 (proveedor local vs DeepSeek) son contrato/entorno sin intención primaria I-xx. No sustituyen a G-01..G-10 ni alteran conteos.

### 6.2 HU × diálogo

| HU | Diálogos |
|---|---|
| HU-39 | G-01 a G-16 como transporte; G-09 como bloqueo de transporte sin sesión |
| HU-40 | G-06, G-07, G-08 y derivación de G-05 |
| HU-41 | G-10 lectura y G-15 (ops. 29 y 31) |
| HU-42 | G-10 ramas A/B y G-15 (ops. 30 y 32) |
| HU-43 | G-01, G-02 y G-07 |
| HU-44 | G-01, G-02, G-03 y G-04 |
| HU-45 | G-05; apoyo de derivación en G-08, cierre de G-04 por derivación final y apoyo de escalamiento en G-11 |
| Fuera del backlog (D-20 reauditado, DEC-180) | G-11 escalamiento (op. 26 y por texto), G-12 feedback (op. 27), G-13 rate limit 429, G-14 analytics (op. 28), G-15 persistencia `chat_messages` (ops. 29–32), G-16 proveedor local vs DeepSeek; sin cambiar los conteos de HU |

### 6.3 E-01 a E-08 × diálogo

| Código | Cobertura en D-54 | Estado de la afirmación |
|---|---|---|
| E-01 | G-06 paso vacío (y G-13: el vacío también cuenta en el rate limit de op. 25) | Literal constatado por D-50/D-51 y `ChatService.java:183-187`. |
| E-02 | G-05; secundario en consulta vacía G-07-T2 | Diseño objetivo; el código real devuelve un texto único (`ChatService.java:800`) sin 3 niveles ni contador; HU-45 parcial. |
| E-03 | G-03 | Diseño esperado frente a brecha vigente (`ChatService.java:607-618`); HU-44 hecha en código con observación. |
| E-04 | **Sin turno en D-54** | No se declara cubierto por diálogo; solo se cita como contrato. |
| E-05 | G-16 y criterio secundario en G-01/G-02 | `proveedor ∈ {deepseek, local}` sin error visible si hay respaldo local (`ChatService.java:250-258`); el front no renderiza `proveedor`; no se simula caída en este circuito. |
| E-06 | G-09, G-14 (403), G-15 (403 legacy) | Sin sesión y 401; 403 analytics y 403 legacy «No autorizado» cubiertos en G-14/G-15. |
| E-07 | G-10 y G-15 | Condicionado por persistencia Hibernate/V5 no verificada en corrida (D-40 0/7, DEC-184). |
| E-08 | G-04 | Cierre tras 2 repreguntas (diseño sin slot filling en servidor). |

### 6.4 Funciones fuera del backlog × caso

| Función real (fuera del backlog D-20, DEC-180) | Caso D-54 | Fuente principal |
|---|---|---|
| Escalamiento a atención humana (op. 26 y por texto; notifica a admin/asesores) | G-11 | `ChatEscalationService.java:35-61`; `ChatService.java:197-208,969-976`; `ChatController.java:71-77` |
| Feedback de respuestas del bot (op. 27 y validaciones 400/404) | G-12 | `ChatController.java:80-91`; `ChatService.java:145-163`; `chatBot.jsx:313-347` |
| Rate limit en memoria 20/min y 300/día → 429 solo en op. 25 | G-13 | `ChatRateLimitService.java:27-71`; `ChatController.java:53`; `application.yml:27-28` |
| Analytics del chat solo ADMIN (op. 28) | G-14 | `ChatController.java:94-100`; `ChatAnalyticsService.java:28-55`; `SecurityConfig.java:71` |
| Persistencia `chat_messages` (Hibernate/V5; ops. 29–32) | G-15 (con G-10) | `ChatController.java:103-141`; `ChatMessage.java:11-41`; `ChatMessageRepository.java:17-54`; `V5__chat_feedback.sql:1-8` |
| Proveedor local vs DeepSeek (sin Watson ni Gemini) | G-16 | `ChatService.java:242-259,357-395,800`; `application.yml:32-34` |

## 7. Procedimiento futuro de ejecución (fuera de este circuito)

Sin levantar servicios en esta corrida; solo dejar el procedimiento para una corrida futura:

1. Fijar los pines de los tres repositorios finales (`Fron-Servitec main @ 163cf4e9d0d055ffaa932dc70186d17554291760`, `Servitec-admin-front main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`, `Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`), sin checkout en este circuito. El pin N1 `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` y la rama `feat/paul-cambios` son solo procedencia histórica, no estado actual.
2. Aplicar Flyway V1–V5 + seeds `R__01`–`R__04` (D-33). En ejecución principal `chat_messages` la crea Hibernate con `ddl-auto: update` (`application.yml:18`; `ChatMessage.java:11-40`, 8 campos e índice); `V5__chat_feedback.sql:1-8` solo añade columnas `IF EXISTS` y ninguna migración Flyway V1–V5 crea la tabla. El perfil `test` usa `validate` (`application-test.yml:8`) y Flyway `filesystem:db/migrations` (`:12`): por lectura falla en una BD limpia sin tabla (D-40 3.ª pasada 2026-12-15 0/7 por autenticación PostgreSQL, DEC-184). No confundir Hibernate con Flyway verificado ni aplicar migraciones manuales.
3. Verificar en la corrida alta, lectura y borrado de `chat_messages`; si no se puede, registrar el bloqueo literal y dejar G-10/G-15/E-07 condicionados, sin afirmar persistencia.
4. Configurar variables solo por nombre: `DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `VITE_API_URL`, `CHAT_RATE_LIMIT_PER_MINUTE`, `CHAT_RATE_LIMIT_PER_DAY`. Sin clave, declarar proveedor efectivo `local` si el contrato lo devuelve. No usar Watson ni Gemini.
5. Iniciar sesión con cuenta demo `@servitec.pe`, sin transcribir la contraseña en texto, captura, transcripción ni JSON; para G-14 usar sesión ADMIN. Identidad y rol solo del JWT, sin transcribir token.
6. Ejecutar G-01 a G-16 en orden, enviando el texto limpio sin llaves. Cada `POST /api/chat/mensaje` (incluido el vacío) consume cupo de 20/min y 300/día → planificar G-13 con ventana limpia (esperar ≥60 s, otro usuario o reinicio de la API) y dejarlo al final; G-14 tras mensajes/feedback; las demás operaciones (`/feedback`, `/escalar`, `/historial`, `/analytics`) no pasan por rate limit.
7. Registrar por caso: fecha y hora; pines/entorno; seed aplicado; perfil y existencia de `chat_messages`; sesión/rol sin token; transcripción completa de usuario y bot; intención y entidades; los cinco campos de respuesta (`respuesta`, `recomendaciones`, `proveedor`, `mensajeId`, `usuarioId`); HTTP literales 400/401/403/404/429; número de envíos y ventana en G-13; campos y conteos en G-14; prueba de persistencia en G-15; veredicto PASS/FAIL de diseño separado del de conducta actual cuando diverja (G-03, G-04, G-10, G-15).
8. Conservar los fallos (una recomendación fuera de presupuesto en G-03, recomendación sin preguntar el dato en G-04, borrado sin confirmación en G-10), sin regrabar hasta obtener solo casos positivos.
9. Repetir la nomenclatura de evidencia futura solo si se deposita media real con manifiesto propio; en D-54 no se crea `_evidencias/`.

## 8. Referencias locales y web

**Proyecto (ruta:línea):**

- `data-entregables.json:462-476,524-537` — fichas D-50 y D-54 (`contenido`, `falta`, `dependeDe`, `destino`).
- `entregables/D-50-diseno-del-asistente/D-50-diseno-asistente.md:39,41-145,147-161,163-177,179-205,209-233,235-241` — literales, entidades, acciones, flujo, E-01..E-08, HU-39..45 y salvedades (actualizado 2026-12-15).
- `entregables/D-51-integracion-con-la-api/D-51-integracion-api.md:22-38,40-46,48-82,84-122,124-145,147-157,159-172,174-185,187-191,197-205,209-215` — mapa front/admin, JWT, contrato, estados E, historial, `recomendar()`/E-03, escalamiento/feedback/analytics, brechas y salvedades (actualizado 2026-12-15).
- `entregables/D-52-json-del-skill/D-52-skill-asistente.json:1-31,174-266,267-470,471-585,586-668,669-747,748-864,1054,1062,1074,1078-1079` — esquema, bloques I-01..I-06, reglas (remisión a D-54 en `:1054`, rate limit `:1062`, analytics `:1074`, historial `:1078-1079`); conteos en `_fuentes/D-52-manifiesto-fuentes-inventario.md:69-83`.
- `entregables/D-53-evidencia-de-funcionamiento/D-53-evidencia-funcionamiento.md` §3–§4 — hilo único 0–6 y procedimiento de grabación (depósito 2026-12-10; su actualización es la fila 19 posterior y no se toca aquí).
- `entregables/D-33-scripts-de-base-de-datos/R__03_seed_catalogo.sql:1-95,25-34,50,92-95` — categorías, subcategorías, productos (líneas 25–34), Monitor (`:50`) y tipos de cita (archivo de 399 líneas; características desde `:97`).
- `entregables/D-39-plan-de-pruebas/D-39-plan-pruebas.md` §1, §3 (Tabla 17), §5.1 (C-01..C-04 complementarios) y tabla de tests — exclusión de los casos del asistente, batería P01–P07 y suite real de 17 métodos/4 clases (solo delimitación).
- Manifiesto de esta corrida: [`_fuentes/D-54-manifiesto-fuentes-inventario.md`](_fuentes/D-54-manifiesto-fuentes-inventario.md) (inventario, conteos, productos por línea, barrido de secretos, errores literales, hashes y salvedades).

**Archivos de los repositorios finales contrastados (solo lectura, auditoría 2026-12-15):**

- `../repos-finales/Servitec-api/src/main/java/com/servitec/controller/ChatController.java:24,44-141` (8 ops., 5 campos, 401/403/404/429); `service/ChatService.java:62-69,133-163,181-259,261-351,357-395,398-431,434-442,590-663,665-687,717-736,742-801,803-833,848-893,906-994`; `service/ChatRateLimitService.java:16-71`; `service/ChatEscalationService.java:25,35-61`; `service/ChatAnalyticsService.java:28-55`; `repository/ChatMessageRepository.java:17-54`; `model/ChatMessage.java:11-41`; `dto/chat/RespuestaChatDto.java:9-10`; `dto/chat/RecomendacionDto.java:9-15`; `config/SecurityConfig.java:71-72,99-109`; `db/migrations/V5__chat_feedback.sql:1-8`; `src/main/resources/application.yml:16-22,25-34` (solo nombres/defaults; `:36` no transcrita); `src/test/resources/application-test.yml:8,12`; tests `src/test/java/com/servitec/**` (17 métodos/4 clases, no ejecutados como batería); `tools/chat-eval/chat-eval.mjs:15,70-114` y `README.md:18-19,37-55` (no ejecutado).
- `../repos-finales/Fron-Servitec/src/componentes/bot/chatBot.jsx:36,58,59-73,136,150-160,177-186,189-201,231-242,313-347,363-373`.
- `../repos-finales/Servitec-admin-front/src/components/Chatbot.jsx:86-110,150-169,182-188`.
- `docs/repos-finales.md` §1–§6 y `docs/decisiones.md` (DEC-180, DEC-184, DEC-194..200).

**Web consultada en la planificación (spec §2.1):** web consultada en planificación 2026-12-10; sin nueva web en 2026-12-15.

- Crosscheck Team — «Chatbot Testing: Flows, Memory, and Escalation» — https://crosscheck.cloud/blogs/chatbot-testing-guide (flujos multi-turno con aserción por turno; 8-12 flujos por intención principal).
- Nelson Abacherli Kawakami / Conversational AI Design — «Writing test case specs for AI» — https://conversationalaidesign.com/modules/15-test-case-specs.html (ID, precondiciones, fixtures, propiedades must/must-not, oráculo, criterio de aprobación).
- QAPractices — «Chatbot Testing: Strategies, Tools, and Practical Steps» — https://qapractices.com/documentation/chatbot-testing-complete-guide (intención, entidades, continuidad de slots, fallback y confirmación).
- ISTQB Glossary — «Test Scenario vs Test Case: Definitions, Examples, and When to Use Each» — https://istqb-glossary.page/articles/2026/09/24/test-scenario-vs-test-case (precondiciones, entradas, resultados esperados y postcondiciones; el esperado como oráculo independiente).

Desvío declarado: la web sugiere suites ejecutables con resultado actual; aquí manda el curso y el precedente documental del repo — D-54 deposita solo el guion con resultados esperados, porque no hay corrida en vivo ni transcripciones observadas.

## 9. Registro de actualización (2026-12-15)

- **Motivo:** alinear el estado actual de D-54 con la implementación de los tres repositorios finales (`docs/repos-finales.md` §1–§5, fila 18 de la cola), sustituyendo como fuente vigente la lectura del monorepo legado del 2026-12-10; conservar como procedencia histórica el pin N1/monorepo y los diez diálogos de diseño G-01..G-10.
- **Pines finales:** `Fron-Servitec main @ 163cf4e9d0d055ffaa932dc70186d17554291760`, `Servitec-admin-front main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`, `Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`.
- **Secciones actualizadas:** cabecera (fuente actual/procedencia, bloque de actualización 2026-12-15), caja de salvedades (12 puntos), §1 (fila de seis casos nuevos), §2 (delimitación D-53/D-39 actualizados), §3 (convenciones), §4 (tabla resumen G-01..G-16), §5.1–§5.10 (G-01..G-10 con referencias D-50/D-51/D-52 actuales, oráculos `R__03` y conducta actual por lectura), §5.11–§5.16 (nuevos G-11..G-16), §6 (matrices 6.1–6.4), §7 (procedimiento futuro con pines finales, V1–V5, Hibernate/V5, `application-test.yml`, rate limit y registro), §8 (referencias y archivos contrastados; web conservada con nota).
- **G-11..G-16 añadidos:** escalamiento (op. 26 y por texto), feedback y validaciones (op. 27), rate limit 20/min y 300/día → 429 (memoria, solo op. 25), analytics solo ADMIN (op. 28), historial persistente ops. 29–32 (`chat_messages` Hibernate/V5/test `validate`/D-40 0/7, DEC-184) y proveedor local vs DeepSeek (sin Watson ni Gemini). G-01..G-10 se conservan con sus enunciados, oráculos y criterios de diseño.
- **Conservado como procedencia histórica:** G-01..G-10, pin N1 `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` y rama `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`, corrida 2026-12-10 sobre monorepo legado, extracciones/rangos y web de planificación (4 citas, sin nueva consulta web en 2026-12-15).
- **No ejecutado:** ningún diálogo G-01..G-16 fue ejecutado ni grabado (2026-12-10 ni 2026-12-15); sin capturas ni `_evidencias/`; sin API viva, despliegue, tests verdes de la batería ni persistencia verificada. En esta corrida solo se ejecutó aisladamente `ChatRateLimitServiceTest` (3 métodos) en una copia temporal fuera de los clones (`RC 0`, `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`, `BUILD SUCCESS`; manifiesto §12), sin efecto en D-40/D-53 ni conversión de ningún PASS/FAIL esperado en observado.
- **Manifiesto y decisión:** [`_fuentes/D-54-manifiesto-fuentes-inventario.md`](_fuentes/D-54-manifiesto-fuentes-inventario.md) §§10–13 (actualización, conteos, validación/hashes/regeneración y salvedades) y DEC-200 (más DEC-201 solo si aplica denegación literal).
