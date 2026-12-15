# D-34 — Especificación de API REST de SERVITEC

> **Entrega final de D-34.** Este documento es la especificación legible para
> sustentación y el archivo compañero `D-34-openapi.yaml` (OpenAPI 3.1) es la
> especificación canónica legible por herramientas; ambos se depositan en esta
> carpeta junto con las evidencias Swagger (`_evidencias/`, 3 capturas de la
> versión anterior de 29 operaciones que no se regeneraron). D-34 consta como
> `hecho` en `data-entregables.json`.
>
> **Actualización 2026-12-15.** Fuente actual (solo lectura): repositorio
> `Servitec-api` (https://github.com/Yax-CalleCas/Servitec-api), rama `main`,
> commit `8366a31d1f2f7a724b063dafbe0a296d41fbe152`. Cada dato actualizado se
> verificó por lectura de los controladores, DTOs, `SecurityConfig`, `CorsConfig`,
> `GlobalExceptionHandler`, `ChatRateLimitService`, `ChatEscalationService`,
> `ChatAnalyticsService`, `ChatService` y `application.yml` de ese HEAD; no se
> ejecutaron pruebas ni se consultó una API viva.
>
> **Procedencia histórica.** El depósito anterior se auditó contra el monorepo
> legado `SERVITEC-Monorepo`, rama `main`, commit
> `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` (su YAML citaba
> `feat/paul-cambios@824491c8c928f526c32a1a9c910139a267b8b7b9`, 29 operaciones),
> auditado el 2026-12-10. El monorepo y esos pines se conservan solo como
> procedencia histórica. Las 3 capturas de `_evidencias/` corresponden a la
> versión anterior y no se regeneraron (ver §11 y §13).

| Campo | Valor |
| --- | --- |
| Entregable | D-34 — Especificación de API (Bloque 3 · Entregables técnicos · AT2) |
| Proyecto / curso | SERVITEC — Proyecto Integrador 02423 (Computación e Informática / TI, sexto ciclo) |
| Integrantes | Juan Alonso Esteban Pajuelo Chipana · Oscar Eduardo Carrillo Bautista · Yaxon Paul Calle Castillo · Sebastian Francisco Egusquiza Jimenez · Sebastian Alejandro Alegria Quispe |
| Responsable | Juan Alonso Esteban Pajuelo Chipana (apoya: Sebastian Alejandro Alegria Quispe) |
| Dependencia | D-30 Documento de arquitectura (`hecho`) |
| Desbloquea a | D-39 Plan de pruebas · D-50 Diseño del asistente · D-51 Integración con la API |

## 1. Alcance

Este documento describe la superficie HTTP que el backend de SERVITEC expone hoy a
la tienda pública (front) y al panel de administración (admin): **32 operaciones**
en 28 rutas, agrupadas en seis módulos.

| Módulo | Operaciones | Acceso general |
| --- | --- | --- |
| Autenticación | 2 | Público |
| Catálogo | 6 | Lectura pública; escritura ADMIN |
| Citas | 9 | Mixto según operación (ver §5) |
| Usuarios | 5 | Según operación (ver §6) |
| Notificaciones | 2 | Usuario autenticado |
| Asistente IA | 8 | ADMIN, ASESOR o CLIENTE; analytics solo ADMIN |

El diseño funcional del asistente (intenciones, prompts y guion de pruebas)
corresponde a D-50/D-51/D-54; aquí solo se documentan sus endpoints ya
implementados porque forman parte de la API real. La misma especificación existe
en formato OpenAPI 3.1 en el archivo compañero `D-34-openapi.yaml`, pensado para
Swagger UI y otras herramientas. El repo final `Servitec-api` **no incluye**
la dependencia `springdoc-openapi` en su `pom.xml` ni un archivo OpenAPI
(verificado en el HEAD auditado), por lo que el YAML se redactó a mano desde el
código; incorporarla a futuro permitiría generarlo automáticamente y evitar
divergencias.

## 2. Convenciones generales

- **Base:** todas las rutas cuelgan de `/api`. En desarrollo local el backend
  escucha en el puerto 8080 (`http://localhost:8080/api/...`, configurable con
  `SERVER_PORT`).
- **Configuración:** CORS se configura con `CORS_ALLOWED_ORIGINS` (defecto
  `http://localhost:5173,http://localhost:5174`); el rate limit del chat se
  configura con `CHAT_RATE_LIMIT_PER_MINUTE` (defecto 20) y
  `CHAT_RATE_LIMIT_PER_DAY` (defecto 300).
- **Formato:** JSON en request y response (`Content-Type: application/json`).
- **Autenticación:** JWT Bearer firmado con HS256, emitido por
  `POST /api/auth/login` y con vigencia de **120 minutos**. Se envía como
  `Authorization: Bearer <token>`.
- **Identidad:** el usuario se toma del claim `sub` del token y el rol del claim
  `rol`, **nunca del cuerpo** de la petición. El claim conserva el nombre del rol
  guardado en la base de datos (por ejemplo `cliente`); el filtro de seguridad lo
  normaliza a la autoridad `ROLE_<ROL>`. Roles de autorización usados por las
  reglas de acceso: `ADMIN`, `ASESOR`, `CLIENTE`.
- **Sesión sin estado:** no hay cookies de sesión ni endpoint de logout; cerrar
  sesión es una acción del cliente (descartar el token), coherente con HU-09.
- **Fechas:** los campos de fecha-hora viajan como instantes ISO-8601 en UTC
  (`2026-12-15T14:00:00Z`). Las consultas de disponibilidad reciben la fecha como
  texto `YYYY-MM-DD`.
- **Paginación:** `GET /api/productos` devuelve una página estilo Spring
  (`content`, `totalElements`, `totalPages`, `number`, `size`, `first`, `last`);
  acepta `page` (desde 0, defecto 0), `size` (defecto 50) y `sort` (ej. `price,asc`).

### 2.1 Formato de error

Todos los errores de negocio y de validación devuelven un único campo:

```json
{"error": "Credenciales inválidas"}
```

| Código | Significado en SERVITEC |
| --- | --- |
| `200` | Operación exitosa (lecturas y acciones sobre citas/chat/notificaciones). |
| `201` | Recurso creado: registro, producto, cita y asesor. |
| `400` | Datos inválidos. El mensaje identifica el primer campo con error (`campo: detalle`) tras una validación; si el JSON o un parámetro no se pueden interpretar, el mensaje es «Solicitud inválida». En el feedback también puede ser «mensajeId es obligatorio», «El feedback debe ser 1 o -1» o «Solo se puede valorar una respuesta del asistente». |
| `401` | Sin token, vencido o inválido («No autenticado»), o credenciales incorrectas en el login. |
| `403` | El rol autenticado no puede hacer la operación («Acceso denegado»); `GET /api/chat/analytics` es solo ADMIN. En el chat heredado también «No autorizado» cuando el token no es dueño del historial. En login: usuario inactivo. |
| `404` | Recurso inexistente (producto, cita, usuario, asesor, cliente, tipo de cita, notificación o mensaje de chat, según la operación). El feedback de un mensaje inexistente o ajeno devuelve «Mensaje no encontrado». |
| `409` | Conflicto: correo ya registrado, horario ocupado, cita ya cancelada o transición de estado inválida. El manejador global también devuelve «Conflicto de datos» ante una violación de integridad no controlada. |
| `429` | Límite de uso del chat superado: más de 20 mensajes en 60 s o más de 300 en el día (hora de Lima) por usuario. Mensajes: «Has enviado demasiados mensajes. Espera un minuto y vuelve a intentarlo.» / «Alcanzaste el límite diario de mensajes del asistente. Inténtalo mañana.». |
| `500` | Error interno («Error interno del servidor»); por ejemplo, un rol semilla no configurado al registrar o crear un asesor. |

## 3. Mapa de endpoints

| # | Módulo | Método y ruta | Acceso | Uso |
| --- | --- | --- | --- | --- |
| 1 | Autenticación | `POST /api/auth/register` | Público | Crear cuenta de cliente |
| 2 | Autenticación | `POST /api/auth/login` | Público | Iniciar sesión y obtener el JWT |
| 3 | Catálogo | `GET /api/categorias` | Público | Árbol de categorías/subcategorías |
| 4 | Catálogo | `GET /api/productos` | Público | Listado público paginado (filtros `categoria`, `subcategoria`) |
| 5 | Catálogo | `GET /api/productos/admin` | ADMIN | Inventario completo, incluidos agotados |
| 6 | Catálogo | `POST /api/productos` | ADMIN | Crear producto |
| 7 | Catálogo | `PUT /api/productos/{id}` | ADMIN | Actualizar producto |
| 8 | Catálogo | `DELETE /api/productos/{id}` | ADMIN | Eliminar producto |
| 9 | Citas | `GET /api/cita/tipoCita` | Público | Tipos de cita ofrecidos |
| 10 | Citas | `GET /api/cita/disponibilidad` | Autenticado | Franjas libres de un asesor en una fecha |
| 11 | Citas | `GET /api/cita/disponibilidadSemana` | Autenticado | Disponibilidad por días desde una fecha |
| 12 | Citas | `GET /api/cita` | ADMIN, ASESOR | Agenda (el asesor solo ve la suya) |
| 13 | Citas | `POST /api/cita/agregarCita` | CLIENTE | Solicitar cita propia |
| 14 | Citas | `POST /api/cita/agregarCitaAdmin` | ADMIN | Agendar en nombre de un cliente |
| 15 | Citas | `POST /api/cita/aprobarCita` | ADMIN, ASESOR | Aprobar cita solicitada |
| 16 | Citas | `POST /api/cita/cancelarCita` | Autenticado | Cancelar cita (se valida propiedad/rol) |
| 17 | Citas | `POST /api/cita/completarCita` | ADMIN, ASESOR | Completar con observación |
| 18 | Usuarios | `GET /api/user/myInfo` | Autenticado | Perfil y rol del token |
| 19 | Usuarios | `GET /api/user` | ADMIN | Listado de usuarios |
| 20 | Usuarios | `GET /api/user/asesores` | Autenticado | Asesores disponibles para agendar |
| 21 | Usuarios | `GET /api/user/clientesPorCorreo/{texto}` | ADMIN | Buscar clientes por correo |
| 22 | Usuarios | `POST /api/user/asesores` | ADMIN | Dar de alta un asesor |
| 23 | Notificaciones | `GET /api/notificaciones` | Autenticado | Bandeja propia |
| 24 | Notificaciones | `POST /api/notificaciones/leer` | Autenticado | Marcar una o todas como leídas |
| 25 | Asistente IA | `POST /api/chat/mensaje` | ADMIN, ASESOR, CLIENTE | Enviar mensaje y recibir respuesta (rate limit; 429) |
| 26 | Asistente IA | `POST /api/chat/escalar` | ADMIN, ASESOR, CLIENTE | Escalar a atención humana (notifica a admin/asesores) |
| 27 | Asistente IA | `POST /api/chat/feedback` | ADMIN, ASESOR, CLIENTE | Valorar respuesta del bot (1 o -1) |
| 28 | Asistente IA | `GET /api/chat/analytics` | ADMIN | Métricas del chat (últimos 7 días y top preguntas) |
| 29 | Asistente IA | `GET /api/chat/historial` | ADMIN, ASESOR, CLIENTE | Historial propio persistido |
| 30 | Asistente IA | `DELETE /api/chat/historial` | ADMIN, ASESOR, CLIENTE | Borrar historial propio |
| 31 | Asistente IA | `GET /api/chat/historial/{usuarioId}` | ADMIN, ASESOR, CLIENTE (solo dueño) | Historial por usuario (compatibilidad) |
| 32 | Asistente IA | `DELETE /api/chat/limpiar/{usuarioId}` | ADMIN, ASESOR, CLIENTE (solo dueño) | Borrar por usuario (compatibilidad) |

## 4. Autenticación y sesión

### 4.1 `POST /api/auth/register` — registrarse

- **Acceso:** público. **Éxito:** `201`.
- **Entrada (JSON):**

  | Campo | Tipo | Obligatorio | Regla |
  | --- | --- | --- | --- |
  | `nombre` | string | Sí | No vacío, máx. 120 |
  | `apellido` | string | No | Máx. 120 |
  | `correo` | string | Sí | Formato email, máx. 150 |
  | `telefono` | string | No | Máx. 30 |
  | `password` | string | Sí | 6 a 72 caracteres; se guarda con BCrypt |

- **Salida `201`:** `mensaje` y `usuario` (`nombre`, `correo`, `rol` = `cliente`).
- **Errores:** `400` validación · `409` «El correo ya está registrado» · `500` rol cliente no configurado.

```json
{
  "mensaje": "Usuario registrado con éxito",
  "usuario": {"nombre": "Ana", "correo": "ana@servitec.pe", "rol": "cliente"}
}
```

### 4.2 `POST /api/auth/login` — iniciar sesión

- **Acceso:** público. **Éxito:** `200`.
- **Entrada:** `correo` y `password` (ambos obligatorios, no vacíos).
- **Salida `200`:** `mensaje`, `token` (JWT) y `usuario` (`nombre`, `rol`).
- **Errores:** `400` validación · `401` «Credenciales inválidas» · `403` «Usuario inactivo».

```json
{
  "mensaje": "Login exitoso",
  "token": "eyJhbGciOiJIUzI1NiJ9.…",
  "usuario": {"nombre": "Ana", "rol": "cliente"}
}
```

## 5. Catálogo

### 5.1 `GET /api/categorias` — árbol de categorías

- **Acceso:** público. Sin parámetros.
- **Salida `200`:** `categorias[]` con `name` y `Subcategoria` (lista de nombres;
  el campo se serializa con mayúscula inicial, así está implementado).

```json
{"categorias": [{"name": "Procesadores", "Subcategoria": ["Intel", "AMD"]}]}
```

### 5.2 `GET /api/productos` — listado público paginado

- **Acceso:** público. **Parámetros de consulta:** `categoria`, `subcategoria`
  (filtros exactos opcionales), `page`, `size`, `sort`.
- **Salida `200`:** página (`content[]`, `totalElements`, `totalPages`, `number`,
  `size`, `first`, `last`). Cada producto tiene `id`, `name`, `price`, `stock`,
  `description` (lista de textos), `img` y `categoria` (`name`, `Subcategoria`).
- **Errores:** `400` si los parámetros de paginación son inválidos.

### 5.3 `GET /api/productos/admin` — inventario privado

- **Acceso:** ADMIN. Mismos filtros `categoria`/`subcategoria`, pero **sin
  paginar** y **incluye productos con stock 0** (la vista pública también los
  devuelve dentro de `content`; la pantalla admin los distingue por el stock).
- **Salida `200`:** arreglo de productos con la misma forma del §5.2.
- **Errores:** `401` sin token · `403` rol insuficiente.

### 5.4 `POST /api/productos` · `PUT /api/productos/{id}` — crear y editar

- **Acceso:** ADMIN. **Éxito:** `201` al crear, `200` al editar.
- **Entrada (JSON):**

  | Campo | Tipo | Obligatorio | Regla |
  | --- | --- | --- | --- |
  | `name` | string | Sí | No vacío, máx. 150 |
  | `price` | number | Sí | Mayor que 0 |
  | `stock` | integer | Sí | Mayor o igual que 0 |
  | `description` | string[] | No | Cada texto máx. 300 |
  | `img` | string | No | Máx. 500 |
  | `categoria` | objeto | Sí | `name` y `Subcategoria` no vacíos |

- **Salida:** `mensaje` y el `producto` creado/actualizado (misma forma del §5.2).
- **Errores:** `400` validación o «Subcategoría no encontrada» · `401` · `403` ·
  `404` «Producto no encontrado» (solo en `PUT`).

> Observación para D-39: **no existe un endpoint público de detalle por id**
> (`GET /api/productos/{id}`); la ficha de detalle del front (HU-18) se arma
> cargando el listado. La especificación refleja lo implementado, no lo deseado.

### 5.5 `DELETE /api/productos/{id}` — eliminar

- **Acceso:** ADMIN. **Éxito `200`:** `{"mensaje": "Producto eliminado con éxito"}`.
- **Errores:** `401` · `403` · `404` «Producto no encontrado».

## 6. Citas, agenda y disponibilidad

Modelo `Cita` (salida): `_id`, `fechaCita`, `fechaCreacion`, `estado`
(`pendiente`, `aprobada`, `cancelada`, `completada`), `descripcion`,
`observacion`, `contacto` (opcional), `cliente`, `asesor` y `tipoCita`
(`{_id, type}`). Los usuarios resumen exponen `_id`, `nombre` y `correo`.

### 6.1 `GET /api/cita/tipoCita` — tipos de cita

- **Acceso:** público. **Salida `200`:** `{"tiposCitas": [{"_id": 1, "type": "…"}, …]}`.

### 6.2 `GET /api/cita/disponibilidad?asesorId=&fecha=` — franjas del día

- **Acceso:** autenticado. **Parámetros requeridos:** `asesorId` (entero positivo)
  y `fecha` (`YYYY-MM-DD`).
- **Salida `200`:** `asesorId`, `fecha` y `franjas[]` (`hora`, `disponible`).
- **Errores:** `400` «Formato de fecha inválido (YYYY-MM-DD)» o parámetro faltante ·
  `401` · `404` «Asesor no encontrado».

### 6.3 `GET /api/cita/disponibilidadSemana?asesorId=&desde=` — semana del asesor

- **Acceso:** autenticado. **Parámetros requeridos:** `asesorId` y `desde`
  (`YYYY-MM-DD`, primer día del rango).
- **Salida `200`:** `asesorId`, `desde` y `dias[]` (`fecha`, `franjas[]`).
- **Errores:** iguales que §6.2.

### 6.4 `GET /api/cita` — agenda

- **Acceso:** ADMIN o ASESOR (un CLIENTE recibe `403`; sus citas las ve vía
  `GET /api/user/myInfo`, §7.1).
- **Parámetros opcionales:** `asesorId`, `clienteId`, `estado`. El asesor solo ve
  su agenda aunque filtre por otro `asesorId`; el alcance lo impone el servicio
  según el rol del token.
- **Salida `200`:** `{"citas": [ … ]}` con el modelo `Cita` completo.

### 6.5 `POST /api/cita/agregarCita` — solicitar cita (CLIENTE)

- **Éxito:** `201` con `mensaje` y la `cita` creada (estado `pendiente`). El
  cliente se toma del token.
- **Entrada:** `asesorId`, `tipoCitaId`, `fechaCita` (instante ISO-8601, todos
  obligatorios), `descripcion` (opcional, máx. 1000) y `contacto` (opcional:
  `nombre`, `apellido`, `correo`, `telefono`, con validación de correo).
- **Errores:** `400` validación o «La fecha no corresponde a una franja válida» ·
  `403` si el rol no es CLIENTE · `404` asesor/tipo de cita · `409` «El horario
  ya está ocupado» (bloqueo de solapamientos, HU-07).

### 6.6 `POST /api/cita/agregarCitaAdmin` — agendar por el cliente (ADMIN)

- Igual que §6.5, pero exige además `clienteId` y responde `201` igual.
- **Errores:** los de §6.5 más `404` «Cliente no encontrado».

### 6.7 Acciones sobre una cita

Las tres acciones comparten respuesta `200` `{mensaje, citaId}` y la regla de que
un asesor solo actúa sobre sus citas (el servicio responde `403` «No autorizado»
si no le corresponde; ADMIN puede actuar sobre cualquiera).

| Operación | Acceso | Entrada | Reglas y errores propios |
| --- | --- | --- | --- |
| `POST /api/cita/aprobarCita` | ADMIN, ASESOR | `citaId` (obligatorio, positivo) | Pasa a `aprobada` y notifica al cliente. `409` «Transición inválida» si el estado no lo permite. |
| `POST /api/cita/cancelarCita` | Autenticado | `citaId` (obligatorio, positivo) | Pasa a `cancelada` sin borrar el registro y notifica al cliente. `409` «La cita ya está cancelada». |
| `POST /api/cita/completarCita` | ADMIN, ASESOR | `citaId` + `observacion` (obligatoria, máx. 1000) | Guarda la observación y pasa a `completada`. `409` «Transición inválida». |

Errores comunes a las tres: `400` validación · `401` · `403` rol o propiedad ·
`404` «Cita no encontrada».

Ejemplo de entrada (§6.5):

```json
{
  "asesorId": 2,
  "tipoCitaId": 1,
  "fechaCita": "2026-12-15T14:00:00Z",
  "descripcion": "Quiero cotizar una PC para oficina",
  "contacto": {"nombre": "Ana", "correo": "ana@servitec.pe"}
}
```

## 7. Usuarios y sesión

### 7.1 `GET /api/user/myInfo` — perfil del token

- **Acceso:** autenticado. **Salida `200`:**
  `{"usuario": {_id, nombre, correo, rol, activo, citas[]}}`, donde cada cita usa
  la vista reducida (`_id`, fechas, `estado`, `descripcion`, `observacion`,
  `contacto`, `asesor`, `tipoCita`) porque el dueño ya es el propio usuario.
- **Errores:** `401`.

### 7.2 `GET /api/user` — usuarios registrados (ADMIN)

- **Salida `200`:** `{"usuarios": [{_id, nombre, correo, rol, activo, fechaRegistro, citas[]}, …]}`.
- **Errores:** `401` · `403`.

### 7.3 `GET /api/user/asesores` — asesores disponibles

- **Acceso:** autenticado. **Salida `200`:**
  `{"asesores": [{"_id":…, "nombre":…, "correo":…}, …]}`.

### 7.4 `GET /api/user/clientesPorCorreo/{texto}` — buscar clientes (ADMIN)

- **Parámetro de ruta:** `texto`, subcadena a buscar dentro del correo.
- **Salida `200`:** `{"clientes": [ … ]}` con usuarios resumen (`_id`, `nombre`, `correo`).
- **Errores:** `401` · `403`.

### 7.5 `POST /api/user/asesores` — dar de alta un asesor (ADMIN)

- **Éxito:** `201` con `mensaje` y `usuario` (`_id`, `nombre`, `correo`, `rol`).
- **Entrada:** `nombre` (máx. 120), `correo` (email, máx. 150) y `password`
  (6 a 72; se guarda con BCrypt), todos obligatorios.
- **Errores:** `400` · `401` · `403` · `409` correo duplicado · `500` rol asesor no configurado.

> Observaciones para D-39: no existen endpoints para editar o eliminar usuarios
> ni para cambiar contraseñas; la gestión de usuarios del panel (HU-13…HU-15) se
> agota en listar, buscar y crear asesores.

## 8. Notificaciones

### 8.1 `GET /api/notificaciones` — bandeja propia

- **Acceso:** autenticado. **Salida `200`:**
  `{"notificaciones": [{_id, tipo, mensaje, leida, fecha, citaId}, …]}` ordenadas
  por fecha descendente; el contador de no leídas lo calcula el cliente contando
  `leida = false`.
- **Errores:** `401`.

### 8.2 `POST /api/notificaciones/leer` — marcar como leída(s)

- **Acceso:** autenticado (solo afecta a notificaciones propias).
- **Entrada:** `notificacionId` (una) **o** `todas: true` (toda la bandeja).
- **Éxito `200`:** `{"mensaje": "…"}`. **Errores:** `400` «Debe indicar
  notificacionId o todas» · `401` · `403` «No autorizado» si no es suya · `404`
  «Notificación no encontrada».

## 9. Asistente IA (chat)

Las ocho operaciones del módulo exigen un rol conocido del JWT: `ADMIN`, `ASESOR`
o `CLIENTE` (`SecurityConfig.java:72`); `GET /api/chat/analytics` exige además
`ADMIN` (`SecurityConfig.java:71`). El `usuarioId` y el rol se toman del token
(`sub` y `rol`); el rol del controlador se normaliza a minúsculas y, si falta o
está vacío, se usa `cliente` (`ChatController.java:49-50,143-157`).

### 9.1 `POST /api/chat/mensaje` — enviar un mensaje

- **Acceso:** ADMIN, ASESOR o CLIENTE. El usuario y el rol salen del JWT.
- **Entrada:** cuerpo opcional (`@RequestBody(required=false)`); si no hay body o
  `mensaje` no es string, se usa `""` (`ChatController.java:47-51`). Ejemplo:
  `{"mensaje": "Quiero un procesador para jugar, mi presupuesto es 700 soles"}`.
- **Rate limit:** por usuario, en memoria (se reinicia si se reinicia la API):
  ventana deslizante de 60 000 ms con máximo 20 mensajes/minuto y tope diario de
  300 según la fecha en America/Lima (UTC-05); configurable con
  `CHAT_RATE_LIMIT_PER_MINUTE` y `CHAT_RATE_LIMIT_PER_DAY`
  (`ChatRateLimitService.java:17-81`, `application.yml:24-28`). Se aplica antes
  de responder (`ChatController.java:53`). Al superar el minuto:
  `429 {"error":"Has enviado demasiados mensajes. Espera un minuto y vuelve a intentarlo."}`;
  al superar el día:
  `429 {"error":"Alcanzaste el límite diario de mensajes del asistente. Inténtalo mañana."}`.
- **Mensaje vacío o en blanco:** devuelve una respuesta fija («Escribe una
  pregunta sobre el catálogo, citas, usuarios, contacto u horarios.»),
  `recomendaciones: []`, `proveedor: "local"` y `mensajeId: null`, y no guarda
  mensajes (`ChatService.java:181-187`); el rate limit sí se aplica.
- **Solicitud de atención humana:** si el texto pide un asesor
  (`ChatService.java:198-208,970-976`), se escala automáticamente, se guardan los
  mensajes `user` y `model`, y se responde en local con el mensaje de escalado y
  `recomendaciones: []`.
- **Salida `200`:** objeto con exactamente los cinco campos `respuesta`,
  `recomendaciones`, `proveedor`, `mensajeId` y `usuarioId`
  (`ChatController.java:56-61`; `RespuestaChatDto.java:9-10`):

```json
{
  "respuesta": "…",
  "recomendaciones": [
    {"id": 12, "nombre": "Procesador …", "precio": 649.00, "stock": 8,
     "categoria": "Procesadores", "motivo": "Dentro de tu presupuesto"}
  ],
  "proveedor": "deepseek",
  "mensajeId": 345,
  "usuarioId": 5
}
```

- **`proveedor`:** refleja el proveedor efectivamente usado
  (`ChatService.java:215-258`): `deepseek` solo cuando hay `DEEPSEEK_API_KEY` y
  la llamada al modelo devuelve texto útil; `local` en respuestas
  fijas/FAQ/saludo/rol/usuarios/consultas exactas, cuando no hay clave, cuando la
  llamada falla o cuando devuelve vacío. No equivale a la simple presencia de la
  clave. El modelo y la URL por defecto están en `application.yml:29-34`
  (`deepseek-ai/deepseek-v4.1-flash-1017` y
  `https://api-cdn.deploy.com/api/v1/chat/completions`); no se usa Watson ni
  Gemini.
- **Recomendaciones:** hasta 4 (`MAX_RECOMENDACIONES = 4`, `ChatService.java:69`),
  productos reales del catálogo; pueden venir vacías. Se eligen según intención y
  presupuesto (`ChatService.java:590-644`). El defecto E-03 sigue vigente: si
  ningún producto cabe en el presupuesto, se conserva la lista original y se
  recomienda fuera de presupuesto (`ChatService.java:607-618`).
- **Errores:** `400` «Solicitud inválida» si el JSON es ilegible · `401` · `403`
  si el rol no está autorizado o es desconocido · `429` por rate limit.

### 9.2 `POST /api/chat/escalar` — escalar a atención humana

- **Acceso:** ADMIN, ASESOR o CLIENTE. Body opcional `{"motivo": "…"}`; si
  `motivo` no es string o no viene, se usa `""` (`ChatController.java:71-77`).
- **Comportamiento:** busca al usuario del token; si no existe responde
  `404 {"error":"Usuario no encontrado"}`. Crea una notificación de tipo `chat`,
  `cita = null`, `leida = false` y fecha actual para cada usuario con rol `admin`
  y luego para cada `asesor` (`ChatEscalationService.java:35-61`,
  `NotificacionService.java:29-38`). El detalle incluye nombre, correo y rol del
  usuario; si hay motivo, se añade el motivo recortado a 200 caracteres, y el
  detalle completo se recorta a 300 (`ChatEscalationService.java:43-48,64-70`).
- **Salida `200`:** `{"mensaje":"Solicitud enviada. Un asesor de SERVITEC te contactará pronto.","notificados":<int>,"usuarioId":<id>,"correoContacto":"<correo>"}`
  (`ChatEscalationService.java:56-61`).
- **Errores:** `400` JSON ilegible · `401` · `403` · `404` «Usuario no encontrado».

### 9.3 `POST /api/chat/feedback` — valorar una respuesta del asistente

- **Acceso:** ADMIN, ASESOR o CLIENTE. Body opcional (`required = false`); se
  leen `mensajeId` (número → Long), `valor` (número → Integer) y `comentario`
  (string, por defecto `""`) (`ChatController.java:80-91`).
- **Validaciones del servicio** (`ChatService.java:145-163`): `mensajeId` nulo →
  `400 {"error":"mensajeId es obligatorio"}`; `valor` nulo o distinto de `1` y
  `-1` → `400 {"error":"El feedback debe ser 1 o -1"}`; el mensaje debe existir y
  pertenecer al usuario del token → si no, `404 {"error":"Mensaje no encontrado"}`
  (también si es de otro usuario); el rol del mensaje debe ser `model` (sin
  distinguir mayúsculas) → si no,
  `400 {"error":"Solo se puede valorar una respuesta del asistente"}`.
- **Persistencia:** guarda `feedback` (1 o -1), `feedbackComentario` (recortado a
  300 caracteres; vacío o en blanco → `null`) y `feedbackEn = Instant.now()`
  (`ChatService.java:158-162,1004-1010`).
- **Salida `200`:** `{"mensaje":"Gracias por tu opinión"}` (`ChatController.java:90`).
- **Errores:** `400` (mensajeId, valor o mensaje no `model`), `401`, `403`, `404`
  «Mensaje no encontrado».

### 9.4 `GET /api/chat/analytics` — métricas del chat (solo ADMIN)

- **Acceso:** solo ADMIN. `SecurityConfig.java:71` exige `hasRole("ADMIN")` y el
  controlador vuelve a comprobar que el rol del JWT sea `admin`; otro rol recibe
  `403 {"error":"Acceso denegado"}` (`ChatController.java:94-100`).
- **Salida `200`:** objeto con `totalMensajes`, `mensajesUsuario` (rol `user`),
  `mensajesBot` (rol `model`), `usuarios` (distintos), `feedbackPositivo` (1),
  `feedbackNegativo` (-1), `ultimos7Dias` (lista de
  `{fecha: "YYYY-MM-DD" en America/Lima, mensajes: long}` desde ahora menos 7 días)
  y `topPreguntas` (hasta 10 objetos `{pregunta: minúsculas, veces: long}` de
  mensajes `rol = user` con longitud ≥ 5) (`ChatAnalyticsService.java:28-55`,
  `ChatMessageRepository.java:25-49`).
- **Errores:** `401` · `403` «Acceso denegado».

### 9.5 Historial propio

- `GET /api/chat/historial` → `200` con la lista de `ChatMessage` del usuario del
  token, ordenada por `creadoEn` ascendente y luego `id` ascendente
  (`ChatController.java:103-106`, `ChatMessageRepository.java:17-18`). Cada
  mensaje tiene 8 campos: `id`, `usuarioId`, `rol` (`user` o `model`), `contenido`,
  `creadoEn`, `feedback`, `feedbackComentario` y `feedbackEn`; los tres de
  feedback pueden ser `null` (`ChatMessage.java:11-40`).
- `DELETE /api/chat/historial` → `200`
  `{"mensaje":"Historial limpiado correctamente","usuarioId":<id>}` y borra los
  mensajes del usuario del token (`ChatController.java:109-118`).
- **Persistencia:** los mensajes viven en `chat_messages`, con índice
  `idx_chat_messages_usuario (usuario_id, creado_en)`. La tabla la crea Hibernate
  con `ddl-auto: update` (`application.yml:16-18`); la migración V5 solo añade
  las columnas de feedback con `ALTER TABLE IF EXISTS`
  (`db/migrations/V5__chat_feedback.sql:1-8`).

### 9.6 Rutas heredadas de compatibilidad

- `GET /api/chat/historial/{usuarioId}` y `DELETE /api/chat/limpiar/{usuarioId}`
  existen para clientes anteriores. Solo se autorizan si el `usuarioId` de la
  ruta coincide con el dueño del token (`sub`); si no, `403 {"error":"No autorizado"}`,
  también para ADMIN (`ChatController.java:124-141`).
- `GET` devuelve la lista de mensajes con los 8 campos del §9.5. `DELETE` devuelve
  `200 {"mensaje":"Historial limpiado correctamente"}` y borra el historial del
  usuario; esta respuesta heredada **no** incluye `usuarioId`.
- Se recomienda usar las rutas propias del §9.5.

## 10. Trazabilidad con el Product Backlog (D-20)

| Módulo | Historias (D-20) respaldadas |
| --- | --- |
| Autenticación | HU-01, HU-08, HU-11 (401), HU-12 (roles) |
| Catálogo | HU-02, HU-06, HU-16…HU-23 |
| Citas | HU-03, HU-04, HU-05, HU-07, HU-24…HU-31 |
| Usuarios | HU-10, HU-13, HU-14, HU-15 (HU-09 cerrar sesión es del cliente, sin endpoint) |
| Notificaciones | HU-32, HU-33, HU-34, HU-35 |
| Asistente IA | HU-39, HU-40, HU-41, HU-42, HU-43, HU-44, HU-45 |

> Nota (actualización 2026-12-15): el escalamiento, el feedback, las métricas de
> analytics y el rate limit se incorporaron al chat después de redactado el
> backlog; deben considerarse en la reauditoría de D-20/D-27 (sin asumir el
> conteo 106/111 ni el cierre de HU-44/HU-45).

## 11. Observaciones de auditoría (para D-39 y siguientes)

1. **Sin detalle de producto por id:** HU-18 se resuelve en el front cargando el
   listado (§5.4). Si se quisiera un contrato dedicado, sería trabajo nuevo.
2. **Usuarios sin edición/borrado:** no hay `PUT`/`DELETE` de usuario ni cambio de
   contraseña.
3. **Roles heredados del chat:** las rutas §9.6 duplican §9.5 y pueden retirarse
   cuando ningún cliente las use.
4. **El rol viaja en el cuerpo de la respuesta de login** y también como claim del
   JWT; el front no debe confiar en el `sub`/`rol` del cuerpo de otras peticiones.
5. **Sin `springdoc-openapi` en `Servitec-api`:** `pom.xml` no declara la
   dependencia y el repo no contiene archivo OpenAPI; el `D-34-openapi.yaml`
   compañero es manual. Si el equipo incorpora la dependencia en el repo final,
   este documento debería generarse desde ella y dejar de mantenerse a mano.
6. **Secretos:** este documento no incluye credenciales, la API key de DeepSeek
   ni el secreto JWT; solo comportamiento observable (algoritmo, vigencia y
   claims).
7. **Evidencias Swagger históricas:** las 3 capturas de `_evidencias/`
   (`D-34-swagger-ui-01..03.png`) corresponden a la versión anterior de 29
   operaciones y no se regeneraron: el repo final no tiene Springdoc/Swagger UI y
   no se verificó una API viva. No se inventan capturas nuevas.
8. **Pruebas y API viva:** en la auditoría del 2026-12-15 no se ejecutaron pruebas
   ni smoke de la API en vivo; el contrato se verificó por lectura de código del
   HEAD `8366a31d1f2f7a724b063dafbe0a296d41fbe152` de `Servitec-api`.

## 12. Checklist de cierre de D-34

- [x] Revisión de conformidad del responsable y cierre como entrega final
      (2026-12-10).
- [x] Archivo final depositado como `D-34-especificacion-api-rest.md`, junto a
      `D-34-openapi.yaml` y las evidencias Swagger en `_evidencias/`.
- [x] D-34 en estado `hecho` en `data-entregables.json` (con `donde`/`falta`
      actualizados); fichas e índice regenerados.
- [x] D-39 y D-50 desbloqueados; D-51 queda solo a la espera de su otra
      dependencia, D-50.

## 13. Registro de actualización (2026-12-15)

- **Fuente actual:** `Servitec-api` (https://github.com/Yax-CalleCas/Servitec-api),
  rama `main`, commit `8366a31d1f2f7a724b063dafbe0a296d41fbe152`, verificado por
  lectura de código.
- **Superficie HTTP:** 32 operaciones en 6 controladores (Auth 2, Catálogo 6,
  Citas 9, Usuarios 5, Notificaciones 2, Chat 8) y 28 rutas.
- **Contrato del chat actualizado:** `POST /api/chat/mensaje` devuelve
  `respuesta`, `recomendaciones`, `proveedor`, `mensajeId` y `usuarioId` y aplica
  rate limit; nuevas operaciones `POST /api/chat/escalar`,
  `POST /api/chat/feedback` y `GET /api/chat/analytics` (solo ADMIN); historial
  propio persistente con 8 campos (incluye `feedback`, `feedbackComentario`,
  `feedbackEn`); `DELETE /api/chat/limpiar/{usuarioId}` conserva su respuesta
  heredada sin `usuarioId`; rutas heredadas solo para el dueño (`403` «No
  autorizado» también para ADMIN).
- **Rate limit y errores:** `429` por más de 20 mensajes/minuto (ventana
  deslizante de 60 s) o más de 300/día (hora de Lima) por usuario, en memoria
  (se reinicia con la API); mensajes exactos documentados en §2.1 y §9.1.
  Escalamiento notifica a admin y asesores; feedback valida `mensajeId`, `valor`
  1/-1 y solo mensajes `rol = model`; analytics solo ADMIN.
- **Límites de la actualización:** no se ejecutaron pruebas ni smoke de la API en
  vivo; las 3 capturas PNG de `_evidencias/` son de la versión anterior (29
  operaciones) y no se regeneraron; D-34 no tiene manifiesto ni hashes propios;
  `Servitec-api` no incluye Springdoc ni archivo OpenAPI, por lo que el YAML
  sigue siendo manual.
- **Procedencia histórica:** el monorepo `SERVITEC-Monorepo`
  (`main@33a17d8fdd0e31fd5b47170ec436b8665210bcb3`; YAML citaba
  `feat/paul-cambios@824491c8c928f526c32a1a9c910139a267b8b7b9`) y las 29
  operaciones anteriores se conservan solo como procedencia declarada.
