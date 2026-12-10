# D-39 — Plan de pruebas

| Campo | Valor |
|---|---|
| Entregable | D-39 — Plan de pruebas (Proyecto Integrador 02423) |
| Responsables | Sebastian F. (titular), Juan (apoyo) |
| Fuentes | Tabla 17 (matriz de pruebas del informe Grupo 10, vía D-30 §B.3 T[22]); D-20 (45 HU); D-34 (29 operaciones); D-26 (HD2/HD3, R1/R2, excepciones); D-12 (OBJ2); D-38 (entorno); D-33 (esquema/seeds) |
| Destino | `entregables/D-39-plan-de-pruebas/` |
| **Nota de control** | **Plan sin ejecuciones: ningún resultado de D-40 se afirma en este documento.** Los estados literales de la Tabla 17 son «Por verificar…» y se conservan tal cual. |

> **Estado de la corrida de depósito (2026-12-10):** el XLSX canónico
> `D-39-plan-de-pruebas.xlsx` (hojas Matriz_HU, Casos_P, Resumen con fórmulas
> COUNTIF/COUNTIFS y Metodologia) se generó desde el inventario de §6 y se
> verificó reabriéndolo (45 HU sin blancos, 59 fórmulas vivas, cero conteos
> tecleados, reconteo 7/8/30 coincidente) tras una primera corrida en la que el
> shell denegó los scripts Python arbitrarios. Precedencia anti-divergencia: el
> XLSX manda en matriz/conteos y este MD en casos/criterios; toda divergencia
> se resuelve regenerando desde §6/inventario, nunca editando un archivo contra
> el otro.

## 1. Objeto, alcance y fuera de alcance

**Dentro:** la batería cerrada de casos P01–P07 de la Tabla 17 (§5), la matriz
de trazabilidad HU↔caso de las 45 historias de D-20 (§6–§7), los criterios de
entrada, suspensión/reanudación y salida que gobernarán la ejecución en D-40
(§8), el tratamiento de las excepciones HU-44/HU-45 (§9) y la evidencia prevista
por caso para D-40 (§10).

**Fuera:** la ejecución misma y sus resultados (D-40); OBJ1 (tiempo de registro
≥30%) y OBJ3 (≤3 s y usabilidad ≥4/5) de D-12, que no tienen caso en la Tabla 17
y no se miden en esta batería; la corroboración general de seguridad (D-42;
aquí solo se cubre el control de roles P02/HD4); los casos del asistente IA
(D-50/D-54); el despliegue a producción; y cualquier caso nuevo P08+ (DEC-065).

## 2. Fuentes e inspección de la rama preexistente `feat/D-39-plan-de-pruebas`

| Fuente | Uso en este plan |
|---|---|
| `_fuentes/D-39-extraccion-tabla17.md` | Transcripción literal de la matriz de pruebas (D-30 §B.3 T[22], P[225]–P[227]) y salvedad sobre caption/códigos |
| D-20 XLSX «Product Backlog» (vía extracción directa de D-21, líneas 13–63) | 45 HU: ID, módulo, prioridad, criterio de aceptación literal y estado en código |
| D-34 `D-34-especificacion-api-rest.md` §§2.1, 3, 4–9, 10, 11 | Mapa de 29 endpoints, códigos de error, huecos declarados (sin detalle por id, sin edición de usuarios, roles heredados del chat) |
| D-26 acuerdo DoR/DoD §§5.1 (HD2 línea 60, HD3 línea 61), 5.3 (R1/R2 líneas 79–80), 8 (líneas 100–107), 9 (línea 113) | Verificación proporcional HD2, defecto crítico, condición de release R2, excepciones HU-44/HU-45 |
| D-12 objetivos (OE2, línea 18; matriz línea 26) | OBJ2: ≥6 casos de funciones prioritarias, 100% de críticos aprobados, evidencia «Plan de pruebas, capturas y logs» |
| D-38 guía de instalación §§4.4/5 y D-33 manifiesto | Entorno local, `servitec_test`, `npm run db:verify`, esquema V1–V4 y seeds R01–R04 |

### 2.1 Resultado medido de la inspección de `feat/D-39-plan-de-pruebas` (solo lectura)

