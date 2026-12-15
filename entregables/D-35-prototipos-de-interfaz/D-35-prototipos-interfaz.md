# D-35 — Prototipos de interfaz de SERVITEC

| Campo | Valor |
| --- | --- |
| Entregable | D-35 — Prototipos de interfaz |
| Bloque / momento | Bloque 3 · Entregables técnicos · AT2 |
| Actualización | 2026-12-15 — auditoría de solo lectura de los tres repositorios finales; capturas conservadas sin recapturar |
| Fuente | assets/servitec/ contiene al 2026-12-15 13 archivos: 11 PNG históricos (01–11) + 2 SVG nuevos de D-30 (12-arquitectura-repos-finales.svg, 13-despliegue-docker-render.svg); D-35 deposita 10 pantallas 02–11 (P-01…P-10); 01-arquitectura-monorepo.png se excluye por ser infografía histórica (no pantalla), conservada en D-30 junto a los 2 SVG nuevos; los SVG 12 y 13 no son pantallas y no se copian a D-35 |
| Archivos depositados | D-35-prototipos-interfaz.md (este índice) · _evidencias/ (10 PNG byte-idénticas) · _fuentes/D-35-manifiesto-capturas.md (inventario y SHA-256) |
| Dependencias | Raíz (dependeDe vacío) · desbloquea a D-37 (Manual de usuario) |
| Ficha de seguimiento | D-35-prototipos-de-interfaz.md — generada desde data-entregables.json, no se edita a mano |

