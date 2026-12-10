# D-39 — Plan de pruebas

| Campo | Valor |
|---|---|
| Entregable | D-39 — Plan de pruebas (Proyecto Integrador 02423) |
| Responsables | Sebastian F. (titular), Juan (apoyo) |
| Fuentes | **Tabla 17 real** del informe Grupo 10, §3.2.4 (caption literal P[196]; extracción en `_fuentes/D-39-extraccion-tabla17.md`); D-20 (45 HU); D-34 (29 operaciones); D-26 (HD2/HD3, R1/R2, excepciones); D-12 (OBJ2); D-38 (entorno); D-33 (esquema/seeds, solo contexto de entorno) |
| Destino | `entregables/D-39-plan-de-pruebas/` |
| **Nota de control** | **Plan sin ejecuciones: ningún resultado de D-40 se afirma en este documento.** P[198]: «los casos están definidos para ejecución futura; no se asigna la condición de "aprobado" ni métricas de rendimiento sin pruebas realizadas». |

> **Corrección (2026-12-10, DEC-069):** el depósito inicial tomó como fuente la
> T[22] de §4.5 (índice 22, posición 250, sin caption, 3 columnas). El barrido
> directo del DOCX (revisión, confirmado en esta corrida) halló la **Tabla 17
> real** en §3.2.4 (índice 16, posición 213, caption literal P[196], 4
> columnas), con códigos P01–P07 y escenarios distintos. Conforme a la spec
> («si el caption/códigos aparecen en el DOCX, mandan y se citan»), la batería
> se remapeó a la Tabla 17 real y la T[22] quedó solo como contraste en
> `_fuentes/`. El XLSX canónico se regeneró desde el mismo inventario y se
> verificó reabriéndolo (conteos por fórmula: Directa 7 / Parcial 6 / Sin caso
> directo 32). Precedencia: el XLSX manda en matriz/conteos y este MD en
> casos/criterios; ante divergencia se regenera, nunca se edita uno contra el otro.

## 1. Objeto, alcance y fuera de alcance

**Dentro:** la batería cerrada de casos P01–P07 de la Tabla 17 (§3.2.4, §5), la
matriz de trazabilidad HU↔caso de las 45 historias de D-20 (§6–§7), los
criterios de entrada, suspensión/reanudación y salida que gobernarán la
ejecución en D-40 (§8), el tratamiento de las excepciones HU-44/HU-45 (§9) y la
evidencia prevista por caso para D-40 (§10).

**Fuera:** la ejecución misma y sus resultados (D-40); OBJ1 (tiempo de registro
≥30%) y OBJ3 (≤3 s y usabilidad ≥4/5) de D-12, sin caso en la Tabla 17 y no
medidos en esta batería; la corroboración general de seguridad (D-42; aquí
solo el rechazo de acceso no autorizado P02/HD4); los casos del asistente IA
(D-50/D-54); el despliegue a producción; y cualquier caso nuevo P08+ (DEC-065).

## 2. Fuentes e inspección de la rama preexistente `feat/D-39-plan-de-pruebas`

| Fuente | Uso en este plan |
|---|---|
| `_fuentes/D-39-extraccion-tabla17.md` | **Tabla 17 real (§3.2.4)** literal con método de barrido propio `python-docx` (índice 16, posición 213, caption P[196], P[198]) y T[22] de §4.5 como contraste distinto |
| D-20 XLSX «Product Backlog» (vía extracción directa de D-21, líneas 13–63) | 45 HU: ID, módulo, prioridad, criterio de aceptación literal y estado en código |
| D-34 `D-34-especificacion-api-rest.md` §§2.1, 3, 4–9, 10, 11 | Mapa de 29 endpoints, códigos de error, huecos declarados; **no define** un código/mensaje para el supuesto «API sin conexión a BD» (P07) |
| D-26 acuerdo DoR/DoD §§5.1 (HD2 línea 60, HD3 línea 61), 5.3 (R1/R2 líneas 79–80), 8 (líneas 100–107), 9 (línea 113) | Verificación proporcional HD2, defecto crítico, condición de release R2, excepciones HU-44/HU-45 |
| D-12 objetivos (OE2, línea 18; matriz línea 26) | OBJ2: ≥6 casos de funciones prioritarias, 100% de críticos aprobados, evidencia «Plan de pruebas, capturas y logs» |
| D-38 guía de instalación §§4.4/5 y D-33 manifiesto | Entorno local para P01–P06 (`db:verify`, API :8080, front :5173, admin :5174); entorno aislado para P07 |

### 2.1 Resultado medido de la inspección de `feat/D-39-plan-de-pruebas` (solo lectura)

- `git log -1 feat/D-39-plan-de-pruebas` → `a96b4270144b6ec5c46fd1a2b362e488ced648bb`,
  2026-12-09 23:46:51 −0500, «docs: cierra la especificación de api (D-34) como
  entrega final»; idéntico en `origin/feat/D-39-plan-de-pruebas`.
- `git log --oneline main..feat/D-39-plan-de-pruebas` → **vacío**: la rama es
  ancestro de `main` (su HEAD es el merge-base; 0 commits por delante).