- `git log -1 feat/D-39-plan-de-pruebas` → `a96b4270144b6ec5c46fd1a2b362e488ced648bb`,
  2026-12-09 23:46:51 −0500, «docs: cierra la especificación de api (D-34) como
  entrega final»; idéntico en `origin/feat/D-39-plan-de-pruebas`.
- `git log --oneline main..feat/D-39-plan-de-pruebas` → **vacío**: la rama es
  ancestro de `main` (su HEAD es el merge-base; 0 commits por delante).
- `git log -1 --stat` sobre ese HEAD: 10 archivos de regeneración del cierre de
  D-34 (JSON, fichas, README, index); en la carpeta D-39 solo cambió la ficha
  generada. `git diff --stat main feat/D-39-plan-de-pruebas` confirma que todo
  el diff es `main` por delante (122 archivos), sin trabajo propio de D-39.
- Denegaciones literales durante la medición: `git rev-parse …` y
  `git merge-base …` → «Permission denied: shell» (sustituidas por `git log`,
  que sí midió hash, fecha y ancestro).

**Veredicto (único, DEC-068 cláusula B): ignorada.** La rama no contiene ningún
plan de pruebas aprovechable: es un ancestro de `main` cuyo HEAD es el cierre
de D-34. Este plan se construyó solo desde `main`. Sin merge, checkout ni copia.

## 3. Tabla 17 literal y asignación de códigos

Transcripción completa en `_fuentes/D-39-extraccion-tabla17.md`. Resumen: la
matriz consultada (D-30 T[22]) tiene 1 encabezado + 7 filas × 3 columnas
(nombre, resultado esperado, estado documental), **sin rótulo «Tabla 17» ni
códigos P01–P07 en la transcripción** (D-30 línea 99: la fuente no numera ni
titula las tablas del capítulo 4), y va precedida de la cautela de P[227]
(«sin reportes de ejecución no debe afirmarse que todos los escenarios
aprobaron; la matriz siguiente se propone para la sustentación»). El barrido
directo del DOCX quedó pendiente en esta corrida (shell denegó los scripts
Python; ver la extracción). Los códigos **P01–P07 se asignan por orden de fila**
(DEC-065) y el rótulo «Tabla 17» se conserva como remisión del repo (JSON/D-26).
Si el barrido mostrara caption o códigos literales, mandarían sobre esta
asignación.

| Código | Nombre (literal) | Resultado esperado (literal) | Estado documental (literal) |
|---|---|---|---|
| P01 | Login de usuario | Ingreso válido y rechazo de credenciales incorrectas | Por verificar con logs |
| P02 | Control de roles | Cliente sin acceso a rutas de administrador | Por verificar |
| P03 | Catálogo | Consulta de productos y categorías | Pantalla evidenciada; API por verificar |
| P04 | Registro de cita | Guardar y consultar una cita | Captura de cita; persistencia por verificar |
| P05 | Cruce de horarios | Bloquear citas solapadas | Por verificar |
| P06 | Cancelación | Cambiar estado de cita consistentemente | Por verificar |
| P07 | Migraciones | Aplicación de V1–V4 y seeds | Por verificar con ejecución |

## 4. Definiciones: cobertura y caso crítico (vocabulario cerrado)

Una categoría por HU (el conteo de §6 suma 45); una HU puede vincularse a varios
casos en la columna «vinculados», pero su **primario** define la categoría; P07
nunca da cobertura a una HU.

- **Directa:** el resultado esperado literal de la fila de la Tabla 17 es el
  observable central del criterio de aceptación de la HU. La aprobación del caso
  primario en D-40 aporta la evidencia HD2 del alcance principal de la HU.
  Directas (7): HU-01 (P01), HU-02 (P03), HU-03 (P04), HU-05 (P06), HU-07 (P05),
  HU-12 (P02), HU-16 (P03).
- **Parcial:** el caso ejercita una subparte (prerrequisito, consecuencia o
  rama) de la HU, pero **no basta** para verificar su criterio completo; HD2
  exige además la verificación complementaria registrada (columna J del XLSX /
  §7 de este MD). Parciales (8): HU-04 (P04), HU-10 (P01), HU-11 (P01),
  HU-17 (P03), HU-25 (P05 primario; P04 secundario), HU-30 (P04+P06),
  HU-35 (P06, solo rama cancelada), HU-38 (P02).
