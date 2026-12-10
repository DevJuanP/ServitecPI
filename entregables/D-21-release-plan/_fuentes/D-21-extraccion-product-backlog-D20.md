# D-21 — Extracción directa del Product Backlog (D-20)

Extracción directa del XLSX de D-20 con openpyxl, fecha 2026-12-10, hojas ['Carátula', 'Product Backlog', 'Resumen'].

Fuente: `entregables/D-20-product-backlog/D-20-product-backlog.xlsx`, hoja «Product Backlog», filas 4-48, y hoja «Resumen». Método real ejecutado: el shell permitió correr Python/openpyxl y leer el XLSX (comando `python -c "import openpyxl; wb=openpyxl.load_workbook(...); print(wb.sheetnames)"` → `['Carátula', 'Product Backlog', 'Resumen']`), por lo que esta extracción sustituye cualquier transcripción desde el borrador Markdown y NO aplica el fallback de la DEC-014.

## Discrepancia detectada respecto de la investigación previa (resuelta a favor del XLSX)

La investigación previa del planificador indicaba «Alta 21 HU / 62 pts, Media 22 HU / 47 pts, Baja 2 HU / 2 pts». El barrido directo del XLSX suma **Alta 22 HU / 64 pts, Media 21 HU / 45 pts, Baja 2 HU / 2 pts** (total 45 HU / 111 pts), y coincide con la propia hoja «Resumen» del XLSX de D-20. La asignación de la spec por historia (prioridad y puntos de cada HU-01..HU-45) sí coincide historia por historia con el XLSX, por lo que se mantiene la asignación §4.1 sin cambios y solo se ajustan las cifras agregadas de prioridad en la Metodología y en la DEC-012. El total 45 historias / 111 puntos no varía.

## Tabla completa extraída (ID, módulo, rol, historia, prioridad, puntos, criterio de aceptación, estado en código)

