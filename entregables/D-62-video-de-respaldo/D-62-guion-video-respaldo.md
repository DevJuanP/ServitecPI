# D-62 — Video de respaldo: guion de grabación plano a plano

- **Entregable:** D-62 — Video de respaldo · Bloque 5 · Final.
- **Destino:** `entregables/D-62-video-de-respaldo/`
- **Dependencias:** D-36 (`hecho`), D-63 (`hecho`)
- **Pin normativo N1 (remoto, sin checkout):** `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`
- **Fecha:** 2026-12-10
- **Manifiesto de fuentes e inventario:** `_fuentes/D-62-manifiesto-fuentes-inventario.md`

> **Caja de salvedades (leer antes que cualquier otra sección)**
>
> 1. **Sin video obtenido en esta corrida** — 0 videos re-verificados en 6 patrones glob. Este documento no afirma ni sugiere que exista grabación alguna; lo depositado es el **guion plano a plano + preflight + contingencia** para producirla fuera de este circuito. La media futura irá a `_evidencias/D-62-recorrido-funcional.mp4` solo el día que se grabe de verdad.
> 2. **SQL D-63 no ejecutado:** `D-63-carga-demo.sql` está depositado por D-63, pero su aplicación está pendiente del carril backend en el monorepo; el guion presupone la BD ya aplicada sin afirmar aplicación hecha en esta corrida.
> 3. **`chat_messages`/D-40:** persistencia del chat no verificada (batería 0/7, `missing table [chat_messages]`); el plano 12 queda condicionado y prohibido reinterpretar `ddl-auto: update` como persistencia verificada.
> 4. **HU-44 No Done / HU-45 Parcial** si el recorrido toca el asistente: E-03 vigente (recomienda fuera de presupuesto si ninguno cabe); prohibido afirmar «bot vivo» ni recomendar como garantizado dentro de presupuesto.
> 5. **Credencial referida:** cuentas demo `@servitec.pe` visibles por diseño (no difuminar); contraseña **nunca transcrita**; ningún valor de secretos (solo nombres de variable).
> 6. **Alcance por repo:** este circuito deposita documentos en ServitecPI; código, aplicación del SQL y grabación futura viven en el monorepo/equipo. Sin checkout, sin servicios, sin tests aquí. **Prohibido:** inventar datos, copiar código del monorepo a `entregables/`, depositar video falso/vacío/renombrado, editar a mano ficha o `index.html`.
> 7. **Naturaleza de cada pieza, siempre rotulada:** guion = derivado de D-37/D-63/D-53, **no observado**; capturas = estáticas remitidas por ruta sin copiar; procedimiento = pendiente fuera del circuito.

## 5.1 Encabezado y naturaleza

Este documento es el guion de grabación del recorrido funcional completo (contenido JSON de D-62: «Grabación del recorrido funcional completo.»), con preflight de producción y plan de contingencia en clase. No sustituye a D-60 (PPT de sustentación, 15 diapositivas/guion 10 min), ni a D-61 (guion del orador), ni a D-64 (ensayos cronometrados, que depende de este respaldo y lo usará); el video narra el sistema, no las diapositivas ni las notas del orador.

**Descartes razonados:** video real (`.mp4/.webm/.mov/.avi/.mkv/.gif`) descartado por 0 videos y requisitos no cumplidos (§5.2); `_evidencias/` descartado hasta depositar el primer archivo de media (`AGENTS.md:11-13`); copiar/incrustar capturas descartado (DEC-095/114; copiar la P-05 original de D-35 arrastraría el correo personal real); XLSX de shot-list descartado (sin fórmulas que auditar; crearía segunda fuente divergible); `.srt`/`.txt` de subtítulos descartado ahora (sin grabación no hay transcripción; si se graba, se genera desde esta tabla con DEC de reemplazo).

## 5.2 Cobertura frente a `contenido`/`falta` pieza a pieza

