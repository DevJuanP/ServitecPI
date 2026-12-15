# D-37 — Manual de usuario de SERVITEC

Recorrido por rol (cliente, asesor y administrador) del sistema SERVITEC, con las 10 capturas P-01…P-10 del depósito histórico 2026-12-10 de D-35, reutilizadas en `_evidencias/` de este entregable; son de una versión previa de la interfaz y no fueron recapturadas contra los HEADs finales. El estado actual se contrastó por lectura con los tres repositorios finales —`Fron-Servitec` (`main @ 163cf4e9d0d055ffaa932dc70186d17554291760`), `Servitec-admin-front` (`main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`) y `Servitec-api` (`main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`), según D-36— y con D-34 actualizado (32 operaciones). Cada tarea sigue el patrón: **Objetivo → Antes de empezar → Pasos → Evidencia → Límites** (cuando aplica). La evidencia de cada tarea se declara en su línea «Evidencia»: «Captura P-xx» cuando hay imagen, o el rótulo «Sin captura depositada» con su respaldo en HU (D-20 reauditado 2026-12-15), en una sección de D-34 o en el código final. Lo afirmado se respalda en HU-01..45 (D-20 reauditado 2026-12-15), D-34, D-35 §2.1 y las funciones nuevas fuera del backlog (escalamiento, feedback, analytics y rate limit).

