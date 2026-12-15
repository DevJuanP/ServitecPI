# D-30 — Extracción del capítulo 4 del informe del Grupo 10

> **Aviso de procedencia histórica (añadido 2026-12-15).** Esta extracción conserva el texto literal del capítulo 4 de `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` y el contraste con el monorepo legado `../SERVITEC-Monorepo` en `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`. **No describe el estado actual del sistema**; el estado actual son los tres repositorios finales (`Fron-Servitec`, `Servitec-admin-front`, `Servitec-api`) documentados en `../D-30-arquitectura-monorepo.md` y en `../../docs/repos-finales.md` (auditoría 2026-12-15). Su cuerpo se conserva íntegro como trazabilidad histórica.

> **Insumo del entregable D-30 (Documento de arquitectura), bloque 3 · AT2.**
> Volcado literal del capítulo 4 de `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx`,
> más la lectura panel por panel de la infografía y el contraste de solo lectura con el
> monorepo hermano. Todo dato del documento `D-30-arquitectura-monorepo.md` que no salga de
> aquí no tiene cabida. Lo no constatado se marca «No consta en la fuente».

## §A. Metadatos y conteos

| Campo | Valor |
| --- | --- |
| Archivo fuente | `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` |
| SHA-256 del DOCX | `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68` |
| Tamaño | 6382814 bytes |
| Método | Python 3.10.11, `zipfile` (stdlib) + `xml.etree.ElementTree` sobre `word/document.xml`; sin instalar paquetes |
| Script | Ejecutado desde un archivo temporal de la propia carpeta D-30 y **eliminado antes del commit**: no se deposita |
| Documento completo | 276 párrafos (`<w:p>`) y 23 tablas (`<w:tbl>`) |
| Capítulo 4 | Encabezado en **P[211]** (`CAPÍTULO 4 — IMPLEMENTACIÓN TÉCNICA Y ESTADO ACTUAL DEL PROTOTIPO`); cierre antes del anexo P[238] (`ANEXO COMPLEMENTARIO — EVIDENCIAS VISUALES DEL SISTEMA`) |
| Conteo del capítulo 4 | **26 párrafos no vacíos** y **3 tablas** (T[20], T[21], T[22]) |
| Numeración | `P[i]` = índice del párrafo dentro del cuerpo del documento; `T[i]` = índice de tabla. Ambos 0-based y en orden de aparición. |

**Compuerta de la spec:** el capítulo 4 existe y contiene la tabla de rutas que declara el campo `donde` del JSON. Ver §B.3, tabla **T[20]**. No se activa ninguna condición de parada.

## §B. Capítulo 4 — volcado literal en orden de documento

### B.1 Epígrafes del capítulo 4

| Índice | Estilo OOXML | Texto literal |
| --- | --- | --- |
| P[211] | `716` | CAPÍTULO 4 — IMPLEMENTACIÓN TÉCNICA Y ESTADO ACTUAL DEL PROTOTIPO |
| P[213] | `717` | 4.1. Arquitectura integral del monorepositorio |
| P[218] | `717` | 4.2. Organización del backend |
| P[221] | `717` | 4.3. Portal público y panel administrativo |
| P[222] | `717` | 4.4. Base de datos, migraciones y entorno |
| P[225] | `717` | 4.5. Seguridad, pruebas y validación |
| P[228] | `717` | 4.6. Estado de los resultados y funciones futuras |
| P[230] | `717` | 4.7. Consideraciones financieras y ambientales |
| P[232] | `717` | 4.8. Recomendaciones para el cierre del proyecto |

Estilos `716` (encabezado de capítulo) y `717` (subepígrafe) son los identificadores de `pStyle` del propio DOCX; el capítulo no usa los estilos `Heading*` de Word.

### B.2 Texto literal de los párrafos (P[])

**[P211]** CAPÍTULO 4 — IMPLEMENTACIÓN TÉCNICA Y ESTADO ACTUAL DEL PROTOTIPO