- **Sin caso directo:** ningún P01–P07 tiene por objeto esa HU; se verifica de
  forma proporcional contra su criterio y endpoint de D-34 (o se registra
  «sin operación dedicada» cuando D-34 no declara endpoint). No implica que la
  HU sea abstracta o no probada en absoluto, sino que **no está cubierta por la
  batería cerrada**. Son 30 (lista en §7).
- **Crítico OBJ2 (DEC-067):** P01 autenticación (ingreso/rechazo), P02
  autorización por roles, P03 listado de catálogo, P04 creación + consulta de
  citas (dos subcheques: guardar y consultar), P05 rechazo de horario ocupado y
  P06 cancelación. P07 (entorno) **no computa** en la tasa OBJ2, pero es
  **bloqueante de entrada**: si migraciones/seeds fallan, la batería se suspende.

## 5. Detalle de casos P01–P07

**Regla de oro:** todo lo no escrito en la Tabla 17 se rotula «No consta en
Tabla 17 → a completar en D-40 antes de ejecutar» (datos y valores concretos) o
como **derivación declarada** desde el criterio HU (D-20) y el endpoint de
D-34, limitada a operación + comprobación observable con datos relacionales
(«franja libre verificada en ejecución», «cita creada en P04»): nunca fechas,
horarios ni credenciales inventados, y **ninguna contraseña se transcribe** en
este plan (las cuentas demo se identifican por rol/correo en el registro de
D-40, según AGENTS.md). Plantilla por caso: código · nombre · resultado ·
estado · objetivo (derivación mínima rotulada) · HU directas/parciales ·
crítico · tipo · endpoint(s) · precondiciones · datos · pasos · resultado
observable exigible · evidencia prevista (D-40) · postcondiciones/limpieza.

### P01 — Login de usuario · Crítico OBJ2: Sí (autenticación)

- **Literal:** resultado «Ingreso válido y rechazo de credenciales incorrectas»;
  estado «Por verificar con logs». HU directa HU-01; parciales HU-10, HU-11.
- **Objetivo (derivación):** comprobar HU-01 («Acceso válido; credenciales
  incorrectas denegadas»).
- **Endpoint (derivación D-34):** #2 `POST /api/auth/login` → 200 con JWT;
  credencial incorrecta → 401 «Credenciales inválidas» (§2.1); cuenta inactiva
  → 403 (§4.2).
- **Precondiciones:** entorno E2 cumplido; cuenta cliente demo existente
  (semillas D-33), identificada por rol/correo en D-40 sin transcribir su
  contraseña. **Datos:** la credencial válida de esa cuenta y una credencial
  incorrecta para esa misma cuenta, *a completar en D-40*.
- **Pasos derivados:** (1) iniciar sesión con la cuenta cliente demo válida →
  ingreso y sesión iniciada; (2) iniciar sesión con credencial incorrecta para
  esa misma cuenta → rechazo.
- **Observable exigible:** ingreso en (1); rechazo 401 en (2). **Evidencia
  prevista (D-40):** captura/log del ingreso válido y de la respuesta 401, sin
  contraseñas. **Postcondición:** sesión limpiable; sin efectos persistentes.

### P02 — Control de roles · Crítico OBJ2: Sí (autorización)

- **Literal:** resultado «Cliente sin acceso a rutas de administrador»; estado
  «Por verificar». HU directa HU-12; parcial HU-38.
- **Objetivo (derivación):** comprobar el observable central de HU-12 («Cliente
  no entra al panel admin; asesor no entra a Catálogo ni Usuarios») y, con
  alcance HD4, solo el comportamiento por rol, sin corroboración general de
  seguridad (D-42).
- **Endpoints (derivación D-34):** rutas ADMIN — #5 `GET /api/productos/admin`,
  #19 `GET /api/user`, #21 `GET /api/user/clientesPorCorreo/{texto}`,
  #22 `POST /api/user/asesores` → 403 «Acceso denegado» para rol no autorizado
  (§2.1). El acceso positivo de ADMIN es complementario, no literal de la fila.
- **Precondiciones:** cuenta cliente autenticada (P01) y cuenta asesor
  identificada por rol en D-40.
- **Pasos derivados:** (1) con sesión cliente, intentar una ruta de
  administrador → acceso denegado; (2) derivación HU-12: con sesión asesor,
  intentar Catálogo/Usuarios → acceso denegado.