> **Actualización 2026-12-15 (auditoría de solo lectura de los tres repositorios finales).** Fuente actual: `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760`, `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544` y `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (`docs/repos-finales.md` §1). Método de verificación: lectura de código; no se ejecutaron la aplicación, pruebas ni smoke. Las capturas corresponden a la versión previa del depósito 2026-12-10 y no sustituyen la lectura del código final.

> Convenciones de lectura: los nombres de controles de la interfaz van en **negrita** exactamente como se ven en pantalla. Las capturas no muestran la barra de direcciones; la ruta de cada pantalla se toma de la lectura del código final (D-35 §2.1), no de la imagen. Las rutas se citan como rutas verificadas en código; direcciones/puertos de arranque siguen remitidos a D-38 (§3.3). Los textos de interfaz descritos como actuales proceden del código final y, cuando difieren de las capturas previas, se identifican expresamente.

## 1. Antes de empezar

**Objetivo:** saber qué es SERVITEC, con qué rol va a trabajar y qué necesita para entrar.

**Qué es SERVITEC.** Es la aplicación web de la tienda SERVITEC: un portal público/cliente con catálogo de productos y combos, información de locales, delivery y modelo de negocio, y un panel de administración para gestionar catálogo e inventario, usuarios, citas y el tablero general. La versión actual se identifica en D-36 como tres repositorios finales en rama `main`: `Fron-Servitec` (portal público), `Servitec-admin-front` (panel de administración) y `Servitec-api` (API REST y migraciones), con los HEADs `163cf4e9d0d055ffaa932dc70186d17554291760`, `da7b5c28b94abc8a0e9afc4c48490ad95babf544` y `8366a31d1f2f7a724b063dafbe0a296d41fbe152`. El monorepo legado `SERVITEC-Monorepo` (`main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3`) se cita solo como procedencia histórica. Las capturas corresponden a una versión previa (depósito 2026-12-10) y no sustituyen la lectura del código final.

**Roles (D-34 §2).** Hay tres roles con sesión: **ADMINISTRADOR**, **ASESOR** y **CLIENTE**. El panel de administración es solo para administradores y asesores; el portal es público en su parte informativa y de cliente en las funciones con cuenta. En el panel, el acceso de un cliente se deniega (`Servitec-admin-front/src/auth/AuthContext.jsx:20-25,47-49`; toast «Acceso denegado: solo administradores y asesores»). En el portal, las entradas **Citas** y **Modalidad de Pago** aparecen con rol `cliente`, y **Panel Admin** (enlace externo a `VITE_ADMIN_URL`) con rol `admin`/`asesor` (`Fron-Servitec/src/componentes/header/Header.jsx:65-90`).

**Antes de empezar (prerrequisitos de acceso).** El sistema debe estar en marcha según la guía de instalación: remítase a D-38 §3.3 (puertos y URLs por defecto), §4 (arranque local), §5 (verificación) y §7 (problemas). Este manual no reproduce esas direcciones porque las capturas no muestran la barra de direcciones.

**Convención de evidencia.** Cada tarea declara su evidencia. Donde dice «Sin captura depositada», el paso se respalda solo en la historia/tarea indicada (HU/D-34) y no debe leerse como si se hubiera visto en pantalla. El mapa completo rol ↔ pantalla ↔ captura está en el §3.

**Datos demo y copia saneada.** Las capturas contienen datos demo visibles a propósito para la sustentación (cuentas `@servitec.pe` y la credencial demo del login), que se mantienen sin difuminar conforme a `AGENTS.md`. La única excepción es la copia de la pantalla de usuarios (P-05), saneada en una sola celda que contenía un dato personal real ajeno al demo; el detalle auditable (rectángulo, hash antes/después y verificaciones) está en `_fuentes/D-37-manifiesto-capturas.md`. D-35 conserva su P-05 original byte-idéntica (sin sanear); D-37 mantiene la copia saneada del depósito 2026-12-10 sin modificar imágenes; el saneamiento definitivo sigue remitido a D-63.

## 2. Acceso y sesión (común)

### 2.1 Entrar al panel (administrador y asesor)

**Objetivo:** iniciar sesión en el panel de administración.

**Antes de empezar:** rol ADMINISTRADOR o ASESOR; sistema en marcha según D-38 §3.3.

**Pasos:**

1. Abra la ruta `/login` del panel (`Servitec-admin-front/src/App.jsx:34-38`; dirección del panel remitida a D-38 §3.3).
2. Confirme el título «Panel de Administración» y el subtítulo «Inicie sesión para continuar» (`Servitec-admin-front/src/pages/login/Login.jsx:45-46`).
3. Revise los campos **Correo electrónico** y **Contraseña**. En la captura P-01 (versión previa) aparecen precargados con la credencial demo; en el código final `Login.jsx:8-9` los campos inician vacíos, con placeholders (`:58-59,73-75`) y aviso demo en el pie (`:89-91`, contenido no transcrito; DEC-062).
4. Pulse el botón **Iniciar sesión** (en carga, «Iniciando sesión...»; `Login.jsx:82-84`).
5. Resultado esperado: se redirige a `/` o a la ruta guardada y se muestra el toast «Login exitoso» (`Login.jsx:26-27`). El pie anuncia «Solo administradores y asesores pueden acceder.» (`Login.jsx:88`). Si la API rechaza el acceso, el error se muestra en `.login-error` y como toast (`Login.jsx:30-32,50`); si un cliente inicia sesión, el panel cierra la sesión y muestra «Acceso denegado: solo administradores y asesores» (`AuthContext.jsx:20-25,47-49`).

**Evidencia:** Captura P-01 (§2, figura P-01).

![Panel de Administración: inicio de sesión](_evidencias/D-37-06-login-admin.png)

*Figura P-01 — Panel de Administración, inicio de sesión (pre-autenticación). Fuente: captura del depósito histórico 2026-12-10 en D-35 (P-01), versión previa no recapturada contra los HEADs finales. Copia en `_evidencias/D-37-06-login-admin.png`.*

### 2.2 Registrar una cuenta de cliente

**Objetivo:** crear una cuenta con rol cliente.

**Antes de empezar:** no tener sesión iniciada como cliente; puede entrar desde el enlace **Crear cuenta** de la cabecera del portal (`Fron-Servitec/src/componentes/header/Header.jsx:102-123`) o desde `/register` (`Fron-Servitec/src/main.jsx:36`), al que también enlaza `/login` (`Fron-Servitec/src/pages/logReg/login.jsx:111-118`).

**Pasos:**

1. Confirme el título «Crear cuenta» y el subtítulo «Regístrate para agendar y gestionar tus citas» (`Fron-Servitec/src/pages/logReg/register.jsx:77-78`).
2. Complete **Nombre completo**, **Correo electrónico**, **Contraseña** (placeholder «Mínimo 6 caracteres») y **Repetir contraseña** (`register.jsx:82-117`). La pantalla valida que la contraseña tenga al menos 6 caracteres y que ambas coincidan (`register.jsx:29-36`).
3. Pulse **Crear cuenta** (en carga, «Creando cuenta…»; `register.jsx:125-134`).
4. Resultado esperado: la cuenta se crea con rol cliente (HU-08) y la interfaz navega a `/login` (`register.jsx:46-49`). Errores visibles: 409 «Ese correo ya está registrado. Inicia sesión.» y 400 u otros con mensaje de la API o texto genérico (`register.jsx:54-66`). La API admite apellido y teléfono opcionales (D-34 §4.1), pero la pantalla no los pide.

**Evidencia:** Sin captura depositada — respaldo HU-08, D-34 §4.1 y código final `Fron-Servitec/src/pages/logReg/register.jsx` (versión previa no recapturada).

### 2.3 Iniciar sesión como cliente

**Objetivo:** entrar al portal con la cuenta de cliente.

**Antes de empezar:** cuenta de cliente creada (§2.2).

**Pasos:**

1. Abra `/login` (`Fron-Servitec/src/main.jsx:35`) desde **Iniciar sesión** en la cabecera (`Fron-Servitec/src/componentes/header/Header.jsx:102-123`).
2. Confirme el título «Iniciar sesión» y el subtítulo «Accede a tu cuenta de SERVITEC» (`Fron-Servitec/src/pages/logReg/login.jsx:69-70`).
3. Ingrese **Correo electrónico** y **Contraseña** y pulse **Ingresar** (en carga, «Ingresando…»; `login.jsx:74-108`).
4. Resultado esperado: se guardan token, nombre y rol en `localStorage` y la interfaz navega a `/` (`login.jsx:36-46`). Errores visibles: 401 «Correo o contraseña incorrectos.», 403 «Tu cuenta está inactiva. Contacta al administrador.» y otro «No se pudo iniciar sesión. Revisa tu conexión e inténtalo otra vez.» (`login.jsx:47-58`).

**Evidencia:** Sin captura depositada — respaldo HU-01, D-34 §4.2 y código final `Fron-Servitec/src/pages/logReg/login.jsx`.

### 2.4 Ver el perfil y el rol de la sesión

**Objetivo:** confirmar qué usuario y rol tiene la sesión activa.

**Pasos:**

1. En el portal, la cabecera muestra el avatar/inicial y el nombre; al desplegar el menú de usuario se ven el nombre y el rol (`Fron-Servitec/src/componentes/header/Header.jsx:125-159,174-212`).
2. En el panel, la barra lateral y la barra superior muestran el nombre y el rol («Administrador» o «Asesor») (`Servitec-admin-front/src/layouts/AdminLayout.jsx:172-188,221-229`).
3. Resultado esperado: se ven el nombre y el rol de la sesión; los datos provienen de `GET /api/user/myInfo` (`AuthContext.jsx:18-31,49-51`; HU-10; D-34 §7.1).

**Evidencia:** Sin captura depositada — respaldo HU-10, D-34 §7.1 y código final. (En las capturas del portal P-06 y P-09, versión previa, sí se ve un chip con el nombre del cliente y el control «Cerrar sesión», pero no el detalle de perfil.)

### 2.5 Sesión expirada

**Objetivo:** saber qué ocurre si la sesión vence.

**Pasos:**

1. En el panel, el interceptor de respuesta de `Servitec-admin-front/src/servicios/api.js:24-44` ante un 401 limpia `token`, `rolUsuario` y `nombreUsuario`, muestra el toast «Sesión expirada. Inicie sesión nuevamente.» y redirige a `/login`; ante un 403 muestra el toast «No tiene permisos para realizar esta acción».
2. En el portal, `Fron-Servitec/src/servicios/api.js:7-18` solo inyecta el JWT y no tiene interceptor de respuesta 401; el chat muestra «Tu sesión expiró. Inicia sesión para continuar y guardar tu historial.» ante 401 (`chatBot.jsx:151-160`) y ofrece **Iniciar sesión**.
3. La API responde 401 «No autenticado» (D-34 §2.1; HU-11). Vuelva a iniciar sesión según el rol (§2.1 o §2.3).

**Evidencia:** Sin captura depositada — respaldo HU-11 y D-34 §2.1. No se describen avisos visuales no verificados en la interfaz.

### 2.6 Cerrar sesión

**Objetivo:** terminar la sesión de forma segura.

**Antes de empezar:** sesión iniciada en el panel o en el portal.

**Pasos:**

1. En el panel, pulse el botón de salida al pie del menú lateral (título «Cerrar sesión»; visible en P-02 y en la copia saneada de P-05) (`Servitec-admin-front/src/layouts/AdminLayout.jsx:180-187`); navega a `/login` (`AdminLayout.jsx:109-112`).
2. En el portal, pulse **Cerrar sesión** en la cabecera o la opción homónima del menú desplegable (`Fron-Servitec/src/componentes/header/Header.jsx:161-169,182-210`); se borran las claves de sesión y se navega a `/` (`Header.jsx:27-34`).
3. Resultado esperado: la sesión se cierra (HU-09). La acción de cliente no llama a un endpoint de logout (D-34 §2).

**Evidencia:** Capturas P-02 y P-05 (versión previa; el control «Cerrar sesión» se ve al pie del menú lateral). En el portal, P-06 y P-09 (versión previa) muestran el chip de sesión del cliente con «Cerrar sesión»; este manual no afirma una ubicación distinta para el rol cliente más allá de lo visible en esas figuras y de la cabecera descrita.

## 3. Correspondencia rol ↔ pantalla ↔ captura

Tabla sin imágenes incrustadas. «Sin captura» significa que D-35 no depositó esa pantalla. Las filas P-01…P-10 describen la captura del depósito 2026-12-10 (versión previa); la ruta verificada y las etiquetas actuales proceden del código final (`Servitec-admin-front/src/App.jsx:32-75`; `Fron-Servitec/src/main.jsx:24-40`; D-35 §2.1).

| Rol | Pantalla | Ruta verificada en código final | Captura / evidencia |
| --- | --- | --- | --- |
| Administrador y asesor (pre-sesión) | Panel de Administración — inicio de sesión | `/login` | P-01 (`D-37-06-login-admin.png`) |
| Administrador | Panel · Dashboard (código final: «Dashboard») | `/` (admin/asesor) | P-02 (`D-37-02-dashboard-admin.png`) |
| Administrador | Panel · Catálogo e inventario | `/catalogo` (solo admin) | P-03 (`D-37-03-catalogo-inventario.png`) |
| Administrador | Panel · Agenda de citas | `/citas` (admin/asesor) | P-04 (`D-37-05-agenda-citas.png`) |
| Administrador | Panel · Usuarios | `/usuarios` (solo admin) | P-05 (`D-37-04-usuarios-roles.png`, copia saneada) |
| Público / cliente | Portal · Catálogo (captura previa: «PC COMBOS») | `/productos` y `/productos/:categoria` | P-06 (`D-37-07-catalogo-combos.png`) |
| Cliente | Portal · Registro de citas (código final: «Agendar cita») | `/citas` | P-07 (`D-37-08-formulario-cita.png`) |
| Público | Portal · Nuestros Locales | `/locales` | P-08 (`D-37-09-ubicacion-local.png`) |
| Público / cliente | Portal · Opciones de Delivery | `/delivery` | P-09 (`D-37-10-delivery.png`) |
| Público | Portal · Modelo de Negocio | `/negocio` | P-10 (`D-37-11-modelo-negocio.png`) |
| Público / cliente | Portal · Home | `/` | Sin captura |
| Público | Portal · Nuestros Servicios | `/servicios` | Sin captura |
| Público | Portal · Mapa de sitio | `/mapsite` | Sin captura |
| Público / cliente | Portal · Detalle de producto | `/productos/detalle/:id` | Sin captura |
| Cliente | Portal · Modalidad de Pago (solo cliente con token) | `/pago` | Sin captura |
| Público | Portal · `/users` (ruta declarada; componente alias `@`, URL fija local) | `/users` | Sin captura; no se afirma funcionamiento ni rol de acceso |
| Cliente | Registro de cliente | `/register` | Sin captura (HU-08, D-34 §4.1) |
| Cliente | Inicio de sesión de cliente | `/login` | Sin captura (HU-01, D-34 §4.2) |
| Cliente | Lista poblada «Mis citas» y botón de cancelar | `/citas` (panel «Mis citas») | Sin captura: solo el panel vacío de P-07 (HU-30, HU-05) |
| Cliente | Notificaciones (campana de cabecera, contador, marcar leída) | Cabecera del portal con sesión | Sin captura (HU-32..35, D-34 §8) |
| Cliente, asesor y administrador | Chat/asistente: chat flotante del portal y chatbot del Dashboard del panel | Global en el portal (`App.jsx:2,10`) y Dashboard del panel (`Dashboard.jsx:7,612`) | Sin captura depositada; presente en el código final como chat flotante del portal y chatbot del Dashboard del panel (rutas y archivos citados en §4.6) |
| Asesor | Asesor: tablero y agenda | `/` y `/citas` (mismas pantallas; menú filtrado; sin vista exclusiva) | sin captura exclusiva |
| Administrador | Alta de cita en nombre del cliente | `/citas/nueva` (solo admin) | Sin captura (HU-27, D-34 §6.6) |
| Administrador | Alta/edición de producto y de asesor, confirmación de eliminación de producto y detalle de producto | `/catalogo`, `/usuarios` (modales) y `/productos/detalle/:id` | Sin captura (solo se ven los botones de entrada en P-03/P-05) |
| Cliente | Checkout / pedido | — | Sin captura; el código final no implementa flujo de pedido/pago (solo `/pago` informativa) |

Estados de carga, error y vacío definidos en el código final y no capturados (D-35 §4 y manifiesto D-35 §7): se detallan en §4.2, §4.5, §4.6, §6.2–§6.5 y §7.

## 4. Cliente

### 4.1 Explorar el portal sin cuenta

**Objetivo:** recorrer las secciones públicas del portal sin iniciar sesión.

**Antes de empezar:** sistema en marcha (D-38 §§3.3–5); no hace falta cuenta para esta exploración.

**Pasos:**

1. Navegue por las rutas públicas del portal: Home `/`, `/productos`, `/servicios`, `/locales`, `/delivery`, `/negocio` y `/mapsite` (`Fron-Servitec/src/main.jsx:24-40`). La cabecera enlaza **Catálogo** (`/productos`), **Nuestros Servicios** (`/servicios`), **Nuestros Locales** (`/locales`), **Delivery** (`/delivery`) y **Modelo de Negocio** (`/negocio`) (`Header.jsx:7-13`). Sin sesión se ven además **Iniciar sesión** y **Crear cuenta** (`Header.jsx:102-123`).
2. En `/productos`, las tarjetas muestran categoría/subcategoría, nombre, descripción de hasta dos líneas, precio «S/ …» con «IGV incluido», stock («N en stock» o «Sin stock»), etiquetas «Agotado» o «Últimas N» (stock ≤ 3) y «Ver detalle» (`ProductoCard.jsx:20-77`). La captura P-06 (versión previa) muestra la sección «PC COMBOS»; en el código final el título de esa categoría es «PC Armadas y Combos» (`servicios/productos.js:61-66`).
3. En `/locales`, el código final muestra dos locales («Servitec Total» y «Wilson Centro Cómputo») con un mapa embebido (iframe), nombre y dirección (`Locales.jsx:6-19,21-60`). La captura P-08 (versión previa) muestra además fotografía y botón «Abrir en Maps», que no constan en `Locales.jsx`.
4. En `/negocio`, el código final muestra el texto institucional, «Los cuatro pilares del negocio», «Nuestros compromisos» y tres guías con video («¿Cómo elegir un teléfono?», «¿Cómo elegir una laptop?» y «Hardware vs Software») (`Negocio.jsx:63-82,160-175,178-208`). La captura P-10 (versión previa) muestra dos videos.

**Evidencia:** Capturas P-06, P-08 y P-10 (todas del depósito histórico 2026-12-10, versión previa). Las figuras se incrustan una sola vez en §4.2 (P-06) y §4.7 (P-08 a P-10); aquí se citan sin repetir la imagen.

### 4.2 Ver el catálogo

**Objetivo:** revisar los productos y combos del catálogo y sus precios.

**Antes de empezar:** portal abierto según D-38 §3.3.

**Pasos (con captura):**

1. Abra `/productos` o una categoría `/productos/:categoria` (`Fron-Servitec/src/main.jsx:32-33`); en la captura P-06 (versión previa) la sección se rotula «PC COMBOS».
2. Filtre por categoría o subcategoría en el panel lateral (árbol de `GET /api/categorias`; `Productos.jsx:88-102,223-260`).
3. Lea en cada tarjeta la categoría/subcategoría, el nombre, la descripción (dos líneas), el precio «S/ …» con «IGV incluido», el stock («N en stock» o «Sin stock»), las etiquetas «Agotado» o «Últimas N» (stock ≤ 3) y «Ver detalle» (`ProductoCard.jsx:20-77`). Al pulsar o activar con teclado una tarjeta se abre `/productos/detalle/:id` (`ProductoCard.jsx:20-31`; `main.jsx:38`; `ProductoDetalle.jsx:33-44`). El botón «COMPRAR AHORA» pertenece a la versión previa de P-06 y al componente `src/componentes/Producto/Producto.jsx:25`, que no está importado en ninguna ruta del código final; este manual **no** documenta carrito, pago ni confirmación (solo existe `/pago` informativa, `Pago.jsx:40-108`).
4. Ordene con el selector «Ordenar por»: «Relevancia», «Menor precio», «Mayor precio» o «Nombre A-Z» (`Productos.jsx:19-24,279-288`); el catálogo se pagina de 12 en 12 (`Productos.jsx:17,357-396`) y muestra «Mostrando X–Y de Z» (`:357-360`). La búsqueda «Buscar en esta página…» filtra solo la página visible (`Productos.jsx:154-159,265-276`).
5. En el detalle, revise el estado («Disponible · N unidades en stock» o «Agotado por el momento»; `ProductoDetalle.jsx:160-166`) y las acciones **Solicitar este equipo** o **Consultar disponibilidad** (enlazan a `/citas`) y **Seguir viendo catálogo** (enlaza a `/productos`) (`ProductoDetalle.jsx:179-186`). El detalle se arma consultando `GET /api/productos?size=500` y buscando el id, sin endpoint por identificador (D-34 §5.4; `ProductoDetalle.jsx:33-44`).

**Evidencia:** Captura P-06 (versión previa).

![Portal: sección PC COMBOS del catálogo](_evidencias/D-37-07-catalogo-combos.png)

*Figura P-06 — Portal, sección «PC COMBOS» del catálogo (captura previa). Fuente: captura del depósito histórico 2026-12-10 en D-35 (P-06), versión previa no recapturada contra los HEADs finales. Copia en `_evidencias/D-37-07-catalogo-combos.png`. La captura rotula «PC COMBOS»; el título en el código final es «PC Armadas y Combos».*

**Sin captura en D-35 (separado y rotulado):**

- Filtrar el catálogo por categoría y subcategoría — HU-02 (código final `Productos.jsx:88-102,223-260`).
- Ver el listado de productos con nombre, precio e imagen — HU-16 (`ProductoCard.jsx:20-77`).
- Ordenar por precio — HU-17 (`Productos.jsx:19-24,279-288`).
- Ver el detalle de un producto — HU-18 (`ProductoDetalle.jsx:33-88,160-186`). Nota de contrato: según D-34 §5.4, el detalle se arma desde el propio listado, sin un endpoint por identificador.
- Estados del código final no capturados: catálogo «Cargando catálogo…» (`Productos.jsx:196`) con esqueleto (`:320-329`), error «No se pudo cargar el catálogo» + **Reintentar** (`:311-319`), vacío «Sin coincidencias» / «No hay productos disponibles» (`:330-348`); detalle «Cargando detalle del producto…» (`ProductoDetalle.jsx:60-68`) y «Producto no disponible» + **Volver al catálogo** (`:71-88`).

**Evidencia:** Sin captura depositada para esos flujos y estados — respaldo HU-02, HU-16, HU-17, HU-18, D-34 §5.4 y código final.

### 4.3 Solicitar una cita

**Objetivo:** dejar creada una cita con un asesor, en el tipo y horario elegidos.

**Antes de empezar:** sesión de cliente iniciada (§2.3); la ruta `/citas` requiere sesión para registrar (`FormularioCitas.jsx:103-106`). En la captura P-07 (versión previa) el bloque «Datos del cliente» aparece poblado; sus valores no se transcriben en este manual.

**Pasos:**

1. Abra `/citas` (`Fron-Servitec/src/main.jsx:34`). En el código final la página lleva el encabezado «Agendar cita» (`FormularioCitas.jsx:177-205`); la captura P-07 (versión previa) muestra «Registro de Citas».
2. Revise **Datos del cliente**: **Nombre**, **Apellido**, **Correo electrónico** y **Teléfono** (`FormularioCitas.jsx:214-251`), prefijados desde `GET /api/user/myInfo` (`:54-63`).
3. En **Detalles de la cita**, elija **Asesor** («Seleccione asesor»), **Tipo de cita**, el día en el calendario semanal (HU-26) y una franja horaria (HU-25) (`FormularioCitas.jsx:253-302`). En la captura P-07 se ven «Disponibilidad semanal», «Franjas disponibles» y franjas **LIBRE**.
4. Complete **Descripción (opcional)** y pulse **Confirmar cita** (en carga, «Registrando...»; `FormularioCitas.jsx:304-324`).
5. Resultado esperado: toast «Cita registrada con éxito» (`FormularioCitas.jsx:125-126`); la cita queda creada en estado **Pendiente** (D-34 §6.5). Si la franja se solapa con otra cita, la API responde 409 y se muestra «Ese horario ya está ocupado» (HU-07; `FormularioCitas.jsx:137-138`); un 400 muestra «Elige una franja válida» (`:135-136`).
6. Resultado esperado del estado vacío: el panel «Mis citas» dice «No tienes citas registradas» (`MisCitas.jsx:54-60`, coincide con P-07). Ese texto significa que el cliente mostrado aún no tiene citas y que el camino a la primera es el propio formulario; no es un error ni un indicador de carga.

**Evidencia:** Captura P-07 (versión previa). Es el flujo mejor evidenciado del conjunto y la única evidencia de estado vacío (D-35 §4).

![Portal: Registro de Citas](_evidencias/D-37-08-formulario-cita.png)

*Figura P-07 — Portal, Registro de Citas: datos del cliente, disponibilidad semanal, franjas LIBRE y panel «No tienes citas registradas». Fuente: captura del depósito histórico 2026-12-10 en D-35 (P-07), versión previa no recapturada contra los HEADs finales. Copia en `_evidencias/D-37-08-formulario-cita.png`.*

### 4.4 Mis citas y cancelación

**Objetivo:** ver las citas propias y cancelar una cuando corresponda.

**Antes de empezar:** sesión de cliente iniciada; al menos una cita solicitada (§4.3).

**Pasos:**

1. En `/citas`, el panel «Mis citas (n)» lista sus citas con las columnas Asesor, Tipo de cita, Fecha de atención, Estado, Descripción y Acciones (`MisCitas.jsx:63-119`; HU-30).
2. Los estados visibles en el código final son **Pendiente**, **Aprobada**, **Realizada** y **Cancelada** (`MisCitas.jsx:40-48`; `CitaService.java:129-161`). Nota: D-34 §6 describe el estado como `completada` en minúsculas; el literal guardado y mostrado por el código final es **Realizada** (`CitaService.java:161`; `MisCitas.jsx:44`; `Citas.jsx:22`).
3. Para cancelar una cita, use el botón **Cancelar** de la fila, disponible solo en estado Pendiente o Aprobada (`MisCitas.jsx:50-52,100-111`); llama a `POST /api/cita/cancelarCita` y muestra el toast «Cita cancelada con éxito» (`MisCitas.jsx:11-16`). La cita pasa a **Cancelada** sin borrarse del registro y se notifica al cliente (HU-05, HU-35; D-34 §6.7).

**Evidencia:** Sin captura depositada de la lista poblada ni del botón de cancelación — P-07 solo evidencia el estado vacío de la versión previa. Respaldo textual: HU-30, HU-05, HU-35, D-34 §§6.7/7.1 y código final `MisCitas.jsx`.

### 4.5 Notificaciones

**Objetivo:** enterarse de los avisos del sistema (por ejemplo, al aprobarse o cancelarse una cita).

**Antes de empezar:** cuenta con sesión iniciada y algún aviso generado (HU-35).

**Pasos:**

1. En el código final, la bandeja está en la cabecera del portal solo con sesión iniciada (`Header.jsx:96-100`): botón de campana con contador de no leídas (badge con tope «9+», aria «N notificaciones sin leer» o «Notificaciones») (`Notificaciones.jsx:85-100`).
2. Al desplegarlo, el título es «Notificaciones» y, si hay no leídas, aparece **Marcar todas leídas** (`Notificaciones.jsx:102-115`); cada ítem muestra tipo, mensaje, fecha relativa («Ahora», «hace N min/h/d») y el botón ✓ con aria «Marcar como leída» (`Notificaciones.jsx:125-153`).
3. Mientras carga se muestra un esqueleto; sin avisos aparece «No hay notificaciones» (`Notificaciones.jsx:116-124`).
4. La bandeja y el contador se cargan con `GET /api/notificaciones` (`Notificaciones.jsx:16-28`); marcar una o todas llama a `POST /api/notificaciones/leer` con `{notificacionId}` o `{todas:true}` (`:30-52`). Al aprobar o cancelar una cita, el cliente recibe el aviso correspondiente (HU-35).

**Evidencia:** Sin captura depositada — respaldo HU-32..35, D-34 §8 y código final `Notificaciones.jsx`. Este manual no describe la posición de ningún icono porque no consta en captura alguna; la ubicación y los textos indicados proceden de la lectura del código final.

### 4.6 Asistente / chat

> **Caja de límites — léase antes de usar el asistente.** Si ningún producto cabe en el presupuesto indicado, hoy puede recomendar igual fuera de él (HU-44, con observación; E-03 vigente): **verifica siempre el precio antes de decidir**. La reauditoría de D-20 (2026-12-15) registra HU-44 como hecha en código con observación (E-03 vigente) y HU-45 como parcial: el escalamiento es explícito (`POST /api/chat/escalar`, op. 26) o automático cuando el texto pide asesor, sin derivación automática a cita (D-34 §§9.1–9.2). Queda prohibido interpretar el asistente como una promesa de recomendación garantizada dentro del presupuesto (DEC-063).

**Objetivo:** conversar con el asistente para pedir ayuda o recomendaciones de productos.

**Antes de empezar:** sesión iniciada con rol autenticado (ADMINISTRADOR, ASESOR o CLIENTE; D-34 §9.1). En el portal, el chat flotante se monta en todas las páginas (`Fron-Servitec/src/App.jsx:2,10`) y exige sesión (`chatBot.jsx:36,48-54,121-124,363-373`); en el panel, el chatbot está en el Dashboard (`Servitec-admin-front/src/pages/dashboard/Dashboard.jsx:7,612`; `src/components/Chatbot.jsx:77`) y envía `usuarioId` de `localStorage` (`Chatbot.jsx:147`).

**Chat flotante del portal público (código final):**

1. Pulse la burbuja flotante (aria «Abrir asistente virtual» / «Cerrar asistente virtual»; `chatBot.jsx:403-420`). Al abrir, si hay sesión carga la conversación con `GET /api/chat/historial` («Cargando tu conversación…»; `chatBot.jsx:49-90,259-261`); sin sesión muestra «Inicia sesión para conversar y guardar tu historial.» y el botón **Iniciar sesión** que enlaza a `/login` (`chatBot.jsx:36,48-54,121-124,363-373`).
2. La cabecera dice «Asistente SERVITEC» y «Catálogo y soporte con IA» (`chatBot.jsx:225-228`); el mensaje inicial es «Hola. Soy el asistente de SERVITEC. Puedo ayudarte con el catálogo, recomendaciones, citas, servicios, contacto y horarios. ¿En qué puedo ayudarte?» (`:13-14`). Los botones de cabecera son **Borrar historial** (`:231-242`; llama a `DELETE /api/chat/historial` en `:177-186`) y **Cerrar chat** (`:243-254`).
3. Escriba en el campo con placeholder «Pregunta por productos, precios o citas…» (`chatBot.jsx:382`) y envíe con Enter o con el botón (aria «Enviar mensaje»; `:170-175,375-398`). El front llama a `POST /api/chat/mensaje` con `{mensaje}` y el JWT que inyecta el interceptor (`chatBot.jsx:136`; `servicios/api.js:12-18`); mientras espera muestra el indicador de escritura (`:351-360`).
4. Lea la respuesta (`data.respuesta`, HU-39) y las recomendaciones como tarjetas con nombre, precio en PEN, categoría, «N en stock» (estilo de stock bajo si ≤ 3) y motivo (`chatBot.jsx:137-149,277-311`); la API devuelve hasta 4 recomendaciones (D-34 §9.1). Si el asistente no reconoce el tema, no inventa datos (HU-40).
5. Valore la respuesta del bot con 👍 o 👎 (aria «Respuesta útil» / «Respuesta no útil»); se envía `POST /api/chat/feedback` con `{mensajeId, valor}` (`1` o `-1`) y se muestra «Gracias por tu opinión» (`chatBot.jsx:188-201,313-347`). Solo las respuestas del bot con `mensajeId` muestran feedback (`chatBot.jsx:313`; `ChatController.java:80-91`; D-34 §9.3).
6. El historial se consulta con `GET /api/chat/historial` (HU-41) y se borra con **Borrar historial** (`DELETE /api/chat/historial`, HU-42); la persistencia usa `chat_messages`, creada por Hibernate, y V5 solo añade columnas de feedback (D-34 §9.5).
7. Límites de uso: 20 mensajes/minuto y 300/día por usuario, con respuesta `429` de la API (D-34 §9.1). El chat público no muestra los literales específicos del 429: cae en el mensaje genérico «No pude conectar con el asistente. Inténtalo de nuevo.» (`chatBot.jsx:150-164`). Ante 401 muestra «Tu sesión expiró. Inicia sesión para continuar y guardar tu historial.» y pide iniciar sesión; ante 403, «No tienes permisos para usar el asistente.» (`chatBot.jsx:152-160`).
8. Escalamiento y analytics: no hay botón de escalamiento en el front público ni llamada a `POST /api/chat/escalar`; la API escala automáticamente cuando el mensaje pide asesor y notifica a admin/asesores (D-34 §§9.1–9.2; op. 26). Tampoco hay interfaz de `/api/chat/analytics` en los fronts (solo ADMIN, op. 28).

**Chatbot del panel de administración (código final):**

1. Abra el Dashboard; la burbuja flotante (aria «Abrir asistente virtual» / «Cerrar asistente virtual»; `Chatbot.jsx:288-305`) abre el panel «Asistente SERVITEC» / «Consultas del sistema» (`:202-204`).
2. Escriba en el campo con placeholder «Escribe tu pregunta...» (`Chatbot.jsx:269`); el envío llama a `POST /api/chat/mensaje` con `{usuarioId, mensaje}`, donde `usuarioId` sale de `Number(localStorage.getItem("usuarioId")) || 1` (`:147-154`). Si la API falla, responde con la función local `generarRespuesta` (`:155-169`).
3. El historial se guarda solo en `localStorage` con la clave `servitec_chatbot_historial` (últimos 50 mensajes; `Chatbot.jsx:86-110`). El botón **Limpiar conversación** solo limpia el estado local (`:182-188,207-218`). Este chatbot no muestra feedback ni llama a `/api/chat/historial`, `/api/chat/feedback`, `/api/chat/escalar` ni `/api/chat/analytics`.

**Evidencia:** Sin captura depositada — respaldo HU-39..45, D-34 §9, D-50/D-51/D-52/D-54 y código final; ninguna captura de D-35/D-37 muestra chat (D-53 §2.1 y §7: 0 capturas del bot al 2026-12-15). Proveedor: la respuesta incluye `proveedor` = `deepseek` con `DEEPSEEK_API_KEY` y respuesta útil, o `local` sin clave o si falla (D-34 §9.1); no es IBM Watson ni Gemini; en el panel hay un comentario obsoleto que menciona Gemini (`Chatbot.jsx:150`), que no es el proveedor real. El chat público no muestra el campo `proveedor` en la interfaz (`chatBot.jsx` solo usa `respuesta`, `recomendaciones` y `mensajeId`). No se afirma funcionamiento en vivo.

### 4.7 Información útil del portal

**Objetivo:** consultar locales, delivery y modelo de negocio sin pasos de compra.

**Pasos:**

1. **Nuestros Locales (P-08, versión previa):** en el código final `/locales` muestra dos locales con mapa embebido (iframe), nombre y dirección (`Locales.jsx:6-19,21-60`); el botón **Abrir en Maps** y la fotografía pertenecen a la captura P-08 (versión previa) y no constan en `Locales.jsx`.
2. **Opciones de Delivery (P-09, versión previa):** `/delivery` es informativa; el código final muestra «Envío Express (Solo Lima)», «Envío a Provincia», la sección «Cómo funciona» y los botones **Realizar pedido** (enlaza a `/productos`), **Ver catálogo** y **Consultar por WhatsApp** (`Delivery.jsx:17-62,119-260`). La captura P-09 (versión previa) muestra «Opciones de Delivery» y el botón «REALIZAR PEDIDO». Este manual no documenta pasos de pedido ni de pago: el código final no implementa flujo de pedido/pago.
3. **Modelo de Negocio (P-10, versión previa):** `/negocio` muestra el texto institucional, «Los cuatro pilares del negocio» (`Negocio.jsx:160-175`) y tres guías con video («¿Cómo elegir un teléfono?», «¿Cómo elegir una laptop?» y «Hardware vs Software»; `Negocio.jsx:63-82,178-208`). La captura P-10 (versión previa) muestra dos videos.

**Evidencia:** Capturas P-08, P-09 y P-10 (depósito histórico 2026-12-10, versión previa).

![Portal: Nuestros Locales](_evidencias/D-37-09-ubicacion-local.png)

*Figura P-08 — Portal, Nuestros Locales: captura previa con dirección, mapa, fotografía y botón «Abrir en Maps»; el código final mantiene dos locales con mapa, nombre y dirección sin fotografía ni botón. Fuente: captura del depósito histórico 2026-12-10 en D-35 (P-08), versión previa no recapturada contra los HEADs finales. Copia en `_evidencias/D-37-09-ubicacion-local.png`.*

![Portal: Opciones de Delivery](_evidencias/D-37-10-delivery.png)

*Figura P-09 — Portal, Opciones de Delivery: captura previa con envío exprés informativo y botón «REALIZAR PEDIDO»; el código final usa «Realizar pedido», «Ver catálogo» y «Consultar por WhatsApp». Fuente: captura del depósito histórico 2026-12-10 en D-35 (P-09), versión previa no recapturada contra los HEADs finales. Copia en `_evidencias/D-37-10-delivery.png`.*

![Portal: Modelo de Negocio](_evidencias/D-37-11-modelo-negocio.png)

*Figura P-10 — Portal, Modelo de Negocio: captura previa con texto institucional y dos videos embebidos; el código final define tres guías con video. Fuente: captura del depósito histórico 2026-12-10 en D-35 (P-10), versión previa no recapturada contra los HEADs finales. Copia en `_evidencias/D-37-11-modelo-negocio.png`.*

## 5. Asesor

> **Declaración de la sección:** no existe en D-35 ninguna captura de la **vista propia del asesor**. El login del panel anuncia que los asesores acceden (P-01) y la agenda del panel los nombra como filtro y columna (P-04), pero ninguna imagen es una pantalla exclusiva de asesor. Esta sección se apoya en HU-04/12/28/29/31/38, D-34 §§6.4/6.7 y el código final: `RoleRoute` permite `/` y `/citas` a `["admin","asesor"]` (`Servitec-admin-front/src/App.jsx:46-60`), el menú se filtra por rol (`AdminLayout.jsx:97-102,114-116`) y no hay vista exclusiva. **No** presenta las pantallas del administrador (P-02, P-03, P-04) como «tu vista de asesor» (DEC-061).

### 5.1 Acceso al panel

**Objetivo:** entrar al panel con la cuenta de asesor.

**Antes de empezar:** cuenta de asesor creada por un administrador (§6.5, HU-15).

**Pasos:**

1. Inicie sesión en el panel como en §2.1 (**Correo electrónico**, **Contraseña**, **Iniciar sesión**; ruta `/login`). Si la cuenta es cliente, el panel la rechaza con «Acceso denegado: solo administradores y asesores» (`AuthContext.jsx:20-25,47-49`).
2. Resultado esperado: entra con rol asesor. Límites de alcance (HU-12/HU-38): el asesor **no** entra al Catálogo ni a Usuarios; su tablero muestra solo **sus** citas, sin productos ni usuarios (`AdminLayout.jsx:97-102,114-116`; `App.jsx:46-70`). El Dashboard adapta sus datos por rol: con `isAsesor` consulta `GET /api/cita?asesorId=…` (`Dashboard.jsx:150,161-169`) y muestra los KPIs «Citas asignadas», «Citas realizadas», «Total de citas» y «Efectividad» (`Dashboard.jsx:356-406`). En contraste explícito, P-02 es una captura de un dashboard del **administrador** (versión previa), no del asesor.

**Evidencia:** Captura P-01 para el acceso (versión previa); sin captura propia para el tablero del asesor — respaldo HU-12, HU-38 y código final.

### 5.2 Mi agenda

**Objetivo:** ver y filtrar únicamente las citas propias.

**Pasos:**

1. Abra `/citas`: lista sus citas propias ordenadas por fecha (`Citas.jsx:168-186`; `:177`; HU-04; alcance «solo las suyas» con `asesorId` en D-34 §6.4). El subtítulo es «Las citas asignadas a tu agenda.» (`Citas.jsx:309-315`), el filtro de asesor aparece deshabilitado y los datos se filtran por su `asesorId` (`Citas.jsx:173,287-289,392`).
2. Filtre por estado y por texto con «Buscar por cliente, asesor o tipo…» (`Citas.jsx:374-424`; HU-31, dentro de su alcance acotado).

**Evidencia:** Sin captura depositada de la vista del asesor — respaldo HU-04, HU-31, D-34 §6.4 y código final. Como referencia de campos puede citarse la agenda del panel (P-04, §6.4 de este manual), versión previa y rotulada expresamente como «referencia vista panel, no captura vista asesor».

### 5.3 Atender citas

**Objetivo:** aprobar una cita solicitada o completar una aprobada.

**Pasos:**

1. **Aprobar:** ante una cita en estado Pendiente, la acción **Aprobar cita** la pasa a **Aprobada** y notifica al cliente (HU-28 y HU-35; `CitaService.java:129-134`; `Citas.jsx:236-238,477-490`).
2. **Concluir:** ante una cita Aprobada, la acción **Concluir cita** abre el modal «Concluir cita», con **Observación \*** obligatoria (ayuda «La observación es obligatoria para concluir la cita.») y botón **Concluir cita**; al guardar, la cita pasa a **Realizada** (HU-29; `CitaService.java:158-161`; `Citas.jsx:594-648`).
3. **Cancelar:** también está disponible **Cancelar cita** para citas Pendientes o Aprobadas (`Citas.jsx:236-241,507-521`). No hay botón ni flujo de rechazo en el código final.
4. El chatbot del panel también está disponible para el asesor en el Dashboard: `Dashboard.jsx:7,612` no lo condiciona a `isAdmin`. El acceso al catálogo como asesor no existe en el panel (`/catalogo` es solo admin); el chat según rol se documenta en §4.6 y D-34 §9.1, sin captura propia.

**Evidencia:** Sin captura depositada — respaldo HU-28, HU-29, HU-35, D-34 §6.7 y código final.

## 6. Administrador

### 6.1 Acceso al panel

**Objetivo:** entrar al panel con la cuenta de administrador.

**Pasos:** siga §2.1 en la ruta `/login` (en P-01, versión previa, la credencial demo aparece visible, declarada en `AGENTS.md`, sin transcribirla; en el código final el formulario inicia vacío y el aviso demo está en el pie, `Login.jsx:89-91`, contenido no transcrito).

**Evidencia:** Captura P-01 (versión previa).

### 6.2 Dashboard

**Objetivo:** ver de un vistazo catálogo, inventario y citas próximas.

**Pasos:**

1. Abra `/` (**Dashboard** en el menú lateral; ruta admin/asesor, `App.jsx:46-50`). El código final muestra el título «Dashboard» y el subtítulo «Resumen del catálogo y la agenda de SERVITEC.», con el enlace **Ver agenda** (`Dashboard.jsx:342-350`).
2. Lea los KPIs del administrador: «Productos en catálogo» (con «N categorías»), «Agotados» (con «N con stock bajo»), «Total de citas» (con «N pendientes») y «Efectividad» (con «Citas concluidas») (`Dashboard.jsx:353-407`).
3. Revise los paneles «Actividad de la semana» / «Citas agendadas por día» con chip «Esta semana» o «Semana del …» (`Dashboard.jsx:259-264,409-480`), «Citas por estado» / «Distribución actual» (`:482-518`), «Próximas citas» / «Pendientes y aprobadas» con vacío «No hay citas próximas» (`:520-564`) y, solo para administrador, «Catálogo por categoría» / «Participación del inventario» con enlace **Gestionar** y vacío «Sin productos registrados» (`:566-608`).
4. Mientras carga se muestra un esqueleto (`Dashboard.jsx:308-319`); ante error, «No se pudo cargar el dashboard» con **Reintentar** (`:321-338`). Al pie del contenido está el chatbot del panel (§4.6; `Dashboard.jsx:611-612`).
5. Distinga los productos agotados de los de stock bajo (HU-37). El toast «Login exitoso» es retroalimentación del login (`Login.jsx:26`), no un estado del tablero.
6. Navegue con el menú lateral (Dashboard / Catálogo / Usuarios / Citas; visible según rol, `AdminLayout.jsx:97-102,114-116`) y cierre sesión con el botón de salida (§2.6).

**Nota sobre la captura:** P-02 (versión previa) muestra «Bienvenido, Administrador Servitec» y KPIs de 59 productos y 3 agotados; esos textos y cifras no son literales de la interfaz del código final. Se conserva la observación de que «Login exitoso» es éxito, no error ni carga.

**Evidencia:** Captura P-02 (versión previa).

![Panel de Administración: Dashboard](_evidencias/D-37-02-dashboard-admin.png)

*Figura P-02 — Panel de Administración, Dashboard del administrador. Fuente: captura del depósito histórico 2026-12-10 en D-35 (P-02), versión previa no recapturada contra los HEADs finales. Copia en `_evidencias/D-37-02-dashboard-admin.png`.*

### 6.3 Catálogo e inventario

**Objetivo:** mantener los productos y su stock desde la tabla del panel.

**Antes de empezar:** acceso de administrador (§6.1); ruta `/catalogo` (solo admin, `App.jsx:51-55`).

**Pasos:**

1. Abra **Catálogo** (`/catalogo`). El código final titula «Catálogo e inventario» con subtítulo «Gestiona los productos, precios y stock de la tienda.» y botón **Nuevo producto** (`Catalogo.jsx:229-240`).
2. Lea los KPIs «Productos totales», «Con stock», «Stock bajo» y «Agotados» (`Catalogo.jsx:242-260`). Un stock en 0 es agotado; stock bajo es 1–3 (`Catalogo.jsx:98-106,180-187`; HU-37).
3. Filtre con la búsqueda «Buscar por nombre o categoría…», el selector de categoría («Todas las categorías»), el de stock («Todo el stock», «Stock bajo (1–3)», «Agotados») y **Limpiar** (`Catalogo.jsx:263-316`).
4. La tabla tiene las columnas Producto (miniatura, nombre y descripción), Categoría, Precio, Stock (badge «Agotado» o «N und.») y Acciones (editar/eliminar) (`Catalogo.jsx:132-225`).
5. **Crear:** pulse **Nuevo producto**; se abre el modal «Nuevo producto» (`Catalogo.jsx:339-351`; HU-20). **Editar:** use la acción de editar por fila, que abre el modal «Editar producto» (HU-21). **Eliminar:** use la acción de eliminar por fila; la confirmación «Eliminar producto» pide «¿Seguro que deseas eliminar "…"? Esta acción no se puede deshacer.» con **Eliminar** / **Cancelar** (`Catalogo.jsx:353-363`; HU-22). Los toasts de resultado son «Producto registrado con éxito», «Producto actualizado con éxito» y «Producto eliminado con éxito» (`Catalogo.jsx:64,80,83`).
6. Vacíos: «Ningún producto coincide con los filtros.» o «No hay productos registrados.» (`Catalogo.jsx:330-334`).

**Nota sobre la captura:** P-03 (versión previa) muestra «Catálogo e Inventario», «+ Nuevo Producto» y columnas con ID, nombre, precio, stock y categoría; esas etiquetas y columnas no coinciden con la interfaz descrita del código final.

**Evidencia:** Captura P-03 (versión previa) para la tabla; sin captura para los formularios de alta/edición y el diálogo de eliminación — respaldo HU-19..23, D-34 §§5.4/5.5 y código final.

![Panel de Administración: Catálogo e Inventario](_evidencias/D-37-03-catalogo-inventario.png)

*Figura P-03 — Panel de Administración, Catálogo e Inventario. Fuente: captura del depósito histórico 2026-12-10 en D-35 (P-03), versión previa no recapturada contra los HEADs finales. Copia en `_evidencias/D-37-03-catalogo-inventario.png`.*

### 6.4 Agenda de citas (administrador)

**Objetivo:** agendar en nombre de un cliente, filtrar la agenda y actuar sobre las filas.

**Antes de empezar:** acceso de administrador (§6.1); ruta `/citas` (admin/asesor, `App.jsx:56-60`).

**Pasos:**

1. Abra **Citas** (`/citas`). El código final titula «Agenda de citas» con subtítulo, para administrador, «Todas las citas registradas en el sistema.» (`Citas.jsx:309-315`). En la cabecera están **Actualizar** y **Nueva cita** (solo administrador; enlaza a `/citas/nueva`) (`Citas.jsx:317-331`).
2. Los KPIs funcionan como filtro de estado: «Total de citas», «Pendientes», «Aprobadas», «Realizadas» y «Canceladas» (`Citas.jsx:19-24,335-371`). Busque por texto con «Buscar por cliente, asesor o tipo…» (`:377-383`) y filtre con los selectores **Asesor** y **Estado** (opción «Todos») y **Limpiar** (`:386-423`), o **Limpiar filtros** desde el vacío (`:453-457`). El filtro por cliente es por texto, no un selector.
3. En cada fila (columnas Fecha, Cliente, Asesor, Tipo, Estado y Acciones; `Citas.jsx:460-573`):
   - En estado **Pendiente**, el icono **Aprobar cita** abre la confirmación «Aprobar cita» / **Aprobar** y pasa la cita a **Aprobada**, notificando al cliente (HU-28; `Citas.jsx:477-490,578-592`; toast «Cita aprobada», `:261`).
   - En estado **Aprobada**, el icono **Concluir cita** abre el modal «Concluir cita» con **Observación \*** obligatoria y botón **Concluir cita**; al confirmar, la cita pasa a **Realizada** (HU-29; `Citas.jsx:492-505,594-648`; toast «Cita concluida», `:272`; error «La observación es obligatoria para concluir la cita», `:267`).
   - En estado **Pendiente** o **Aprobada**, el icono **Cancelar cita** abre la confirmación «Cancelar cita» (`Citas.jsx:507-521,578-592`; toast «Cita cancelada», `:264`).
   El código final **no** tiene acción de rechazo (D-34 §6.7 contempla aprobar, cancelar y completar). La captura P-04 (versión previa) muestra un control de rechazo que no se documenta como funcionalidad actual.
4. Estados de la pantalla en código final: carga con esqueleto y subtítulo «Cargando información…» (`Citas.jsx:292-304`), error «No se pudo cargar la agenda» + **Reintentar** (`:435-443`), vacío «Aún no hay citas» o «Sin coincidencias» (`:444-458`).
5. **Nueva cita (solo administrador, `/citas/nueva`, `App.jsx:61-65`):** el código final titula «Nueva Cita (Administrador)» (`NuevaCita.jsx:203`). En «Datos del Cliente» busque por «Buscar cliente por correo» (mínimo 3 caracteres; placeholder «Ingrese al menos 3 caracteres del correo...») (`NuevaCita.jsx:214-228`; mínimo en `:72`), seleccione un resultado y verá «Cliente seleccionado» con **Cambiar** (`:233-261`); complete contacto **Nombre \***, **Apellido \***, **Correo \*** y **Teléfono** (`:263-307`). En «Detalles de la Cita» elija **Asesor \***, **Tipo de cita \***, **Fecha \*** (deshabilitada hasta elegir asesor; ayuda «Seleccione un asesor primero»), franjas y «Descripción (opcional)» (`:310-381`). Pulse **Registrar Cita** (o **Cancelar**) (`:384-391`); errores 400/409 con toasts e interfaz de validaciones (`:108-130,174-181`). Por lectura, `App.jsx:61-65` no pasa la prop `onCancel`, por lo que el botón «← Volver a Citas» (`NuevaCita.jsx:204-208`) no se muestra.

**Nota de datos:** la tabla de P-04 (versión previa) muestra registros de prueba; su limpieza se remite a D-63. Son datos demo/de prueba: no se difuminan ni se transcriben en este texto.

**Evidencia:** Captura P-04 (versión previa; referencia de campos del panel, no vista propia del asesor, §5.2); sin captura para `/citas/nueva` — respaldo HU-27, D-34 §6.6 y código final.

![Panel de Administración: Agenda de Citas](_evidencias/D-37-05-agenda-citas.png)

*Figura P-04 — Panel de Administración, Agenda de Citas, con la fila pendiente recuadrada. Fuente: captura del depósito histórico 2026-12-10 en D-35 (P-04), versión previa no recapturada contra los HEADs finales. Copia en `_evidencias/D-37-05-agenda-citas.png`.*

### 6.5 Usuarios

**Objetivo:** leer la tabla de usuarios y dar de alta a un asesor.

**Antes de empezar:** acceso de administrador (§6.1); ruta `/usuarios` (solo admin, `App.jsx:66-70`).

**Pasos:**

1. Abra **Usuarios** (`/usuarios`); el código final titula «Usuarios del Sistema» y ofrece **+ Nuevo Asesor** (`Usuarios.jsx:240-249`).
2. **Leer:** la tabla tiene columnas Nombre, Correo Electrónico, Rol, Estado, Registro y Acciones (`Usuarios.jsx:182-189`), con badges de rol «Administrador» / «Asesor» / «Cliente» y de estado «Activo» / «Inactivo» (`:160-174`). Vacío «No hay usuarios registrados» (`:255`) y esqueleto de carga (`:217-235`). Los correos `@servitec.pe` visibles en la captura son datos demo y se mantienen sin difuminar; la única celda saneada es la indicada en el manifiesto (§2), sin reproducir su valor en ningún texto.
3. **Alta de asesor:** pulse **+ Nuevo Asesor** (HU-15); el modal «Nuevo Asesor» pide **Nombre \***, **Correo \*** y **Contraseña \*** (placeholder «Mínimo 6 caracteres»), con **Cancelar** / **Crear Asesor** (`Usuarios.jsx:259-328`). Valida «Complete todos los campos» y «La contraseña debe tener al menos 6 caracteres» (`:117-124`) y confirma con el toast «Asesor registrado con éxito» (`:132`). El asesor creado puede iniciar sesión y ver su agenda (§5.1).
4. **Acciones por fila:** en filas que no son de administrador, los botones **Ver detalles** (sin manejador) y **Eliminar**; al confirmar la eliminación se muestra el toast informativo «La eliminación de usuarios no está implementada en esta versión (solo alta de asesores)» (`Usuarios.jsx:145-158,191-215`). No hay endpoint de borrado; no se puede eliminar a un administrador (`:146-149`). Las filas de administrador no muestran acciones (`:193`).
5. Al pie del menú lateral, **Cerrar sesión** (§2.6).

**Nota sobre la captura y la búsqueda:** la captura P-05 (versión previa) muestra un buscador «Buscar Clientes»; la pantalla final de Usuarios **no** tiene buscador. La búsqueda de clientes por correo (mínimo 3 caracteres) está en `/citas/nueva` (§6.4), respaldo HU-14/D-34 op. 21.

**Límites (leer antes de actuar):** según la observación de D-34 tras §7.5 (artículo REST de usuarios) **no** existen endpoints de editar o eliminar usuarios ni de cambiar contraseñas. La gestión documentada es listar, buscar (vía `/citas/nueva`) y crear asesores (HU-13..15); este manual **no** presenta el borrado de usuarios como una operación soportada por el contrato.

**Evidencia:** Captura P-05 saneada (copia en `_evidencias/D-37-04-usuarios-roles.png`, versión previa).

![Panel de Administración: Usuarios (copia saneada)](_evidencias/D-37-04-usuarios-roles.png)

*Figura P-05 — Panel de Administración, Usuarios (copia saneada solo en la celda de correo personal real de la fila indicada; ver manifiesto). Fuente: captura del depósito histórico 2026-12-10 en D-35 (P-05), versión previa no recapturada; copia saneada según `_fuentes/D-37-manifiesto-capturas.md`.*

## 7. Estados y problemas frecuentes

| Estado o problema | Qué dice la evidencia | Qué hacer |
| --- | --- | --- |
| Normal / poblado | P-01 a P-10 muestran la versión previa (§3); el código final añade chat, chatbot y otras vistas (§3 y D-35 §4) | Seguir la tarea del rol correspondiente (§4–§6) |
| Vacío | Solo P-07 en capturas («No tienes citas registradas», §4.3); el código final también define «Sin coincidencias» / «No hay productos disponibles» (`Productos.jsx:330-348`), «No hay citas próximas» (`Dashboard.jsx:533-537`), «Sin productos registrados» (`Dashboard.jsx:578-582`), «Aún no hay citas» / «Sin coincidencias» (`Citas.jsx:444-458`), «No hay usuarios registrados» (`Usuarios.jsx:255`) y «No hay notificaciones» (`Notificaciones.jsx:123-124`), no capturados | Solicitar la primera cita (§4.3) o revisar los filtros aplicados |
| Error | Sin evidencia visual en las capturas; el código final define «No se pudo cargar el catálogo» + «Reintentar» (`Productos.jsx:311-319`), «No se pudo cargar el dashboard» + «Reintentar» (`Dashboard.jsx:321-338`), «No se pudo cargar la agenda» + «Reintentar» (`Citas.jsx:435-443`), «Producto no disponible» (`ProductoDetalle.jsx:71-88`) y toasts de error 401/403/409/429 según corresponda; UI no ejecutada | Reintentar según la pantalla; si el sistema no arranca o un puerto falla, remitirse a la guía de instalación D-38 §7. Los códigos del contrato de errores de la API (D-34 §2.1) son contrato técnico, no textos de pantalla |
| Carga | Sin evidencia visual en las capturas; el código final define «Cargando catálogo…» (`Productos.jsx:196`), esqueletos en Dashboard (`:308-319`), Citas (`Citas.jsx:292-304`) y Usuarios (`Usuarios.jsx:217-235`), «Cargando detalle del producto…» (`ProductoDetalle.jsx:60-68`) y «Cargando tu conversación…» (`chatBot.jsx:259-261`) | Esperar a que la pantalla termine de responder; no se describen indicadores no verificados |
| Inicio de sesión rechazado | En el panel se muestra el mensaje de la API o «Credenciales inválidas» (401) (`Login.jsx:30-32`; D-34 §4.2); en el portal 401 «Correo o contraseña incorrectos.» y 403 «Tu cuenta está inactiva. Contacta al administrador.» (`login.jsx:47-58`) | Revise la cuenta con quien la creó; no existe recuperación de contraseña documentada (sin endpoint ni pantalla; observación de D-34 tras §7.5) |
| Sesión expirada | Panel: ante 401 limpia la sesión, toast «Sesión expirada. Inicie sesión nuevamente.» y redirige a `/login` (`api.js:24-38`); portal: el chat muestra «Tu sesión expiró. Inicia sesión para continuar y guardar tu historial.» (`chatBot.jsx:151-160`) | Volver a iniciar sesión según el rol (§2) |

## 8. Trazabilidad, glosario mínimo y referencias

**Advertencia dato vs. interfaz (D-35 §4).** Los estados de una cita (**Pendiente**, **Aprobada**, **Realizada**, **Cancelada**) y del stock (agotado, stock bajo) son **estados del dato**, no estados de interfaz: no deben confundirse con vacío, error o carga de la pantalla.

**Glosario mínimo.**

- **ADMINISTRADOR / ASESOR / CLIENTE:** roles con sesión (D-34 §2).
- **Pendiente, Aprobada, Realizada, Cancelada:** estados posibles de una cita (literal `CitaService.java:129-161`; nota en §4.4 sobre D-34 §6, que escribe `completada` en minúsculas).
- **Franja LIBRE:** horario disponible dentro de las franjas del día elegido en Registro de Citas (§4.3).
- **Stock 0 / agotado:** producto sin unidades; es un valor del dato (HU-37), no una pantalla vacía. **Stock bajo:** entre 1 y 3 unidades (`Catalogo.jsx:103-106,180-187`).
- **Asistente/chat:** chat flotante del portal público y chatbot del panel de administración (§4.6).
- **Feedback útil/no útil:** valoración 👍/👎 de las respuestas del bot con el mensaje «Gracias por tu opinión» (`chatBot.jsx:313-347`; D-34 §9.3).
- **Rate limit:** límite del chat de 20 mensajes/minuto y 300/día por usuario → `429` (D-34 §9.1).
- **Escalamiento:** `POST /api/chat/escalar` notifica a admin/asesores (D-34 §9.2); en el portal puede activarse por texto que pide asesor.
- **`chat_messages`:** tabla de mensajes del chat creada por Hibernate (`ddl-auto: update`); `V5__chat_feedback.sql` solo añade columnas de feedback (D-34 §9.5).

**Fuentes y referencias.**

- D-20 — Product Backlog: historias HU-01..45 y reauditoría de 2026-12-15 (HU-44 hecha en código con observación; HU-45 parcial).
- D-34 — Especificación de API: 32 operaciones; roles y sesión (§2), cliente (§4), catálogo (§5), citas (§6), perfil y límites de usuarios (§7), notificaciones (§8) y asistente (§9).
- D-35 — Prototipos de interfaz: capturas P-01..P-10 del depósito 2026-12-10 y su manifiesto; actualizado 2026-12-15 con §2.1 (rutas del código final) y §4 (estados).
- D-36 — Aplicación desarrollada: tres repositorios finales y sus pines.
- D-38 — Guía de instalación: tres repositorios; prerrequisitos de acceso (§3.3), arranque (§4), verificación (§5) y problemas (§7).
- D-50 — Diseño del asistente.
- D-51 — Integración con la API.
- D-52 — JSON de configuración del asistente.
- D-53 — Evidencia de funcionamiento (sin capturas del bot al 2026-12-15).
- D-54 — Guion y pruebas del bot (casos G-01..G-16 no ejecutados).
- `docs/repos-finales.md` y `AGENTS.md` — auditoría de los tres repositorios finales y criterios del repositorio.

Las fuentes actuales son los tres repositorios finales; el monorepo legado y el pin `33a17d8…` se conservan solo como procedencia histórica. No se ejecutaron pruebas ni la aplicación; la interfaz se verificó por lectura de código.

*Manifiesto de copia y saneamiento de las imágenes de este manual: `_fuentes/D-37-manifiesto-capturas.md` (§§1–3 históricas y §§4–5 de actualización 2026-12-15).*