> **Actualización 2026-12-15 (auditoría de solo lectura de los tres repositorios finales).** Fuente actual: `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760` (`../repos-finales/Fron-Servitec`), `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544` (`../repos-finales/Servitec-admin-front`) y `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (`../repos-finales/Servitec-api`), según `docs/repos-finales.md` §1. Las diez capturas P-01…P-10 y sus copias en `_evidencias/` son las mismas del depósito 2026-12-10 (origen `assets/servitec/`), no recapturadas contra los HEADs finales, y corresponden a una versión previa de la interfaz. El código final conserva pantallas equivalentes con rutas verificadas por lectura (§2.1), añade el chat/asistente en ambos fronts y otras vistas no capturadas; ninguna captura muestra el chat. No se crean capturas nuevas ni se modifican imágenes. Los datos demo se mantienen sin difuminar y la excepción P-05 sigue remitida a D-63 (§5). La cobertura de estados sigue siendo parcial (§4). Detalle en `_fuentes/D-35-manifiesto-capturas.md` §§6–8, coherente con D-53 §2.1 y D-37 sin modificarlos.

## 1. Alcance y criterio de fidelidad

Este documento reúne las pantallas del depósito histórico 2026-12-10 del sistema SERVITEC, en diez fichas ordenadas por rol y flujo de tarea (P-01 a P-10), cada una con la imagen real incrustada y una copia byte-idéntica en _evidencias/.

Qué son y qué no son. Son capturas estáticas de una versión previa de la interfaz, depositadas el 2026-12-10 desde assets/servitec/ y no recapturadas contra los tres repositorios finales; no describen el estado actual del código ni afirman funcionamiento vivo. No son mockups de Figma ni prototipos desechables probados con usuarios: en la fuente disponible no consta ningún archivo de diseño, enlace a herramienta de prototipado, ni registro de pruebas con usuarios, y este documento no los inventa. Tampoco hay un prototipo de baja fidelidad previo al código que se pueda mostrar.

Criterio de fidelidad aplicado. Las diez pantallas son de alta fidelidad visual y de contenido: muestran tipografía, colores, componentes, textos y datos reales del sistema. Son, sin embargo, estáticas: la interactividad no se demuestra con una imagen, de modo que cada ficha registra la acción visible (el texto del botón o del control) y no afirma que la acción funcione. En términos de proceso, corresponden al extremo de un prototipo evolutivo ya cristalizado en el producto y, en la práctica, su reutilización por D-37 se conserva, pero estas capturas no sostienen por sí solas el estado actual de los HEADs finales (remisión a §2.1 y §4).

Estados: definiciones aplicadas. Normal es contenido poblado y legible; vacío es el mensaje que comunica que no hay datos tras una carga exitosa; error es el mensaje de fallo con una vía de recuperación o reintento; carga es el indicador de progreso o esqueleto mientras llegan los datos. Las definiciones provienen de las referencias del §7 y su aplicación concreta a estas capturas se detalla en el §4.

## 2. Mapa por rol y flujo de tarea

Orden único declarado: primero acceso y administración (P-01 a P-05), después portal público y cliente (P-06 a P-10). La numeración P es propia de este documento; en cada ficha consta el nombre original. Ninguna captura muestra la barra de dirección del navegador, así que la ruta URL no consta en la imagen y solo se cita el texto visible.

| P | Miniatura | Nombre original | Pantalla / ruta visible | Rol | Acción visible | Estado |
| --- | --- | --- | --- | --- | --- | --- |
| P-01 | ![](_evidencias/D-35-06-login-admin.png) | 06-login-admin.png | Panel de Administración · «Inicie sesión para continuar» (URL no consta) | Pre-autenticación | «Iniciar sesión» | Normal |
| P-02 | ![](_evidencias/D-35-02-dashboard-admin.png) | 02-dashboard-admin.png | Panel de Administración · Dashboard (URL no consta) | Administrador | Menú lateral y «Cerrar sesión» | Normal |
| P-03 | ![](_evidencias/D-35-03-catalogo-inventario.png) | 03-catalogo-inventario.png | Panel de Administración · Catálogo e Inventario (URL no consta) | Administrador | «+ Nuevo Producto»; editar y eliminar | Normal |
| P-04 | ![](_evidencias/D-35-05-agenda-citas.png) | 05-agenda-citas.png | Panel de Administración · Agenda de Citas (URL no consta) | Administrador | «+ Nueva Cita», filtros y «Limpiar» | Normal |
| P-05 | ![](_evidencias/D-35-04-usuarios-roles.png) | 04-usuarios-roles.png | Panel de Administración · Usuarios (URL no consta) | Administrador | «+ Nuevo Asesor», «Buscar Clientes» | Normal |
| P-06 | ![](_evidencias/D-35-07-catalogo-combos.png) | 07-catalogo-combos.png | Portal · «PC COMBOS» (URL no consta) | Público / cliente | «COMPRAR AHORA» | Normal |
| P-07 | ![](_evidencias/D-35-08-formulario-cita.png) | 08-formulario-cita.png | Portal · Registro de Citas (URL no consta) | Cliente | Selección de asesor, tipo, día y franja LIBRE | Vacío parcial + normal |
| P-08 | ![](_evidencias/D-35-09-ubicacion-local.png) | 09-ubicacion-local.png | Portal · Nuestros Locales (URL no consta) | Público | «Abrir en Maps» | Normal |
| P-09 | ![](_evidencias/D-35-10-delivery.png) | 10-delivery.png | Portal · «Opciones de Delivery» (URL no consta) | Cliente | «REALIZAR PEDIDO» | Normal |
| P-10 | ![](_evidencias/D-35-11-modelo-negocio.png) | 11-modelo-negocio.png | Portal · Modelo de Negocio (URL no consta) | Público | Reproducir videos embebidos | Normal |

### 2.1 Correspondencia con el código final (auditoría 2026-12-15)

La correspondencia siguiente se verificó por lectura del código de los tres repositorios finales en los HEADs congelados (`docs/repos-finales.md` §1); la ruta es la del código final y no consta en la imagen, porque ninguna captura muestra la barra de dirección del navegador.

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

**Vistas/rutas del código final sin captura en D-35.** En el portal público (`Fron-Servitec/src/main.jsx:24-40`): Home `/` (:26), `/pago` (:30), `/servicios` (:31), `/login` (:35), `/register` (:36), `/mapsite` (:37), `/productos/detalle/:id` (:38) y `/users` (:39); además, las notificaciones de cabecera (`src/componentes/header/Header.jsx:96-100`) y el chat flotante (`src/App.jsx:2,10`; `src/componentes/bot/chatBot.jsx:6-11,277-347,363-399`). En el panel de administración: `/citas/nueva` (`Servitec-admin-front/src/App.jsx:61-65`; `src/pages/citas/NuevaCita.jsx:203`) y el chatbot (`src/pages/dashboard/Dashboard.jsx:7,612`; `src/components/Chatbot.jsx:77`). El rol asesor no tiene vista exclusiva capturada: comparte `/` y `/citas` con `RoleRoute` para admin/asesor (`src/App.jsx:46-60`), el menú se filtra por rol (`src/layouts/AdminLayout.jsx:97-102,114-116`) y el Dashboard adapta sus datos por rol (`src/pages/dashboard/Dashboard.jsx:150,167-169,356-406`).

**Diferencias verificadas respecto de la versión capturada.** La lectura de los HEADs finales muestra diferencias frente a las imágenes del depósito: P-01 presenta en la captura la credencial demo precargada, mientras `Login.jsx:8-9` inicializa correo y contraseña vacíos, con placeholders en `:58-59,73-75` y aviso demo en el pie `:89-91` (contenido no transcrito); P-02 muestra en la captura «Bienvenido, Administrador Servitec» con KPIs de 59 productos y 3 agotados, mientras `Dashboard.jsx:342-350` usa el título «Dashboard» con subtítulo y `:353-407` define los KPIs «Productos en catálogo», «Agotados», «Total de citas» y «Efectividad», con esqueleto de carga y error con reintento en `:308-337`; P-06 muestra «PC COMBOS», mientras `Productos.jsx:17,26-45,104-145,147` pagina el catálogo de 12 en 12 y `src/servicios/productos.js:66` denomina la categoría «PC Armadas y Combos»; P-08 muestra dirección, mapa, fotografía y botón «Abrir en Maps», mientras `Locales.jsx:6-19,21-60` lista dos locales con iframe de mapa y datos, sin fotografía ni botón; P-10 muestra dos videos embebidos, mientras `Negocio.jsx:63-82` define tres guías con video de YouTube. El chat/asistente está ausente en todas las capturas y presente en el código final (`Fron-Servitec/src/App.jsx:2,10`; `Servitec-admin-front/src/pages/dashboard/Dashboard.jsx:7,612`). No se describen diferencias de píxeles no verificadas.

## 3. Fichas por pantalla

Cada ficha lleva la imagen real incrustada, el nombre original con su ruta de origen, la copia en _evidencias/ y los metadatos leídos de la imagen. Los SHA-256 no se repiten aquí: viven en _fuentes/D-35-manifiesto-capturas.md, que es la única fuente de hashes. El contenido de cada ficha describe lo que muestra la imagen del depósito 2026-12-10; la ruta vigente del código final figura en §2.1 y no convierte a la captura en evidencia del estado actual de los HEADs finales.

### P-01 — Panel de Administración (login)

![P-01 · 06-login-admin.png](_evidencias/D-35-06-login-admin.png)

*Figura P-01. Pantalla de acceso del panel, con la credencial demo visible a propósito.*

| Campo | Valor |
| --- | --- |
| Nombre original | 06-login-admin.png |
| Fuente | assets/servitec/06-login-admin.png |
| Copia | _evidencias/D-35-06-login-admin.png (byte-idéntica) |
| Pantalla / ruta visible | Panel de Administración · «Inicie sesión para continuar» · URL no consta en la imagen |
| Rol | Pre-autenticación; el cartel indica que solo administradores y asesores pueden acceder |
| Acción visible | «Iniciar sesión» |
| Estado evidenciado | Normal: formulario con correo y contraseña de demostración precargados |
| Fuente de verificación | Manifiesto §1 y §2 |

### P-02 — Dashboard del administrador

![P-02 · 02-dashboard-admin.png](_evidencias/D-35-02-dashboard-admin.png)

*Figura P-02. Dashboard con indicadores de catálogo, inventario y citas.*

| Campo | Valor |
| --- | --- |
| Nombre original | 02-dashboard-admin.png |
| Fuente | assets/servitec/02-dashboard-admin.png |
| Copia | _evidencias/D-35-02-dashboard-admin.png (byte-idéntica) |
| Pantalla / ruta visible | Panel de Administración · Dashboard, encabezado «Bienvenido, Administrador Servitec» · URL no consta |
| Rol | Administrador (menú lateral y pie de sesión) |
| Acción visible | Navegación lateral Dashboard / Catálogo / Usuarios / Citas y «Cerrar sesión»; el contenido es de solo lectura |
| Estado evidenciado | Normal poblado: 59 productos, 3 agotados, resumen de citas y próximas citas con datos. El aviso emergente de inicio de sesión correcto es retroalimentación de éxito, no estado de error ni de carga |
| Fuente de verificación | Manifiesto §1 y §2 |

### P-03 — Catálogo e inventario

![P-03 · 03-catalogo-inventario.png](_evidencias/D-35-03-catalogo-inventario.png)

*Figura P-03. Tabla de productos con precio, stock y categoría.*

| Campo | Valor |
| --- | --- |
| Nombre original | 03-catalogo-inventario.png |
| Fuente | assets/servitec/03-catalogo-inventario.png |
| Copia | _evidencias/D-35-03-catalogo-inventario.png (byte-idéntica) |
| Pantalla / ruta visible | Panel de Administración · Catálogo e Inventario · URL no consta |
| Rol | Administrador |
| Acción visible | «+ Nuevo Producto»; editar y eliminar por fila |
| Estado evidenciado | Normal poblado. Los productos con stock 0 son un valor del dato, no un estado vacío de interfaz |
| Fuente de verificación | Manifiesto §1 y §2 |

### P-04 — Agenda de citas

![P-04 · 05-agenda-citas.png](_evidencias/D-35-05-agenda-citas.png)

*Figura P-04. Agenda con filtros y estados del dato (realizada, cancelada, pendiente).*

| Campo | Valor |
| --- | --- |
| Nombre original | 05-agenda-citas.png |
| Fuente | assets/servitec/05-agenda-citas.png |
| Copia | _evidencias/D-35-05-agenda-citas.png (byte-idéntica) |
| Pantalla / ruta visible | Panel de Administración · Agenda de Citas · URL no consta |
| Rol | Administrador |
| Acción visible | «+ Nueva Cita», filtros de asesor y de estado, «Limpiar»; aprobar o rechazar solo en la fila pendiente recuadrada |
| Estado evidenciado | Normal poblado. Realizada, Cancelada y Pendiente son estados del dato de la cita, no estados de interfaz |
| Observación | La tabla incluye registros de prueba con texto sin sentido y una fila pendiente recuadrada en la propia imagen; se remiten a la limpieza de D-63 y no se difuminan, porque son datos demo, no personales reales |
| Fuente de verificación | Manifiesto §1 y §2 |

### P-05 — Usuarios y roles

![P-05 · 04-usuarios-roles.png](_evidencias/D-35-04-usuarios-roles.png)

*Figura P-05. Tabla de usuarios con rol y estado, y buscador de clientes.*

| Campo | Valor |
| --- | --- |
| Nombre original | 04-usuarios-roles.png |
| Fuente | assets/servitec/04-usuarios-roles.png |
| Copia | _evidencias/D-35-04-usuarios-roles.png (byte-idéntica, sin difuminar ni editar) |
| Pantalla / ruta visible | Panel de Administración · Usuarios · URL no consta |
| Rol | Administrador |
| Acción visible | «+ Nuevo Asesor», buscador «Buscar Clientes», eliminar por fila |
| Estado evidenciado | Normal poblado: usuarios con rol administrador, asesor o cliente y estado activo |
| Observación | Excepción de datos: una fila de usuario de prueba muestra una dirección de correo personal real de un integrante del equipo. Se deposita tal cual por ser la única evidencia visual del módulo y por estar ya versionada en el repositorio; su saneamiento se remite a D-63, sin difuminar ni editar píxeles. Este documento no transcribe esa dirección (ver §5) |
| Fuente de verificación | Manifiesto §1, §2 y §5 |

### P-06 — Catálogo de combos

![P-06 · 07-catalogo-combos.png](_evidencias/D-35-07-catalogo-combos.png)

*Figura P-06. Sección de combos del portal público, con precio y botón de compra.*

| Campo | Valor |
| --- | --- |
| Nombre original | 07-catalogo-combos.png |
| Fuente | assets/servitec/07-catalogo-combos.png |
| Copia | _evidencias/D-35-07-catalogo-combos.png (byte-idéntica) |
| Pantalla / ruta visible | Portal · sección «PC COMBOS» del catálogo · URL no consta |
| Rol | Público / cliente (chip de sesión visible) |
| Acción visible | «COMPRAR AHORA» |
| Estado evidenciado | Normal poblado: tarjetas de combos con especificaciones y precio (por ejemplo, s/ 950.00) |
| Fuente de verificación | Manifiesto §1 y §2 |

### P-07 — Registro de citas del cliente

![P-07 · 08-formulario-cita.png](_evidencias/D-35-08-formulario-cita.png)

*Figura P-07. Formulario de cita con el panel de citas del cliente en estado vacío.*

| Campo | Valor |
| --- | --- |
| Nombre original | 08-formulario-cita.png |
| Fuente | assets/servitec/08-formulario-cita.png |
| Copia | _evidencias/D-35-08-formulario-cita.png (byte-idéntica) |
| Pantalla / ruta visible | Portal · Registro de Citas · URL no consta |
| Rol | Cliente (bloque «Datos del cliente» poblado) |
| Acción visible | Selección de asesor, tipo de cita, día en la disponibilidad semanal y franja horaria marcada LIBRE |
| Estado evidenciado | Vacío parcial y normal a la vez: el panel superior derecho muestra literalmente «No tienes citas registradas», mientras el formulario, la disponibilidad semanal y las franjas están poblados |
| Fuente de verificación | Manifiesto §1, §2 y §4 |

### P-08 — Nuestros Locales

![P-08 · 09-ubicacion-local.png](_evidencias/D-35-09-ubicacion-local.png)

*Figura P-08. Dirección del local, mapa incrustado y fotografía del establecimiento.*

| Campo | Valor |
| --- | --- |
| Nombre original | 09-ubicacion-local.png |
| Fuente | assets/servitec/09-ubicacion-local.png |
| Copia | _evidencias/D-35-09-ubicacion-local.png (byte-idéntica) |
| Pantalla / ruta visible | Portal · Nuestros Locales, con la dirección del local en el encabezado · URL no consta |
| Rol | Público (sin chip de sesión visible) |
| Acción visible | «Abrir en Maps» |
| Estado evidenciado | Normal: mapa incrustado ya cargado y fotografía del local; no se aprecia indicador de carga |
| Fuente de verificación | Manifiesto §1 y §2 |

### P-09 — Opciones de Delivery

![P-09 · 10-delivery.png](_evidencias/D-35-10-delivery.png)

*Figura P-09. Contenido informativo del envío express y llamada al pedido.*

| Campo | Valor |
| --- | --- |
| Nombre original | 10-delivery.png |
| Fuente | assets/servitec/10-delivery.png |
| Copia | _evidencias/D-35-10-delivery.png (byte-idéntica) |
| Pantalla / ruta visible | Portal · «Opciones de Delivery» · URL no consta |
| Rol | Cliente (chip de sesión visible) |
| Acción visible | «REALIZAR PEDIDO» |
| Estado evidenciado | Normal: contenido informativo del envío express |
| Fuente de verificación | Manifiesto §1 y §2 |

### P-10 — Modelo de Negocio

![P-10 · 11-modelo-negocio.png](_evidencias/D-35-11-modelo-negocio.png)

*Figura P-10. Texto institucional y videos explicativos embebidos.*

| Campo | Valor |
| --- | --- |
| Nombre original | 11-modelo-negocio.png |
| Fuente | assets/servitec/11-modelo-negocio.png |
| Copia | _evidencias/D-35-11-modelo-negocio.png (byte-idéntica) |
| Pantalla / ruta visible | Portal · Modelo de Negocio · URL no consta |
| Rol | Público (sin chip de sesión visible) |
| Acción visible | Reproducir los videos embebidos (dos reproductores con miniatura visible) |
| Estado evidenciado | Normal: texto institucional y videos cargados |
| Fuente de verificación | Manifiesto §1 y §2 |

## 4. Cobertura de estados

| Pantalla | Normal | Vacío | Error | Carga |
| --- | --- | --- | --- | --- |
| P-01 login | sí | no | no consta | no consta |
| P-02 dashboard | sí | no | no consta | no consta |
| P-03 catálogo e inventario | sí | no | no consta | no consta |
| P-04 agenda de citas | sí | no | no consta | no consta |
| P-05 usuarios y roles | sí | no | no consta | no consta |
| P-06 combos | sí | no | no consta | no consta |
| P-07 registro de citas | sí | sí (parcial) | no consta | no consta |
| P-08 locales | sí | no | no consta | no consta |
| P-09 delivery | sí | no | no consta | no consta |
| P-10 modelo de negocio | sí | no | no consta | no consta |

Lectura de la matriz. El estado vacío se evidencia una sola vez y de forma parcial, en P-07, con el texto literal «No tienes citas registradas». Ni el error ni la carga aparecen en ninguna captura: no hay mensaje de fallo con recuperación ni indicador de progreso o esqueleto. La cobertura es por tanto parcial declarada frente a lo que pide el campo contenido del JSON, y el hueco no se rellena fabricando pantallas ni editando las existentes.

No confundir el estado del dato con el estado de la interfaz. Los distintivos Cancelada, Realizada y Pendiente de P-04, y el recuento de citas canceladas de P-02, describen el dato de una cita concreta; no son mensajes de error, de carga ni de ausencia de datos.

Rol asesor. No hay captura de una vista propia del asesor. P-01 anuncia que los asesores acceden al panel y P-04 los usa como filtro y como columna, pero ninguna imagen es una pantalla exclusiva de ese rol: la ausencia se declara aquí y en el manifiesto, y no se simula.

Estados presentes en el código final y no capturados (auditoría 2026-12-15). Por lectura de los HEADs finales existen estados de carga, error y vacío que no aparecen en ninguna captura: esqueleto de carga y error con botón «Reintentar» en el Dashboard (`Servitec-admin-front/src/pages/dashboard/Dashboard.jsx:308-319` y `:321-337`); error y carga del botón de login (`src/pages/login/Login.jsx:50,82-84`); carga, error con «Reintentar», vacío «Aún no hay citas» y «Sin coincidencias» en citas (`src/pages/citas/Citas.jsx:295,435-447`); vacío «No hay usuarios registrados» (`src/pages/usuarios/Usuarios.jsx:255`); «Cargando catálogo…» y error con «Reintentar» en el portal (`Fron-Servitec/src/pages/productos/Productos.jsx:196,311-320`); y vacío «No tienes citas registradas» en `src/pages/citas/components/MisCitas.jsx:58` (coincide con el vacío parcial de P-07). Estos estados constan en código, NO están evidenciados visualmente en las capturas ni fueron ejecutados en esta auditoría; la matriz de imágenes no cambia.

## 5. Datos visibles y excepción

Criterio del plan (Fase 0). Los datos demo del proyecto se mantienen visibles a propósito para la sustentación: las cuentas del dominio corporativo del proyecto y la credencial de demostración del login de P-01 no se difuminan, recortan ni sustituyen. En la actualización 2026-12-15 no se recapturan ni editan imágenes; el saneamiento de la excepción P-05 y de los registros de prueba sigue remitido a D-63.

Excepción única y su trámite. En 04-usuarios-roles.png (P-05) la fila de un usuario de prueba contiene una dirección de correo personal real de un integrante del equipo. Se deposita tal cual, byte-idéntica, sin difuminar ni editar píxeles, porque es la única evidencia visual del módulo de usuarios y porque esa imagen ya está versionada en el repositorio, de modo que la copia no amplía la exposición. Su saneamiento se remite a D-63: tras limpiar la base se recaptura la pantalla y esta copia se reemplaza por la nueva, byte-idéntica, actualizando su SHA-256. La alternativa de difuminar se descarta porque presentaría una copia alterada como si fuera el original y rompería la trazabilidad por hash de D-30.

Registros de prueba. La tabla de P-04 (05-agenda-citas.png) incluye registros con texto sin sentido. Son datos demo, no personales reales, y se remiten a la misma limpieza de D-63 sin difuminar.

Regla de no transcripción. Ni este documento ni el manifiesto transcriben en texto la dirección personal de P-05, ni correos o teléfonos de filas de otras capturas, ni la contraseña de demostración: esos valores constan únicamente dentro de las imágenes.

## 6. Trazabilidad

- Método de copia (depósito 2026-12-10). Cada archivo se copió con shutil.copyfile, es decir, byte a byte y sin PIL: no se recomprimió, redimensionó, recortó ni editó ningún píxel. El nombre de destino se forma anteponiendo el prefijo D-35- al nombre original, y esa regla es el mapa de equivalencias completo.
- Verificación (depósito 2026-12-10). Tras la copia se recalcularon tamaño y SHA-256 de las diez copias y se compararon con su origen: diez de diez idénticos. La comprobación se repitió al cerrar el depósito.
- Conteos. En assets/servitec/ hay, al 2026-12-15, 13 archivos: 11 PNG históricos (archivos 01 a 11) y 2 SVG nuevos de D-30 (12-arquitectura-repos-finales.svg y 13-despliegue-docker-render.svg). Se excluye 01-arquitectura-monorepo.png, infografía histórica de estructura del monorepo, no una pantalla, conservada en D-30 junto a los dos SVG nuevos. Los SVG 12 y 13 no son pantallas y no se copian a D-35. D-35 deposita por tanto 10 pantallas de interfaz (archivos 02 a 11).
- Divergencia declarada. El campo donde anterior del JSON afirmaba diecisiete capturas; la medición real da 11 PNG de origen (históricos, al 2026-12-10) y 10 pantallas. No se fuerza la cifra de diecisiete y la corrección se explica en el manifiesto, no se aplica en silencio.
- Copias y hashes vigentes. Las 10 copias de _evidencias/ no se modificaron en la actualización 2026-12-15; los SHA-256 vigentes, su verificación/recálculo real y el resultado constan en _fuentes/D-35-manifiesto-capturas.md §§1 y 8.
- Fuente de hashes. El inventario con bytes y SHA-256 par a par vive en _fuentes/D-35-manifiesto-capturas.md. Este índice remite a él y no duplica los valores, para que no puedan divergir por transcripción.

## 7. Referencias

### 7.1 Fuentes del proyecto

- Las diez capturas de assets/servitec/ depositadas en _evidencias/ (archivos 02 a 11), con su inventario y SHA-256 en _fuentes/D-35-manifiesto-capturas.md.
- Exclusión declarada: assets/servitec/01-arquitectura-monorepo.png — infografía histórica de estructura del proyecto, no una pantalla; pertenece a D-30, donde consta con su hash y que conserva además los 2 SVG nuevos 12-arquitectura-repos-finales.svg y 13-despliegue-docker-render.svg.
- Plan de trabajo del proyecto, plan-de-accion.md, Fase 0: criterio sobre datos demo visibles y sobre el saneamiento remitido a D-63.
- Auditoría de repositorios finales: docs/repos-finales.md (fila 22 de la cola), ../repos-finales/Fron-Servitec (rutas y pantallas), ../repos-finales/Servitec-admin-front (rutas y pantallas); D-36 (identificación de los tres repositorios), D-53 §2.1 (las capturas D-35 son estáticas y ninguna es del chat) y D-30 (infografía histórica y 2 SVG nuevos).

### 7.2 Marcos teóricos y precedentes de formato consultados

- Kara Pernice (Nielsen Norman Group), «UX Prototypes: Low Fidelity vs. High Fidelity», 18-12-2016 — https://www.nngroup.com/articles/ux-prototype-hi-lo-fidelity/
- Kate Kaplan (Nielsen Norman Group), «Designing Empty States in Complex Applications: 3 Guidelines», 19-09-2021 — https://www.nngroup.com/articles/empty-state-interface-design/
- Agriculture Design System (Gobierno de Australia), «Loading, empty and error states» — https://design-system.agriculture.gov.au/patterns/loading-error-empty-states
- University of Waterloo, CS 449/649, semana 10, «Create visual design mockups» y «Create a high-fidelity prototype» — https://student.cs.uwaterloo.ca/~cs449/f22/docs/todos/week10.html
- UCL, COMP0016 (proyecto PenPals), «UI/UX Design» — https://students.cs.ucl.ac.uk/2025/group2/ui-design.html
- IEEE Technology Navigator, «Software prototyping» (prototipado desechable o exploratorio frente a evolutivo) — https://technav.ieee.org/topic/software-prototyping
- Figma, «Low-fidelity prototyping: What is it and how can it help?» — https://www.figma.com/resource-library/low-fidelity-prototyping/
