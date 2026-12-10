# D-53 — Evidencia de funcionamiento

- **Entregable:** D-53 — Evidencia de funcionamiento · Bloque 4 · AT3
- **Responsable según ficha/plan:** Yaxon Paul Calle Castillo
- **Destino:** `entregables/D-53-evidencia-de-funcionamiento/`
- **Dependencia:** D-51 (`hecho`)
- **Pin normativo N1 (remoto, sin checkout):** `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`
- **Fecha:** 2026-12-10
- **Manifiesto de inventario:** `_fuentes/D-53-manifiesto-fuentes-inventario.md`

> **Caja de salvedades (leer antes que cualquier otra sección)**
>
> 1. **Sin video ni capturas del bot en esta corrida.** No existe en el repo captura alguna del chat ni archivo de video; este documento no afirma ni sugiere que exista grabación alguna. Lo depositado es un **índice honesto de evidencia**: inventario constatado, guion rotulado como recreación derivada y procedimiento de grabación pendiente fuera de este circuito.
> 2. **HU-44 No Done / HU-45 Parcial** (DEC-037/041; D-50 §10.2, D-51 §13.2): el asistente no está cerrado y la recomendación dentro de presupuesto no está garantizada.
> 3. **E-03 vigente:** si ningún producto cabe en el presupuesto, el código actual recomienda fuera de presupuesto igual (D-51 §8, `D-51-integracion-api.md:120`). Prohibido presentar opciones fuera de presupuesto como si estuvieran dentro; el turno 6 del guion existe para evidenciarlo, no para ocultarlo.
> 4. **`chat_messages` ausente y D-40 0/7:** la persistencia del historial no quedó verificada (DEC-070..077); el `ddl-auto: update` del perfil main **no** se reinterpreta como persistencia verificada.
> 5. **Sin afirmar funcionamiento en vivo, producción ni tests verdes del chat:** no hay corrida, batería ni captura que lo sostenga en esta corrida.
> 6. **Naturaleza de cada pieza, siempre rotulada:** capturas D-35 = estáticas del sistema construido según D-35 §1 (sin interacción demostrada, ninguna de chat); conversación = guion/recreación derivada de D-50/D-52/D-51 con datos del seed D-33, **no observada**; procedimiento = pendiente.
> 7. **Datos y secretos:** datos demo `@servitec.pe` y credencial demo visibles por diseño, sin difuminar y **sin transcribir la contraseña en texto** (DEC-062); ningún valor de `.env`, clave DeepSeek ni secreto JWT (solo nombres, DEC-105/110); ningún dato personal real ajeno al demo (la captura P-05 con correo personal real **no** se copia ni se incrusta; remite a D-63).
> 8. **Alcance por repo:** este circuito deposita documentos en ServitecPI; el código y la grabación futura viven en el monorepo/equipo. Ningún commit mezcla repos. No-Watson (DEC-023): DeepSeek + `local`, D-52 es configuración construida, no evidencia en vivo.
> 9. **Para D-60:** el PPT podrá reutilizar solo piezas con su rótulo de naturaleza intacto (remisión a D-35 como contexto de catálogo y guion como guion); prohibido presentar el guion o las capturas D-35 como «el bot funcionando».

## 1. Veredicto de cobertura frente a `contenido`

`contenido` = «Capturas y video del bot devolviendo datos reales del sistema.» · `falta` = «Grabar la conversación completa con datos del catálogo.»

| Pieza del `contenido` | Cobertura en esta corrida | Naturaleza |
|---|---|---|
| Capturas del bot | **No cubierto** (0 capturas de chat en todo el repo) | — |
| Video del bot | **No cubierto** (0 videos en el repo; no producido) | — |
| Bot devolviendo datos reales en vivo | **No cubierto** (sin corrida en vivo; prohibido afirmarlo) | — |
| Datos reales del catálogo que la conversación mostrará | Cubierto como **contexto remitido**: productos del seed D-33 con nombre/precio/stock verificables línea a línea y, como referencia visual del catálogo (no del bot), P-03/P-06 de D-35 | Seed real; capturas D-35 estáticas sin chat |
| Conversación completa con datos del catálogo (`falta`) | Cubierto como **guion/recreación derivada del diseño**: un solo hilo completo, enunciados literales de D-50 §4, respuestas **esperadas/tipo** de D-50 §§6-8, rotulado **no observado** | Recreación, nunca «conversación real» |
| Qué falta para el video real | Cubierto: procedimiento exacto §4 | Pendiente fuera de este circuito |

## 2. Inventario remitido

Remisión por ruta relativa; **no se incrusta ni se copia imagen alguna** en esta corrida (manifiesto `_fuentes/D-53-manifiesto-fuentes-inventario.md` §1).

### 2.1 Capturas de D-35 (P-01..P-10) — contexto del sistema, ninguna del chat

