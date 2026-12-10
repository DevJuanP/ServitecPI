# D-37 — Manual de usuario de SERVITEC

Recorrido por rol (cliente, asesor y administrador) del sistema SERVITEC, con las capturas reales depositadas en D-35 reutilizadas en `_evidencias/` de este entregable. Cada tarea sigue el patrón: **Objetivo → Antes de empezar → Pasos → Evidencia → Límites** (cuando aplica). La evidencia de cada tarea se declara en su línea «Evidencia»: «Captura P-xx» cuando hay imagen, o el rótulo «Sin captura depositada» con su respaldo en HU (D-20) o en una sección de D-34 cuando no la hay. Nada de lo afirmado está fuera de HU-01..45 (D-20) y de la especificación de API (D-34).

> Convenciones de lectura: los nombres de controles de la interfaz van en **negrita** exactamente como se ven en pantalla. Las capturas no muestran la barra de direcciones del navegador; por eso este manual no cita ninguna ruta por pantalla y remite las direcciones de acceso a la guía de instalación (D-38).

## 1. Antes de empezar

**Objetivo:** saber qué es SERVITEC, con qué rol va a trabajar y qué necesita para entrar.

**Qué es SERVITEC.** Es la aplicación web de la tienda SERVITEC: un portal público/cliente con catálogo de productos y combos, información de locales, delivery y modelo de negocio, y un panel de administración para gestionar catálogo e inventario, usuarios, citas y el tablero general. El comportamiento descrito aquí corresponde a la **versión auditada en D-36** (repositorio externo SERVITEC-Monorepo, rama `main@33a17d8fdd0e31fd5b47170ec436b8665210bcb3`, según D-36).

**Roles (D-34 §2).** Hay tres roles con sesión: **ADMINISTRADOR**, **ASESOR** y **CLIENTE**. El panel de administración es solo para administradores y asesores; el portal es público en su parte informativa y de cliente en las funciones con cuenta.

**Antes de empezar (prerrequisitos de acceso).** El sistema debe estar en marcha según la guía de instalación: remítase a D-38 §§3.3–5 (direcciones de acceso al portal y al panel, y puesta en marcha). Este manual no reproduce esas direcciones porque las capturas no muestran la barra de direcciones.

**Convención de evidencia.** Cada tarea declara su evidencia. Donde dice «Sin captura depositada», el paso se respalda solo en la historia/tarea indicada (HU/D-34) y no debe leerse como si se hubiera visto en pantalla. El mapa completo rol ↔ pantalla ↔ captura está en el §3.

**Datos demo y copia saneada.** Las capturas contienen datos demo visibles a propósito para la sustentación (cuentas `@servitec.pe` y la credencial demo del login), que se mantienen sin difuminar conforme a `AGENTS.md`. La única excepción es la copia de la pantalla de usuarios (P-05), saneada en una sola celda que contenía un dato personal real ajeno al demo; el detalle auditable (rectángulo, hash antes/después y verificaciones) está en `_fuentes/D-37-manifiesto-capturas.md`.

## 2. Acceso y sesión (común)

### 2.1 Entrar al panel (administrador y asesor)

**Objetivo:** iniciar sesión en el panel de administración.

**Antes de empezar:** rol ADMINISTRADOR o ASESOR; sistema en marcha según D-38 §§3.3–5.

**Pasos:**

1. Abra el acceso al panel (dirección remitida a D-38 §3.3).
2. Confirme el título «Panel de Administración» y el subtítulo «Inicie sesión para continuar».
3. Revise los campos **Correo electrónico** y **Contraseña**, que en la captura vienen precargados con la credencial demo (declarada intencionalmente en `AGENTS.md`; su valor no se transcribe en este manual, ver DEC-062: «credencial demo visible en figura P-01, declarada en AGENTS.md»).
4. Pulse el botón **Iniciar sesión**.
5. Resultado esperado: se entra al panel (el pie del formulario anuncia «Solo administradores y asesores pueden acceder»).

