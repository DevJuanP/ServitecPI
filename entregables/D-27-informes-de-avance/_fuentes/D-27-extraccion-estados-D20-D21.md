# D-27 — Extracción de estados D-20/D-21

## Método

- Fecha: 2026-12-10.
- Spot-check directo **sí ejecutado** en esta corrida con secuencias cortas `python -c` + openpyxl (shell permitió la lectura):
  - `entregables/D-21-release-plan/D-21-release-plan.xlsx`, hoja `Release_Plan` filas 4-7: objetivos literales por sprint y asignación de HU (ver §Objetivos literales). Sin error.
  - `entregables/D-20-product-backlog/D-20-product-backlog.xlsx`, hoja `Product Backlog` filas 4-48: 45 filas leídas; primera HU-01 «Hecha» y última HU-45 «Parcial» contrastadas; solo se registró `UserWarning: Data Validation extension is not supported and will be removed` de openpyxl (no afecta la lectura de valores).
- Fuente depositada complementaria: `entregables/D-21-release-plan/_fuentes/D-21-extraccion-product-backlog-D20.md` líneas 15-59 (extracción directa del XLSX de D-20), y extracciones por sprint D-22 (`_fuentes/D-22-extraccion-sprint1-D21-D20.md`), D-23, D-24 y D-25, con criterios/respaldo literales de tarjeta reverificados en D-22..D-25.
- Categorías D-27 (DEC-041, columna F del XLSX): `DONE` ninguna; `HECHA-PENDIENTE-HD2` = Hecha/Hecha* sin excepción declarada; `NO-DONE-EXCEPCION-HU44`; `PARCIAL-HU45`.

## Objetivos literales D-21 (Release_Plan, spot-check de esta corrida)

- **Sprint 1 (semanas relativas 1-2):** «Dejar utilizable la base del sistema: registro e inicio de sesión con roles, alta de asesor por el administrador y catálogo público/administrable con inventario visible.»
- **Sprint 2 (semanas relativas 3-4):** «Completar el flujo principal de citas sin solapamientos: el cliente solicita según tipos y disponibilidad, el administrador agenda en su nombre, y el asesor consulta y aprueba su agenda.»
- **Sprint 3 (semanas relativas 5-6):** «Completar la operación diaria: mantenimiento completo de catálogo e inventario, seguimiento de la agenda y avisos al usuario cuando su cita es aprobada o cancelada.»
- **Sprint 4 (semanas relativas 7-8):** «Cerrar el prototipo con el panel de administración/asesor y el asistente que responde y recomienda hardware desde el catálogo según presupuesto, declarando sus límites cuando no hay coincidencia.»

## Tabla de las 45 HU