- **Observable exigible:** denegación 403 en ambos intentos. **Evidencia
  prevista:** capturas/respuestas 403 de (1) y (2). **Postcondición:** ninguna
  (solo intentos de lectura/denegación; sin altas).

### P03 — Catálogo · Crítico OBJ2: Sí (listado de catálogo)

- **Literal:** resultado «Consulta de productos y categorías»; estado «Pantalla
  evidenciada; API por verificar». HU directas HU-02, HU-16; parcial HU-17.
- **Objetivo (derivación):** comprobar HU-16 («El listado muestra los productos
  publicados») y HU-02 («Listado coincide con categoría y subcategoría»); HU-17
  (orden por precio) queda como subchequeo parcial con `sort=price`.
- **Endpoints (derivación D-34):** #3 `GET /api/categorias` y #4
  `GET /api/productos` (filtros `categoria`/`subcategoria` expresables) → 200;
  paginación inválida → 400.
- **Precondiciones:** catálogo sembrado (P07/E3); categoría verificada en
  ejecución. **Datos:** una categoría/subcategoría existente en la siembra
  *a completar en D-40 con el valor observado*.
- **Pasos derivados:** (1) consultar categorías → árbol devuelto; (2) consultar
  el listado de productos → productos publicados; (3) consultar con un filtro
  de categoría/subcategoría → solo coincidencias; (4) subchequeo HU-17
  (parcial): ordenar por precio y comprobar el orden sobre lo devuelto.
- **Observable exigible:** contenido de (1)–(3) coherente con la siembra y
  (4) ordenado. **Evidencia prevista:** respuestas GET (contenido) y captura de
  pantalla del listado. **Postcondición:** ninguna (solo lecturas).

### P04 — Registro de cita · Crítico OBJ2: Sí (creación + consulta)

- **Literal:** resultado «Guardar y consultar una cita»; estado «Captura de
  cita; persistencia por verificar». HU directa HU-03; parciales HU-04, HU-30 y
  HU-25 (secundaria). **Dos subcheques, sin códigos nuevos:** P04a guardar,
  P04b consultar (no cambia el conteo de 7 casos).
- **Objetivo (derivación):** comprobar HU-03 («Cita creada con horario
  disponible») en sus dos observables: la cita se guarda y puede consultarse.
