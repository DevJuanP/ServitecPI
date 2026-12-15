# D-35 — Manifiesto de capturas de interfaz (inventario y SHA-256)

| Campo | Valor |
| --- | --- |
| Entregable | D-35 — Prototipos de interfaz (bloque 3 · AT2) |
| Actualización | 2026-12-15 — auditoría de solo lectura de los tres repositorios finales |
| Origen | assets/servitec/ — 13 archivos al 2026-12-15: 11 PNG históricos (01–11) + 2 SVG nuevos de D-30 (12-arquitectura-repos-finales.svg, 13-despliegue-docker-render.svg); enumerados con glob ordenado |
| Destino | entregables/D-35-prototipos-de-interfaz/_evidencias/ (10 copias); este manifiesto vive en _fuentes/ |
| Fecha de depósito | 2026-12-10 |
| Método de hash | hashlib.sha256 sobre el contenido binario completo de cada archivo |
| Método de copia | shutil.copyfile — copia binaria directa, sin recomprimir, redimensionar, recortar ni editar píxeles |
| Regla de nombre | se antepone el prefijo D-35- al nombre original nn-slug.png; esa regla es el mapa de equivalencias completo |
| Comprobación ejecutada | tamaño y SHA-256 de cada copia recalculados tras copiar y comparados con su origen: 10 de 10 idénticos (depósito 2026-12-10) |

> **Vigencia.** Las §§1–5 son el registro histórico del depósito 2026-12-10 y se conservan sin alterar tablas ni hashes. Las §§6–8 corresponden a la actualización 2026-12-15 (auditoría de solo lectura de los tres repositorios finales) y prevalecen para describir el estado actual de la correspondencia, el inventario de `assets/servitec/` y la verificación de hashes.

## 1. Inventario por par origen / copia

| # | Archivo original (assets/servitec/) | Bytes | SHA-256 origen | Copia (_evidencias/) | SHA-256 copia | ¿Idénticos? |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 01-arquitectura-monorepo.png | 2537756 | 21b1959a5a9bac9b222aca52ba3b95f084622b3c278a309d85c0bc7a70b771a6 | — (excluida: es de D-30) | — | no aplica |
| 2 | 02-dashboard-admin.png | 66369 | 7550de95a53847299ebdcc0851489c331e1d3c726cc399a81eada2cd97f12d4a | D-35-02-dashboard-admin.png | 7550de95a53847299ebdcc0851489c331e1d3c726cc399a81eada2cd97f12d4a | sí |
| 3 | 03-catalogo-inventario.png | 98775 | 7636b438d7972fa32ba78a156ca1ee4171636b6b4025d6104c350f5f15caf445 | D-35-03-catalogo-inventario.png | 7636b438d7972fa32ba78a156ca1ee4171636b6b4025d6104c350f5f15caf445 | sí |
| 4 | 04-usuarios-roles.png | 93786 | 19c5de1d41040e53c2dcfb7624dd0f619256a0b3f0849f0580266ca4a3b2a0ac | D-35-04-usuarios-roles.png | 19c5de1d41040e53c2dcfb7624dd0f619256a0b3f0849f0580266ca4a3b2a0ac | sí |
| 5 | 05-agenda-citas.png | 99992 | cbec7aeff8a718273ba0991275f95009ed305d5e40b14c6adff2c23a105c7afc | D-35-05-agenda-citas.png | cbec7aeff8a718273ba0991275f95009ed305d5e40b14c6adff2c23a105c7afc | sí |
| 6 | 06-login-admin.png | 82373 | a33b5918ee565eb95c1814daf4b6cb2d79290c3361de3ee324f2641965cea391 | D-35-06-login-admin.png | a33b5918ee565eb95c1814daf4b6cb2d79290c3361de3ee324f2641965cea391 | sí |
| 7 | 07-catalogo-combos.png | 340996 | 95da06a8b2227d570f2aafd34ea1d3642d50b4afe4d41c14fbdaaee7b6f4d0f9 | D-35-07-catalogo-combos.png | 95da06a8b2227d570f2aafd34ea1d3642d50b4afe4d41c14fbdaaee7b6f4d0f9 | sí |
| 8 | 08-formulario-cita.png | 45613 | f68cfc4f8251d0e95b711a4bef7da1459e2ac943115157f03847767b2eba3ec3 | D-35-08-formulario-cita.png | f68cfc4f8251d0e95b711a4bef7da1459e2ac943115157f03847767b2eba3ec3 | sí |
| 9 | 09-ubicacion-local.png | 990105 | 2f35efda50955bfb8e833ffb87eb7bc884b452f521160b5d41f09b267c1b24f5 | D-35-09-ubicacion-local.png | 2f35efda50955bfb8e833ffb87eb7bc884b452f521160b5d41f09b267c1b24f5 | sí |
| 10 | 10-delivery.png | 163845 | 1fa8670b6c8755c4c6e08871827b63d81594a9abd1711bfa7a877be7b18a3448 | D-35-10-delivery.png | 1fa8670b6c8755c4c6e08871827b63d81594a9abd1711bfa7a877be7b18a3448 | sí |
| 11 | 11-modelo-negocio.png | 275115 | 18ca8a4e70d184546b67ce853ebe4343392bf5b135180407a085dbbd3adc3077 | D-35-11-modelo-negocio.png | 18ca8a4e70d184546b67ce853ebe4343392bf5b135180407a085dbbd3adc3077 | sí |