- `git log -1 --stat` sobre ese HEAD: 10 archivos de regeneración del cierre de
  D-34; en la carpeta D-39 solo cambió la ficha generada.

**Veredicto (único, DEC-068 cláusula B): ignorada.** La rama no contiene ningún
plan de pruebas aprovechable: es un ancestro de `main` cuyo HEAD es el cierre
de D-34. Este plan se construyó solo desde `main`. Sin merge, checkout ni copia.

## 3. Tabla 17 real (§3.2.4) y contraste con la T[22] de §4.5

Transcripción completa y método en `_fuentes/D-39-extraccion-tabla17.md`
(barrido propio `python-docx` de esta corrida, coincidente con el barrido de
revisión). Resumen: CAPÍTULO 3 → 3.2.4 «Plan mínimo de pruebas técnicas»
(P[195]); caption literal P[196] «Tabla 17. Plan de pruebas técnicas (casos y
evidencia)»; tabla índice 16 de 23, posición 213 en `w:body`; 8 filas
(1 encabezado + 7 datos) × 4 columnas (`Código | Escenario | Resultado
esperado | Evidencia`); seguida de P[198] (estado de validación literal en la
nota de control). **Sin pasos, datos, precondiciones, tipo, prioridad ni
responsable en la fuente.**

| Código | Escenario (literal) | Resultado esperado (literal) | Evidencia (literal) |
|---|---|---|---|
| P01 | Inicio de sesión con credenciales válidas | Acceso según rol | Captura / log por adjuntar |
| P02 | Intento de acceso no autorizado | Rechazo de acceso | Captura / log por adjuntar |
| P03 | Crear cita disponible | Registro en BD y confirmación en interfaz | Captura / log por adjuntar |
| P04 | Conflicto de horario | Evitar duplicidad de citas | Captura / log por adjuntar |
| P05 | Cancelar una cita | Estado actualizado en BD | Captura / log por adjuntar |
| P06 | Consultar catálogo por categoría | Listado coherente con BD | Captura / log por adjuntar |
| P07 | API sin conexión a BD | Error controlado y registrado | Log por adjuntar |

**Contraste (tabla distinta, solo contexto):** la T[22] de §4.5 (índice 22,
posición 250, sin caption, 3 columnas, cautela P[227]) es la «matriz de pruebas
propuesta» que el depósito inicial usó por error de referente. Sus filas
(login, roles, catálogo, registro de cita, cruce, cancelación, migraciones)
**no** son la Tabla 17 y ya no alimentan ningún caso; se conservan transcritas
en `_fuentes/` únicamente como contraste.

## 4. Definiciones: cobertura y caso crítico (vocabulario cerrado)

Una categoría por HU (el conteo de §6 suma 45); una HU puede vincularse a varios
casos en la columna «vinculados», pero su **primario** define la categoría; P07
(es escenario de resiliencia/entorno) nunca da cobertura a una HU.

- **Directa:** el escenario y resultado literal de la fila de la Tabla 17 son el
  observable central del criterio de la HU. Directas (7): HU-01 → P01 (acceso
  según rol al iniciar sesión), HU-12 → P02 (rechazo de acceso no autorizado),
  HU-03 → P03 (crear cita: registro en BD + confirmación), HU-07 → P04
  (conflicto: evitar duplicidad), HU-05 → P05 (cancelar: estado actualizado en
  BD), HU-02 → P06 y HU-16 → P06 (consultar por categoría: listado coherente).
- **Parcial:** el caso ejercita una subparte de la HU y no basta para su
  criterio completo; HD2 exige además la verificación complementaria registrada
  (columna J del XLSX / §7 de este MD). Parciales (6), con justificación:
  HU-10 → P01 (el login abre la sesión cuyo nombre/rol muestra «mi perfil»;
  falta contrastar contra `myInfo`), HU-11 → P01 primario (la expiración/401
  toca la sesión abierta en P01; vinculada también a P02 porque el 401 es el
  rechazo de acceso sin sesión válida), HU-25 → P04 primario (las franjas sin
  cita confirmada son la cara previa del conflicto; vinculada a P03 como
  prerrequisito: la cita que ocupa la franja se crea en P03), HU-30 → P03
  primario (la confirmación en interfaz ejercita ver la cita creada; vinculada
  a P05 para el estado tras cancelar), HU-35 → P05 (solo la rama cancelada de
  la notificación aprobar/cancelar), HU-38 → P02 (límites por rol del asesor:
  el rechazo ejercita que no accede a lo ajeno; falta comprobar que ve solo
  sus citas).
- **Sin caso directo:** ningún P01–P07 tiene por objeto esa HU; se verifica de
  forma proporcional contra su criterio y endpoint de D-34 (o se registra «sin
  operación dedicada»). Son **32**. Dos reclasificaciones deliberadas de esta
  corrección: **HU-17** (ordenar por precio) pasa a Sin caso directo porque
  «consultar catálogo por categoría» (P06) no es ordenar — no se fuerza un
  subchequeo que el escenario literal no dice; y **HU-04** (agenda del asesor
  ordenada por fecha) pasa a Sin caso directo porque el resultado literal de
  P03 («confirmación en interfaz») es la confirmación al **cliente** que crea
  la cita, no la agenda del asesor: no se la conserva parcial por inercia del
  mapeo anterior (que venía de la T[22] equivocada).
