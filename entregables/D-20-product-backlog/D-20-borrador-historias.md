# D-20 — Product Backlog (BORRADOR para revisión)

> **Estado: borrador histórico de trabajo.** Se conserva como procedencia del texto de
> las historias; el entregable final es `D-20-product-backlog.xlsx` (reauditado contra
> los tres repositorios finales el 2026-12-15).
>
> **Nota de actualización (2026-12-15):** este borrador se conserva como procedencia
> histórica (derivación de HU-08 a HU-45 desde el monorepo legado
> `SERVITEC-Monorepo`, rama `feat/paul-cambios`). El estado vigente está en
> `D-20-product-backlog.xlsx`, reauditado contra los tres repositorios finales
> (`Fron-Servitec @ 163cf4e9d0d055ffaa932dc70186d17554291760`,
> `Servitec-admin-front @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`,
> `Servitec-api @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`, rama `main`):
> 44 HU hechas en código (2 con observación: HU-18* y HU-44 con E-03 vigente) y
> HU-45 parcial. El proveedor vigente es DeepSeek con respaldo local, no Gemini.
>
> - HU-01 a HU-07 son **textuales de la Tabla 16** del Informe Grupo 10 (se conservan
>   porque D-39/P01–P07 se referencian a esos IDs).
> - HU-08 en adelante se derivaron del sistema ya construido (`SERVITEC-Monorepo`):
>   controladores, servicios y pantallas. La columna *Respaldo* indica dónde vive
>   hoy cada funcionalidad, para revisar que ninguna historia sea inventada.
> - Prioridad (Alta/Media/Baja) y puntos (Fibonacci 1-2-3-5-8) son **propuesta** —
>   a ajustar en la revisión.
> - Sin asignación de sprint: eso es D-21 (Release Plan).
> - Auditoría histórica de código (monorepo legado, rama `feat/paul-cambios`): 44 historias hechas,
>   HU-45 parcial. HU-44 **sí está implementada** (`ChatService.recomendar()` ya
>   recomienda desde el catálogo respetando el presupuesto cuando hay productos
>   dentro de él; filo: si ninguno cabe, recomienda igual). De HU-45 falta la
>   derivación genérica a asesoría/cita cuando no hay coincidencia.

## Resumen

| Módulo | Historias | IDs |
|---|---|---|
| Autenticación, sesión y usuarios | 9 | HU-01, HU-08 – HU-15 |
| Catálogo e inventario | 10 | HU-02, HU-06, HU-16 – HU-23 |
| Citas, agenda y disponibilidad | 12 | HU-03, HU-04, HU-05, HU-07, HU-24 – HU-31 |
| Notificaciones | 4 | HU-32 – HU-35 |
| Panel de administración (dashboard) | 3 | HU-36 – HU-38 |
| Asistente / chat | 7 | HU-39 – HU-45 |
| **Total** | **45** | |

## Historias