**[P212]** Esta ampliación integra el Entregable N.º 2 con el informe técnico, el inventario de carpetas SERVITEC-Monorepo y las evidencias visuales. Se conserva la distinción entre componentes identificados, pantallas observadas y funcionalidades que todavía requieren pruebas o implementación. El inventario describe la estructura aportada, no equivale a una auditoría completa del código fuente.

**[P213]** 4.1. Arquitectura integral del monorepositorio

**[P214]** El sistema reúne tres aplicaciones: apps/front, sitio público React + Vite; apps/admin, panel de gestión React + Vite; y apps/api, servicio REST Java Spring Boot con Maven, JPA y componentes de seguridad. PostgreSQL aloja el modelo de persistencia, mientras db/migrations organiza los cambios SQL y tools/db-setup facilita la preparación del entorno mediante Node.js.

**[P216]** Figura 1. Infografía general del monorepositorio SERVITEC (material proporcionado por el equipo).

**[P217]** Flujo arquitectónico previsto: usuario o administrador → SPA React → API REST Spring Boot → servicios y repositorios JPA → PostgreSQL. La autorización utiliza una estructura preparada para JWT y roles; el funcionamiento efectivo de seguridad y conectividad debe corroborarse con pruebas.

**[P218]** 4.2. Organización del backend

**[P219]** Punto de entrada: ServitecApplication.java. Configuración: AppProperties, CorsConfig y SecurityConfig. Los controladores se distribuyen por dominio: Auth, Cita, Notificacion, Producto y User. Los DTO separan entradas y salidas; los servicios aplican reglas de negocio; los repositorios JPA administran persistencia; y GlobalExceptionHandler junto con ApiException centralizan errores.

**[P220]** Modelos identificados en el inventario: Caracteristica, Categoria, Cita, Notificacion, Producto, Rol, Subcategoria, TipoCita y Usuario. Se reportan nueve repositorios JPA. Para acceso y validación de tokens figuran JwtAuthoritiesConverter y TokenService. La configuración del proyecto se centraliza en application.yml.

**[P221]** 4.3. Portal público y panel administrativo

**[P222]** 4.4. Base de datos, migraciones y entorno

**[P223]** La carpeta db/migrations contiene V1__esquema_inicial.sql, V2__catalogo.sql, V3__citas.sql y V4__contacto_notificaciones.sql, además de cuatro scripts repetibles R__01_seed_roles.sql, R__02_seed_usuarios.sql, R__03_seed_catalogo.sql y R__04_seed_citas.sql. El contenido exacto de sus sentencias no está disponible en los materiales para comprobar índices, claves y restricciones.

**[P224]** El asistente Node.js de tools/db-setup agrupa index.mjs, config.mjs, env.mjs, flyway.mjs, generate-env.mjs, postgres.mjs y verify.mjs. Los archivos .env se deben conservar fuera del control de versiones cuando incluyan secretos; .env.example documenta la configuración sin credenciales.

**[P225]** 4.5. Seguridad, pruebas y validación

**[P226]** El inventario identifica SecurityConfig, CorsConfig, TokenService, AuthContext, ProtectedRoute y RoleRoute, que permiten diseñar un esquema de autenticación, autorización y restricciones por perfil. Debe comprobarse el vencimiento y firma de JWT, permisos de endpoints, validación de formularios, protección de datos personales, configuración CORS y manejo seguro de errores.

**[P227]** Se identificaron ApiIntegrationTest.java, BootstrapContextTest.java y P07DatabaseFailureTest.java. Los nombres confirman la presencia de archivos de prueba, pero sin reportes de ejecución no debe afirmarse que todos los escenarios aprobaron. La matriz siguiente se propone para la sustentación.

**[P228]** 4.6. Estado de los resultados y funciones futuras