**Evidencia:** Captura P-01 (§2, figura P-01).

![Panel de Administración: inicio de sesión](_evidencias/D-37-06-login-admin.png)

*Figura P-01 — Panel de Administración, inicio de sesión (pre-autenticación). Fuente: captura real del sistema en D-35 (P-01). Copia en `_evidencias/D-37-06-login-admin.png`.*

### 2.2 Registrar una cuenta de cliente

**Objetivo:** crear una cuenta con rol cliente.

**Antes de empezar:** no tener sesión iniciada como cliente (§2.3 no aplica todavía).

**Pasos:**

1. Complete nombre, correo y contraseña (el apellido y el teléfono son opcionales, D-34 §4.1).
2. Resultado esperado: queda creada la cuenta con rol cliente (HU-08).

**Evidencia:** Sin captura depositada — respaldo HU-08 y D-34 §4.1. No existe en D-35 ninguna captura del registro de cliente.

### 2.3 Iniciar sesión como cliente

**Objetivo:** entrar al portal con la cuenta de cliente.

**Antes de empezar:** cuenta de cliente creada (§2.2).

**Pasos:**

1. Ingrese correo y contraseña de la cuenta de cliente (D-34 §4.2).
2. Resultado esperado: la sesión se inicia; unas credenciales incorrectas son denegadas (HU-01), sin que este manual cite un mensaje literal de pantalla porque ninguna captura lo muestra.

**Evidencia:** Sin captura depositada — respaldo HU-01 y D-34 §4.2.

### 2.4 Ver el perfil y el rol de la sesión

**Objetivo:** confirmar qué usuario y rol tiene la sesión activa.

**Pasos:**

1. Abra el perfil de la sesión.
2. Resultado esperado: se ven el nombre y el rol de la sesión (HU-10, D-34 §7.1).

**Evidencia:** Sin captura depositada — respaldo HU-10 y D-34 §7.1. (En las capturas del portal P-06 y P-09 sí se ve un chip con el nombre del cliente y el control «Cerrar sesión», pero no el detalle de perfil.)

### 2.5 Sesión expirada

**Objetivo:** saber qué ocurre si la sesión vence.

**Pasos:**

1. Si el sistema responde «no autorizado» (401), la sesión expiró y vuelve al inicio de sesión (HU-11, D-34 §2.1).
2. Vuelva a iniciar sesión según el rol (§2.1 o §2.3).

**Evidencia:** Sin captura depositada — respaldo HU-11 y D-34 §2.1. No se describe ningún aviso visual porque ninguna captura muestra la expiración.

### 2.6 Cerrar sesión

**Objetivo:** terminar la sesión de forma segura.

**Antes de empezar:** sesión iniciada en el panel.

**Pasos:**

1. Pulse **Cerrar sesión**, al pie del menú lateral del panel (visible en P-02 y en la copia saneada de P-05).
2. Resultado esperado: la sesión se cierra (HU-09).

**Evidencia:** Capturas P-02 y P-05 (el control «Cerrar sesión» se ve al pie del menú lateral). En el portal, P-06 y P-09 muestran el chip de sesión del cliente con «Cerrar sesión», pero este manual no afirma su ubicación para el rol cliente más allá de lo visible en esas figuras.

## 3. Correspondencia rol ↔ pantalla ↔ captura

Tabla sin imágenes incrustadas. «Sin captura» significa que D-35 no depositó esa pantalla.