`contenido` = «Grabación del recorrido funcional completo.» · `falta` = «Grabar en la semana 7 como seguro frente a fallos en clase.»

| Pieza | Cobertura en esta corrida | Naturaleza |
|---|---|---|
| Grabación del recorrido | **No obtenida** — 0 videos; ningún `.mp4` depositado ni sugerido | — |
| Recorrido funcional completo | Guionizado plano a plano por rol (§5.3) desde D-37 + D-63 §8 | Guion derivado, no observado |
| Seguro frente a fallos en clase (`falta`) | Procedimiento de producción (§5.4) + plan de contingencia (§5.5) listos para grabar y reproducir offline | Pendiente de ejecución fuera del circuito |

Requisitos NO cumplidos para grabar en esta corrida: stack levantado no consta verificable (puertos solo documentados, D-38 §3.3 `:185-195`, §4 `:199-258`); BD demo con D-63 aplicado — SQL depositado **pero no ejecutado** (D-63 `:11`, procedimiento `:102-110`); `chat_messages` ausente, batería 0/7 (D-40 `:9,21,34`); sin navegador/captura de pantalla en el circuito (mismos motivos que D-53 manifiesto §2); clon no convergido a N1 en este circuito (L1/L2 divergentes declarados).

## 5.3 Guion de grabación plano a plano (tabla canónica)

**Precondición declarada:** BD demo con `D-63-carga-demo.sql` **ya aplicado** por el carril backend (D-63 §7 `:102-110`: SELECT previo, transacción, SELECT posterior = 5 citas C-01…C-05 + 1 notificación N-01 + 0 literales basura) y clon convergido a N1. Si el preflight (§5.4) falla, el plano condicionado se omite y el video sale en versión corta declarada (sin rellenar huecos).

Columnas: Plano | Inicio acum. | Rol/pantalla (D-37 §) | Acción a ejecutar en pantalla | Narración sugerida (1 frase, texto a decir) | Dato demo/oráculo (con línea) | Duración | Referencia visual (ruta, sin copiar) | Condición.