**[P229]** La documentación gráfica muestra interfaz del catálogo, combos, inicio de sesión, registro y consulta de citas, acceso administrativo, dashboard, usuarios y listado de citas. Las secciones delivery y modalidades de pago aparecen como vistas informativas, pero se mantienen fuera del alcance transaccional de esta etapa. No se adjuntaron comprobantes de despliegue a producción ni de procesamiento real de pagos.

**[P230]** 4.7. Consideraciones financieras y ambientales

**[P231]** La viabilidad futura requiere presupuestar desarrollo, infraestructura, hosting, dominio, bases de datos, soporte, respaldo, seguridad, mantenimiento y eventuales integraciones con pagos y reparto. Como no se aportaron cotizaciones ni ventas históricas, no se presentan VPN, TIR o rentabilidad como cifras reales. Se recomienda considerar consumo energético, obsolescencia de equipos, embalajes, desplazamientos y gestión de residuos electrónicos; ignorar estos costos compromete la evaluación de sostenibilidad.

**[P232]** 4.8. Recomendaciones para el cierre del proyecto

**[P233]** • Agregar una matriz de trazabilidad entre cada objetivo SMART, requisito, prueba y evidencia.

**[P234]** • Adjuntar capturas de ejecución y resultados de las pruebas automáticas, API y persistencia PostgreSQL.

**[P235]** • Mantener pagos, reparto y facturación electrónica como fases posteriores hasta contar con integraciones verificables.

**[P236]** • Documentar instalación reproducible, versiones del stack, estructura SQL, endpoints y control de accesos.

**[P237]** • Completar mediciones de eficiencia, usabilidad y rendimiento antes de declarar el cumplimiento de metas SMART.

### B.3 Tablas del capítulo 4 (T[])

La fuente **no numera ni titula las tablas** del capítulo 4: ningún párrafo contiguo las encabeza con «Tabla N». Se identifican por su índice `T[]` y su fila de encabezado literal.

#### T[20] — Tabla de rutas del monorepositorio (la que cita el campo `donde` del JSON)

Filas: **6** (1 encabezado + 5 de datos) · Columnas: **3**

| Ruta principal | Tecnología | Responsabilidad |
| --- | --- | --- |
| apps/api | Java / Spring Boot / Maven | Servicios REST, lógica de negocio, JPA y seguridad |
| apps/front | React / Vite | Portal público: catálogo, servicios, citas y acceso de clientes |
| apps/admin | React / Vite | Panel de administración: dashboard, catálogo, citas y usuarios |
| db/migrations | SQL / Flyway (propuesto en estructura) | Versionamiento del esquema y carga de datos |
| tools/db-setup | Node.js | Configuración inicial, migraciones y validación del entorno |

#### T[21] — Módulos del portal público y del panel administrativo

Filas: **8** (1 encabezado + 7 de datos) · Columnas: **3**

| Módulo | Elementos aportados | Alcance sustentado |
| --- | --- | --- |
| Portal público | Home, productos, servicios, negocio, locales, sitemap | Pantallas y organización de interfaz |
| Acceso | login.jsx, register.jsx, login administrativo | Vistas de ingreso; autenticación por comprobar |
| Citas | FormularioCitas, CalendarioSemanal, FranjaPicker, MisCitas | Formulario, cita agendada y vista administrativa en capturas |
| Catálogo | Producto.jsx, productos.js, public/productos.json | Catálogo y combos visibles en capturas |
| Administración | Dashboard, catálogo, citas, usuarios, DataTable, Modal | Panel y tablas observables |
| Notificaciones | Header/Notificaciones, controladores y servicios backend | Componentes identificados; integración no validada |
| Delivery y pagos | Secciones públicas | Pantallas informativas; flujo transaccional pendiente |

#### T[22] — Matriz de pruebas propuesta

Filas: **8** (1 encabezado + 7 de datos) · Columnas: **3**