## 2. Clasificación visual de las capturas

Lectura directa de cada PNG. Ninguna captura muestra la barra de dirección del navegador, de modo que la ruta URL no consta en la imagen: la pantalla se identifica por el texto visible (menú, título o encabezado) y no se reconstruye ninguna ruta.

| P | Copia | Pantalla visible | Rol evidenciado | Acción visible | Estado evidenciado | Observaciones |
| --- | --- | --- | --- | --- | --- | --- |
| P-01 | D-35-06-login-admin.png | Panel de Administración — «Inicie sesión para continuar» | Pre-autenticación; el cartel indica que solo administradores y asesores pueden acceder | «Iniciar sesión» | Normal (formulario inicial con credencial demo visible a propósito) | Sin chip de sesión; el pie anuncia el acceso del rol asesor |
| P-02 | D-35-02-dashboard-admin.png | Panel de Administración · Dashboard («Bienvenido, Administrador Servitec») | Administrador (menú lateral y pie de sesión) | Navegación lateral Dashboard / Catálogo / Usuarios / Citas y «Cerrar sesión» (contenido de solo lectura) | Normal (poblado) | KPIs de catálogo e inventario, resumen y próximas citas con datos; aviso emergente de inicio de sesión correcto (retroalimentación de éxito, no estado de error ni de carga) |
| P-03 | D-35-03-catalogo-inventario.png | Panel de Administración · Catálogo e Inventario | Administrador | «+ Nuevo Producto»; editar y eliminar por fila | Normal (poblado) | Tabla con precio, stock y categoría; los stock 0 son valores del dato, no estado vacío de interfaz |
| P-04 | D-35-05-agenda-citas.png | Panel de Administración · Agenda de Citas | Administrador | «+ Nueva Cita», filtros de asesor y de estado, «Limpiar»; aprobar o rechazar solo en la fila pendiente recuadrada | Normal (poblado) | Estados del dato: Realizada / Cancelada / Pendiente. Registros de prueba visibles con texto sin sentido, remitidos a limpieza en D-63 |
| P-05 | D-35-04-usuarios-roles.png | Panel de Administración · Usuarios | Administrador | «+ Nuevo Asesor», buscador «Buscar Clientes», eliminar por fila | Normal (poblado) | Tabla de usuarios con rol y estado. Excepción de datos: fila de un usuario de prueba con una dirección personal real de un integrante, depositada tal cual y remitida a D-63 (ver §5) |
| P-06 | D-35-07-catalogo-combos.png | Portal · sección «PC COMBOS» del catálogo | Público / cliente (chip de sesión visible) | «COMPRAR AHORA» | Normal (poblado) | Tarjetas de combos con especificaciones y precio; incluye el menú superior del portal |
| P-07 | D-35-08-formulario-cita.png | Portal · Registro de Citas | Cliente (bloque «Datos del cliente» poblado) | Selección de asesor, tipo de cita, día de la semana y franja horaria LIBRE | Vacío parcial + normal | El panel superior derecho dice literalmente «No tienes citas registradas», mientras el formulario y la disponibilidad semanal están poblados. Única evidencia de estado vacío del conjunto |
| P-08 | D-35-09-ubicacion-local.png | Portal · Nuestros Locales (dirección y mapa del local) | Público (sin chip de sesión visible) | «Abrir en Maps» | Normal | Mapa incrustado ya cargado y fotografía del local; no se aprecia indicador de carga |
| P-09 | D-35-10-delivery.png | Portal · «Opciones de Delivery» | Cliente (chip de sesión visible) | «REALIZAR PEDIDO» | Normal | Contenido informativo del envío express |
| P-10 | D-35-11-modelo-negocio.png | Portal · Modelo de Negocio | Público (sin chip de sesión visible) | Reproducir los videos embebidos | Normal | Texto institucional y dos videos de YouTube embebidos con miniatura visible |