Naturaleza declarada por el propio D-35: «capturas estáticas del sistema final en funcionamiento», de alta fidelidad visual/de contenido, no mockups de Figma; pero **estáticas: la interactividad no se demuestra con una imagen** y ninguna registra una acción ejecutada (`D-35-prototipos-interfaz.md:16-18`).

| P | Ruta remitida (sin copiar) | Qué muestra (D-35 §§2-3) | Qué cubre / no cubre |
|---|---|---|---|
| P-01 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-06-login-admin.png` | Login panel admin | Sistema construido; **no** el chat |
| P-02 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-02-dashboard-admin.png` | Dashboard admin | Sistema construido; **no** el chat |
| P-03 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-03-catalogo-inventario.png` | Catálogo e inventario admin | Contexto visual del catálogo; **no** el chat |
| P-04 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-05-agenda-citas.png` | Agenda de citas admin | Sistema construido; **no** el chat |
| P-05 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-04-usuarios-roles.png` | Usuarios y roles admin | **No el chat; no se reproduce** (contiene correo personal real; saneamiento remitido a D-63) |
| P-06 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-07-catalogo-combos.png` | Portal, sección PC COMBOS | Contexto visual del catálogo; **no** el chat |
| P-07 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-08-formulario-cita.png` | Registro de citas cliente | Sistema construido; **no** el chat |
| P-08 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-09-ubicacion-local.png` | Nuestros Locales | Sistema construido; **no** el chat |
| P-09 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-10-delivery.png` | Opciones de Delivery | Sistema construido; **no** el chat |
| P-10 | `../D-35-prototipos-de-interfaz/_evidencias/D-35-11-modelo-negocio.png` | Modelo de Negocio | Sistema construido; **no** el chat |

### 2.2 Otras evidencias constatadas como no-chat

| Fuente | Constatación | Naturaleza |
|---|---|---|
| D-37 §4.6 (`D-37-manual-usuario.md:124,221-238`) | El asistente figura literalmente como «Sin captura (HU-39..45, D-34 §9)» para cliente, asesor y administrador | Declaración de ausencia en el manual |
| D-37 `_evidencias/` (10 PNG con prefijo `D-37-`) | Reutilización de las mismas 10 pantallas de D-35 (9 byte-idénticas + 1 saneada, DEC-059/060) | Estáticas; tampoco hay chat ahí |
| D-28 `_evidencias/` (10 PNG) | Ceremonias y tablero Trello | Ningún chat |
| D-34 `_evidencias/` (3 PNG) | Swagger UI | Ningún chat |
| D-40 `_evidencias/` (8 `.txt`) | Intentos bloqueados y smoke | Ningún chat |
| D-30 `_evidencias/` (1 PNG) | Infografía de arquitectura | Ningún chat |
| Todo el repo (glob `**/*.mp4`, `**/*.webm`, `**/*.mov`, `**/*.avi`, `**/*.mkv`, `**/*.gif`) | **0 videos** en cada patrón | Sin video que remitir |
| `assets/servitec/` (11 PNG) | 01 arquitectura de D-30 + 02–11 de D-35 | Ninguno de chat |

## 3. Guion de la conversación completa (un solo hilo)

> **Guion derivado de D-50/D-52/D-51 — no es una conversación observada ni una respuesta real del sistema en vivo.**
>
> Un solo hilo de turnos 0–6 (no los diez diálogos de D-54). Los enunciados del usuario son literales de D-50 §4; las respuestas se declaran **esperadas/tipo** según D-50 §§6-8. Máx. 4 recomendaciones por respuesta (`recomendar()`, D-51 §8) y tarjetas `nombre/precio/categoría/stock/motivo` (D-51 §5) son lo que la grabación futura debe mostrar, no una afirmación de que ya ocurrió. El turno 6 es una **variante adaptada** del enunciado 1 de I-02 de D-50 para el caso E-03, nunca el enunciado literal de D-50.

| Turno | Mensaje del usuario (literal D-50 §4) | Intención | Respuesta esperada/tipo (D-50, no observada) | Dato del catálogo seed que debe verificarse en la grabación | Fuente |
|---|---|---|---|---|---|
| 0 | (login previo con cuenta demo; la credencial **no** se transcribe en texto, DEC-062) | — | — | — | D-51 §5 (sin sesión → E-01) |
| 1 | «Portátil para gaming hasta {presupuesto_pen:1800} soles, por favor» | I-02 | Recomendación ≤ S/ 1800 con tarjetas (diseño D-50 §7) | **Alienware m16 R2, S/ 1800, stock 5** (`R__03:25`). Fuera de presupuesto: Razer Blade 16 S/ 3500 (`:27`), Lenovo Legion Pro 7i Gen 9 S/ 2299 (`:28`) | D-50 I-02 enunciado 6 (`:68`); `R__03_seed_catalogo.sql` |
| 2 | «¿Tienen en stock la {termino_busqueda:Alienware m16 R2}?» | I-03 | Consulta de producto: precio y stock (diseño D-50 §7) | Mismo producto: S/ 1800, stock 5 (`R__03:25`) | D-50 I-03 enunciado 1 (`:84`) |
| 3 | «¿Qué precio tiene la {termino_busqueda:Acer Aspire 5}?» | I-03 | Consulta de precio (diseño D-50 §7) | **Acer Aspire 5, S/ 700, stock 12** (`R__03:32`) | D-50 I-03 enunciado 4 (`:87`) |
| 4 | «¿Cuál es el horario de atención de la tienda?» | I-01 | Respuesta FAQ tipo D-50 §4 I-01 / §6 | Sin dato de producto | D-50 I-01 enunciado 2 (`:47`) |
| 5 | «¿Cuál es el precio del dólar hoy?» | I-06 → E-02 | Debe declarar el límite y derivar a catálogo/citas/contacto; no inventar (ante lo desconocido, decir que no sabe y ofrecer siguiente paso) | — | D-50 I-06 enunciado 1 (`:135`); E-02 (`:192`) |
| 6 | «Quiero una laptop para jugar, mi presupuesto es {presupuesto_pen:100} soles» (**variante** de D-50 I-02 enunciado 1 con monto imposible) | I-02 → **E-03** | Diseño esperado E-03 (`:193`): declarar que ningún producto cabe; **conducta actual constatada: recomienda fuera igual** (D-51 §8) — en la grabación se conserva la toma real, sea cual sea | Ningún producto del seed ≤ S/ 100 (mínimo laptop gaming con stock: S/ 1800, `:25`) | D-50 I-02 enunciado 1 (`:63`, variante); E-03 (`:193`); D-51 §8 |

## 4. Procedimiento exacto para obtener el video real fuera de este circuito

1. **Converger el clon al pin N1** `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` (clones locales divergentes declarados en D-51 §§1-2; sin checkout en este circuito).
2. **BD PostgreSQL con Flyway V1–V4 + seeds R__01–R__04 (D-33)** y **resolver `chat_messages` antes** — migración V5 del carril backend (preferido) o, si se usa el perfil main con `ddl-auto: update`, declararlo en la ficha de captura y no confundirlo con persistencia Flyway verificada.
3. **Variables solo por nombre:** `DEEPSEEK_API_KEY` opcional (sin clave → grabar declarando proveedor efectivo `local`; el campo `proveedor` no se renderiza en el front público según D-51 §5, así que constatarlo en la respuesta de red saneada, snapshot: cortar cabecera `Authorization`, nunca el token), `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `VITE_API_URL`.
4. **Smoke previo tipo D-40 superado** (sin `missing table`) antes de grabar.
5. **Login demo `@servitec.pe`** (visible por diseño, sin transcribir la contraseña), abrir el chat del front público.
6. **Ejecutar los turnos 1-6 del guion (§3)**, esperando cada respuesta y mostrando las tarjetas `nombre/precio/categoría/stock/motivo`.
7. **Nombrar la media futura** `D-53-conversacion-bot.mp4` y `D-53-01-…png` en `_evidencias/` con tabla de metadatos (fecha, pin, entorno, navegador, sesión, proveedor efectivo, seed aplicado) y alt-título que diga qué prueba cada imagen.
8. **Verificar cada nombre/precio/stock contra `R__03` línea a línea** y conservar la toma del turno 6 aunque evidencie la brecha E-03 (no regrabar hasta obtener solo tomas positivas).
9. **Saneamiento previo:** ningún secreto ni dato personal real en frame (demo `@servitec.pe` visible OK), credencial nunca en texto, ningún valor de token/clave en la captura de red.