| Prueba propuesta | Resultado esperado | Estado documental |
| --- | --- | --- |
| Login de usuario | Ingreso válido y rechazo de credenciales incorrectas | Por verificar con logs |
| Control de roles | Cliente sin acceso a rutas de administrador | Por verificar |
| Catálogo | Consulta de productos y categorías | Pantalla evidenciada; API por verificar |
| Registro de cita | Guardar y consultar una cita | Captura de cita; persistencia por verificar |
| Cruce de horarios | Bloquear citas solapadas | Por verificar |
| Cancelación | Cambiar estado de cita consistentemente | Por verificar |
| Migraciones | Aplicación de V1–V4 y seeds | Por verificar con ejecución |

**Ubicación de T[20]:** entre P[217] (flujo arquitectónico previsto) y P[218] (4.2). Es la única tabla del capítulo con encabezado `Ruta principal | Tecnología | Responsabilidad`.

## §C. Lectura de la infografía, panel por panel

Fuente: `assets/servitec/01-arquitectura-monorepo.png` (leída a resolución nativa; 2.537.756 bytes).

| Panel / zona | Legible | Contenido registrado |
| --- | --- | --- |
| Título | Sí | «SERVITEC-Monorepo» · «Estructura del Proyecto» |
| Árbol izquierdo — raíz | Sí | `SERVITEC-Monorepo/` con `.env`, `.env.example`, `.gitignore`, `README.md`, `dev-env.ps1`, `dev-env.sh` |
| Árbol — `apps/api` | Sí | «(Backend Spring Boot)»: `mvnw/` (maven-wrapper.jar, maven-wrapper.properties), `mvnw`, `mvnw.cmd`, `pom.xml`, `README.md`, `run-backend.bat`; `src/main/java/com/servitec/` con `ServitecApplication.java`; paquetes `config/ (AppProperties, CorsConfig, SecurityConfig)`, `controller/ (Auth, Cita, Notificacion, Producto, User)`, `dto/ (auth/ cita/ notificacion/ producto/ user/)`, `exception/ (ApiException, GlobalExceptionHandler)`, `model/ (Caracteristica, Categoria, Cita, Notificacion, Producto, Rol, Subcategoria, TipoCita, Usuario)`, `repository/ (9 repositorios JPA)`, `security/ (JwtAuthoritiesConverter, TokenService)`, `service/ (Auth, Cita, CitaMapper, Notificacion, Producto, User)`; `main/resources/ (application.yml)`; `test/java/com/servitec/` con `ApiIntegrationTest.java`, `BootstrapContextTest.java`, `P07DatabaseFailureTest.java`, `resources/application-test.yml` |
| Árbol — `apps/front` | Sí | «(SPA Pública)»: `.env / .env.example`, `.planning/codebase/ (ARCHITECTURE, CONCERNS, CONVENTIONS, INTEGRATIONS, STACK, STRUCTURE, TESTING)`, `dist/ (build de producción)`, `public/productos.json`, `index.html`, `eslint.config.js`, `package.json`, `vite.config.js`; `src/` con `App.jsx / App.css`, `main.jsx / index.css`, `components/ (bot, footer, header, Producto)`, `pages/ (home, productos, servicios, citas, logReg, negocio, locales, mapSite, delivery, pago)`, `services/ (api.js, productos.js)` |
| Árbol — `apps/admin` | Sí | «(Panel de administración React)»: `.env / .env.example`, `.oxlintrc.json`, `dist/`, `public/ (favicon.svg, icons.svg)`, `index.html`, `package.json`, `vite.config.js`; `src/ (App, assets, auth, components, layouts, pages, services)` |
| Árbol — `db/migrations` | Sí | `README.md`, `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql` |
| Árbol — `tools/db-setup` | Sí | «(Script Node.js de setup)»: `.env / .env.example`, `index.mjs`, `flyway.mjs`, `generate-env.mjs`, `package.json`, `README.md`, `postgres.mjs`, `verify.mjs` (más `config.mjs`, `env.mjs` visibles en el mismo bloque) |
| «Arquitectura General del Proyecto» | Sí | Frontend (SPA Pública) **React + Vite** → **HTTP/REST** → Backend (API REST) **Spring Boot, JPA + Spring Security**, ejemplo `GET /api/productos` → **JDBC** → **PostgreSQL (Flyway)** |
| Bloque Frontend | Sí | Captura del sitio, menú (Inicio, Productos, Servicios, Negocio, Locales, Nosotros, Contacto) y bullets: catálogo de productos y servicios; registro e inicio de sesión; agendar citas (calendario); información del negocio y locales; ChatBot y notificaciones; páginas home, productos, servicios, citas, negocio, locales, delivery, pago |
| Bloque Backend | Sí | Ejemplo de respuesta JSON `GET /api/productos` (id, nombre, descripción, precio) y bullets: autenticación JWT; gestión de usuarios y roles; productos, categorías y subcategorías; citas y disponibilidad; notificaciones; seguridad y CORS; pruebas de integración |
| Bloque Base de Datos | Sí | «PostgreSQL (Flyway)»: migraciones SQL (V1–V4); datos iniciales (R__01–R__04); tablas usuarios, roles, productos, categorías, citas, notificaciones, etc. |
| «Panel de Administración» | Sí | React + Vite; menú Dashboard, Catálogo, Citas, Usuarios; métricas 25/18/12/5; tabla de citas recientes; bullets: dashboard con métricas, gestión de productos (catálogo), gestión de citas, gestión de usuarios y roles, componentes reutilizables (DataTable, Modal), rutas protegidas por rol |
| «Herramienta de Setup BD» | Sí | Node.js: `node src/index.mjs` con salida «Configurando base de datos… Ejecutando migraciones Flyway… Migraciones completadas, Datos iniciales insertados, Verificación completada»; bullets: configuración de entorno, ejecuta migraciones Flyway, inserta datos iniciales, verifica conexión y estructura |
| «Tecnologías Utilizadas» | Sí | Java 17+ / Spring Boot; React + Vite (Frontend y Admin); PostgreSQL (Flyway); Node.js (Setup BD); Maven (gestión de dependencias); Git (control de versiones); Vite (build frontend); Spring Security (JWT) |
| «Principales Funcionalidades» | Sí | Autenticación y autorización con roles; catálogo de productos y servicios; agendamiento de citas con calendario semanal; notificaciones al usuario; panel de administración; base de datos versionada con migraciones (Flyway); pruebas de integración (backend); arquitectura modular (monorepo); interfaz moderna y responsiva |
| Puertos | **No constan** | La infografía **no dibuja ni escribe ningún puerto**: no aparece 8080, 5173, 5174 ni 5432. Tampoco URLs de despliegue. Los únicos números son métricas del dashboard (25, 18, 12, 5) y fechas en la tabla de citas (20/10/2026, 21/10/2026, 22/10/2026). |