| ID | Módulo | Rol | Historia (Quiero…) | Prioridad | Puntos | Criterios de aceptación | Estado en código |
|---|---|---|---|---|---:|---|---|
| HU-01 | Autenticación, sesión y usuarios | Cliente | iniciar sesión para consultar mis citas | Alta | 3 | Acceso válido; credenciales incorrectas denegadas | Hecha |
| HU-02 | Catálogo e inventario | Cliente | filtrar hardware para encontrar componentes | Alta | 3 | Listado coincide con categoría y subcategoría | Hecha |
| HU-03 | Citas, agenda y disponibilidad | Cliente | solicitar una cita para recibir asesoría | Alta | 5 | Cita creada con horario disponible | Hecha |
| HU-04 | Citas, agenda y disponibilidad | Asesor | consultar mi agenda para organizar mi atención | Alta | 3 | Citas visibles y ordenadas por fecha | Hecha |
| HU-05 | Citas, agenda y disponibilidad | Cliente | cancelar una cita para liberar el horario | Alta | 2 | Estado cambiado sin borrar su trazabilidad | Hecha |
| HU-06 | Catálogo e inventario | Administrador | mantener un catálogo confiable | Alta | 3 | Altas y cambios validados antes de guardarse | Hecha |
| HU-07 | Citas, agenda y disponibilidad | Sistema | bloquear solapamientos para evitar dobles reservas | Alta | 5 | Dos citas incompatibles no se confirman | Hecha |
| HU-08 | Autenticación, sesión y usuarios | Cliente | registrarme con nombre, correo y contraseña para acceder a los servicios | Alta | 3 | Cuenta creada con rol cliente; correo duplicado es rechazado | Hecha |
| HU-09 | Autenticación, sesión y usuarios | Usuario | cerrar sesión para proteger mi cuenta en un equipo compartido | Media | 1 | Al cerrar, se limpia la sesión local y se vuelve al login | Hecha |
| HU-10 | Autenticación, sesión y usuarios | Usuario | consultar los datos de mi perfil y mi rol para confirmar mi sesión | Media | 2 | Se muestra nombre y rol del usuario autenticado | Hecha |
| HU-11 | Autenticación, sesión y usuarios | Sistema | redirigir al login cuando la sesión expira para proteger los datos | Alta | 2 | Un 401 limpia el token y redirige a `/login` con aviso | Hecha |
| HU-12 | Autenticación, sesión y usuarios | Sistema | impedir el acceso según el rol para que cada quien vea solo lo suyo | Alta | 3 | Cliente no entra al panel admin; asesor no entra a Catálogo ni Usuarios | Hecha |
| HU-13 | Autenticación, sesión y usuarios | Administrador | listar los usuarios registrados para conocer quiénes usan el sistema | Media | 2 | Lista de usuarios con correo y rol visibles | Hecha |
| HU-14 | Autenticación, sesión y usuarios | Administrador | buscar clientes por correo para ubicarlos rápidamente al atenderlos | Media | 2 | La búsqueda devuelve solo clientes cuyo correo contiene el texto | Hecha |
| HU-15 | Autenticación, sesión y usuarios | Administrador | dar de alta a un asesor para que pueda atender citas | Alta | 3 | Asesor creado con rol asesor; puede iniciar sesión y ver su agenda | Hecha |
| HU-16 | Catálogo e inventario | Cliente | ver el listado de productos con nombre, precio e imagen para comparar opciones | Alta | 3 | El listado muestra los productos publicados de la tienda | Hecha |
| HU-17 | Catálogo e inventario | Cliente | ordenar el catálogo por precio para ajustarme a mi presupuesto | Media | 2 | El orden ascendente/descendente se aplica sobre todo el listado | Hecha |
| HU-18 | Catálogo e inventario | Cliente | ver el detalle de un producto con su descripción, precio, stock y categoría para decidir la compra | Media | 3 | La ficha muestra descripción, precio, stock y categoría/subcategoría | Hecha* |
| HU-19 | Catálogo e inventario | Administrador | ver el inventario completo incluidos los agotados para controlarlo | Alta | 2 | La pantalla admin muestra también productos con stock 0, distinguiendo su estado | Hecha |
| HU-20 | Catálogo e inventario | Administrador | crear un producto con categoría, precio y stock para publicar una oferta nueva | Alta | 3 | El producto creado aparece en el catálogo público | Hecha |
| HU-21 | Catálogo e inventario | Administrador | editar un producto (precio, stock, descripción) para mantener los datos al día | Alta | 2 | Los cambios guardados se reflejan en catálogo público y admin | Hecha |
| HU-22 | Catálogo e inventario | Administrador | eliminar un producto con confirmación previa para no borrar por accidente | Media | 2 | Sin confirmar no se borra; confirmado, el producto ya no aparece | Hecha |
| HU-23 | Catálogo e inventario | Administrador | buscar y filtrar el inventario por texto, categoría y estado de stock para encontrar un producto | Media | 3 | El listado responde a los tres filtros combinados; sin coincidencias lo indica | Hecha |
| HU-24 | Citas, agenda y disponibilidad | Cliente | ver los tipos de cita disponibles para elegir el servicio adecuado | Media | 1 | Se listan los tipos de cita registrados (servicios ofrecidos) | Hecha |
| HU-25 | Citas, agenda y disponibilidad | Cliente | consultar la disponibilidad de un asesor en una fecha para elegir una franja libre | Alta | 3 | Solo se ofrecen franjas sin cita confirmada ese día | Hecha |
| HU-26 | Citas, agenda y disponibilidad | Cliente | ver la disponibilidad semanal de un asesor para planear mi visita | Media | 3 | El calendario semanal muestra los días y sus franjas ocupadas/libres | Hecha |
| HU-27 | Citas, agenda y disponibilidad | Administrador | agendar una cita en nombre de un cliente para atender solicitudes telefónicas o presenciales | Alta | 3 | Cita creada por el admin queda asociada al cliente y al asesor elegidos | Hecha |
| HU-28 | Citas, agenda y disponibilidad | Asesor | aprobar una cita solicitada para confirmar la atención | Alta | 2 | La cita pasa a estado aprobada y se avisa al cliente | Hecha |
| HU-29 | Citas, agenda y disponibilidad | Asesor | completar una cita registrando una observación para dejar constancia de lo atendido | Media | 2 | La cita completada guarda la observación ingresada | Hecha |
| HU-30 | Citas, agenda y disponibilidad | Cliente | ver mis citas con su estado para hacerles seguimiento | Alta | 3 | Mis citas se listan con estado (pendiente, aprobada, cancelada, completada) | Hecha |
| HU-31 | Citas, agenda y disponibilidad | Administrador o asesor | filtrar la agenda por asesor, cliente y estado para revisar un caso puntual | Media | 2 | El listado responde a los filtros aplicados | Hecha |
| HU-32 | Notificaciones | Usuario | ver mis notificaciones con el contador de no leídas para enterarme de novedades | Media | 3 | Campana lista mis notificaciones ordenadas por fecha; el contador coincide con las no leídas | Hecha |
| HU-33 | Notificaciones | Usuario | marcar una notificación como leída para mantener al día mi bandeja | Media | 1 | La notificación deja de contar como no leída | Hecha |
| HU-34 | Notificaciones | Usuario | marcar todas mis notificaciones como leídas de una sola vez | Baja | 1 | El contador de no leídas vuelve a cero | Hecha |
| HU-35 | Notificaciones | Cliente | recibir una notificación cuando mi cita es aprobada o cancelada para estar informado | Alta | 2 | Al aprobar/cancelar se crea la notificación al cliente con el motivo | Hecha |
| HU-36 | Panel de administración (dashboard) | Administrador | ver un resumen del negocio (productos, usuarios, citas por estado, productos por categoría) para decidir | Media | 3 | El dashboard muestra los totales y la distribución por estado/categoría con datos reales | Hecha |
| HU-37 | Panel de administración (dashboard) | Administrador | detectar productos agotados o con stock bajo (≤ 3) para reponerlos a tiempo | Media | 2 | El panel distingue y cuenta los productos en esos estados | Hecha |
| HU-38 | Panel de administración (dashboard) | Asesor | ver en el dashboard solo mis citas para enfocarme en mi atención | Media | 2 | El asesor ve sus citas y no los datos de productos ni de usuarios | Hecha |
| HU-39 | Asistente / chat | Usuario | enviar un mensaje al asistente y recibir respuesta para resolver dudas sin esperar | Alta | 3 | La respuesta llega en el chat, asociada a mi usuario autenticado (JWT) | Hecha |
| HU-40 | Asistente / chat | Usuario | que el asistente responda preguntas frecuentes (servicios, horarios, cómo agendar una cita) | Media | 3 | Ante una pregunta frecuente responde el tema correcto; ante un tema desconocido no inventa datos | Hecha |
| HU-41 | Asistente / chat | Usuario | recuperar mi historial de conversación para continuar donde quedó | Media | 2 | El historial propio se obtiene del usuario autenticado | Hecha |
| HU-42 | Asistente / chat | Usuario | borrar mi propio historial de chat para empezar de cero | Baja | 1 | El historial propio queda vacío tras la limpieza | Hecha |
| HU-43 | Asistente / chat | Usuario | recibir recomendaciones de productos junto a la respuesta del asistente para explorar opciones afines | Media | 2 | La respuesta incluye una lista de recomendaciones (puede ir vacía) | Hecha |
| HU-44 | Asistente / chat | Cliente | que el asistente me recomiende hardware según mi presupuesto usando datos del catálogo | Alta | 3 | La recomendación cita productos reales del catálogo dentro del presupuesto indicado (observación: si ningún producto cabe en el presupuesto, hoy recomienda igual fuera de él) | Hecha (con observación) |
| HU-45 | Asistente / chat | Cliente | que, si el asistente no encuentra coincidencias, me lo diga y me derive a asesoría para no quedarme sin respuesta | Media | 2 | Sin coincidencia, el asistente declara que no tiene el dato y ofrece agendar una cita (parcial: el fallback local declara el límite, pero la derivación a cita no ocurre en todos los temas) | Parcial |