| ID | Historia de usuario | Prioridad | Pts | Criterio de aceptación observable | Respaldo en el sistema |
|---|---|---|---|---|---|
| HU-01 | Como cliente quiero iniciar sesión para consultar mis citas | Alta | 3 | Acceso válido; credenciales incorrectas denegadas | Tabla 16 · `POST /api/auth/login` · login front/admin |
| HU-08 | Como cliente quiero registrarme con nombre, correo y contraseña para acceder a los servicios | Alta | 3 | Cuenta creada con rol cliente; correo duplicado es rechazado | `POST /api/auth/register` · `register.jsx` |
| HU-09 | Como usuario quiero cerrar sesión para proteger mi cuenta en un equipo compartido | Media | 1 | Al cerrar, se limpia la sesión local y se vuelve al login | `logout()` en `auth.js` (admin) |
| HU-10 | Como usuario quiero consultar los datos de mi perfil y mi rol para confirmar mi sesión | Media | 2 | Se muestra nombre y rol del usuario autenticado | `GET /api/user/myInfo` |
| HU-11 | Como sistema quiero redirigir al login cuando la sesión expira para proteger los datos | Alta | 2 | Un 401 limpia el token y redirige a `/login` con aviso | Interceptor 401 en `servicios/api.js` |
| HU-12 | Como sistema quiero impedir el acceso según el rol para que cada quien vea solo lo suyo | Alta | 3 | Cliente no entra al panel admin; asesor no entra a Catálogo ni Usuarios | `ProtectedRoute` / `RoleRoute` en admin |
| HU-13 | Como administrador quiero listar los usuarios registrados para conocer quiénes usan el sistema | Media | 2 | Lista de usuarios con correo y rol visibles | `GET /api/user` · pantalla Usuarios |
| HU-14 | Como administrador quiero buscar clientes por correo para ubicarlos rápidamente al atenderlos | Media | 2 | La búsqueda devuelve solo clientes cuyo correo contiene el texto | `GET /api/user/clientesPorCorreo/{texto}` |
| HU-15 | Como administrador quiero dar de alta a un asesor para que pueda atender citas | Alta | 3 | Asesor creado con rol asesor; puede iniciar sesión y ver su agenda | `POST /api/user/asesores` · pantalla Usuarios |
| HU-02 | Como cliente quiero filtrar hardware para encontrar componentes | Alta | 3 | Listado coincide con categoría y subcategoría | Tabla 16 · `GET /api/productos` · página Productos (front) |
| HU-06 | Como administrador quiero mantener un catálogo confiable | Alta | 3 | Altas y cambios validados antes de guardarse | Tabla 16 · `ProductoController` · pantalla Catálogo |
| HU-16 | Como cliente quiero ver el listado de productos con nombre, precio e imagen para comparar opciones | Alta | 3 | El listado muestra los productos publicados de la tienda | `GET /api/productos` · `ProductoCard` (front) |
| HU-17 | Como cliente quiero ordenar el catálogo por precio para ajustarme a mi presupuesto | Media | 2 | El orden ascendente/descendente se aplica sobre todo el listado | Parámetro `sort=price` en `Productos.jsx` |
| HU-18 | Como cliente quiero ver el detalle de un producto con su descripción, precio, stock y categoría para decidir la compra | Media | 3 | La ficha muestra descripción, precio, stock y categoría/subcategoría | `ProductoDetalle.jsx` (front) |
| HU-19 | Como administrador quiero ver el inventario completo incluidos los agotados para controlarlo | Alta | 2 | La pantalla admin muestra también productos con stock 0, distinguiendo su estado | `GET /api/productos/admin` · pantalla Catálogo |
| HU-20 | Como administrador quiero crear un producto con categoría, precio y stock para publicar una oferta nueva | Alta | 3 | El producto creado aparece en el catálogo público | `POST /api/productos` · `ProductoForm` |
| HU-21 | Como administrador quiero editar un producto (precio, stock, descripción) para mantener los datos al día | Alta | 2 | Los cambios guardados se reflejan en catálogo público y admin | `PUT /api/productos/{id}` |
| HU-22 | Como administrador quiero eliminar un producto con confirmación previa para no borrar por accidente | Media | 2 | Sin confirmar no se borra; confirmado, el producto ya no aparece | `DELETE /api/productos/{id}` · `ConfirmDialog` |
| HU-23 | Como administrador quiero buscar y filtrar el inventario por texto, categoría y estado de stock para encontrar un producto | Media | 3 | El listado responde a los tres filtros combinados; sin coincidencias lo indica | Filtros en `Catalogo.jsx` (admin) |
| HU-03 | Como cliente quiero solicitar una cita para recibir asesoría | Alta | 5 | Cita creada con horario disponible | Tabla 16 · `POST /api/cita/agregarCita` · `FormularioCitas.jsx` |
| HU-04 | Como asesor quiero consultar mi agenda para organizar mi atención | Alta | 3 | Citas visibles y ordenadas por fecha | Tabla 16 · `GET /api/cita?asesorId=` · pantalla Citas |
| HU-05 | Como cliente quiero cancelar una cita para liberar el horario | Alta | 2 | Estado cambiado sin borrar su trazabilidad | Tabla 16 · `POST /api/cita/cancelarCita` · `MisCitas.jsx` |
| HU-07 | Como sistema quiero bloquear solapamientos para evitar dobles reservas | Alta | 5 | Dos citas incompatibles no se confirman | Tabla 16 · índice único parcial de agenda (V3) |
| HU-24 | Como cliente quiero ver los tipos de cita disponibles para elegir el servicio adecuado | Media | 1 | Se listan los tipos de cita registrados (servicios ofrecidos) | `GET /api/cita/tipoCita` |
| HU-25 | Como cliente quiero consultar la disponibilidad de un asesor en una fecha para elegir una franja libre | Alta | 3 | Solo se ofrecen franjas sin cita confirmada ese día | `GET /api/cita/disponibilidad` · `FranjaPicker` |
| HU-26 | Como cliente quiero ver la disponibilidad semanal de un asesor para planear mi visita | Media | 3 | El calendario semanal muestra los días y sus franjas ocupadas/libres | `GET /api/cita/disponibilidadSemana` · `CalendarioSemanal` |
| HU-27 | Como administrador quiero agendar una cita en nombre de un cliente para atender solicitudes telefónicas o presenciales | Alta | 3 | Cita creada por el admin queda asociada al cliente y al asesor elegidos | `POST /api/cita/agregarCitaAdmin` · `/citas/nueva` (solo admin) |
| HU-28 | Como asesor quiero aprobar una cita solicitada para confirmar la atención | Alta | 2 | La cita pasa a estado aprobada y se avisa al cliente | `POST /api/cita/aprobarCita` |
| HU-29 | Como asesor quiero completar una cita registrando una observación para dejar constancia de lo atendido | Media | 2 | La cita completada guarda la observación ingresada | `POST /api/cita/completarCita` |
| HU-30 | Como cliente quiero ver mis citas con su estado para hacerles seguimiento | Alta | 3 | Mis citas se listan con estado (pendiente, aprobada, cancelada, completada) | `MisCitas.jsx` (front) · `GET /api/cita` |
| HU-31 | Como administrador o asesor quiero filtrar la agenda por asesor, cliente y estado para revisar un caso puntual | Media | 2 | El listado responde a los filtros aplicados | Parámetros `asesorId`/`clienteId`/`estado` en `GET /api/cita` |
| HU-32 | Como usuario quiero ver mis notificaciones con el contador de no leídas para enterarme de novedades | Media | 3 | Campana lista mis notificaciones ordenadas por fecha; el contador coincide con las no leídas | `GET /api/notificaciones` · `Notificaciones.jsx` (front) |
| HU-33 | Como usuario quiero marcar una notificación como leída para mantener al día mi bandeja | Media | 1 | La notificación deja de contar como no leída | `POST /api/notificaciones/leer` (por ID) |
| HU-34 | Como usuario quiero marcar todas mis notificaciones como leídas de una sola vez | Baja | 1 | El contador de no leídas vuelve a cero | `POST /api/notificaciones/leer` (`todas`) |
| HU-35 | Como cliente quiero recibir una notificación cuando mi cita es aprobada o cancelada para estar informado | Alta | 2 | Al aprobar/cancelar se crea la notificación al cliente con el motivo | `CitaService` → `NotificacionService.crear()` |
| HU-36 | Como administrador quiero ver un resumen del negocio (productos, usuarios, citas por estado, productos por categoría) para decidir | Media | 3 | El dashboard muestra los totales y la distribución por estado/categoría con datos reales | `Dashboard.jsx` (admin) |
| HU-37 | Como administrador quiero detectar productos agotados o con stock bajo (≤ 3) para reponerlos a tiempo | Media | 2 | El panel distingue y cuenta los productos en esos estados | Dashboard y Catálogo admin (stock 0 / ≤ 3) |
| HU-38 | Como asesor quiero ver en el dashboard solo mis citas para enfocarme en mi atención | Media | 2 | El asesor ve sus citas y no los datos de productos ni de usuarios | `Dashboard.jsx` (vista asesor, solo citas) |
| HU-39 | Como usuario quiero enviar un mensaje al asistente y recibir respuesta para resolver dudas sin esperar | Alta | 3 | La respuesta llega en el chat, asociada a mi usuario autenticado (JWT) | `POST /api/chat/mensaje` · `Chatbot.jsx` |
| HU-40 | Como usuario quiero que el asistente responda preguntas frecuentes (servicios, horarios, cómo agendar una cita) | Media | 3 | Ante una pregunta frecuente responde el tema correcto; ante un tema desconocido no inventa datos | `ChatService.responderMensaje` · respuestas del `Chatbot.jsx` |
| HU-41 | Como usuario quiero recuperar mi historial de conversación para continuar donde quedó | Media | 2 | El historial propio se obtiene del usuario autenticado | `GET /api/chat/historial` (persistente) |
| HU-42 | Como usuario quiero borrar mi propio historial de chat para empezar de cero | Baja | 1 | El historial propio queda vacío tras la limpieza | `DELETE /api/chat/historial` |
| HU-43 | Como usuario quiero recibir recomendaciones de productos junto a la respuesta del asistente para explorar opciones afines | Media | 2 | La respuesta incluye una lista de recomendaciones (puede ir vacía) | Campo `recomendaciones` de `RespuestaChatDto` |
| HU-44 | Como cliente quiero que el asistente me recomiende hardware según mi presupuesto usando datos del catálogo | Alta | 3 | La recomendación cita productos reales del catálogo dentro del presupuesto indicado (observación: si ningún producto cabe en el presupuesto, hoy recomienda igual fuera de él) | `ChatService.recomendar()` + `extraerPresupuesto()` · prompt DeepSeek usa solo esas recomendaciones (respaldo local si falla) |
| HU-45 | Como cliente quiero que, si el asistente no encuentra coincidencias, me lo diga y me derive a asesoría para no quedarme sin respuesta | Media | 2 | Sin coincidencia, el asistente declara que no tiene el dato y ofrece agendar una cita (parcial: el fallback local declara el límite, pero la derivación a cita no ocurre en todos los temas) | `ChatService.respuestaLocal()` (rama por defecto) · escalamiento explícito `POST /api/chat/escalar` · guion D-54 pendiente |

## Notas para la revisión

- [ ] Confirmar escala de puntos (Fibonacci propuesta) y criterio de prioridad.
- [ ] HU-38 se solapa con HU-04: ¿se mantiene como historia propia o se fusiona?
- [ ] HU-09 (cerrar sesión) hoy es solo limpieza local en el front; ¿entra como historia o es tarea técnica?
- [x] HU-44/HU-45 auditadas contra código: HU-44 hecha (con filo de presupuesto), HU-45 parcial (falta derivación genérica a cita en el fallback).
- [ ] Evidencia del asistente (no es código): D-50 diseño/equivalencia, D-52 JSON de configuración del proveedor, D-53 capturas/video, D-54 guion de pruebas.
- [ ] Ordenar por prioridad dentro del tablero (lista *Product Backlog*) al cargarlas a Trello.