| Rol | Pantalla | Captura / evidencia |
| --- | --- | --- |
| Administrador y asesor (pre-sesión) | Panel de Administración — inicio de sesión | P-01 (`D-37-06-login-admin.png`) |
| Administrador | Panel · Dashboard («Bienvenido, Administrador Servitec») | P-02 (`D-37-02-dashboard-admin.png`) |
| Administrador | Panel · Catálogo e Inventario | P-03 (`D-37-03-catalogo-inventario.png`) |
| Administrador | Panel · Agenda de Citas | P-04 (`D-37-05-agenda-citas.png`) |
| Administrador | Panel · Usuarios | P-05 (`D-37-04-usuarios-roles.png`, copia saneada) |
| Público / cliente | Portal · sección «PC COMBOS» del catálogo | P-06 (`D-37-07-catalogo-combos.png`) |
| Cliente | Portal · Registro de Citas | P-07 (`D-37-08-formulario-cita.png`) |
| Público | Portal · Nuestros Locales | P-08 (`D-37-09-ubicacion-local.png`) |
| Cliente | Portal · Opciones de Delivery | P-09 (`D-37-10-delivery.png`) |
| Público | Portal · Modelo de Negocio | P-10 (`D-37-11-modelo-negocio.png`) |
| Cliente | Registro de cliente | Sin captura (HU-08, D-34 §4.1) |
| Cliente | Inicio de sesión de cliente | Sin captura (HU-01, D-34 §4.2) |
| Cliente | Lista poblada «Mis citas» y botón de cancelar | Sin captura: solo el panel vacío de P-07 (HU-30, HU-05) |
| Cliente | Notificaciones (bandeja, contador, marcar leída) | Sin captura (HU-32..35, D-34 §8) |
| Cliente, asesor y administrador | Asistente / chat | Sin captura (HU-39..45, D-34 §9) |
| Asesor | Vista propia del asesor | Sin captura propia (HU-04/12/28/29/31/38, D-34 §§6.4/6.7) |
| Administrador | Alta/edición de producto y de asesor, detalle de producto | Sin captura (solo se ven los botones de entrada en P-03/P-05) |
| Cliente | Checkout / pedido | Sin captura (solo el botón visible en P-06/P-09) |

## 4. Cliente

### 4.1 Explorar el portal sin cuenta

**Objetivo:** recorrer las secciones públicas del portal sin iniciar sesión.

**Antes de empezar:** sistema en marcha (D-38 §§3.3–5); no hace falta cuenta para esta exploración.

**Pasos:**

1. Reconozca las tarjetas de la sección «PC COMBOS» (P-06): cada una muestra nombre, especificaciones y precio.
2. En «Nuestros Locales» (P-08), lea la dirección del local y el mapa ya cargado; el botón **Abrir en Maps** es el control visible (este manual no afirma su destino).
3. En «Modelo de Negocio» (P-10), lea el texto institucional y reproduzca los videos embebidos.

**Evidencia:** Capturas P-06, P-08 y P-10. Las figuras se incrustan una sola vez en §4.2 (P-06) y §4.7 (P-08 a P-10); aquí se citan sin repetir la imagen.

### 4.2 Ver el catálogo

**Objetivo:** revisar los productos y combos del catálogo y sus precios.

**Antes de empezar:** portal abierto según D-38 §3.3.

**Pasos (con captura):**

1. Abra la sección **PC COMBOS** (P-06).
2. Lea en cada tarjeta el nombre del combo, sus especificaciones y su precio.
3. El botón **COMPRAR AHORA** es solo el punto de entrada visible: este manual **no** documenta carrito, pago ni confirmación, porque ninguna captura los muestra.

**Evidencia:** Captura P-06.

![Portal: sección PC COMBOS del catálogo](_evidencias/D-37-07-catalogo-combos.png)

*Figura P-06 — Portal, sección «PC COMBOS» del catálogo. Fuente: captura real del sistema en D-35 (P-06). Copia en `_evidencias/D-37-07-catalogo-combos.png`.*

**Sin captura en D-35 (separado y rotulado):**

- Filtrar el catálogo por categoría y subcategoría — HU-02.
- Ver el listado de productos con nombre, precio e imagen — HU-16.
- Ordenar por precio — HU-17.
- Ver el detalle de un producto — HU-18. Nota de contrato: según D-34 §5.4, el detalle se arma desde el propio listado, sin un endpoint por identificador.