- **Crítico OBJ2 (DEC-067, remapeado por DEC-069):** las funciones prioritarias
  de OBJ2 se mapean ahora a **P01** autenticación, **P02** autorización por
  roles, **P06** listado de catálogo, **P03** creación de citas (con la
  «consulta» cubierta por el resultado literal «registro en BD y confirmación
  en interfaz» más el subchequeo declarado de consulta posterior en §5),
  **P04** rechazo de horario ocupado y **P05** cancelación → críticos =
  **P01–P06** (mismo conjunto de códigos, distinta asignación por código).
  **P07 no computa** en la tasa OBJ2 ni bloquea la entrada del resto de la
  batería (§8): se ejecuta aislado, pero es **requerido para la salida S1**.

## 5. Detalle de casos P01–P07

**Regla de oro:** todo lo no escrito en la Tabla 17 se rotula «No consta en
Tabla 17 → a completar en D-40 antes de ejecutar» (datos y valores concretos) o
como **derivación declarada** desde el criterio HU (D-20) y el endpoint de
D-34, limitada a operación + comprobación observable con datos relacionales
(«franja libre verificada en ejecución», «cita creada en P03»): nunca fechas,
horarios ni credenciales inventados, y **ninguna contraseña se transcribe** en
este plan. Plantilla por caso: código · escenario · resultado · evidencia ·
objetivo (derivación mínima rotulada) · HU directas/parciales · crítico ·
tipo · endpoint(s) · precondiciones · datos · pasos · resultado observable
exigible · postcondiciones/limpieza. La evidencia prevista en D-40 es, por
caso, el literal de la columna Evidencia (tabla §10).

### P01 — Inicio de sesión con credenciales válidas · Crítico OBJ2: Sí (autenticación)

- **Literal:** resultado «Acceso según rol»; evidencia «Captura / log por
  adjuntar». HU directa HU-01; parciales HU-10 y HU-11 (primario P01).
- **Objetivo (derivación):** comprobar HU-01 («Acceso válido; credenciales
  incorrectas denegadas») en su observable: con credenciales válidas se accede
  **según el rol** de la cuenta.
- **Endpoint (derivación D-34):** #2 `POST /api/auth/login` → 200 con JWT y rol
  (cliente/asesor/admin según la cuenta de la siembra).
- **Precondiciones:** entorno E2 cumplido; cuenta demo existente (semillas
  D-33), identificada por rol/correo en D-40 sin transcribir su contraseña.
  **Datos:** la credencial válida de esa cuenta *a completar en D-40*.
- **Pasos derivados:** (1) iniciar sesión con la cuenta demo válida → acceso
  concedido con el rol de esa cuenta observable (sesión/perfil según rol).
- **Observable exigible:** ingreso con rol correcto en (1). **Postcondición:**
  sesión limpiable; sin efectos persistentes. (El rechazo de credenciales
  incorrectas ya no es literal de esta fila: quedó en la T[22]; no se ejecuta
  como parte de P01 salvo registro proporcional de HU-01 si D-40 lo decide.)

### P02 — Intento de acceso no autorizado · Crítico OBJ2: Sí (autorización)

- **Literal:** resultado «Rechazo de acceso»; evidencia «Captura / log por
  adjuntar». HU directa HU-12; parciales HU-38 y HU-11 (vinculada).
- **Objetivo (derivación):** comprobar el observable central de HU-12 («Cliente
  no entra al panel admin; asesor no entra a Catálogo ni Usuarios») como
  rechazo efectivo; alcance HD4 limitado a roles, sin corroboración general
  de seguridad (D-42).
- **Endpoints (derivación D-34):** rutas ADMIN — #5 `GET /api/productos/admin`,
  #19 `GET /api/user`, #21 `GET /api/user/clientesPorCorreo/{texto}`,
  #22 `POST /api/user/asesores` → rechazo 403 «Acceso denegado» (§2.1).
- **Precondiciones:** sesiones cliente y asesor iniciadas (P01) o cuentas
  identificadas por rol registradas en D-40.
- **Pasos derivados:** (1) con sesión cliente, intentar una ruta de
  administrador → rechazo; (2) derivación HU-12/HU-38: con sesión asesor,
  intentar Catálogo/Usuarios → rechazo, y comprobar que su vista se limita a
  sus citas (complementaria de HU-38).
- **Observable exigible:** rechazo 403 en ambos intentos. **Postcondición:**
  ninguna (solo intentos denegados).

### P03 — Crear cita disponible · Crítico OBJ2: Sí (creación; consulta como subchequeo declarado)

- **Literal:** resultado «Registro en BD y confirmación en interfaz»; evidencia
  «Captura / log por adjuntar». HU directa HU-03; parciales HU-30 (primario) y
  HU-25 (vinculada como prerquisito de franja).
