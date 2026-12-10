# D-62 — Manifiesto de fuentes e inventario

- **Entregable:** D-62 — Video de respaldo · Bloque 5 · Final.
- **Destino:** `entregables/D-62-video-de-respaldo/`
- **Dependencias:** D-36 (`hecho`), D-63 (`hecho`)
- **Responsable según ficha/plan:** Sebastian Alejandro Alegria Quispe (`plan-de-accion.md:35`)
- **Pin normativo N1 (remoto, sin checkout):** `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`
- **Fecha:** 2026-12-10
- **Método:** lecturas con línea de uno en uno, un glob por patrón, sin levantar servicios, sin checkout/fetch/pull/tests en el monorepo, sin ejecutar SQL D-63, sin copiar código ni imágenes, sin navegador/captura en este circuito.

## 1. Lecturas con línea re-confirmadas en esta corrida

| Fuente | Líneas leídas | Qué se constató |
|---|---|---|
| `data-entregables.json` | 539-568 (D-60/D-61), 570-583 (D-62), 601-616 (D-64) | D-62 `contenido` «Grabación del recorrido funcional completo.» (:575), `donde: "No existe."` (:576), `falta` «Grabar en la semana 7 como seguro frente a fallos en clase.» (:577), `dependeDe: [D-36, D-63]` (:579-582), `destino` (:583). D-60 depende de D-70+D-53 (:548-551), no de D-62; D-61 depende de D-60; D-64 depende de D-60/D-61/**D-62** (:610-614) |
| `entregables/D-62-video-de-respaldo/D-62-video-de-respaldo.md` (ficha generada, no editada) | 1-53 | Dependencias cerradas (:10-12), responsable Sebastian A. (:9), desbloquea a D-64 (:11) |
| `D-53-evidencia-funcionamiento.md` | 11-21 (caja), 86-96 (procedimiento) | Caja de salvedades sin video/chat; procedimiento de 9 pasos (pin, `chat_messages`, variables por nombre, smoke, login, turnos, nomenclatura, verificación, saneamiento) |
| `D-53-manifiesto-fuentes-inventario.md` | 12-23, 58-79 | 0 videos en 6 patrones; variantes (a)-(d); barridos sin valores de secretos ni contraseña transcripta |
| `D-63-relato-demo.md` | 9-16 (salvedades), 70-90 (agenda), 102-114 (procedimiento y recorrido §8) | SQL D-63 no ejecutado (:11); estados `Pendiente|Aprobada|Realizada|Cancelada` (:72); C-01…C-05/N-01 (:78-90); SELECT posterior 5+1+0 (:108); recorrido (2) oráculos y (3)-(4) agenda/notificación (:114) |
| `D-63-manifiesto-fuentes-inventario.md` §§1-2 | 1-60 | Método, lecturas, pin N1 vs. L1/L2 divergentes declarados (:41-43) |
| `R__03_seed_catalogo.sql` (D-33) | 25, 32, 92-95 | Alienware m16 R2 S/ 1800 stock 5 (:25); Acer Aspire 5 S/ 700 stock 12 (:32); tipos 1 Presencial / 2 Virtual (:92-95) |
| `D-37-manual-usuario.md` | 1-130 (§§1-3) y mapa rol↔pantalla :104-127 | Convención «Sin captura depositada» con respaldo HU/D-34 (:3,17); P-05 saneada (:19); sin captura: registro/login cliente, lista poblada, notificaciones, asistente/chat, vista asesor, formularios alta/edición, checkout (:120-127) |
| `D-37-manifiesto-capturas.md` | 14-29 | Mapa P→ruta/hash D-37; 9 byte-idénticas + P-05 saneada |
| `D-38-guia-instalacion.md` | 185-195 (puertos), 199-258 (arranque) | Solo `localhost:8080/5173/5174` y `:5432` documentados; ningún puerto escrito en código |
| `D-36-...-identificacion.md` | 11-13, 75-83 | URL/rama/SHA N1 `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` en `main` |
| `D-40-reporte-ejecucion.md` | 9, 21, 34 | Batería 0/7; smoke `missing table [chat_messages]`; stack por puertos no levantado |
| `plan-de-accion.md` | 35, 116-118 | Titular D-62 Sebastian A. (:35); D-62 se graba sobre datos demo limpios de D-63 (:117); D-60→D-61/D-62→D-64 (:116-118) |
| `AGENTS.md` | 7-25, 36-42 | Subcarpetas solo con primer archivo (:11-13); JSON primero y regeneración (:20-23); datos demo `@servitec.pe` visibles, no difuminar (:36-37); código en monorepo hermano (:41-42) |
| `docs/decisiones.md` (cola) | 1422-1429 | Último correlativo DEC-125; DEC-126 libre al inicio de esta corrida |

## 2. Globs de video (un patrón por llamada, re-ejecutados en esta corrida)

| Patrón ejecutado | Resultado |
|---|---|
| `**/*.mp4` | 0 archivos |
| `**/*.webm` | 0 archivos |
| `**/*.mov` | 0 archivos |
| `**/*.avi` | 0 archivos |
| `**/*.mkv` | 0 archivos |
| `**/*.gif` | 0 archivos |

Coincide con D-53 (`D-53-manifiesto-fuentes-inventario.md:12-23`). **No hay video alguno que remitir ni reutilizar.** Glob `assets/servitec/*.png`: **11 archivos** (01 arquitectura de D-30 + 02-11 de D-35). Glob `entregables/D-37-manual-de-usuario/_evidencias/*.png`: **10 archivos** (P-01..P-10).

## 3. Inventario remitido sin copia (§3.2 de la spec)

Origen: `assets/servitec/` = 11 PNG. Copias en D-35 `_evidencias/` (10) y D-37 `_evidencias/` (10, 9 byte-idénticas + P-05 saneada). Naturaleza declarada en D-35: capturas estáticas; la interactividad no se demuestra con una imagen (`D-35-prototipos-interfaz.md:16-18`, vía D-53).

| P | Pantalla | Ruta remitida en D-62 (sin copiar) | Qué NO prueba |
|---|---|---|---|
| P-01 | Login panel admin | `../D-37-manual-de-usuario/_evidencias/D-37-06-login-admin.png` | Clic de login; sesión cliente; chat |
| P-02 | Dashboard admin | `../D-37-manual-de-usuario/_evidencias/D-37-02-dashboard-admin.png` | Interactividad; vista del asesor |
| P-03 | Catálogo e inventario admin | `../D-37-manual-de-usuario/_evidencias/D-37-03-catalogo-inventario.png` | Alta/edición |
| P-04 | Agenda de citas admin | `../D-37-manual-de-usuario/_evidencias/D-37-05-agenda-citas.png` | Aprobar en vivo |
| P-05 | Usuarios y roles | `../D-37-manual-de-usuario/_evidencias/D-37-04-usuarios-roles.png` (copia saneada de D-37 únicamente; jamás la original de D-35 con correo personal real) | Nada del módulo en vivo |
| P-06 | Portal PC COMBOS | `../D-37-manual-de-usuario/_evidencias/D-37-07-catalogo-combos.png` | Compra/checkout |
| P-07 | Registro de citas cliente | `../D-37-manual-de-usuario/_evidencias/D-37-08-formulario-cita.png` | Lista poblada «Mis citas» |
| P-08 | Nuestros Locales | `../D-37-manual-de-usuario/_evidencias/D-37-09-ubicacion-local.png` | Destino del botón Maps |
| P-09 | Delivery | `../D-37-manual-de-usuario/_evidencias/D-37-10-delivery.png` | Pedido/pago |
| P-10 | Modelo de Negocio | `../D-37-manual-de-usuario/_evidencias/D-37-11-modelo-negocio.png` | Videos embebidos |

Sin captura en D-35/D-37 (D-37 §3 `:104-127`): registro y login de cliente, lista poblada de citas y cancelar, notificaciones, asistente/chat, vista propia del asesor, formularios de alta/edición, checkout.

## 4. Pin N1 vs. divergencias declaradas

| Pin | Valor | Estado |
|---|---|---|
| N1 (normativo remoto) | `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` en `main` | Citado (D-36 :11-13,75-83; D-53 :7; D-63 :5). Sin checkout en este circuito |
| L1 (clon local) | `824491c8c928f526c32a1a9c910139a267b8b7b9` en `feat/paul-cambios` | Declarado divergente (D-63 manifiesto §2). No adoptado |
| L2 (clon local) | `ca7dafa26ae7246a4d416661e3f6025db5dbc209` en `main` local | Declarado divergente. No adoptado |

## 5. Constatado vs. no constatado

**Constatado:** 0 videos (6 patrones glob re-ejecutados); 11 PNG en `assets/servitec/`; 10 PNG en D-37 `_evidencias/`; oráculos `R__03:25,32`; carpeta destino con solo la ficha generada preexistente; SQL D-63 depositado pero no ejecutado (D-63 :11); `chat_messages` bloqueante D-40 0/7.

**No constatado (y no afirmado):** ninguna grabación, ningún stack levantado verificable (8080/5173/5174 solo documentados, D-38 :185-195), ninguna aplicación del SQL D-63 en esta corrida, ninguna persistencia del chat, ningún bot vivo.

## 6. Barridos obligatorios sobre los dos archivos nuevos (conteos de esta corrida)

Registrados tras escribir el documento principal (Paso 5 de la spec); ver §8 para los conteos finales. Por construcción: contraseña demo **no copiada** a ningún comando ni archivo (0 por construcción, sin siquiera el patrón); hash BCrypt 0; correo personal contiguo del dominio prohibido 0; valores con valor de las variables de secreto (solo nombres) 0; afirmación positiva de video depositado 0 (solo la frase honesta); fechas fijas de R__04 como datos nuevos 0.

## 7. Errores literales de herramientas / regeneración

- Inventario ejecutado con herramientas de lectura en esta corrida; sin denegación de shell hasta la redacción de este manifiesto.
- **DEC-130: condicional.** Si no hay denegación en esta corrida, DEC-130 no se anexa y no se renumera nada. La constatación final queda en §8.

## 8. Barridos y regeneración (resultado final de la corrida)

**Barridos (Paso 5, grep de uno en uno sobre `entregables/D-62-video-de-respaldo/`):**

| Barrido | Resultado |
|---|---|
| Contraseña demo | **0 por construcción** — su valor no se copió a ningún comando ni archivo; ni siquiera se buscó el patrón |
| Hash BCrypt (patrón `$2[aby]$`) | 0 coincidencias |
| Correo personal contiguo (dominio prohibido) | 0 coincidencias (una primera redacción del §6 lo contenía literal y se corrigió antes del cierre; re-barrido = 0) |
| Valores con valor de `DEEPSEEK_API_KEY=` / `JWT_SECRET=` | 0 en ambos patrones (solo nombres de variable) |
| Afirmación positiva de video depositado/obtenido | 0 — las 2 coincidencias de «video obtenido» son la frase honesta negada («Sin video obtenido en esta corrida») y las de «depositado» niegan el depósito |
| Fechas fijas de R__04 como datos nuevos (`2026-07`) | 0 coincidencias |
| Referencia a la P-05 original de D-35 (nombre de archivo) | 0 — solo se remite a la copia saneada de D-37 |

**Regeneración:** se ejecuta en orden tras cerrar el JSON (`python build.py`, luego `python entregables/generar-entregables.py`); el resultado literal se constata en el reporte al orquestador y, si hubiera denegación, se anotaría aquí con DEC-130. Hasta el commit de esta corrida no hubo denegación de shell (solo `git status` inicial y las lecturas/globs); **DEC-130: ausente si la regeneración tampoco es denegada** — ver reporte final (no se renumera nada).