| Plano | Inicio | Rol / D-37 § | Acción | Narración modelo | Oráculo | Duración | Ref. visual | Condición |
|---|---|---|---|---|---|---|---|---|
| T0 | 0:00 | Título | Tarjeta de título (16:9) | «SERVITEC: recorrido funcional de respaldo» | — | 0:20 | — | — |
| 1 | 0:20 | Público/cliente §4.1-4.2 | Portal sin cuenta → sección PC COMBOS | «El portal público muestra combos con precio» | Tarjetas visibles P-06 | 0:50 | `../D-37-manual-de-usuario/_evidencias/D-37-07-catalogo-combos.png` | — |
| 2 | 1:10 | Cliente §4.2 | Buscar/ver detalle por categoría | «Buscamos dos productos del catálogo demo» | Alienware m16 R2 S/ 1800 stock 5 (`R__03:25`); Acer Aspire 5 S/ 700 stock 12 (`R__03:32`) | 1:00 | P-06 (contexto); filtros HU-02/16/17/18 sin captura | Login cliente §2.3 previo (sin captura) |
| 3 | 2:10 | Cliente §4.3 | Registro de Citas: asesor, tipo Presencial/Virtual, día, franja LIBRE → enviar | «El cliente solicita una cita en una franja libre» | Tipos Presencial/Virtual (`R__03:92-95`); estado resultante Pendiente (HU-03) | 1:10 | `../D-37-manual-de-usuario/_evidencias/D-37-08-formulario-cita.png` (P-07) | Sesión cliente iniciada |
| 4 | 3:20 | Cliente §4.4-4.5 | Mis citas → cancelar una → leer notificación | «Cancelar no borra: cambia el estado y avisa» | C-04 Cancelada + N-01 `Tu cita fue cancelada` (D-63 `:80,88-90`) | 0:50 | Sin captura depositada — respaldo HU-30/HU-05/HU-35, D-34 §§6.7/7.1/8 | — |
| 5 | 4:10 | Admin/asesor §2.1/§6.1 | Login panel con cuenta demo `@servitec.pe` (referida, sin transcribir contraseña) | «Ahora el panel de administración» | Credencial referida | 0:30 | `../D-37-manual-de-usuario/_evidencias/D-37-06-login-admin.png` (P-01) | — |
| 6 | 4:40 | Administrador §6.2 | Dashboard: indicadores y próximas citas | «El dashboard resume catálogo e inventario» | HU-36/HU-37 | 0:40 | `../D-37-manual-de-usuario/_evidencias/D-37-02-dashboard-admin.png` (P-02) | No presentar como vista del asesor |
| 7 | 5:20 | Administrador §6.3 | Catálogo e inventario: verificar oráculos y stock/bajo/agotados | «En inventario verificamos los mismos productos» | Alienware/Acer (`R__03:25,32`); HU-19..23 | 0:50 | `../D-37-manual-de-usuario/_evidencias/D-37-03-catalogo-inventario.png` (P-03) | — |
| 8 | 6:10 | Administrador §6.4 | Agenda: filtros, aprobar pendiente | «La agenda muestra los cuatro estados del relato» | C-01 Pendiente, C-02 Aprobada, C-03 Realizada, C-04 Cancelada (D-63 `:78-82`) | 0:50 | `../D-37-manual-de-usuario/_evidencias/D-37-05-agenda-citas.png` (P-04) | Basura previa ya limpiada por D-63 aplicado |
| 9 | 7:00 | Asesor §5.1-5.3 | Login asesor → solo sus citas → aprobar/completar | «El asesor solo ve su agenda» | HU-04/12/28/29/31/38 | 0:40 | Sin captura propia (prohibido mostrar P-02 como «vista asesor») | **Condicionado:** solo si el rol asesor entra y muestra agenda propia |
| 10 | 7:40 | Administrador §6.5 | Usuarios: buscar cliente por correo (mín. 3 caracteres) | «Los usuarios demo del dominio del proyecto» | Cuentas demo vía D-63 `:49-55` | 0:30 | `../D-37-manual-de-usuario/_evidencias/D-37-04-usuarios-roles.png` (**saneada**; nunca la original de D-35) | **Condicionado:** BD saneada y recaptura limpia (D-63 §6); si no, omitir |
| 11 | 8:10 | Público §4.7 | Locales, Delivery, Modelo de Negocio (barrido breve) | «Información útil: locales, delivery y modelo» | — | 0:40 | P-08/P-09/P-10 de D-37 (`D-37-09-ubicacion-local.png`, `D-37-10-delivery.png`, `D-37-11-modelo-negocio.png`) | — |
| 12 | 8:50 | Cliente §4.6 | Chat: consulta de presupuesto y de producto | «El asistente recomienda desde el catálogo demo» | Presupuesto 1800 → Alienware (`R__03:25`); precio Acer (`R__03:32`); hilo reducido de D-53 §3 turnos 1-3 | 0:50 | Sin captura depositada — respaldo HU-39..45, D-34 §9 | **Condicionado:** `chat_messages` resuelto + smoke superado; sin afirmar bot vivo (HU-44 No Done/HU-45 Parcial, E-03 vigente) |
| 13 | 9:40 | Cierre | Recap de estados de la agenda | «Pendiente, aprobada, realizada y cancelada: el relato completo» | C-01…C-05 + N-01 | 0:20 | — | — |