| HU | Sprint | Historia (texto corto D-20) | Prioridad | Puntos comprometidos | Estado en código (literal D-20) | Categoría D-27 (DEC-041) |
|---|---|---|---|---:|---|---|
| HU-01 | 1 | iniciar sesión para consultar mis citas | Alta | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-02 | 1 | filtrar hardware para encontrar componentes | Alta | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-08 | 1 | registrarme con nombre, correo y contraseña para acceder a los servicios | Alta | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-09 | 1 | cerrar sesión para proteger mi cuenta en un equipo compartido | Media | 1 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-10 | 1 | consultar los datos de mi perfil y mi rol para confirmar mi sesión | Media | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-11 | 1 | redirigir al login cuando la sesión expira para proteger los datos | Alta | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-12 | 1 | impedir el acceso según el rol para que cada quien vea solo lo suyo | Alta | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-15 | 1 | dar de alta a un asesor para que pueda atender citas | Alta | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-16 | 1 | ver el listado de productos con nombre, precio e imagen para comparar opciones | Alta | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-19 | 1 | ver el inventario completo incluidos los agotados para controlarlo | Alta | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-20 | 1 | crear un producto con categoría, precio y stock para publicar una oferta nueva | Alta | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-03 | 2 | solicitar una cita para recibir asesoría | Alta | 5 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-04 | 2 | consultar mi agenda para organizar mi atención | Alta | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-05 | 2 | cancelar una cita para liberar el horario | Alta | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-07 | 2 | bloquear solapamientos para evitar dobles reservas | Alta | 5 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-24 | 2 | ver los tipos de cita disponibles para elegir el servicio adecuado | Media | 1 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-25 | 2 | consultar la disponibilidad de un asesor en una fecha para elegir una franja libre | Alta | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-27 | 2 | agendar una cita en nombre de un cliente para atender solicitudes telefónicas o presenciales | Alta | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-28 | 2 | aprobar una cita solicitada para confirmar la atención | Alta | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-30 | 2 | ver mis citas con su estado para hacerles seguimiento | Alta | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-06 | 3 | mantener un catálogo confiable | Alta | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-17 | 3 | ordenar el catálogo por precio para ajustarme a mi presupuesto | Media | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-18 | 3 | ver el detalle de un producto con su descripción, precio, stock y categoría para decidir la compra | Media | 3 | Hecha* | HECHA-PENDIENTE-HD2 |
| HU-21 | 3 | editar un producto (precio, stock, descripción) para mantener los datos al día | Alta | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-22 | 3 | eliminar un producto con confirmación previa para no borrar por accidente | Media | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-23 | 3 | buscar y filtrar el inventario por texto, categoría y estado de stock para encontrar un producto | Media | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-26 | 3 | ver la disponibilidad semanal de un asesor para planear mi visita | Media | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-29 | 3 | completar una cita registrando una observación para dejar constancia de lo atendido | Media | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-31 | 3 | filtrar la agenda por asesor, cliente y estado para revisar un caso puntual | Media | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-32 | 3 | ver mis notificaciones con el contador de no leídas para enterarme de novedades | Media | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-33 | 3 | marcar una notificación como leída para mantener al día mi bandeja | Media | 1 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-34 | 3 | marcar todas mis notificaciones como leídas de una sola vez | Baja | 1 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-35 | 3 | recibir una notificación cuando mi cita es aprobada o cancelada para estar informado | Alta | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-13 | 4 | listar los usuarios registrados para conocer quiénes usan el sistema | Media | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-14 | 4 | buscar clientes por correo para ubicarlos rápidamente al atenderlos | Media | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-36 | 4 | ver un resumen del negocio (productos, usuarios, citas por estado, productos por categoría) para decidir | Media | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-37 | 4 | detectar productos agotados o con stock bajo (≤ 3) para reponerlos a tiempo | Media | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-38 | 4 | ver en el dashboard solo mis citas para enfocarme en mi atención | Media | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-39 | 4 | enviar un mensaje al asistente y recibir respuesta para resolver dudas sin esperar | Alta | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-40 | 4 | que el asistente responda preguntas frecuentes (servicios, horarios, cómo agendar una cita) | Media | 3 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-41 | 4 | recuperar mi historial de conversación para continuar donde quedó | Media | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-42 | 4 | borrar mi propio historial de chat para empezar de cero | Baja | 1 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-43 | 4 | recibir recomendaciones de productos junto a la respuesta del asistente para explorar opciones afines | Media | 2 | Hecha | HECHA-PENDIENTE-HD2 |
| HU-44 | 4 | que el asistente me recomiende hardware según mi presupuesto usando datos del catálogo | Alta | 3 | Hecha (con observación) | NO-DONE-EXCEPCION-HU44 |
| HU-45 | 4 | que, si el asistente no encuentra coincidencias, me lo diga y me derive a asesoría para no quedarme sin respuesta | Media | 2 | Parcial | PARCIAL-HU45 |

Totales (por las reglas de conteo de DEC-041, a recomputar por fórmula en el XLSX): comprometido 28/27/29/27 = 111 pts; código sin excepción 28/27/29/22 = 106 pts (95,5 %); código incl. observación 109 pts (98,2 %); Hecha-pendiente-HD2 43 HU / 106 pts; No Done excepción HU-44 3 pts; Parcial HU-45 2 pts; Done estricto 0 pts (0 %).

## Discrepancias

