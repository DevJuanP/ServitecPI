# D-53 — Manifiesto de fuentes e inventario

- **Entregable:** D-53 — Evidencia de funcionamiento · Bloque 4 · AT3
- **Destino:** `entregables/D-53-evidencia-de-funcionamiento/`
- **Dependencia:** D-51 (`hecho`)
- **Pin normativo N1 (remoto, sin checkout):** `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`
- **Fecha:** 2026-12-10
- **Método:** inventario con herramientas de lectura (un glob/grep por llamada, sin shell compuesto), lectura puntual de la línea `ddl-auto` y de las líneas del seed citadas; sin levantar servicios, sin checkout/fetch/tests en el monorepo y sin copiar código ni imágenes.

## 1. Inventario constatado

### 1.1 Videos — 0 en todo el repo

| Patrón glob | Resultado |
|---|---|
| `**/*.mp4` | 0 archivos |
| `**/*.webm` | 0 archivos |
| `**/*.mov` | 0 archivos |
| `**/*.avi` | 0 archivos |
| `**/*.mkv` | 0 archivos |
| `**/*.gif` | 0 archivos |

No hay video alguno que reutilizar ni remitir; no se produjo ninguno en esta corrida.

### 1.2 Evidencias existentes — ninguna es del chat/bot

Glob `entregables/**/_evidencias/**`: **42 archivos** (conteo de la corrida).

| Carpeta | Conteo | Qué es | ¿Chat/bot? |
|---|---|---|---|
| `D-35-prototipos-de-interfaz/_evidencias/` | 10 PNG (P-01..P-10) | Login admin, dashboard admin, catálogo/inventario admin, agenda de citas, usuarios/roles, portal combos, formulario de cita, ubicación, delivery, modelo de negocio | No — ninguna muestra el chat |
| `D-37-manual-de-usuario/_evidencias/` | 10 PNG con prefijo `D-37-` | Reutilización de las mismas pantallas de D-35 | No — el asistente figura «Sin captura (HU-39..45)» (D-37 §4.6) |
| `D-28-evidencia-de-ceremonias/_evidencias/` | 10 PNG (`D-28-01…10`) | Tablero Trello y checklists de ceremonias | No |
| `D-34-especificacion-de-api/_evidencias/` | 3 PNG (`D-34-swagger-ui-01…03.png`) | Swagger UI | No |
| `D-30-documento-de-arquitectura/_evidencias/` | 1 PNG | Infografía de arquitectura | No |
| `D-40-reporte-de-ejecucion/_evidencias/` | 8 `.txt` (`D-40-01…07,09`) | Intentos bloqueados y smoke | No |

Glob `assets/servitec/*`: **11 PNG** (01 arquitectura de D-30 + 02–11 origen de D-35); ninguno de chat.

Grep `chat|bot|asistente` en `entregables/D-35-prototipos-de-interfaz/`: **2 coincidencias**, ambas por la subcadena «bot» dentro de «botón» (D-35 `:18` «el texto del botón» y `:134` «botón de compra»); ninguna menciona una pantalla de chat ni del asistente.

### 1.3 Persistencia del chat

- Grep `chat_messages` en `../SERVITEC-Monorepo/db`: **0 coincidencias** (tabla ausente en Flyway V1–V4).
- `../SERVITEC-Monorepo/apps/api/src/main/resources/application.yml:18` (working tree local): la propiedad `ddl-auto` vale `update` en el perfil principal. **No se interpreta como persistencia verificada**: levantar con `update` crearía la tabla por Hibernate enmascarando el hueco Flyway (salvedad D-51 §7; D-40 quedó 0/7 con `ddl-auto: validate` en test).

### 1.4 Datos del seed verificados línea a línea

Fuente: `entregables/D-33-scripts-de-base-de-datos/R__03_seed_catalogo.sql`.

| Producto | Precio (S/) | Stock | Línea |
|---|---|---|---|
| Alienware m16 R2 | 1800 | 5 | `:25` |
| Acer Aspire 5 | 700 | 12 | `:32` |
| Lenovo Legion Pro 7i Gen 9 | 2299 | 7 | `:28` (fuera del presupuesto del turno 1) |
| Razer Blade 16 | 3500 | 3 | `:27` (fuera del presupuesto del turno 1) |

## 2. Variantes consideradas

| Variante | Veredicto | Motivo |
|---|---|---|
| (a) Capturas reales nuevas del bot | Descartada | Sin instancia corriendo verificable, sin navegador/control de captura en este circuito, persistencia `chat_messages` bloqueante y claves/pin fuera de este circuito |
| (b) Remisión por ruta, sin copia, a las capturas existentes | Aplicada | Ninguna es del bot; copiarlas sugeriría evidencia que no son y duplicaría binarios (precedente DEC-095/D-10) |
| (c) Guion/transcripción rotulada como recreación derivada | Aplicada | Una conversación multi-turno con aserción por turno, denominadores literales de D-50 §4 y datos del seed D-33; nunca «conversación observada» |
| (d) Reporte de bloqueo con procedimiento exacto de grabación | Aplicada | Patrón D-40: alcance honesto depositado como `hecho` con el procedimiento fuera de este circuito |

## 3. Constatado vs. no constatado

**Constatado:** 0 videos (6 patrones glob); 0 capturas de chat en todo `_evidencias/` (42 archivos revisados por nombre y por la naturaleza declarada en D-35/D-37); `chat_messages` ausente en `../SERVITEC-Monorepo/db` (grep = 0); datos del seed en `R__03:25,32`; carpeta destino con solo la ficha generada preexistente al inicio de la corrida.

**No constatado (y no afirmado):** ninguna corrida en vivo del bot, ninguna respuesta real observada, ningún video, ninguna captura del chat, ningún test verde del chat, ninguna persistencia del historial.

## 4. Barrido de secretos y datos personales

- Solo se nombran variables/propiedades (`DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `VITE_API_URL`, propiedad `ddl-auto`); **ningún valor** de secreto, clave ni configuración aparece en el manifiesto ni en el documento principal.
- La contraseña demo **no** se transcribe en texto en ninguno de los dos archivos.
- Solo se admite el dominio demo genérico `@servitec.pe` en la forma ya usada por el repo; ningún correo personal real aparece en texto.
- La captura P-05 de D-35 (con correo personal real) **no** se copia ni se incrusta; su saneamiento sigue remitido a D-63.
- Sin imágenes incrustadas en ninguno de los dos archivos; sin PNG copiado; sin carpeta `_evidencias/` creada.

## 5. Errores literales de herramientas / regeneración

- Inventario ejecutado con herramientas de lectura en esta corrida; sin errores que impedir el inventario.
- **DEC-116: ausente — sin denegaciones en esta corrida.** Ningún comando simple fue denegado; por tanto no se anexa DEC-116.

## 6. Regeneración

- `python build.py` → `Generado: index.html` (ejecutado, sin denegación).
- `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (35 completados, 2 iniciados, 7 pendientes)` (ejecutado después, sin denegación).
- La regeneración sí se ejecutó en esta corrida; no se editó a mano ninguna ficha ni `index.html`.
- Corrección ordenada por el revisor (sin DEC nueva): actualizada la cláusula del `donde` de D-53 en `data-entregables.json` al literal «sin capturas del bot ni video obtenidos en esta corrida» y regenerado en orden sobre el JSON final — `python build.py` → `Generado: index.html`; `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (35 completados, 2 iniciados, 7 pendientes)`. Sin denegaciones en esta corrección; DEC-116 sigue ausente.