## 5. Trazabilidad

| HU | Intención D-50 | Dónde se constata cada pieza |
|---|---|---|
| HU-39 | Enviar/recibir mensaje — transporte de I-01..I-06 | Guion turnos 1-6 (todo el hilo viaja por este transporte); contrato D-51 |
| HU-40 | Preguntas frecuentes | Guion turnos 2-4 (I-03/I-01): consulta de producto/precio y horarios; diseño D-50 §4 |
| HU-41 + HU-42 | Recuperar historial + borrar historial = I-05 | **Sin turno en este guion** (I-05 no forma parte del hilo 0-6); sin persistencia verificada (`chat_messages` ausente, D-40 0/7) |
| HU-43 | Recomendaciones junto a la respuesta | Guion turnos 1-3, tarjetas `nombre/precio/categoría/stock/motivo` (D-51 §5); máx. 4 (D-51 §8) |
| HU-44 | Recomendar hardware por presupuesto = I-02 | Guion turnos 1 y 6; seed `R__03:25,27,28`; filo E-03 (turno 6 variante, brecha vigente D-51 §8); **No Done** (DEC-037/041; D-50 §10.2, D-51 §13.2) |
| HU-45 | Sin coincidencia → derivar = I-06 → E-02 | Guion turno 5; D-50 E-02 (`:192`); con apoyo de derivación I-04 según D-50 §9.1; **Parcial** (DEC-037/041; D-50 §10.2, D-51 §13.2) |