- **Objetivo (derivación):** comprobar HU-03 («Cita creada con horario
  disponible») en sus dos observables literales: queda **registrada en BD** y
  hay **confirmación en la interfaz**. La función «consulta» de OBJ2 se cubre
  con un **subchequeo declarado** (paso 3), sin código nuevo.
- **Endpoints (derivación D-34):** prerrequisito #10 `GET
  /api/cita/disponibilidad` (franja libre verificada en ejecución); #13
  `POST /api/cita/agregarCita` → 201, estado `pendiente`; subchequeo de
  consulta según rol (#12 `GET /api/cita` o las citas del cliente).
- **Precondiciones:** cliente autenticado (P01); una franja libre identificada
  en ejecución. **Datos:** franja libre verificada y datos de la cita *a
  completar en D-40* (sin inventar fechas/horarios en este plan).
- **Pasos derivados:** (1) con sesión cliente, consultar disponibilidad y
  elegir una franja libre; (2) crear la cita en esa franja → registro en BD +
  confirmación en interfaz; (3) subchequeo declarado (función consulta de
  OBJ2): consultar las citas y comprobar que la creada aparece. La «cita creada
  en P03» es el dato relacional que reutilizan P04 y P05.
- **Observable exigible:** 201/confirmación en (2) y aparición en (3).
  **Postcondición:** la cita queda para P04/P05 o se limpia según D-40.

### P04 — Conflicto de horario · Crítico OBJ2: Sí (rechazo de horario ocupado)

- **Literal:** resultado «Evitar duplicidad de citas»; evidencia «Captura / log
  por adjuntar». HU directa HU-07; parcial HU-25 (primario).
- **Objetivo (derivación):** comprobar HU-07 («Dos citas incompatibles no se
  confirman») y el literal OBJ2 «rechazo de horario ocupado».
- **Endpoint (derivación D-34):** segundo #13 `POST /api/cita/agregarCita`
  sobre la misma franja ocupada → 409 «El horario ya está ocupado» (D-34 §6.5).
- **Precondiciones:** una franja ocupada identificable: la cita creada en P03 o
  una preexistente identificada en D-40.
- **Pasos derivados:** (1) intentar crear una segunda cita en la misma franja
  ocupada → rechazo; (2) comprobar que solo queda una cita vigente en esa
  franja (sin duplicidad). La cara previa (que la franja ocupada no se ofrezca
  como libre) es la complementaria de HU-25 vía #10.
- **Observable exigible:** 409 en (1) y unicidad en (2). **Postcondición:** la
  cita ocupante permanece intacta.

### P05 — Cancelar una cita · Crítico OBJ2: Sí (cancelación)

- **Literal:** resultado «Estado actualizado en BD»; evidencia «Captura / log
  por adjuntar». HU directa HU-05; parciales HU-35 (rama cancelada) y HU-30
  (vinculada: estado visible tras cancelar).
- **Objetivo (derivación):** comprobar HU-05 («Estado cambiado sin borrar su
  trazabilidad») como actualización de estado en BD sobre el mismo registro.
- **Endpoints (derivación D-34):** #16 `POST /api/cita/cancelarCita` → 200;
  ya cancelada → 409 (§2.1); re-consulta del mismo id (#12 / citas del cliente)
  para observar el estado `cancelada` en BD.
- **Precondiciones:** una cita cancelable identificable (la creada en P03 o una
  identificada en D-40 en estado válido para cancelar).
- **Pasos derivados:** (1) cancelar la cita → aceptación; (2) re-consultar el
  **mismo id** → presente con estado cancelada en BD (actualizado, no borrado);
  (3) subchequeo de consistencia: repetir la cancelación → 409.
- **Observable exigible:** transición aceptada y estado cancelada persistente
  en el mismo registro. **Postcondición:** la cita permanece cancelada.

### P06 — Consultar catálogo por categoría · Crítico OBJ2: Sí (listado de catálogo)

- **Literal:** resultado «Listado coherente con BD»; evidencia «Captura / log
  por adjuntar». HU directas HU-02 y HU-16. (HU-17 orden por precio: **sin
  caso directo**, ver §4/§7.)
- **Objetivo (derivación):** comprobar HU-16 («El listado muestra los productos
  publicados») y HU-02 («Listado coincide con categoría y subcategoría») como
  coherencia entre lo listado y la BD sembrada/consultable.
- **Endpoints (derivación D-34):** #3 `GET /api/categorias`; #4 `GET
  /api/productos` con filtro `categoria`/`subcategoria` → 200 (paginación
  inválida → 400).
- **Precondiciones:** catálogo sembrado (E3); una categoría verificada en
  ejecución. **Datos:** una categoría/subcategoría existente en la siembra *a
  completar en D-40 con el valor observado*.
- **Pasos derivados:** (1) consultar categorías → árbol devuelto; (2) consultar
  el catálogo por esa categoría → listado; (3) contrastar el listado contra la
  BD/la siembra observable → coherencia.
- **Observable exigible:** listado de (2) coincidente con (1) y con la BD en
  (3). **Postcondición:** ninguna (solo lecturas).

### P07 — API sin conexión a BD · Crítico OBJ2: No (fuera del cómputo; requerido para S1)

- **Literal:** resultado «Error controlado y registrado»; evidencia «Log por
  adjuntar». **Sin HU asignadas:** huérfano de cobertura; es un escenario de
  resiliencia/entorno, **no** de migraciones (eso era la fila homónima de la
  T[22], ya no fuente).
- **Objetivo (derivación):** ejercitar un endpoint representativo con la BD
  detenida y comprobar que la API responde con un **error controlado y
  registrado** (observable en log), sin caída descontrolada ni cuelgue.
- **Endpoint representativo elegido (declarado):** #4 `GET /api/productos`
  (público, de solo lectura) contra la API con la BD detenida, **en entorno
  aislado de D-40** (su momento controlado, separado de la batería P01–P06).
  **D-34 no define** código ni mensaje para el supuesto sin-conexión: el
  observable exigible es el literal «error controlado y registrado» y su
  detalle concreto (código/mensaje/registro) es *a completar en D-40* con lo
  observado — no se afirma ningún código que D-34 no defina.
- **Precondiciones:** entorno aislado preparado por el ejecutor de D-40 (BD
  detenible sin afectar el resto de la campaña) y registro de log accesible.
  **Pasos derivados:** (1) detener la BD en el entorno aislado; (2) invocar el
  endpoint representativo → error controlado (sin respuesta de éxito ni caída
  del proceso); (3) comprobar el registro en el log; (4) restablecer la BD y
  comprobar que la API vuelve a responder (sonda `GET /api/productos` 200).
- **Observable exigible:** error controlado en (2), asiento en log en (3) y
  recuperación en (4). **Postcondición:** entorno restablecido y verificado
  antes de cualquier otra ejecución; prohibido `db:reset` salvo autorización
  registrada en D-40. P07 **no** es condición de entrada de P01–P06 (§8).

**Tipo (los siete):** «funcional — derivación; modo (manual UI/API/automatizado):
a completar en D-40» — no se fija en este plan porque la Tabla 17 no lo escribe.

## 6. Matriz de trazabilidad (resumen)

Conteos por fórmula viva en el XLSX (`Resumen`), verificados por reconteo
independiente sobre las 45 filas del anexo:

- Total HU: **45**. Cobertura: **Directa 7 · Parcial 6 · Sin caso directo 32**.
- Por módulo (Autenticación 9: 2/2/5 · Catálogo 10: 2/0/8 · Citas 12: 3/2/7 ·
  Notificaciones 4: 0/1/3 · Panel 3: 0/1/2 · Asistente 7: 0/0/7).
- Por caso (directas + parciales vinculadas): P01 1+2 · P02 1+2 · P03 1+2 ·
  P04 1+1 · P05 1+2 · P06 2+0 · P07 0+0.
- Críticos OBJ2: **6** (P01–P06, remapeados). P07: 0 HU.

### 6.1 Vista inversa por caso

| Caso | HU directas | HU parciales vinculadas |
|---|---|---|
| P01 Inicio de sesión | HU-01 | HU-10, HU-11 (primario) |
| P02 Acceso no autorizado | HU-12 | HU-38, HU-11 (vinculada) |
| P03 Crear cita disponible | HU-03 | HU-30 (primario), HU-25 (vinculada/prerrequisito) |
| P04 Conflicto de horario | HU-07 | HU-25 (primario) |
| P05 Cancelar una cita | HU-05 | HU-35 (primario), HU-30 (vinculada) |
| P06 Consultar catálogo por categoría | HU-02, HU-16 | — |
| P07 API sin conexión a BD | — | — (resiliencia/entorno; requerido S1, fuera de OBJ2) |

### 6.2 Anexo condensado de las 45 HU (mismo inventario que Matriz_HU)

Los criterios literales completos viven en D-20/D-21 y, prevalente para la
matriz, en Matriz_HU; aquí se condensan HU | primario | cobertura | endpoint(s)
D-34. «—» = sin operación dedicada declarada en D-34.

| HU | Caso primario | Cobertura | Endpoint(s) D-34 |
|---|---|---|---|
| HU-01 | P01 | Directa | #2 POST /api/auth/login (acceso según rol) |
| HU-02 | P06 | Directa | #4 GET /api/productos (filtro categoria/subcategoria) |
| HU-03 | P03 | Directa | #13 POST /api/cita/agregarCita (201; confirmación) |
| HU-04 | — | Sin caso directo | #12 GET /api/cita (agenda por rol) — P03 es confirmación del cliente, no agenda del asesor (§4) |
| HU-05 | P05 | Directa | #16 POST /api/cita/cancelarCita (200/409) |
| HU-06 | — | Sin caso directo | #6–8 CRUD admin validado |
| HU-07 | P04 | Directa | #13 segundo POST misma franja → 409 (D-34 §6.5) |
| HU-08 | — | Sin caso directo | #1 POST /api/auth/register (409 duplicado) |
| HU-09 | — | Sin caso directo | — (logout: acción de front, D-34 §2/§10) |
| HU-10 | P01 | Parcial | #18 GET /api/user/myInfo |
| HU-11 | P01 | Parcial | §2.1: 401 limpia token (vinculada también a P02) |
| HU-12 | P02 | Directa | Rutas ADMIN #5,#19,#21,#22 → 403 rechazo |
| HU-13 | — | Sin caso directo | #19 GET /api/user (ADMIN) |
| HU-14 | — | Sin caso directo | #21 GET /api/user/clientesPorCorreo/{texto} |
| HU-15 | — | Sin caso directo | #22 POST /api/user/asesores (ADMIN) + login/agenda |
| HU-16 | P06 | Directa | #4 GET /api/productos (listado coherente) |
| HU-17 | — | Sin caso directo | #4 con sort=price existe como capacidad; P06 (por categoría) no la cubre (§4) |
| HU-18 | — | Sin caso directo | — sin endpoint dedicado (ficha front desde el listado, D-34 §§5.4/11.1) |
| HU-19 | — | Sin caso directo | #5 incluye stock 0 |
| HU-20 | — | Sin caso directo | #6 POST /api/productos |
| HU-21 | — | Sin caso directo | #7 PUT /api/productos/{id} |
| HU-22 | — | Sin caso directo | #8 DELETE + confirmación UI sin captura |
| HU-23 | — | Sin caso directo | #5 filtros cat/subcat; filtro por texto consta en D-20, no en D-34 (discrepancia declarada) |
| HU-24 | — | Sin caso directo | #9 GET /api/cita/tipoCita |
| HU-25 | P04 | Parcial | #10 GET /api/cita/disponibilidad (vinculada a P03: prerrequisito) |
| HU-26 | — | Sin caso directo | #11 disponibilidadSemana |
| HU-27 | — | Sin caso directo | #14 POST /api/cita/agregarCitaAdmin (solo admin) |
| HU-28 | — | Sin caso directo | #15 aprobarCita |
| HU-29 | — | Sin caso directo | #17 completarCita + observación obligatoria (§6.7) |
| HU-30 | P03 | Parcial | Consulta de citas (#12 / del cliente) + estado tras cancelar en P05 |
| HU-31 | — | Sin caso directo | #12 GET /api/cita (filtros asesor/cliente/estado) |
| HU-32 | — | Sin caso directo | #23 GET /api/notificaciones + contador |
| HU-33 | — | Sin caso directo | #24 leer una |
| HU-34 | — | Sin caso directo | #24 leer todas |
| HU-35 | P05 | Parcial | #15/#16 + #23 notificación (solo rama cancelada en P05) |
| HU-36 | — | Sin caso directo | — sin operación dedicada (agregación dashboard front; datos #5/#12) |
| HU-37 | — | Sin caso directo | — sin operación dedicada (dashboard/catálogo stock 0/≤3) |
| HU-38 | P02 | Parcial | — vista asesor solo citas (alcance #12); P02 ejercita el rechazo |
| HU-39 | — | Sin caso directo | #25 POST /api/chat/mensaje |
| HU-40 | — | Sin caso directo | #25 ChatService (temas frecuentes) |
| HU-41 | — | Sin caso directo | #26 GET /api/chat/historial |
| HU-42 | — | Sin caso directo | #27 DELETE historial |
| HU-43 | — | Sin caso directo | #25 campo recomendaciones (RespuestaChatDto) |
| HU-44 | — | Sin caso directo | #25 recomendar + presupuesto (excepción §9) |
| HU-45 | — | Sin caso directo | #25 fallback local (excepción §9) |

## 7. HU sin caso directo y justificación de parciales

**Sin caso directo (32):** HU-04, 06, 08, 09, 13, 14, 15, 17, 18, 19, 20, 21, 22,
23, 24, 26, 27, 28, 29, 31, 32, 33, 34, 36, 37, 39, 40, 41, 42, 43, 44, 45. No se
cubren creando casos P08+: conforme a HD2 (D-26 §5.1), cada una se verifica en
D-40 contra su criterio literal usando el endpoint de §6.2 (o registrando «sin
operación dedicada» para HU-09, HU-18, HU-36, HU-37), con resultado separado
del veredicto de los casos P. Riesgo residual declarado: cobertura directa baja
(7/45) y verificaciones proporcionales fuera de la tasa OBJ2; HU-18 sin
endpoint dedicado (D-34 §11.1); dashboard (HU-36/HU-37) agregado en el front;
el filtro por texto de HU-23 consta en D-20 pero no en D-34. Reclasificaciones
de esta corrección: **HU-17** sin directo porque consultar por categoría (P06)
no es ordenar por precio; **HU-04** sin directo porque la confirmación en
interfaz de P03 es del cliente que crea, no la agenda ordenada del asesor.

**Parciales (6) y por qué no bastan:** HU-10 (falta contrastar `myInfo`),
HU-11 (falta provocar la expiración y observar limpieza/redirección; primario
P01 por ser la sesión, vinculada a P02 por el rechazo 401), HU-25 (falta
comprobar que #10 no ofrece la franja ocupada; P04 ejercita el conflicto y P03
es el prerrequisito que la ocupa), HU-30 (P03 ejercita ver la cita creada y
P05 el estado tras cancelar; falta el listado completo por estados), HU-35
(solo la rama cancelada), HU-38 (falta comprobar positivamente que el asesor
solo ve sus citas). Ninguna parcial se deja por inercia del mapeo anterior:
cada una nace del escenario literal remapeado.

## 8. Criterios de entrada, suspensión y salida

### Entrada (E1–E7) — entorno «arriba» para P01–P06; P07 aislado

- **E1.** Este plan vigente (D-39 `hecho` en el JSON, con revisión cruzada
  registrada) y la matriz sin blancos de HU ni de casos.
- **E2.** Entorno según D-38 §5 **para P01–P06**: base migrada, `db:verify` sin
  error registrado, API en :8080 (`GET /api/productos` 200), front :5173 y
  admin :5174 arriba, CORS coherente. Se registra build/rama/HEAD realmente
  ejecutado (referencia auditada: monorepo `main@33a17d8…`, D-36/D-34; si
  difiere, se anota el real). P07 **no** usa este entorno: usa su entorno
  aislado con la BD detenida (§5 P07) y no forma parte de E2.
- **E3.** Datos demo por rol (cuentas cliente/asesor/admin de las semillas
  D-33), catálogo y tipos sembrados, y al menos una franja libre y una ocupada
  identificables para P03/P04. Sin contraseñas en los textos: solo roles/cuentas
  registrados en D-40. (La aplicación de migraciones/seeds se verifica como
  parte de preparar E2; ya no es un caso de la batería.)
- **E4.** Casos completados antes de correr: cada Pxx con precondiciones, datos
  y pasos de §5 sin huecos («a completar en D-40» cerrados y fechados antes de
  la primera ejecución de ese caso; en P07, cerrado también el detalle del
  entorno aislado y del endpoint representativo elegido).
- **E5.** Trazabilidad congelada: categorías y conjunto crítico P01–P06 de esta
  matriz/§4. Todo cambio exige DEC nueva antes de ejecutar.
- **E6.** Smoke previo de P01–P06: login demo válido y `GET /api/productos`
  responden. Un fallo aquí suspende P01–P06 (no es ejecución parcial); P07 no
  depende de E6 porque se ejecuta con la BD detenida a propósito.
- **E7.** Roles registrados por caso: ejecuta Sebastian A. (titular de la Fase 3
  en el plan; responsable de D-40), corrige Juan, supervisa Sebastian F. El rol
  ejecutor de cada fila de D-40 se registra expresamente.

### Suspensión y reanudación

Se suspende **P01–P06** si fallan E2/E3/E6, si la API o la BD no responden en
condiciones normales, o si un defecto crítico bloquea el flujo principal.
Reanudar exige re-verificar E2/E3/E6 y reintentar el caso suspendido **desde el
inicio**, registrando el corte en D-40. Una suspensión **no** computa como
aprobado ni como ejecutado. **P07 se rige por su propio momento controlado:**
su fallo (error no controlado, sin registro o sin recuperación) se registra
como caso reprobado/bloqueado de P07 y **no suspende** la batería P01–P06 ya
ejecutada con entorno arriba, pero sí deja la salida S1 incumplida (7/7).

### Salida (S1–S7)

- **S1.** Ejecución completa 7/7 —incluido P07 con su log en entorno aislado—,
  cada caso con fecha, entorno/build, entradas, resultado actual contra
  esperado y evidencia (OBJ2/D-12). «Bloqueado» ≠ aprobado: deja la salida
  incumplida.
- **S2.** Críticos OBJ2: **6/6 aprobados (100%)** (P01 autenticación, P02
  autorización, P06 catálogo, P03 creación+consulta, P04 conflicto, P05
  cancelación). Se reporta además la tasa total aprobados/ejecutados y el
  mínimo de ≥6 ejecutados (aquí: 7 planificados, P07 incluido en el conteo de
  ejecutados pero fuera de la tasa de críticos). Un crítico reprobado tras
  retest = salida incumplida aunque todo lo demás pase.
- **S3.** Defectos: **0 críticos abiertos** al cierre. «Crítico» (operacionalización
  de D-26 HD2): impide la función del caso, confirma un solape/duplicidad,
  concede acceso a un rol indebido, pierde/borra una cita o falsea su estado,
  o (en P07) deja la API caída sin error controlado ni recuperación. Todo
  defecto (crítico o no) se registra en D-40 con severidad; un no crítico
  abierto se lista con su HU afectada y esa HU queda no verificada en esa parte.
- **S4.** Alcance HD2/HD3 por HU con los conteos vigentes (Directa 7 / Parcial 6
  / Sin 32): Directa solo evidenciada si su caso primario aprueba sin defecto
  crítico asociado; Parcial exige además su verificación complementaria
  registrada; Sin caso directo solo cuenta por su verificación proporcional
  registrada contra el criterio. Defecto crítico abierto en una HU ⇒ no Done
  (HD2/HD3, D-26 §5.1).
- **S5.** Condición de release R2 (D-26 §5.3): cerrar el release exige D-40
  ejecutado y reportado. Cumplir S1–S4 describe la batería; **no** declara el
  release cerrado ni mueve el Done estricto de D-27 (0 hoy) sin la
  reclasificación con evidencia y DEC que corresponda.
- **S6.** Evidencia indexada: cada caso aprobado referencia su evidencia de
  D-40 archivada por código Pxx (el literal de la Tabla 17: «Captura / log por
  adjuntar» P01–P06, «Log por adjuntar» P07). Sin evidencia, no cuenta como
  aprobado (cautela P[227]/P[198]).
- **S7.** Las excepciones HU-44/HU-45 permanecen intactas aunque S1–S3 se
  cumplan (§9).

## 9. Tratamiento de HU-44/HU-45 (excepciones únicas, D-26 §8)

HU-44 (recomendación dentro del presupuesto) y HU-45 (fallback con derivación a
asesoría) son las únicas excepciones declaradas (D-26 §8, DEC-037/DEC-041):
no cuentan como entregadas en D-27 y **ningún P01–P07 las cubre**. (a) La
batería puede cumplir S1–S3 con HU-44/HU-45 todavía no-Done/parciales, y el
reporte de D-40 debe seguir mostrándolas como excepción. (b) Si D-40 ejercita
su verificación proporcional (#25 chat) y observa el filo (recomendar fuera de
presupuesto; derivación que no ocurre en todos los temas), registra
defecto/HU no verificada en esa rama — no una aprobación de caso, porque no hay
caso. (c) Solo la corrección + reverificación, o la reformulación del criterio
en refinamiento con DEC nueva (D-26 §8), retira la excepción. Este plan no
promete recomendación garantizada dentro del presupuesto (límites D-37/DEC-063).

## 10. Relación con D-40: evidencia por caso

D-40 registrará por fila: código P, fecha, entorno/build, rol ejecutor,
entradas/datos usados sin secretos, resultado actual, veredicto
(aprobado/reprobado/bloqueado), defecto asociado si lo hay, y referencia de
evidencia. Además registrará, separadas de los veredictos P, las verificaciones
proporcionales de las HU Parcial/Sin caso directo que ejecute. D-39 no ejecuta,
no captura y no afirma resultado alguno: **D-40 sigue `falta` tras cerrar D-39**
(su dependencia queda satisfecha, su ejecución pendiente).

| Caso | Evidencia prevista en D-40 (literal Tabla 17) |
|---|---|
| P01 | «Captura / log por adjuntar»: ingreso con acceso según rol observable, sin contraseñas |
| P02 | «Captura / log por adjuntar»: rechazos 403 cliente→admin y asesor→catálogo/usuarios |
| P03 | «Captura / log por adjuntar»: registro creado (201/pendiente) + confirmación en interfaz y consulta posterior |
| P04 | «Captura / log por adjuntar»: segundo intento 409 + una sola cita vigente en la franja |
| P05 | «Captura / log por adjuntar»: mismo id con estado actualizado a cancelada en BD tras cancelar |
| P06 | «Captura / log por adjuntar»: listado por categoría coherente con la BD consultada |
| P07 | «Log por adjuntar»: error controlado y registrado con BD detenida (entorno aislado) + recuperación verificada |

## 11. Riesgos y limitaciones del plan

Cobertura directa baja y declarada (7/45; 32 HU por verificación proporcional
fuera de la tasa OBJ2); P07 huérfano hacia atrás (sin HU: escenario de
resiliencia sin endpoint de error definido en D-34 — el detalle se completa
con lo observado en D-40); huecos del contrato D-34 §11 (sin detalle por id
para HU-18, sin edición/borrado de usuarios, rutas heredadas del chat); datos
demo y limpieza pendientes de D-63. La T[22] de §4.5 ya no alimenta ningún caso.

## 12. Anexo: checklist de preparación de D-40 (copiable)

- [ ] E1 Este plan `hecho` y revisado; matriz sin blancos.
- [ ] E2 Entorno D-38 §5 arriba **para P01–P06**; `db:verify` sin error; puertos y CORS registrados (build/rama/HEAD real). Entorno aislado de P07 preparado por separado.
- [ ] E3 Cuentas demo por rol identificadas sin transcribir secretos; catálogo/tipos sembrados; franja libre y ocupada identificables.
- [ ] E4 Los 7 casos con precondiciones/datos/pasos completos (sin «a completar en D-40» abiertos) y fechados; endpoint representativo y aislamiento de P07 cerrados.
- [ ] E5 Categorías y críticos P01–P06 congelados (cambio = DEC previa).
- [ ] E6 Smoke P01–P06: login demo válido y `GET /api/productos` 200 (no aplica a P07).
- [ ] E7 Rol ejecutor registrado por caso (Sebastian A. ejecuta; Juan corrige; Sebastian F. supervisa).
- [ ] Por caso (registrar en D-40): código P · fecha · entorno/build · rol ejecutor · entradas sin secretos · resultado actual · veredicto · defecto asociado · referencia de evidencia.
- [ ] Verificaciones proporcionales de HU Parcial/Sin caso directo registradas por separado.
- [ ] HU-44/HU-45 mostradas como excepción aunque la batería cumpla (§9).