## §D. Contraste de solo lectura con `../SERVITEC-Monorepo`

**HEAD anotado:** `824491c8c928f526c32a1a9c910139a267b8b7b9` (rama `feat/paul-cambios`), leído de `.git/HEAD` → `.git/refs/heads/feat/paul-cambios`; `.git` es directorio normal y no hay `commondir`, luego no es un worktree ni un HEAD desprendido. El comando `git -C <ruta> rev-parse HEAD` fue **denegado por el permiso de shell de la sesión**, por lo que el valor se obtuvo leyendo los refs; se declara el método para que sea reproducible.

No se ha copiado código, configuración ni valores de secretos: solo nombres de variable, puertos y rutas, con el veredicto frente a las otras dos fuentes.

| Ítem contrastado | Valor leído | Ruta de la lectura | Frente a la infografía | Frente al capítulo 4 |
| --- | --- | --- | --- | --- |
| Estructura de primer nivel | `apps/front`, `apps/admin`, `apps/api`, `db/migrations`, `tools/db-setup` | `README.md` §Estructura | **Coincide** | **Coincide** (P[214], T[20]) |
| Rol de `apps/front` | «Frontend público React 19 + Vite» | `README.md` §Estructura | Coincide (`apps/front` SPA pública React) | Coincide (P[214]: «sitio público React + Vite») |
| Rol de `apps/admin` | «Panel de administración … (segundo front)» | `README.md` §Estructura | Coincide | Coincide (P[214]) |
| Rol de `apps/api` | «Backend Spring Boot 4.1.x + Java 21» | `README.md` §Estructura y §Stack | Coincide en rol | Coincide en rol (P[214]) |
| Rol de `db/migrations` | «Migraciones Flyway (esquema + semilla)» | `README.md` §Estructura | Coincide | Coincide (T[20]) |
| Rol de `tools/db-setup` | «Script Node.js: crea rol/bases, genera .env y aplica Flyway» | `README.md` §Estructura | Coincide | Coincide (P[224]: «asistente Node.js») |
| Versión de Java | **JDK 21** (LTS); el README aclara que «el equipo trabaja hoy con JDK 17; el backend requiere 21» | `README.md` §Stack y §Requisitos previos | **Diverge**: la infografía rotula «Java 17+» | No consta versión (P[214] solo dice «Java Spring Boot») |
| Versión de Spring Boot | **Spring Boot 4.1.x** | `README.md` §Stack | **Diverge**: la infografía no da versión, solo el logo y «Spring Boot» | No consta |
| Versión de React | **React 19 + Vite** | `README.md` §Stack | **Diverge**: la infografía solo dice «React + Vite», sin número | No consta (P[214]: «React + Vite») |
| Versión de PostgreSQL | **PostgreSQL 18** | `README.md` §Stack | **Diverge**: la infografía solo dice «PostgreSQL (Flyway)», sin número | No consta |
| Seguridad | «Spring Security 7 · OAuth2 Resource Server (JWT HS256)» | `README.md` §Stack | Coincide en concepto (Spring Security + JWT) | Coincide en concepto (P[226]: `SecurityConfig`, `CorsConfig`, `TokenService`) |
| Puerto API (por defecto) | `8080` vía `SERVER_PORT` | `README.md` §URLs finales; `apps/api/src/main/resources/application.yml` → `server: port: ${SERVER_PORT:8080}` | **No consta** en la infografía | **No consta** en el capítulo 4 |
| Puerto front público (por defecto) | `5173` vía `VITE_PORT` | `README.md` §URLs finales; `apps/front/vite.config.js` → `Number(env.VITE_PORT ?? 5173)` | **No consta** | **No consta** |
| Puerto panel admin (por defecto) | `5174` vía `VITE_PORT` | `README.md` §URLs finales; `apps/admin/vite.config.js` → `Number(env.VITE_PORT ?? 5174)` | **No consta** | **No consta** |
| Puerto PostgreSQL (por defecto) | `5432` | `application.yml` → `jdbc:postgresql://${DB_HOST:localhost}:${DB_PORT:5432}/${DB_NAME:servitec}` | **No consta** | **No consta** |
| CORS | Orígenes `5173` y `5174` por `CORS_ALLOWED_ORIGINS` | `README.md` §URLs finales; `application.yml` → `app.cors.allowed-origins` | Coincide en concepto (la infografía cita «seguridad y CORS») | Coincide en concepto (P[226] cita `CorsConfig`) |
| Migraciones | `V1`–`V4` + semilla `R__01`–`R__04` | `README.md` §Estado actual | Coincide | **Coincide** (P[223] lista los ocho archivos) |
| Nombres de las migraciones | `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql` | `README.md` §Estado actual + infografía (árbol) | Coincide | Coincide literalmente (P[223]) |
| Despliegue | 4 recursos: `servitec-api` (Web Service, Docker, `apps/api`), `servitec-front` (Static Site, `apps/front`), `servitec-admin` (Static Site, `apps/admin`), `servitec-db` (PostgreSQL) | `README.md` §Despliegue en Render; `render.yaml` (`databases` + `services`) | **No consta** en la infografía | **No consta** en el capítulo 4 |
| Pruebas | «JUnit + MockMvc (P01–P13)» | `README.md` §Stack y §Estado actual | Coincide en concepto («pruebas de integración») | Coincide en concepto (P[227]: `ApiIntegrationTest.java`, `BootstrapContextTest.java`, `P07DatabaseFailureTest.java`) |
| Estado de `apps/admin` | «implementado» | `README.md` §Estado actual | Coincide (panel de administración dibujado) | Coincide (T[21]) |