**Evidencia:** Sin captura depositada para esos cuatro flujos — respaldo HU-02, HU-16, HU-17, HU-18 y D-34 §5.4.

### 4.3 Solicitar una cita

**Objetivo:** dejar creada una cita con un asesor, en el tipo y horario elegidos.

**Antes de empezar:** sesión de cliente iniciada (§2.3); el bloque «Datos del cliente» aparece poblado en la captura (sus valores no se transcriben en este manual).

**Pasos:**

1. En **Registro de Citas**, revise el bloque **Datos del cliente** ya poblado (P-07).
2. Elija el asesor en su selector (el primer selector de «Detalles de la cita»; en la captura se ve un asesor seleccionado).
3. Elija el tipo de cita en su selector (en la captura se ve «Presencial» como ejemplo visible; los tipos de cita son HU-24).
4. En **Disponibilidad semanal** («Cupos libres por día»), elija el día (HU-26: disponibilidad por semana).
5. En **Franjas disponibles**, pulse una franja marcada **LIBRE** para el día elegido (HU-25: disponibilidad por día).
6. Complete y envíe la solicitud solo con el respaldo HU-03 / D-34 §6.5: la cita queda creada en estado pendiente. Si la franja se solapa con otra cita, el conflicto se rechaza (HU-07) sin que este manual cite un mensaje de pantalla no capturado.
7. Resultado esperado del estado vacío: el panel superior derecho dice «No tienes citas registradas». Ese texto significa que el cliente mostrado aún no tiene citas y que el camino a la primera es el propio formulario de la izquierda; no es un error ni un indicador de carga.

**Evidencia:** Captura P-07. Es el flujo mejor evidenciado del conjunto y la única evidencia de estado vacío (D-35 §4).

![Portal: Registro de Citas](_evidencias/D-37-08-formulario-cita.png)

*Figura P-07 — Portal, Registro de Citas: datos del cliente, disponibilidad semanal, franjas LIBRE y panel «No tienes citas registradas». Fuente: captura real del sistema en D-35 (P-07). Copia en `_evidencias/D-37-08-formulario-cita.png`.*

### 4.4 Mis citas y cancelación

**Objetivo:** ver las citas propias y cancelar una cuando corresponda.

**Antes de empezar:** sesión de cliente iniciada; al menos una cita solicitada (§4.3).

**Pasos:**

1. Abra el panel de sus citas: verá sus citas con su estado (pendiente, aprobada, cancelada o completada) según HU-30 / D-34 §7.1.
2. Para cancelar una cita, use la acción de cancelación (HU-05 / D-34 §6.7): la cita cambia de estado a cancelada **sin borrarse** del registro, y se genera la notificación correspondiente al cliente (HU-35; D-34 §6.7: cancelar «notifica al cliente» y pasa a `cancelada` sin borrar el registro).

**Evidencia:** Sin captura depositada de la lista poblada ni del botón de cancelación — el panel de P-07 solo evidencia el estado vacío (§4.3). Respaldo textual: HU-30, HU-05, HU-35 y D-34 §§6.7/7.1.

### 4.5 Notificaciones

**Objetivo:** enterarse de los avisos del sistema (por ejemplo, al aprobarse o cancelarse una cita).

**Antes de empezar:** cuenta con sesión iniciada y algún aviso generado (HU-35).

**Pasos:**

1. Revise la bandeja de notificaciones y su contador (HU-32).
2. Marque una notificación como leída (HU-33) o marque todas como leídas (HU-34), según D-34 §8.
3. Al aprobar o cancelar una cita, el cliente recibe el aviso correspondiente (HU-35).

**Evidencia:** Sin captura depositada — respaldo HU-32..35 y D-34 §8. Este manual no describe la posición de ningún icono porque no consta en captura alguna.

### 4.6 Asistente / chat

