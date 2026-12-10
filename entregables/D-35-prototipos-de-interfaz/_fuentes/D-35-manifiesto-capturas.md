# D-35 — Manifiesto de capturas de interfaz (inventario y SHA-256)

| Campo | Valor |
| --- | --- |
| Entregable | D-35 — Prototipos de interfaz (bloque 3 · AT2) |
| Origen | assets/servitec/*.png — 11 archivos, enumerados con glob ordenado |
| Destino | entregables/D-35-prototipos-de-interfaz/_evidencias/ (10 copias); este manifiesto vive en _fuentes/ |
| Fecha de depósito | 2026-12-10 |
| Método de hash | hashlib.sha256 sobre el contenido binario completo de cada archivo |
| Método de copia | shutil.copyfile — copia binaria directa, sin recomprimir, redimensionar, recortar ni editar píxeles |
| Regla de nombre | se antepone el prefijo D-35- al nombre original nn-slug.png; esa regla es el mapa de equivalencias completo |
| Comprobación ejecutada | tamaño y SHA-256 de cada copia recalculados tras copiar y comparados con su origen: 10 de 10 idénticos |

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