Totales verificados por barrido: 45 historias HU-01..HU-45 (sin duplicados ni ausentes), 111 puntos Fibonacci. Por prioridad: Alta 22 HU / 64 pts, Media 21 HU / 45 pts, Baja 2 HU (HU-34, HU-42) / 2 pts. Por módulo (hoja Resumen): Autenticación 9 HU, Catálogo e inventario 10 HU, Citas 12 HU, Notificaciones 4 HU, Panel admin 3 HU, Asistente 7 HU.

Notas de la hoja fuente (filas 51-57): 44 historias hechas y HU-45 parcial; HU-44 con observación (puede recomendar fuera del presupuesto si ningún producto cabe); HU-18 sin endpoint público dedicado; «Sin sprint asignado en esta hoja: la distribución por releases/sprints corresponde a D-21».

## Barrido opcional del DOCX del informe Grupo 10 (bloque separado)

Se ejecutó además un barrido de solo lectura de `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` (python-docx, 23 tablas). La tabla de índice 13 contiene un cronograma por semana de 1 a 7 («Sem» / «Trabajo propuesto» / «Hito / evidencia» / «Verificación»: semana 1 identificación de actores; semana 2 diagnóstico y SEPTE; semana 3 objetivos SMART e historias; semana 4 arquitectura y diseño; semana 5 comparativa, Gantt y diseño de pruebas; semana 6 construcción e integración; semana 7 ejecución de escenarios, documentación y presentación) y la tabla de índice 12 es un Gantt de actividades por fase en S1..S7. No existe en el DOCX una tabla de actividades semana a semana por historia de usuario ni un plan de cuatro sprints: el cronograma de 8 semanas (4 sprints × 2) de D-21 es construcción nueva, salvo el hito de cierre en semana 7 (coherente con los objetivos SMART de D-12: OBJ1 semanas 5-7 y OBJ2/OBJ3 con cierre en semana 7). Esta ausencia se declara en la hoja Metodologia §5.