## 3. Reconciliación de conteo

| Medición | Valor |
| --- | --- |
| Campo donde del JSON antes de este depósito | «Diecisiete capturas del sistema construido, superiores a cualquier mockup» |
| PNG reales en assets/servitec/ (glob ordenado) | 11 (archivos 01 a 11) |
| Pantallas de interfaz depositadas en D-35 | 10 (archivos 02 a 11) |
| Excluidas | 1 — 01-arquitectura-monorepo.png, infografía de estructura del monorepo, no es pantalla y ya está depositada byte-idéntica en D-30 |
| Otros PNG de pantallas en el repositorio | Ninguno fuera de las evidencias ya depositadas en D-30 y D-34 |

El conteo de diecisiete no se fuerza: la evidencia real disponible son 11 PNG, de los cuales 10 son pantallas de interfaz. El campo donde se corrige para reflejar la medición, no la cifra previa.

## 4. Cobertura de estados

| Estado | ¿Evidenciado visualmente? | Detalle |
| --- | --- | --- |
| Normal / poblado | Sí | P-01 a P-06 y P-08 a P-10, todas con contenido cargado |
| Vacío | Parcial | Solo P-07, con el texto literal «No tienes citas registradas» en el panel de citas del cliente |
| Error | No | Ninguna captura muestra mensaje de fallo ni acción de recuperación o reintento |
| Carga | No | Ninguna captura muestra indicador de progreso ni esqueleto de carga |

Advertencias:

- Los distintivos Cancelada y Pendiente de P-04, y el recuento de canceladas de P-02, son estados del dato de la cita, no estados de interfaz: no se contabilizan como error, carga ni vacío.
- No existe captura de una vista propia del rol asesor. El login de P-01 anuncia que los asesores acceden al panel y P-04 los nombra como filtro y columna, pero ninguna imagen es una pantalla exclusiva de asesor: la ausencia se declara.
- La cobertura completa de error y carga exigiría capturar esos estados desde el sistema en marcha; queda fuera de este depósito y se anota como hueco para D-37 o D-40 si procede. No se fabrican pantallas ni se alteran las existentes para simularlos.

## 5. Nota de datos personales y demo

- Datos demo visibles a propósito (criterio del plan de acción, Fase 0): las cuentas del dominio corporativo del proyecto y la credencial demo del login se mantienen visibles y no se difuminan.
- Excepción única: 04-usuarios-roles.png (P-05) muestra, en la fila de un usuario de prueba, una dirección de correo personal real de un integrante del equipo. Se deposita tal cual, byte-idéntica, sin difuminar ni editar píxeles, porque ya está versionada en assets/servitec/ y es la única evidencia visual del módulo de usuarios. Su saneamiento se remite a D-63: tras limpiar la base se recaptura la pantalla y esta copia se reemplaza por la nueva, byte-idéntica, actualizando su SHA-256. Este manifiesto no transcribe esa dirección.
- Los registros de prueba de 05-agenda-citas.png (P-04) se remiten a la misma limpieza de D-63; no son datos personales reales.
- Por regla, no se transcribe en texto ninguna dirección de correo ni teléfono de las filas de las capturas, ni la contraseña demo: esos valores solo constan dentro de las imágenes.

## 6. Actualización 2026-12-15: repositorios finales y versión de las capturas