> **Caja de límites — léase antes de usar el asistente.** Si ningún producto cabe en el presupuesto indicado, hoy puede recomendar igual fuera de él (HU-44, con observación): **verifica siempre el precio antes de decidir**; y si no hay coincidencias, declararlo y derivar a asesoría/cita no ocurre en todos los temas (HU-45, parcial). Queda prohibido interpretar el asistente como una promesa de recomendación garantizada dentro del presupuesto (DEC-063).

**Objetivo:** conversar con el asistente para pedir ayuda o recomendaciones de productos.

**Antes de empezar:** sesión iniciada con un rol autenticado (ADMINISTRADOR, ASESOR o CLIENTE, D-34 §9.1).

**Pasos:**

1. Inicie sesión (§2) y abra el chat del asistente.
2. Escriba su mensaje y envíelo.
3. Lea la respuesta (HU-39). Si el asistente no reconoce el tema, no inventa datos (HU-40).
4. Consulte su historial de conversación (HU-41) y bórrelo cuando lo desee (HU-42).
5. Si busca una recomendación por presupuesto, la ayuda de recomendación por presupuesto es HU-43/HU-44, **con el límite HU-44 declarado en la caja de arriba**.
6. En temas sin coincidencia, la declaración del límite y la derivación a asesoría/cita puede no ocurrir (HU-45 parcial): en ese caso, pida asesoría directamente vía su cita (§4.3).

**Evidencia:** Sin captura depositada — respaldo HU-39..45 y D-34 §9. El proveedor efectivo es DeepSeek con clave o, sin clave, el modo local sobre el catálogo (D-34 §9.1 y D-36); no es IBM Watson ni Gemini. Ningún paso promete una recomendación siempre dentro del presupuesto.

### 4.7 Información útil del portal

**Objetivo:** consultar locales, delivery y modelo de negocio sin pasos de compra.

**Pasos:**

1. **Nuestros Locales (P-08):** lea la dirección y el mapa del local; el botón **Abrir en Maps** es solo el control visible y no se afirma su destino.
2. **Opciones de Delivery (P-09):** lea el contenido informativo del envío exprés (Solo Lima) y el botón **REALIZAR PEDIDO**, que es solo la entrada visible: este manual no documenta pasos de pedido ni de pago.
3. **Modelo de Negocio (P-10):** lea el texto institucional y reproduzca los videos embebidos (por ejemplo, «¿Cómo elegir un teléfono?» y «¿Cómo elegir una laptop?»).

**Evidencia:** Capturas P-08, P-09 y P-10.

![Portal: Nuestros Locales](_evidencias/D-37-09-ubicacion-local.png)

*Figura P-08 — Portal, Nuestros Locales: dirección, mapa cargado y botón «Abrir en Maps». Fuente: captura real del sistema en D-35 (P-08). Copia en `_evidencias/D-37-09-ubicacion-local.png`.*

![Portal: Opciones de Delivery](_evidencias/D-37-10-delivery.png)

*Figura P-09 — Portal, Opciones de Delivery: envío exprés informativo y botón «REALIZAR PEDIDO». Fuente: captura real del sistema en D-35 (P-09). Copia en `_evidencias/D-37-10-delivery.png`.*

![Portal: Modelo de Negocio](_evidencias/D-37-11-modelo-negocio.png)

*Figura P-10 — Portal, Modelo de Negocio: texto institucional y videos embebidos. Fuente: captura real del sistema en D-35 (P-10). Copia en `_evidencias/D-37-11-modelo-negocio.png`.*

## 5. Asesor

> **Declaración de la sección:** no existe en D-35 ninguna captura de la **vista propia del asesor**. El login del panel anuncia que los asesores acceden (P-01) y la agenda del panel los nombra como filtro y columna (P-04), pero ninguna imagen es una pantalla exclusiva de asesor. Esta sección se apoya en HU-04/12/28/29/31/38 y en D-34 §§6.4/6.7, y **no** presenta las pantallas del administrador (P-02, P-03, P-04) como «tu vista de asesor» (DEC-061).