**Avisos de lectura:** el `README.md` documenta que el `.env` versionado contiene credenciales de desarrollo y una clave de proveedor de IA, y `application.yml` trae valores por defecto para el secreto JWT y la contraseña de base de datos. Ninguno de esos valores se reproduce aquí ni en el documento: solo se citan nombres de variable (`SERVER_PORT`, `VITE_PORT`, `CORS_ALLOWED_ORIGINS`, `DB_PORT`, `JWT_SECRET`) y puertos por defecto.

## §E. Ausencias y divergencias

### E.1 «No consta en la fuente»

- **Puertos en la infografía:** confirmado por lectura a resolución nativa; ningún puerto ni URL aparece dibujado.
- **Puertos en el capítulo 4:** el texto de 4.1–4.8 no menciona ningún puerto ni URL de ejecución.
- **Versiones exactas en la infografía:** solo hay un número de versión de plataforma, «Java 17+». Spring Boot, React y PostgreSQL aparecen sin versión.
- **Actores externos nominales:** el capítulo 4 nombra «usuario o administrador» (P[217]) y roles por perfil (P[226]); no nombra actores institucionales ni un proveedor de IA como parte de la arquitectura.
- **Numeración o título de tablas:** el capítulo 4 no numera sus tablas; se identifican por `T[]` (ver §B.3).
- **Motivos de las decisiones técnicas:** el capítulo 4 describe estructura, no justifica elecciones (ver §6 del documento).
- **Reportes de ejecución de pruebas:** P[227] declara explícitamente que sin reportes «no debe afirmarse que todos los escenarios aprobaron»; T[22] marca casi todo «Por verificar».
- **Contenido SQL:** P[223] indica que «el contenido exacto de sus sentencias no está disponible en los materiales».
- **Despliegue en producción:** P[229] afirma que «no se adjuntaron comprobantes de despliegue a producción ni de procesamiento real de pagos».