- **Endpoints (derivación D-34):** prerrequisito #10 `GET
  /api/cita/disponibilidad` (franja libre verificada en ejecución); P04a #13
  `POST /api/cita/agregarCita` → 201, estado `pendiente`; P04b consulta según
  rol: #12 `GET /api/cita` (ADMIN/ASESOR) o las citas devueltas al cliente.
- **Precondiciones:** cliente autenticado (P01); una franja libre identificada
  en ejecución. **Datos:** franja libre verificada y datos de la cita *a
  completar en D-40* (sin inventar fechas/horarios en este plan).
- **Pasos derivados:** (1) con sesión cliente, consultar disponibilidad y
  elegir una franja libre; (2) registrar la cita en esa franja → creada; (3)
  consultar las citas del cliente → la cita creada aparece (id/estado
  `pendiente` observables). La «cita creada en P04» es el dato relacional que
  reutilizan P05 y P06.
- **Observable exigible:** 201 con la cita creada y su (re)aparición en la
  consulta. **Evidencia prevista:** respuesta de creación (sin secretos) y
  captura/respuesta de la consulta posterior. **Postcondición:** la cita queda
  para P06 o se limpia según lo registrado en D-40.

### P05 — Cruce de horarios · Crítico OBJ2: Sí (rechazo de horario ocupado)

- **Literal:** resultado «Bloquear citas solapadas»; estado «Por verificar».
  HU directa HU-07; parcial HU-25 (solo franjas sin cita confirmada).
- **Objetivo (derivación):** comprobar HU-07 («Dos citas incompatibles no se
  confirman») y el literal OBJ2 «rechazo de horario ocupado».
- **Endpoint (derivación D-34):** segundo #13 `POST /api/cita/agregarCita`
  sobre la misma franja ocupada → 409 «El horario ya está ocupado» (D-34 §6.5).
- **Precondiciones:** una franja ocupada identificable: la cita creada en P04 o
  una preexistente identificada en D-40.
- **Pasos derivados:** (1) intentar registrar una segunda cita en la misma
  franja ocupada → rechazo; (2) comprobar que solo queda una cita vigente en
  esa franja.
- **Observable exigible:** 409 en (1) y unicidad en (2). **Evidencia prevista:**
  respuesta 409 y consulta que muestra una sola franja vigente.
  **Postcondición:** la cita ocupante permanece intacta.

### P06 — Cancelación · Crítico OBJ2: Sí (cancelación)

- **Literal:** resultado «Cambiar estado de cita consistentemente»; estado
  «Por verificar». HU directa HU-05; parciales HU-30 (estado visible tras
  cancelar) y HU-35 (solo la rama cancelada).
- **Objetivo (derivación):** comprobar HU-05 («Estado cambiado sin borrar su
  trazabilidad»).
- **Endpoints (derivación D-34):** #16 `POST /api/cita/cancelarCita` → 200;
  cita ya cancelada → 409 (§2.1); #12 `GET /api/cita` / consulta del cliente
  para re-consultar el mismo id.
- **Precondiciones:** una cita cancelable identificable (la creada en P04 o una
  identificada en D-40 en estado válido para cancelar).
- **Pasos derivados:** (1) cancelar la cita → cambio de estado aceptado; (2)
  re-consultar el **mismo id** → sigue presente con estado cancelada (sin
  borrado); (3) subchequeo de consistencia: repetir la cancelación → 409.
- **Observable exigible:** transición aceptada y estado cancelada persistente
  en el mismo registro. **Evidencia prevista:** respuestas de cancelar y de la
  re-consulta del mismo id. **Postcondición:** la cita permanece cancelada
  (trazabilidad), no se recrea.

### P07 — Migraciones · Crítico OBJ2: No (bloqueante de entrada)

- **Literal:** resultado «Aplicación de V1–V4 y seeds»; estado «Por verificar
  con ejecución». **Sin HU asignadas:** huérfano declarado de trazabilidad
  hacia atrás (su soporte es de entorno: D-33/D-38).
- **Objetivo (derivación de entorno):** comprobar que el esquema V1–V4 y las
  semillas R01–R04 (D-33) están aplicados antes de cualquier otra verificación.
- **Verificación (derivación D-38 §5):** `npm run db:verify` + `GET
  /api/productos` 200 como sonda de que la siembra es legible por la API. Este
  plan solo dice «verificar estado»: prohibido `db:reset` salvo autorización
  registrada en D-40.
- **Pasos derivados:** (1) aplicar/verificar V1–V4 y seeds según D-38;
  (2) comprobar el historial Flyway / volumen de siembra (conteos observables) y
  la sonda HTTP (3).
- **Evidencia prevista:** salida de la verificación de migraciones/seeds y
  conteos legibles por la API. **Bloqueante:** si P07 falla, rigen E3/E6 y la
  suspensión (§8); no computa en la tasa OBJ2.

**Tipo (los siete):** «funcional — derivación; modo (manual UI/API/automatizado):
a completar en D-40» — no se fija en este plan porque la Tabla 17 no lo escribe.

## 6. Matriz de trazabilidad (resumen)

Conteos verificados por reconteo independiente sobre las 45 filas del anexo
(devengados de D-20 + D-34 según §3.5 de la spec; el XLSX canónico con
fórmulas COUNTIF/COUNTIFS, ver la nota de control):

- Total HU: **45**. Cobertura: **Directa 7 · Parcial 8 · Sin caso directo 30**.
- Por módulo (Autenticación 9: 2/2/5 · Catálogo 10: 2/1/7 · Citas 12: 3/3/6 ·
  Notificaciones 4: 0/1/3 · Panel 3: 0/1/2 · Asistente 7: 0/0/7).
- Por caso (directas + parciales vinculadas): P01 1+2 · P02 1+1 · P03 2+1 ·
  P04 1+3 (incl. HU-25 secundaria) · P05 1+1 · P06 1+2 · P07 0+0.
- Críticos OBJ2: **6** (P01–P06). P07: 0 HU.

### 6.1 Vista inversa por caso

| Caso | HU directas | HU parciales vinculadas |
|---|---|---|
| P01 Login | HU-01 | HU-10, HU-11 |
| P02 Control de roles | HU-12 | HU-38 |
| P03 Catálogo | HU-02, HU-16 | HU-17 |
| P04 Registro de cita | HU-03 | HU-04, HU-30, HU-25 (secundaria) |
| P05 Cruce de horarios | HU-07 | HU-25 (primaria) |
| P06 Cancelación | HU-05 | HU-30, HU-35 (solo rama cancelada) |
| P07 Migraciones | — | — (entorno; bloqueante de entrada) |

### 6.2 Anexo condensado de las 45 HU (mismo inventario que alimentará Matriz_HU)

Los criterios literales completos viven en D-20/D-21 y, cuando se genere, en
Matriz_HU (prevalente para la matriz); aquí se condensan HU | primario |
cobertura | endpoint(s) D-34. «—» = sin operación dedicada declarada en D-34.

| HU | Caso primario | Cobertura | Endpoint(s) D-34 |
|---|---|---|---|
| HU-01 | P01 | Directa | #2 POST /api/auth/login (200/401) |
| HU-02 | P03 | Directa | #4 GET /api/productos (filtros categoria/subcategoria) |
| HU-03 | P04 | Directa | #13 POST /api/cita/agregarCita (201 pendiente) |
| HU-04 | P04 | Parcial | #12 GET /api/cita (alcance por rol) |
| HU-05 | P06 | Directa | #16 POST /api/cita/cancelarCita (200/409) |
| HU-06 | — | Sin caso directo | #6–8 CRUD admin validado |
| HU-07 | P05 | Directa | #13 segundo POST misma franja → 409 (D-34 §6.5) |
| HU-08 | — | Sin caso directo | #1 POST /api/auth/register (409 duplicado) |
| HU-09 | — | Sin caso directo | — (logout: acción de front, D-34 §2/§10) |
| HU-10 | P01 | Parcial | #18 GET /api/user/myInfo |
| HU-11 | P01 | Parcial | §2.1: 401 limpia token (interceptor) |
| HU-12 | P02 | Directa | Rutas ADMIN #5,#19,#21,#22 → 403 |
| HU-13 | — | Sin caso directo | #19 GET /api/user (ADMIN) |
| HU-14 | — | Sin caso directo | #21 GET /api/user/clientesPorCorreo/{texto} |
| HU-15 | — | Sin caso directo | #22 POST /api/user/asesores + login/agenda |
| HU-16 | P03 | Directa | #4 GET /api/productos |
| HU-17 | P03 | Parcial | #4 orden por precio (subchequeo) |
| HU-18 | — | Sin caso directo | — sin endpoint dedicado (ficha front desde el listado, D-34 §§5.4/11.1) |
| HU-19 | — | Sin caso directo | #5 incluye stock 0 |
| HU-20 | — | Sin caso directo | #6 POST /api/productos |
| HU-21 | — | Sin caso directo | #7 PUT /api/productos/{id} |
| HU-22 | — | Sin caso directo | #8 DELETE + confirmación UI sin captura |
| HU-23 | — | Sin caso directo | #5 filtros cat/subcat; filtro por texto consta en D-20, no en D-34 (discrepancia declarada) |
| HU-24 | — | Sin caso directo | #9 GET /api/cita/tipoCita |
| HU-25 | P05 (P04 sec.) | Parcial | #10 GET /api/cita/disponibilidad (+#11 semana: HU-26) |
| HU-26 | — | Sin caso directo | #11 disponibilidadSemana |
| HU-27 | — | Sin caso directo | #14 POST /api/cita/agregarCitaAdmin (solo admin) |
| HU-28 | — | Sin caso directo | #15 aprobarCita |
| HU-29 | — | Sin caso directo | #17 completarCita + observación obligatoria (§6.7) |
| HU-30 | P04 | Parcial | #12 GET /api/cita estados / #18 myInfo (+P06 estado tras cancelar) |
| HU-31 | — | Sin caso directo | #12 GET /api/cita (filtros asesor/cliente/estado) |
| HU-32 | — | Sin caso directo | #23 GET /api/notificaciones + contador |
| HU-33 | — | Sin caso directo | #24 leer una |
| HU-34 | — | Sin caso directo | #24 leer todas |
| HU-35 | P06 | Parcial | #15/#16 + #23 notificación (solo rama cancelada en P06) |
| HU-36 | — | Sin caso directo | — sin operación dedicada (agregación dashboard front; datos #5/#12) |
| HU-37 | — | Sin caso directo | — sin operación dedicada (dashboard/catálogo stock 0/≤3) |
| HU-38 | P02 | Parcial | — vista asesor solo citas (parcial P02) |
| HU-39 | — | Sin caso directo | #25 POST /api/chat/mensaje |
| HU-40 | — | Sin caso directo | #25 ChatService (temas frecuentes) |
| HU-41 | — | Sin caso directo | #26 GET /api/chat/historial |
| HU-42 | — | Sin caso directo | #27 DELETE historial |
| HU-43 | — | Sin caso directo | #25 campo recomendaciones (RespuestaChatDto) |
| HU-44 | — | Sin caso directo | #25 recomendar + presupuesto (excepción §9) |
| HU-45 | — | Sin caso directo | #25 fallback local (excepción §9) |

## 7. HU sin caso directo: verificación proporcional y riesgo residual

Las 30 HU «Sin caso directo» (HU-06, 08, 09, 13, 14, 15, 18, 19, 20, 21, 22, 23,
24, 26, 27, 28, 29, 31, 32, 33, 34, 36, 37, 39, 40, 41, 42, 43, 44, 45) no se
cubren creando casos P08+: conforme a HD2 (D-26 §5.1), cada una se verifica en
D-40 contra su criterio literal usando el endpoint de §6.2 (o registrando «sin
operación dedicada» para HU-09, HU-18, HU-36, HU-37), con resultado registrado
separado del veredicto de los casos P. Riesgo residual declarado: la cobertura
directa de la batería es baja (7/45) y las verificaciones proporcionales NO
forman parte de la tasa OBJ2; HU-18 carece de endpoint dedicado (D-34 §11.1) y
el dashboard (HU-36/HU-37) agrega en el front sin operación propia; el filtro
por texto de HU-23 consta en D-20 pero no en el contrato D-34. Ninguno de estos
huecos se disimula inventando casos.

## 8. Criterios de entrada, suspensión y salida

### Entrada (E1–E7) — todos deben cumplirse antes de la primera ejecución

- **E1.** Este plan vigente (D-39 `hecho` en el JSON, con revisión cruzada
  registrada) y la matriz sin blancos de HU ni de casos.
- **E2.** Entorno según D-38 §5: base migrada, `db:verify` sin error registrado,
  API en :8080 (`GET /api/productos` 200), front :5173 y admin :5174 arriba, CORS
  coherente. Se registra build/rama/HEAD realmente ejecutado (referencia
  auditada: monorepo `main@33a17d8…`, D-36/D-34; si difiere, se anota el real).
- **E3.** Datos demo por rol (cuentas cliente/asesor/admin de las semillas
  D-33), catálogo y tipos sembrados, y al menos una franja libre y una ocupada
  identificables; P07 aprobado/verificado. Sin contraseñas en los textos: solo
  roles/cuentas registrados en D-40.
- **E4.** Casos completados antes de correr: cada Pxx con precondiciones, datos
  y pasos de §5 sin huecos («a completar en D-40» cerrados y fechados antes de
  la primera ejecución).
- **E5.** Trazabilidad congelada: categorías y conjunto crítico P01–P06 de esta
  matriz/§4. Todo cambio exige DEC nueva antes de ejecutar.
- **E6.** Smoke previo: login demo válido y `GET /api/productos` responden. Un
  fallo aquí es suspensión, no ejecución parcial.
- **E7.** Roles registrados por caso: ejecuta Sebastian A. (titular de la Fase 3
  en el plan; responsable de D-40), corrige Juan, supervisa Sebastian F. El rol
  ejecutor de cada fila de D-40 se registra expresamente.

### Suspensión y reanudación

Se suspende si fallan P07/E2/E3/E6, si la API o la BD no responden, o si un
defecto crítico bloquea el flujo principal. Reanudar exige re-verificar
E2/E3/E6 y reintentar el caso suspendido **desde el inicio**, registrando el
corte en D-40. Una suspensión **no** computa como aprobado ni como ejecutado.

### Salida (S1–S7)

- **S1.** Ejecución completa 7/7, cada caso con fecha, entorno/build, entradas,
  resultado actual contra esperado y evidencia (OBJ2/D-12). «Bloqueado» ≠
  aprobado: deja la salida incumplida.
- **S2.** Críticos OBJ2: **6/6 aprobados (100%)**. Se reporta además la tasa
  total aprobados/ejecutados y el mínimo de ≥6 ejecutados (aquí: 7 planificados).
  Un crítico reprobado tras retest = salida incumplida aunque todo lo demás pase.
- **S3.** Defectos: **0 críticos abiertos** al cierre. «Crítico» (operacionalización
  de D-26 HD2): impide la función del caso, confirma un solape, concede acceso a
  un rol indebido, pierde/borra una cita o falsea su estado. Todo defecto (crítico
  o no) se registra en D-40 con severidad; un no crítico abierto se lista con su
  HU afectada y esa HU queda no verificada en esa parte.
- **S4.** Alcance HD2/HD3 por HU: Directa solo evidenciada si su caso primario
  aprueba sin defecto crítico asociado; Parcial exige además su verificación
  complementaria registrada; Sin caso directo solo cuenta por su verificación
  proporcional registrada contra el criterio. Defecto crítico abierto en una
  HU ⇒ no Done (HD2/HD3, D-26 §5.1).
- **S5.** Condición de release R2 (D-26 §5.3): cerrar el release exige D-40
  ejecutado y reportado. Cumplir S1–S4 describe la batería; **no** declara el
  release cerrado ni mueve el Done estricto de D-27 (0 hoy) sin la
  reclasificación con evidencia y DEC que corresponda.
- **S6.** Evidencia indexada: cada caso aprobado referencia su evidencia de
  D-40 (captura, respuesta API, log o consulta) archivada por código Pxx. Sin
  evidencia, no cuenta como aprobado (cautela P[227]).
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

| Caso | Evidencia prevista en D-40 |
|---|---|
| P01 | Login válido + rechazo 401: captura/log sin contraseñas |
| P02 | Denegaciones 403 cliente→admin (+ asesor→catálogo/usuarios, derivación HU-12) |
| P03 | Contenido de listados/filtros GET + pantalla del listado |
| P04 | Cita creada (id, estado `pendiente`) + su consulta posterior |
| P05 | Segundo intento 409 «El horario ya está ocupado» + una sola franja vigente |
| P06 | Mismo id re-consultado en estado cancelada tras cancelar |
| P07 | Salida de verificación de migraciones/seeds + conteos legibles por la API |

## 11. Riesgos y limitaciones del plan

Cobertura directa baja y declarada (7/45; 30 HU por verificación proporcional
fuera de la tasa OBJ2); P07 huérfano hacia atrás (sin HU) aunque bloqueante de
entrada; huecos del contrato D-34 §11 (sin detalle por id para HU-18, sin
edición/borrado de usuarios, rutas heredadas del chat); datos demo y limpieza
pendientes de D-63; y la salvedad de §3 (caption/códigos de la Tabla 17
pendientes de confirmación por barrido directo del DOCX).

## 12. Anexo: checklist de preparación de D-40 (copiable)

- [ ] E1 Este plan `hecho` y revisado; matriz sin blancos.
- [ ] E2 Entorno D-38 §5 arriba; `db:verify` sin error; puertos y CORS registrados (build/rama/HEAD real).
- [ ] E3 Cuentas demo por rol identificadas sin transcribir secretos; catálogo/tipos sembrados; franja libre y ocupada identificables; P07 verificado.
- [ ] E4 Los 7 casos con precondiciones/datos/pasos completos (sin «a completar en D-40» abiertos) y fechados.
- [ ] E5 Categorías y críticos P01–P06 congelados (cambio = DEC previa).
- [ ] E6 Smoke: login demo válido y `GET /api/productos` 200.
- [ ] E7 Rol ejecutor registrado por caso (Sebastian A. ejecuta; Juan corrige; Sebastian F. supervisa).
- [ ] Por caso (registrar en D-40): código P · fecha · entorno/build · rol ejecutor · entradas sin secretos · resultado actual · veredicto · defecto asociado · referencia de evidencia.
- [ ] Verificaciones proporcionales de HU Parcial/Sin caso directo registradas por separado.
- [ ] HU-44/HU-45 mostradas como excepción aunque la batería cumpla (§9).