### 5.1 Acceso al panel

**Objetivo:** entrar al panel con la cuenta de asesor.

**Antes de empezar:** cuenta de asesor creada por un administrador (§6.5, HU-15).

**Pasos:**

1. Inicie sesión en el panel como en §2.1 (**Correo electrónico**, **Contraseña**, **Iniciar sesión**).
2. Resultado esperado: entra con rol asesor. Límites de alcance (HU-12): el asesor **no** entra al Catálogo ni a Usuarios; su tablero muestra solo **sus** citas, sin productos ni usuarios (HU-38) — en contraste explícito, P-02 es el dashboard del **administrador**, no del asesor.

**Evidencia:** Captura P-01 para el acceso; sin captura propia para el tablero del asesor — respaldo HU-12 y HU-38.

### 5.2 Mi agenda

**Objetivo:** ver y filtrar únicamente las citas propias.

**Pasos:**

1. Abra su agenda: lista sus citas propias ordenadas por fecha (HU-04; alcance «solo las suyas» en D-34 §6.4).
2. Filtre dentro de su propio alcance por asesor, cliente o estado (HU-31, dentro de ese alcance acotado).

**Evidencia:** Sin captura depositada de la vista del asesor — respaldo HU-04, HU-31 y D-34 §6.4. Como referencia de campos puede citarse la agenda del panel (P-04, §6.4 de este manual), rotulada expresamente como «referencia vista panel, no captura vista asesor».

### 5.3 Atender citas

**Objetivo:** aprobar una cita solicitada o completar una aprobada.

**Pasos:**

1. **Aprobar:** ante una cita solicitada, apruebe para pasarla a aprobada; el cliente recibe el aviso (HU-28 y HU-35).
2. **Completar:** ante una cita aprobada, complétela registrando la observación, que es obligatoria (HU-29; obligatoriedad en D-34 §6.7).

**Evidencia:** Sin captura depositada — respaldo HU-28, HU-29, HU-35 y D-34 §6.7. El acceso al catálogo como asesor y al chat según rol se documenta en §4.6 y D-34 §§5.2/9.1, sin captura propia.

## 6. Administrador

### 6.1 Acceso al panel

**Objetivo:** entrar al panel con la cuenta de administrador.

**Pasos:** siga §2.1 (**Iniciar sesión** con la credencial demo visible en la figura P-01, declarada en `AGENTS.md`, sin transcribirla).

**Evidencia:** Captura P-01.

### 6.2 Dashboard

**Objetivo:** ver de un vistazo catálogo, inventario y citas próximas.

**Pasos:**

1. Abra **Dashboard** en el menú lateral (P-02).
2. Lea los indicadores de catálogo e inventario y el resumen de citas (pendientes, aprobadas, realizadas, canceladas) con las próximas citas (HU-36).
3. Distinga los productos agotados de los de stock bajo (HU-37); el aviso «Login exitoso» (inicio de sesión correcto) visible en la captura es retroalimentación de éxito, no un estado de error ni de carga (D-35, P-02).
4. Navegue con el menú lateral (Dashboard / Catálogo / Usuarios / Citas); el contenido del tablero es de solo lectura y al pie está **Cerrar sesión** (§2.6).

**Evidencia:** Captura P-02.

![Panel de Administración: Dashboard](_evidencias/D-37-02-dashboard-admin.png)

*Figura P-02 — Panel de Administración, Dashboard del administrador. Fuente: captura real del sistema en D-35 (P-02). Copia en `_evidencias/D-37-02-dashboard-admin.png`.*

### 6.3 Catálogo e inventario

**Objetivo:** mantener los productos y su stock desde la tabla del panel.

**Antes de empezar:** acceso de administrador (§6.1).

**Pasos:**