**Duración:** total **10:00** (0:20+0:50+1:00+1:10+0:50+0:30+0:40+0:50+0:50+0:40+0:30+0:40+0:50+0:20 = 600 s); si se omiten los planos condicionados 9+10+12 (−2:00) → versión corta declarada **8:00** (sin 9, 10, 12). Cada plano es un chunk ≤1:10 (principio de trocear, IBM/TechSmith). El índice de inicios acumulados (T0 0:00, 1 0:20, 2 1:10, 3 2:10, 4 3:20, 5 4:10, 6 4:40, 7 5:20, 8 6:10, 9 7:00, 10 7:40, 11 8:10, 12 8:50, 13 9:40) sirve para saltar al plano en clase sin rebobinar. Referencias visuales solo por ruta: ninguna imagen copiada ni incrustada en este documento; la P-05 se remite únicamente a la copia saneada de D-37.

## 5.4 Preflight exacto de producción (futura grabación, fuera de este circuito)

1. Converger el clon a N1 `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` (`git rev-parse HEAD` exacto; D-38 §2).
2. Levantar PostgreSQL 18, BD demo con Flyway V1-V4 + R__01-R__04 (D-38 §3.2), **aplicar `D-63-carga-demo.sql`** y verificar SELECT posterior (D-63 §7 paso 5: 5 citas + 1 notificación + 0 literales basura). Declarar en metadatos que la aplicación la hizo el carril backend — nunca afirmar aplicación hecha en esta corrida.
3. Resolver `chat_messages` en el monorepo (migración del carril backend) **antes** del plano 12; si no se resuelve, omitir plano 12 y declarar versión corta. Prohibido reinterpretar `ddl-auto: update` como persistencia verificada (D-53 §4 paso 2).
4. Variables solo por nombre: `SERVER_PORT=8080`, `VITE_PORT 5173/5174`, `VITE_API_URL`, `VITE_ADMIN_URL`, `SPRING_DATASOURCE_URL`, `DEEPSEEK_*` (sin clave → proveedor efectivo `local` declarado). Ningún valor en texto. Solo se usan las URLs documentadas `localhost:8080/5173/5174` y `:5432` (D-38 §3.3).
5. Smoke tipo D-40 superado (contexto carga sin tabla faltante) antes de grabar.
6. Ensayo cronometrado completo con la tabla §5.3 + prueba de grabación de 1 min (resolución, audio, cursor).
7. Grabar por **planos separados** (no una sola toma), 1920×1080, 30 fps, H.264 + AAC 48 kHz, Hybrid MP4 o MKV→remux MP4; escritorio limpio, notificaciones off, perfil de navegador dedicado.
8. Verificar cada oráculo línea a línea contra `R__03:25,32` y conservar tomas que evidencien límites (HU-44/E-03) sin regrabar a resultado positivo forzado (patrón D-53 §4 paso 8).
9. **Verificación offline:** desconectar red/Wi-Fi, reproducir el MP4 completo en el equipo de sustentación (video + audio audibles, sin streaming), copiar a USB y a segundo equipo.
10. **Saneamiento previo a cada toma:** demo `@servitec.pe` visible OK (no difuminar); ningún correo personal real en frame (plano 10 solo tras saneamiento de BD); credencial nunca en texto; ningún secreto/token en capturas de red.

## 5.5 Plan de contingencia en clase (si falla la demo en vivo)

1. **Disparador:** login expirado, red caída, pantalla lenta o error de app → no depurar en vivo; frase única («Pasamos a la grabación de respaldo, mismo recorrido») y reproducir el video local **sin depender de YouTube/red** (fallback en <30 s).
2. Reproducir en este orden: (a) video desde el inicio; (b) salto al plano por índice acumulado §5.3 si la falla es parcial; (c) si el video también falla, recorrer el storyboard con las rutas D-37 de §5.3 / este guion impreso.
3. Llevar **dos copias locales verificadas** (laptop de sustentación + USB) y segundo equipo con el archivo abierto en pausa.
4. No repetir la acción que falló en vivo frente al jurado.

## 5.6 Metadatos y nomenclatura del archivo futuro (plantilla vacía, no datos inventados)