Pines congelados de la auditoría de solo lectura (`docs/repos-finales.md` §1, fecha de auditoría 2026-12-15): `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760` (`../repos-finales/Fron-Servitec`), `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544` (`../repos-finales/Servitec-admin-front`) y `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (`../repos-finales/Servitec-api`). El monorepo legado queda solo como procedencia histórica declarada (`docs/repos-finales.md` §1; `AGENTS.md`).

Las diez copias de `_evidencias/` (P-01…P-10, archivos 02–11) son las mismas del depósito 2026-12-10, con origen en `assets/servitec/`, conservadas byte-idénticas, no recapturadas contra los HEADs finales y correspondientes a una versión previa de la interfaz. No se crearon capturas nuevas, no se editaron imágenes y no se cambiaron hashes.

Evidencias de la diferencia por lectura del código final:

- **P-01** (login): la captura muestra la credencial demo precargada (ver §2); en el código final `Servitec-admin-front/src/pages/login/Login.jsx:8-9` inicializa correo y contraseña vacíos, con placeholders en `:58-59,73-75` y aviso demo en el pie en `:89-91` (contenido no transcrito).
- **P-02** (dashboard): la captura muestra «Bienvenido, Administrador Servitec» y KPIs de 59 productos y 3 agotados; el código final `src/pages/dashboard/Dashboard.jsx:342-350` usa el título «Dashboard» con subtítulo, `:353-407` define los KPIs «Productos en catálogo», «Agotados», «Total de citas» y «Efectividad», y `:308-337` contiene esqueleto de carga y error con reintento.
- **P-06** (catálogo/combos): la captura muestra «PC COMBOS»; el código final `Fron-Servitec/src/pages/productos/Productos.jsx:17,26-45,104-145,147` pagina el catálogo de 12 en 12 y `src/servicios/productos.js:66` denomina la categoría «PC Armadas y Combos».
- **P-08** (Nuestros Locales): la captura muestra dirección, mapa, fotografía y botón «Abrir en Maps»; `src/pages/locales/Locales.jsx:6-19,21-60` lista dos locales con iframe de mapa y datos, sin fotografía ni botón.
- **P-10** (Modelo de Negocio): la captura muestra dos videos embebidos; `src/pages/negocio/Negocio.jsx:63-82` define tres guías con video de YouTube.
- **Chat/asistente:** ausente en todas las capturas; presente en el código final en `Fron-Servitec/src/App.jsx:2,10` (componente `src/componentes/bot/chatBot.jsx:6-11,277-347,363-399`) y en `Servitec-admin-front/src/pages/dashboard/Dashboard.jsx:7,612` (componente `src/components/Chatbot.jsx:77`).

Inventario actual de `assets/servitec/` (2026-12-15): 13 archivos = 11 PNG históricos (01–11) + 2 SVG nuevos de D-30 (`12-arquitectura-repos-finales.svg`, `13-despliegue-docker-render.svg`). D-35 usa 10 PNG (02–11) y excluye `01-arquitectura-monorepo.png` como infografía histórica conservada en D-30 junto a los dos SVG nuevos; los SVG 12 y 13 no son pantallas y no se copian a D-35. `_evidencias/` sigue conteniendo exactamente 10 PNG.

## 7. Correspondencia de rutas en el código final

La correspondencia se verificó por lectura de los HEADs finales (§6); la ruta es la del código final y no consta en las imágenes porque ninguna captura muestra la barra de dirección del navegador.

| P | Pantalla capturada | Ruta verificada en el código final | Archivo:línea |
| --- | --- | --- | --- |
| P-01 | Panel de Administración (login) | `/login` | `Servitec-admin-front/src/App.jsx:34-38`; `src/pages/login/Login.jsx:45-46,88-89` |
| P-02 | Dashboard del administrador | `/` (roles admin y asesor) | `Servitec-admin-front/src/App.jsx:46-50`; `src/layouts/AdminLayout.jsx:97-102`; `src/pages/dashboard/Dashboard.jsx:149-350` |
| P-03 | Catálogo e inventario | `/catalogo` (solo admin) | `Servitec-admin-front/src/App.jsx:51-55` |
| P-04 | Agenda de citas | `/citas` (admin y asesor) | `Servitec-admin-front/src/App.jsx:56-60` |
| P-05 | Usuarios y roles | `/usuarios` (solo admin) | `Servitec-admin-front/src/App.jsx:66-70` |
| P-06 | Portal catálogo/combos | `/productos` y `/productos/:categoria` (subcategoría combos) | `Fron-Servitec/src/main.jsx:32-33`; `src/pages/productos/Productos.jsx:26-45,76-80` |
| P-07 | Portal registro de citas | `/citas` | `Fron-Servitec/src/main.jsx:34`; `src/pages/citas/FormularioCitas.jsx:5-7,15`; `src/pages/citas/components/MisCitas.jsx:58` |
| P-08 | Portal Nuestros Locales | `/locales` | `Fron-Servitec/src/main.jsx:28`; `src/componentes/header/Header.jsx:10`; `src/pages/locales/Locales.jsx:21-60` |
| P-09 | Portal Delivery | `/delivery` | `Fron-Servitec/src/main.jsx:27`; `src/componentes/header/Header.jsx:11`; `src/pages/delivery/Delivery.jsx:17-62,126` |
| P-10 | Portal Modelo de Negocio | `/negocio` | `Fron-Servitec/src/main.jsx:29`; `src/componentes/header/Header.jsx:12`; `src/pages/negocio/Negocio.jsx:63-82` |

Vistas/rutas del código final sin captura en D-35:

- **Portal público** (`Fron-Servitec/src/main.jsx:24-40`): Home `/` (:26), `/pago` (:30), `/servicios` (:31), `/login` (:35), `/register` (:36), `/mapsite` (:37), `/productos/detalle/:id` (:38) y `/users` (:39); además, notificaciones de cabecera (`src/componentes/header/Header.jsx:96-100`) y chat flotante (`src/App.jsx:2,10`).
- **Panel de administración**: `/citas/nueva` (`Servitec-admin-front/src/App.jsx:61-65`; `src/pages/citas/NuevaCita.jsx:203`) y chatbot (`src/pages/dashboard/Dashboard.jsx:7,612`; `src/components/Chatbot.jsx:77`).
- **Rol asesor**: sin vista exclusiva capturada; comparte `/` y `/citas` con `RoleRoute` para admin/asesor (`Servitec-admin-front/src/App.jsx:46-60`), el menú se filtra por rol (`src/layouts/AdminLayout.jsx:97-102,114-116`) y el Dashboard adapta sus datos por rol (`src/pages/dashboard/Dashboard.jsx:150,167-169,356-406`).

Estados presentes en código y no evidenciados en las capturas (sin ejecución): Dashboard `Dashboard.jsx:308-319` (esqueleto de carga) y `:321-337` (error con «Reintentar»); Login `Login.jsx:50,82-84` (error y carga del botón); Citas `src/pages/citas/Citas.jsx:295,435-447` (carga, error con «Reintentar», vacío «Aún no hay citas» y «Sin coincidencias»); Usuarios `src/pages/usuarios/Usuarios.jsx:255` (vacío «No hay usuarios registrados»); Productos `Fron-Servitec/src/pages/productos/Productos.jsx:196,311-320` («Cargando catálogo…» y error con «Reintentar»); MisCitas `src/pages/citas/components/MisCitas.jsx:58` (vacío «No tienes citas registradas», que coincide con el vacío parcial de P-07). La matriz de estados del §4 no cambia.

## 8. Verificación de hashes, validación, regeneración y no ejecución

- **Recálculo de hashes.** Los SHA-256 del §1 se conservan sin cambiar. En esta ejecución (2026-12-15) se intentó recalcular los 10 pares origen/copia con `python -c` + `hashlib.sha256` sobre `assets/servitec/02`…`11` y `_evidencias/D-35-02`…`11`. Resultado literal observado: **10 de 10 coinciden con §1**, tanto el origen como la copia con su valor declarado, y cada par es byte-idéntico. No se inventó ningún hash. En comandos iniciales de comprobación (`git branch --show-current` y `ls entregables/D-35-prototipos-de-interfaz/_evidencias`) el shell devolvió literalmente `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}`; la contingencia con `python -c` y comandos simples por separado permitió completar el recálculo y el resto de pasos mecánicos.
- **SHA-256 del documento principal actualizado.** `entregables/D-35-prototipos-de-interfaz/D-35-prototipos-interfaz.md` (tras la edición final de esta corrida): `00b63b6f5f327f896d04f3c210f3fd6f209e803cc84fcdb62cd506d362a887b3`. Este manifiesto no se auto-hashea.
- **Validación.** `data-entregables.json` válido con `json.load` y D-35 con `estado: hecho`, `falta: ""`, `dependeDe: []` y destino `entregables/D-35-prototipos-de-interfaz/`; sintaxis de `entregables/generar-entregables.py` válida con `ast.parse`.
- **Regeneración (salidas reales).** `python build.py` → `Generado: index.html`; `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (44 completados, 0 iniciados, 0 pendientes)`. La ficha `D-35-prototipos-de-interfaz.md`, `entregables/README.md` e `index.html` se regeneraron, no se editaron a mano.
- **No ejecutado.** No se levantaron API ni fronts, no se ejecutaron pruebas, build de la aplicación ni smoke; no se hicieron capturas, video ni mockups nuevos; no se afirma funcionamiento en vivo ni equivalencia píxel a píxel. La revisión de los repositorios finales fue de solo lectura y no se modificó `../repos-finales/`.
- **Barrido de secretos y datos.** No se abrió ni transcribió ningún `.env`, `JWT_SECRET`, `DEEPSEEK_API_KEY`, token, hash BCrypt ni contraseña demo (solo se nombran variables cuando aplica); `@servitec.pe` y la credencial demo se mantienen sin difuminar; P-05 no se copió, recortó ni editó y su saneamiento sigue remitido a D-63; no se copió código de los repositorios finales.