1. Abra **Catálogo** (P-03): la tabla muestra ID, nombre, precio, stock y categoría. Un stock en 0 es un valor del dato, no un estado vacío de la interfaz.
2. **Crear:** pulse **+ Nuevo Producto** (HU-20). *(Sin captura del formulario de alta; solo se ve el botón de entrada.)*
3. **Editar:** use la acción de editar por fila para cambiar precio, stock o descripción (HU-21). *(Sin captura del formulario de edición.)*
4. **Eliminar:** use la acción de eliminar por fila; el paso exige confirmación previa (HU-22). *(El diálogo de confirmación no tiene captura depositada; se rotula como tal.)*
5. **Buscar y filtrar:** localice productos por texto, categoría y estado de stock (HU-23, textual).
6. **Ver agotados:** filtre los productos con stock 0 (HU-19).

**Evidencia:** Captura P-03 para la tabla y los controles por fila; sin captura para los formularios de alta/edición y el diálogo de eliminación — respaldo HU-19..23 y contratos D-34 §§5.4/5.5.

![Panel de Administración: Catálogo e Inventario](_evidencias/D-37-03-catalogo-inventario.png)

*Figura P-03 — Panel de Administración, Catálogo e Inventario. Fuente: captura real del sistema en D-35 (P-03). Copia en `_evidencias/D-37-03-catalogo-inventario.png`.*

### 6.4 Agenda de citas (administrador)

**Objetivo:** agendar en nombre de un cliente, filtrar la agenda y actuar sobre filas pendientes.

**Pasos:**

1. Pulse **+ Nueva Cita** para agendar en nombre del cliente, asociando cliente y asesor (HU-27; según D-34 §6.6, solo el administrador agenda en nombre del cliente).
2. Filtre por asesor y por estado con los selectores visibles y restablezca con **Limpiar** (HU-31). El filtro por cliente consta en HU-31/D-34 §6.4, pero no se afirma que se vea en la captura.
3. En la fila pendiente recuadrada, pulse la acción de **aprobar** (HU-28). La captura muestra también un control de rechazo, pero D-34 no define un endpoint de rechazo separado (las acciones de §6.7 son aprobar, completar y cancelar): este manual documenta «aprobar» y **no** documenta un flujo de rechazo.

**Nota de datos:** la tabla muestra registros de prueba; su limpieza se remite a D-63. Son datos demo/de prueba: no se difuminan ni se transcriben en este texto.

**Evidencia:** Captura P-04 (referencia de campos del panel, no vista propia del asesor, §5.2).

![Panel de Administración: Agenda de Citas](_evidencias/D-37-05-agenda-citas.png)

*Figura P-04 — Panel de Administración, Agenda de Citas, con la fila pendiente recuadrada. Fuente: captura real del sistema en D-35 (P-04). Copia en `_evidencias/D-37-05-agenda-citas.png`.*

### 6.5 Usuarios

**Objetivo:** localizar clientes por correo, leer la tabla de usuarios y dar de alta a un asesor.

**Antes de empezar:** acceso de administrador (§6.1).

**Pasos:**

1. Abra **Usuarios** (P-05, copia saneada).
2. **Buscar:** escriba en **Buscar Clientes** (campo «Correo del cliente»). La pista visible pide «Ingrese al menos 3 caracteres…»: localizar clientes por correo exige ese mínimo (HU-14).
3. **Leer:** revise la tabla ID / NOMBRE / CORREO / ROL / ESTADO / REGISTRO / ACCIONES (HU-13). Los correos `@servitec.pe` visibles son datos demo y se mantienen sin difuminar; la única celda saneada es la indicada en el manifiesto de este entregable (§1), sin reproducir su valor en ningún texto.
4. **Alta de asesor:** pulse **+ Nuevo Asesor** (HU-15); el asesor creado puede iniciar sesión y ver su agenda (§5.1). *(Sin captura del formulario de alta.)*
5. Al pie del menú lateral, **Cerrar sesión** (§2.6).