- **HU-18\*:** estado literal D-20 «Hecha\*» —sin endpoint público dedicado; respaldo `ProductoDetalle.jsx` verificado en tarjeta/D-24—. Se cuenta como código sin excepción (HECHA-PENDIENTE-HD2) con esta nota; no es una excepción nueva (DEC-041).
- **HU-44:** «Hecha (con observación)» —si ningún producto cabe en el presupuesto hoy recomienda igual fuera de él—: falla HD1 en esa rama (DEC-037/D-26 §8); categoría única NO-DONE-EXCEPCION-HU44.
- **HU-45:** «Parcial» —la derivación a cita no ocurre en todos los temas; guion D-54 pendiente—: categoría única PARCIAL-HU45.
- Ninguna otra discrepancia entre el spot-check D-20/D-21 de esta corrida y la extracción depositada D-21 ni las extracciones D-22..D-25.

## Actualización 2026-12-15 (repositorios finales y coherencia D-20/D-39/D-40)

- **Fuente actual:** auditoría de solo lectura 2026-12-15 contra los tres repositorios finales
  (`Fron-Servitec` main@163cf4e9d0d055ffaa932dc70186d17554291760,
  `Servitec-admin-front` main@da7b5c28b94abc8a0e9afc4c48490ad95babf544,
  `Servitec-api` main@8366a31d1f2f7a724b063dafbe0a296d41fbe152; `docs/repos-finales.md` §1–§5 fila 13).
- **D-20 reauditado (2026-12-15, DEC-180):** `D-20-product-backlog.xlsx` hoja `Product Backlog`
  filas 4-48 mantiene 45 HU y los estados: 42 `Hecha`, `HU-18` (`H17`) `Hecha*`, `HU-44` (`H47`)
  `Hecha (con observación)`, `HU-45` (`H48`) `Parcial`; notas `A53:A59`. Categorías D-27 sin cambio:
  `HECHA-PENDIENTE-HD2` 43 HU/106 pts (28/27/29/22), `NO-DONE-EXCEPCION-HU44` 3 pts,
  `PARCIAL-HU45` 2 pts, `DONE` 0 pts; comprometido 111 pts; incl. observación 109 pts.
- **D-39 actualizado 2026-12-15:** define la matriz HU↔caso (`Matriz_HU`, 45 HU; Directa 7 /
  Parcial 6 / Sin caso directo 32), casos P01-P07 y suite real de 17 métodos en 4 clases
  (`ApiIntegrationTest` 12, `BootstrapContextTest` 1, `P07DatabaseFailureTest` 1,
  `ChatRateLimitServiceTest` 3); **no ejecutada** en la auditoría; sin resultados por HU.
- **D-40 `hecho` (3.ª pasada 2026-12-15, DEC-184):** intento de ejecución bloqueado, **0/7**
  casos con evidencia, P01–P07 Bloqueado; smoke `BootstrapContextTest` RC 1 por autenticación
  PostgreSQL; perfil `test` con `ddl-auto: validate` frente a Flyway V1–V5 que no crea
  `chat_messages` (la crea Hibernate con `ddl-auto: update`; V5 solo `ALTER TABLE IF EXISTS`).
- **Código final verificado en `Servitec-api`:** 32 operaciones en 6 controladores (Chat 8:
  mensaje, escalar, feedback, analytics solo ADMIN, historial y compatibilidad); rate limit
  20/min y 300/día por usuario → 429; DeepSeek + respaldo local (sin Watson ni Gemini);
  E-03 vigente en `ChatService.recomendar()` (`ChatService.java:590-663`, presupuesto `:606-618`:
  si ningún producto cabe recomienda igual fuera de él); HU-45 sin derivación automática a cita
  (escalamiento solo explícito `POST /api/chat/escalar`, `ChatController.java:71-77`);
  `ChatMessage` 8 campos e índice `idx_chat_messages_usuario` (`ChatMessage.java:11-40`);
  10 tablas/57 campos en runtime.
- **Efecto en D-27:** no se alteran puntos, categorías, fórmulas ni conteos (111/106/109/0);
  solo se actualizan textos de fuentes, limitaciones HD y remisiones D-28/D-39/D-40. Sin
  operaciones Trello, sin pruebas ejecutadas y sin manifiesto/hashes propios.