- Nombre: `D-62-recorrido-funcional.mp4` en `_evidencias/` (solo al grabarlo de verdad) + copia de trabajo USB/laptop.
- Tabla de metadatos a rellenar **el día de la grabación**: fecha/hora, pin N1 verificado, entorno (local), navegador y versión, BD demo (constancia de aplicación D-63: fecha + SELECT posterior 5+1+0), proveedor efectivo del chat si plano 12 (`DeepSeek`/`local`), duración real, códec/resolución/fps, tamaño y SHA-256 del MP4.
- Al depositarlo: DEC de reemplazo y actualización del `donde` (nunca antes).

## 5.7 Trazabilidad

| Flujo/HU | Plano | Fuente (D-37 §, HU, D-34 §, oráculo) |
|---|---|---|
| Portal público / combos | 1 | D-37 §4.1-4.2; P-06 |
| Catálogo demo (oráculos) | 2, 7, 12 | `R__03:25` Alienware S/1800 stock 5; `R__03:32` Acer S/700 stock 12; HU-02/16/17/18 |
| Cita cliente (crear) | 3 | D-37 §4.3; tipos `R__03:92-95`; HU-03; estado Pendiente |
| Cancelar + notificación | 4 | D-37 §4.4-4.5; HU-30/HU-05/HU-35; C-04 + N-01 (D-63 `:80,88-90`) |
| Login panel | 5 | D-37 §2.1/§6.1; P-01; credencial referida |
| Dashboard admin | 6 | D-37 §6.2; HU-36/HU-37; P-02 |
| Agenda (4 estados) | 8, 13 | D-37 §6.4; C-01…C-05 (D-63 `:78-82`) |
| Vista asesor | 9 | D-37 §5.1-5.3; HU-04/12/28/29/31/38; sin captura propia |
| Usuarios demo | 10 | D-37 §6.5; cuentas D-63 `:49-55`; P-05 saneada de D-37 únicamente |
| Info pública | 11 | D-37 §4.7; P-08/P-09/P-10 |
| Asistente/chat | 12 | D-37 §4.6; HU-39..45, D-34 §9; D-53 §3 turnos 1-3; condicionado a `chat_messages` |

**Salvedades repetidas (§6 de la spec, intactas):** (1) sin video obtenido en esta corrida; (2) SQL D-63 no ejecutado en esta corrida, aplicación pendiente del carril backend; (3) `chat_messages`/D-40 0/7, plano 12 condicionado; (4) HU-44 No Done/HU-45 Parcial, E-03 vigente, sin afirmar «bot vivo»; (5) credencial demo referida, nunca transcripta, solo nombres de variables de secretos; (6) alcance ServitecPI vs. monorepo, sin checkout/servicios/tests aquí, prohibido depósito de media falsa.

**Referencias web consultadas por el planificador (con desvío declarado):** SlidesMate — https://slidesmate.com/blog/product-demo-presentation-guide (grabación corta del mismo flujo + capturas de respaldo y fallback <30 s); Waveup — https://waveup.com/blog/product-demo-presentation (video 2-3 min, copia offline, no depender del Wi-Fi del recinto); IBM Support — https://www.ibm.com/support/pages/create-screencasts-effective-training-demonstrations (storyboard con screenshots por paso + guion antes de grabar, ensayo, verificación de render); TechSmith — https://www.techsmith.com/blog/how-to-storyboard-a-video (storyboard objetivo→guion→escenas; shot-list numerada con duración); Castr — https://castr.com/blog/best-obs-settings-streaming-recording (H.264 1080p30 AAC 48 kHz, Hybrid MP4/MKV→MP4). **Desvío:** la web sugiere entregar el `mp4` con duraciones de 2-5 min; aquí manda D-40/D-53 (sin corrida en vivo producible) y el `contenido` «recorrido completo» por rol → guion+procedimiento sin video, tope 10:00 por la sustentación de 10 min de D-60, con versión corta declarada de 8:00; la nomenclatura/códec MP4 es especificación futura del preflight, no afirmación de archivo existente.