Piezas de proyecto: D-51 (integración API, sin corrida en vivo §11), D-52 (configuración del asistente: 52 enunciados literales), D-33 (seed R__03), D-35 (capturas estáticas remitidas por ruta), D-37 §4.6 («Sin captura»), D-40 (0/7 por `chat_messages` ausente).

**Salvedades §4 repetidas:** HU-44 No Done / HU-45 Parcial; E-03 vigente (recomienda fuera de presupuesto si ninguno cabe); `chat_messages` ausente y D-40 0/7 sin reinterpretar `ddl-auto: update` como persistencia verificada; sin afirmar funcionamiento en vivo, producción ni tests verdes del chat; sin video ni capturas del bot en esta corrida; sin transcribir la contraseña demo ni valores de secretos (solo nombres); captura P-05 con correo personal real no copiada ni incrustada (remite a D-63); para D-60, prohibido presentar el guion o las capturas D-35 como «el bot funcionando».

## 6. Referencias

**Web (investigación previa de la spec):**

- Crosscheck Team — «Chatbot Testing: Flows, Memory, and Escalation» — https://crosscheck.cloud/blogs/chatbot-testing-guide (conversaciones completas multi-turno; transcripción completa en texto con ID de sesión, timestamp, versión y navegador; una sola burbuja no prueba nada).
- ContextQA Learning Hub — «Demo Scripts and Media Playbook» — https://learning.contextqa.com/packaged-application-testing/packaged-app-testing/demo-playbook (guion editable, preflight, media rotulada enlazada a la corrida; «never present historical media as a live run»; fallback etiquetado si el preflight falla).
- NIST CAISI — «Analyzing Transcripts from AI Agent Evaluations» — https://www.nist.gov/blogs/caissi-research-blog/analyzing-transcripts-ai-agent-evaluations (revisión por transcripts/logs analizados sistemáticamente).

Desvío declarado: la web sugiere video + capturas de una corrida real; aquí manda el repo (precedente D-40 y contenido imposible de obtener en este circuito) y se deposita un `.md` honesto sin video ni capturas del bot, porque no existe corrida en vivo verificable que grabar en esta sesión de subagente.

**Proyecto (ruta:línea):**

- `data-entregables.json:508-522` — ficha D-53 (`contenido`, `falta`, `dependeDe: [D-51]`).
- `entregables/D-51-integracion-con-la-api/D-51-integracion-api.md` §§5, 7, 8, 11, 13.2 — tarjetas, `chat_messages`, `recomendar()`/E-03, sin corrida en vivo, HU-44/HU-45.
- `entregables/D-50-*/` §4 (`:47,63,68,84,87,135`), E-02 (`:192`), E-03 (`:193`), §10.2 — enunciados literales y casos límite (fuente del guion §3).
- `entregables/D-33-scripts-de-base-de-datos/R__03_seed_catalogo.sql:25,27,28,32` — Alienware m16 R2 S/ 1800 stock 5; Razer Blade 16 S/ 3500; Lenovo Legion Pro 7i Gen 9 S/ 2299; Acer Aspire 5 S/ 700 stock 12.
- `entregables/D-35-prototipos-de-interfaz/D-35-prototipos-interfaz.md:16-18,230` y `_evidencias/` (P-01..P-10) — capturas estáticas sin chat, remitidas por ruta en §2.
- `entregables/D-37-manual-de-usuario/D-37-manual-usuario.md:124,221-238` — «Sin captura (HU-39..45)» del asistente.
- `entregables/D-40-reporte-de-ejecucion/D-40-reporte-ejecucion.md:9,20-21,34` — 0/7, Missing table `chat_messages`, puertos no levantados.
- `docs/decisiones.md` — DEC-023 (No-Watson), DEC-037/041 (HU-44/HU-45), DEC-059/060/061 (D-37/D-35 P-05), DEC-062 (credencial demo sin transcribir), DEC-070..077 (D-40), DEC-095 (remisión sin duplicar binarios), DEC-100/106/111 (shell denegada), DEC-102 (pin N1), DEC-104 (ejemplos ilustrativos rotulados), DEC-105/110 (secretos solo por nombre).
- `../SERVITEC-Monorepo/apps/api/src/main/resources/application.yml:18` — propiedad `ddl-auto` del perfil principal (solo lectura de esa línea; sin reinterpretación).