### E.2 Divergencias detectadas (se declaran, no se reconcilian)

| # | Materia | Infografía | Capítulo 4 | `README.md` del monorepo | Tratamiento |
| --- | --- | --- | --- | --- | --- |
| D1 | Versión de Java | «Java 17+» | No consta | JDK 21 (LTS); nota de que el equipo usa JDK 17 | Se atribuye por fuente; no se promedia |
| D2 | Versión de Spring Boot | Sin versión | «Java Spring Boot» (P[214]) | Spring Boot 4.1.x | Se atribuye por fuente |
| D3 | Versión de React | «React + Vite» | «React + Vite» | React 19 + Vite | Se atribuye por fuente |
| D4 | Versión de PostgreSQL | «PostgreSQL (Flyway)» | No consta | PostgreSQL 18 | Se atribuye por fuente |
| D5 | Puertos | No constan | No constan | 8080 / 5173 / 5174 / 5432 | Solo entran etiquetados como «contraste monorepo» |
| D6 | Flyway en `db/migrations` | «Migraciones SQL (V1–V4)» | «SQL / Flyway (propuesto en estructura)» (T[20]) | «Flyway (esquema + semilla implementados)» | Se cita cada formulación con su fuente: el capítulo 4 matiza «propuesto en estructura» |
| D7 | Estado de seguridad | JWT y Spring Security como capacidades | «estructura preparada para JWT y roles; el funcionamiento efectivo … debe corroborarse con pruebas» (P[217]) | «implementado», con pruebas en verde | Se recoge la cautela del capítulo 4 y no se afirma más de lo que dice cada fuente |