**Límites (leer antes de actuar):** según la observación de D-34 tras §7.5 (artículo REST de usuarios) **no** existen endpoints de editar o eliminar usuarios ni de cambiar contraseñas. La gestión documentada es listar, buscar y crear asesores (HU-13..15); aunque la tabla muestra un control por fila en ACCIONES, este manual **no** presenta el borrado de usuarios como una operación soportada por el contrato.

**Evidencia:** Captura P-05 saneada (copia en `_evidencias/D-37-04-usuarios-roles.png`).

![Panel de Administración: Usuarios (copia saneada)](_evidencias/D-37-04-usuarios-roles.png)

*Figura P-05 — Panel de Administración, Usuarios (copia saneada solo en la celda de correo personal real de la fila indicada; ver manifiesto). Fuente: captura real del sistema en D-35 (P-05), saneada según `_fuentes/D-37-manifiesto-capturas.md`. Copia en `_evidencias/D-37-04-usuarios-roles.png`.*

## 7. Estados y problemas frecuentes

| Estado o problema | Qué dice la evidencia | Qué hacer |
| --- | --- | --- |
| Normal / poblado | P-01 a P-10 muestran las pantallas con contenido (§3) | Seguir la tarea del rol correspondiente (§4–§6) |
| Vacío | Solo P-07: «No tienes citas registradas» significa cliente aún sin citas y camino a la primera por el propio formulario; no es error ni carga (§4.3) | Solicitar la primera cita (§4.3) |
| Error | Sin evidencia visual en las capturas depositadas (D-35 §4): ninguna captura muestra un mensaje de fallo | No hay pasos inventados; si el sistema no arranca o un puerto falla, remitirse a la guía instalable D-38 §7. Los códigos del contrato de errores de la API (D-34 §2.1) son contrato técnico, no textos de pantalla |
| Carga | Sin evidencia visual en las capturas depositadas (D-35 §4): ninguna captura muestra un indicador de carga | Esperar a que la pantalla termine de responder; no se describen indicadores no capturados |
| Inicio de sesión rechazado | Credenciales incorrectas denegadas (HU-01, §2.3) | Revise la cuenta con quien la creó; no existe recuperación de contraseña documentada (sin endpoint ni pantalla; observación de D-34 tras §7.5) |
| Sesión expirada | Vuelve al inicio de sesión ante un 401 (HU-11, §2.5) | Volver a iniciar sesión según el rol (§2) |

## 8. Trazabilidad, glosario mínimo y referencias

**Advertencia dato vs. interfaz (D-35 §4).** Los estados de una cita (pendiente, aprobada, cancelada, completada) y del stock (agotado, stock bajo) son **estados del dato**, no estados de interfaz: no deben confundirse con vacío, error o carga de la pantalla.

**Glosario mínimo.**

- **ADMINISTRADOR / ASESOR / CLIENTE:** roles con sesión (D-34 §2).
- **Pendiente, aprobada, cancelada, completada:** estados posibles de una cita (§§4.3–4.4, 5.3, 6.4).
- **Franja LIBRE:** horario disponible dentro de las franjas del día elegido en el Registro de Citas (§4.3).
- **Stock 0 / agotado:** producto sin unidades; es un valor del dato (HU-37), no una pantalla vacía.

**Fuentes y referencias.**

- D-20 — Product Backlog: historias HU-01..45 y auditoría (incl. HU-44/HU-45).
- D-34 — Especificación de API: roles y sesión (§2), cliente (§4), catálogo (§5), citas (§6), perfil y límites de usuarios (§7), notificaciones (§8) y asistente (§9).
- D-35 — Prototipos de interfaz: capturas reales P-01..P-10, su manifiesto y la cobertura de estados (§§2–4).
- D-36 — Aplicación desarrollada: versión auditada y proveedor efectivo del asistente.
- D-38 — Guía de instalación: prerrequisitos de acceso (§§3.3–5) y solución instalable (§7).

*Manifiesto de copia y saneamiento de las imágenes de este manual: `_fuentes/D-37-manifiesto-capturas.md`.*
