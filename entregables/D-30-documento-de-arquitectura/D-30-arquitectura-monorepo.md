# D-30 — Documento de arquitectura de SERVITEC

| Campo | Valor |
| --- | --- |
| Entregable | D-30 · Documento de arquitectura |
| Bloque / momento | Bloque 3 — Entregables técnicos · AT2 |
| Proyecto / curso | SERVITEC · Proyecto Integrador 02423 |
| Dependencia inversa | Desbloquea a **D-34** (especificación de API REST) y a **D-42** (documento de seguridad) |
| Fuentes del sistema | Infografía `assets/servitec/01-arquitectura-monorepo.png`; capítulo 4 de `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx`; contraste de solo lectura con `../SERVITEC-Monorepo` en `824491c8c928f526c32a1a9c910139a267b8b7b9` |
| Insumo de este documento | [`_fuentes/D-30-extraccion-capitulo-4.md`](_fuentes/D-30-extraccion-capitulo-4.md) (volcado literal, índices `P[]`/`T[]`, lectura de la infografía y contraste del monorepo) |
| Figura | [`_evidencias/D-30-arquitectura-monorepo.png`](_evidencias/D-30-arquitectura-monorepo.png) — copia byte-idéntica de la infografía (SHA-256 en §8) |
| Nota de alcance | Se documenta el **subconjunto útil** de arc42: §§3, 5 y 7. **No** se declara conformidad formal con ISO/IEC/IEEE 42010 |
| Numeración | `P[i]` = párrafo e `T[i]` = tabla del DOCX fuente, según la extracción de `_fuentes/` |

---

## 1. Alcance, fuentes y mapa de vistas

Este documento describe la arquitectura de SERVITEC en tres planos: **contexto**, **contenedores y componentes** y **despliegue**. La única figura es la infografía del monorepositorio; **no se ha redibujado ningún diagrama** de contexto, componentes o despliegue. Dibujarlos por separado obligaría a introducir cajas, actores y puertos que ninguna fuente muestra, de modo que las vistas se descomponen en tablas trazables cuya última columna siempre apunta al panel de la infografía, al epígrafe `P[]`, a la tabla `T[]` o a la ruta leída del monorepo.

**Tabla 1.1 — Mapa de vistas.** *Derivada de la investigación de marcos (arc42, C4, Kruchten 4+1); no es contenido del sistema.*

| Exigencia del JSON | Vista arc42 | Nivel C4 | Vista 4+1 | Sección de este documento | Fuente sustentante |
| --- | --- | --- | --- | --- | --- |
| Contexto | §3 Contexto y alcance (negocio y técnico) | Nivel 1 — contexto de sistema | — (no aplica; el modelo 4+1 no tiene vista de contexto) | §2 | Infografía (paneles «Arquitectura General del Proyecto», «Panel de Administración»); cap. 4 P[214], P[217] |
| Componentes | §5 Vista de bloques de construcción | Niveles 2 y 3 — contenedores y componentes | Desarrollo (organización estática) y lógica | §3 | Infografía (árbol izquierdo y paneles); cap. 4 P[214]–P[224], T[20], T[21] |
| Despliegue | §7 Vista de despliegue | Diagrama de despliegue (nodos e instancias) | Física (mapeo software → hardware) | §4 | Migraciones y setup: infografía y P[223]/P[224]. Puertos y recursos: **contraste** con el monorepo |

El mapeo anterior se declara **derivado del marco teórico** y sirve solo para justificar qué se documenta y con qué vocabulario. Ninguna fila de la tabla describe el sistema.

Las secciones **6 (§Vista runtime)**, **10 (requisitos de calidad)** y **11 (riesgos y deuda)** de arc42 no se rellenan: la fuente no aporta comportamiento en ejecución medido ni atributos de calidad verificados, y la cautela del propio capítulo 4 (`P[227]`: sin reportes «no debe afirmarse que todos los escenarios aprobaron») impide fabricarlos. El nivel 4 de C4 (código) tampoco se documenta: el detalle de clases vive en el monorepo hermano, que este entregable no copia.

## 2. Contexto

Vista de caja negra: qué hay fuera del sistema, qué entrega y qué recibe. La fuente describe el flujo como «usuario o administrador → SPA React → API REST Spring Boot → servicios y repositorios JPA → PostgreSQL» (`P[217]`).

![Figura 1. Infografía del monorepositorio SERVITEC](_evidencias/D-30-arquitectura-monorepo.png)

**Figura 1.** Infografía «SERVITEC-Monorepo | Estructura del Proyecto». Fuente: `assets/servitec/01-arquitectura-monorepo.png`; copia idéntica (SHA-256 en §8) en `_evidencias/D-30-arquitectura-monorepo.png`.

**Tabla 2.1 — Partes externas y roles nombrados en la fuente.**

| Parte externa o rol nombrado en la fuente | Entrada / interacción | Salida | Canal / tecnología | Fuente (panel o epígrafe P/T) |
| --- | --- | --- | --- | --- |
| «usuario» (cliente del portal público) | Consulta catálogo y combos, revisa servicios, negocio y locales, agenda citas con calendario semanal, se registra e inicia sesión | Solicitudes al backend; cita agendada y sus datos personales asociados | HTTP/REST desde la SPA | `P[217]`; panel «Arquitectura General del Proyecto» (bloque Frontend); T[21] (Portal público, Acceso, Citas, Catálogo) |
| «administrador» (panel de administración) | Dashboard con métricas, gestión de productos, gestión de citas, gestión de usuarios y roles; acceso por rutas protegidas por rol | Operaciones sobre catálogo, citas y usuarios; cambios persistidos | HTTP/REST (el panel se dibuja sobre React + Vite; **la infografía no dibuja una flecha propia del admin hacia la API**) | Panel «Panel de Administración»; T[21] (Administración); `P[226]` (`ProtectedRoute`, `RoleRoute`) |

**Fuera de esta tabla, por no constar:** la fuente no nombra ningún actor institucional externo, ningún servicio de terceros como parte de la arquitectura ni ningún proveedor de IA (ver §8.2). Los roles por perfil se citan solo como restricción declarada (`P[226]`).

## 3. Contenedores y componentes

### 3.1 Contenedores

**Tabla 3.1 — Contenedores y almacenes.**

| Contenedor | Responsabilidad (literal o resumida con cita) | Tecnología declarada | Se comunica con | Fuente |
| --- | --- | --- | --- | --- |
| Frontend SPA pública (`apps/front`) | «Portal público: catálogo, servicios, citas y acceso de clientes» (T[20]); «sitio público React + Vite» (`P[214]`) | React + Vite | Backend API REST, por **HTTP/REST** (flecha dibujada en «Arquitectura General del Proyecto») | Infografía; `P[214]`; T[20] |
| Panel de administración (`apps/admin`) | «Panel de administración: dashboard, catálogo, citas y usuarios» (T[20]); «panel de gestión React + Vite» (`P[214]`) | React + Vite | Backend API REST — **No consta en la fuente** el canal dibujado para este contenedor: la infografía solo traza la flecha del front público; el sentido de la comunicación se infiere del flujo de `P[217]` pero no se dibuja | Infografía; `P[214]`, `P[221]`; T[20], T[21] |
| Backend API REST (`apps/api`) | «Servicios REST, lógica de negocio, JPA y seguridad» (T[20]); «servicio REST Java Spring Boot con Maven, JPA y componentes de seguridad» (`P[214]`) | Java / Spring Boot / Maven (T[20]); «Spring Boot», «JPA + Spring Security» (panel Backend) | Lee y escribe en PostgreSQL por **JDBC** (flecha dibujada); atiende a la SPA pública por HTTP/REST | Infografía; `P[214]`, `P[219]`, `P[220]`; T[20] |
| Base de datos PostgreSQL | Almacén de persistencia: «usuarios, roles, productos, categorías, citas, notificaciones, etc.» (panel Base de Datos); «PostgreSQL aloja el modelo de persistencia» (`P[214]`) | PostgreSQL (con Flyway para migraciones) | Recibe JDBC del backend; recibe migraciones y semillas de `db/migrations` | Infografía; `P[214]`, `P[223]` |
| Herramienta de setup BD (`tools/db-setup`) — **herramienta de apoyo, fuera del flujo en ejecución** | «Configuración inicial, migraciones y validación del entorno» (T[20]); «facilita la preparación del entorno mediante Node.js» (`P[214]`) | Node.js | Aplica Flyway sobre PostgreSQL y verifica conexión y estructura (panel «Herramienta de Setup BD») | Infografía; `P[214]`, `P[224]`; T[20] |

### 3.2 Componentes y paquetes visibles

Solo se transcribe la descomposición que la fuente hace visible en el árbol del panel izquierdo y en el texto del capítulo 4. Las carpetas cuya función el texto no enuncia se marcan como tales.

**Tabla 3.2 — Componentes, paquetes y carpetas.**

| Ámbito | Elemento visible (carpeta/paquete) | Rol enunciado en la fuente | Fuente |
| --- | --- | --- | --- |
| `apps/api` | `config/` — `AppProperties`, `CorsConfig`, `SecurityConfig` | «Configuración: AppProperties, CorsConfig y SecurityConfig» | Infografía (árbol); `P[219]` |
| `apps/api` | `controller/` — `Auth`, `Cita`, `Notificacion`, `Producto`, `User` | «Los controladores se distribuyen por dominio» | Infografía (árbol); `P[219]` |
| `apps/api` | `dto/` — `auth`, `cita`, `notificacion`, `producto`, `user` | «Los DTO separan entradas y salidas» | Infografía (árbol); `P[219]` |
| `apps/api` | `exception/` — `ApiException`, `GlobalExceptionHandler` | «centralizan errores» | Infografía (árbol); `P[219]` |
| `apps/api` | `model/` — `Caracteristica`, `Categoria`, `Cita`, `Notificacion`, `Producto`, `Rol`, `Subcategoria`, `TipoCita`, `Usuario` | «Modelos identificados en el inventario» | Infografía (árbol); `P[220]` |
| `apps/api` | `repository/` — 9 repositorios JPA | «nueve repositorios JPA» | Infografía (árbol); `P[220]` |
| `apps/api` | `security/` — `JwtAuthoritiesConverter`, `TokenService` | «Para acceso y validación de tokens figuran JwtAuthoritiesConverter y TokenService» | Infografía (árbol); `P[220]` |
| `apps/api` | `service/` — `Auth`, `Cita`, `CitaMapper`, `Notificacion`, `Producto`, `User` | «los servicios aplican reglas de negocio» | Infografía (árbol); `P[219]` |
| `apps/api` | `ServitecApplication.java` | «Punto de entrada» | Infografía (árbol); `P[219]` |
| `apps/api` | `main/resources/application.yml` | «La configuración del proyecto se centraliza en application.yml» | Infografía (árbol); `P[220]` |
| `apps/api` | `test/java/com/servitec/` — `ApiIntegrationTest.java`, `BootstrapContextTest.java`, `P07DatabaseFailureTest.java`, `resources/application-test.yml` | «Se identificaron … Los nombres confirman la presencia de archivos de prueba» | Infografía (árbol); `P[227]` |
| `apps/front` | `components/`, `pages/`, `services/`, `public/productos.json`, `vite.config.js` | Carpetas visibles; el capítulo 4 no describe su rol interno y en su lugar enumera **módulos** (T[21]) | Infografía (árbol); T[21] |
| `apps/admin` | `src/` — `App`, `assets`, `auth`, `components`, `layouts`, `pages`, `services` | Carpetas visibles; rol: **No consta en la fuente** (el panel se describe por pantallas en T[21]) | Infografía (árbol); T[21] |
| `db/migrations` | `V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql` | «Versionamiento del esquema y carga de datos» | Infografía (árbol); `P[223]`; T[20] |
| `tools/db-setup` | `index.mjs`, `config.mjs`, `env.mjs`, `flyway.mjs`, `generate-env.mjs`, `postgres.mjs`, `verify.mjs` | «El asistente Node.js de tools/db-setup agrupa …» | Infografía (árbol); `P[224]` |

### 3.3 Tabla de rutas del capítulo 4 (literal)

Tabla **T[20]** del capítulo 4, reproducida con **los mismos encabezados y el mismo orden** que la fuente (ver `_fuentes/D-30-extraccion-capitulo-4.md` §B.3). El capítulo 4 **no numera** esta tabla; se identifica por `T[20]`. La columna final `Fuente` es la **única añadida** y se declara derivada: no existe en el DOCX.

| Ruta principal | Tecnología | Responsabilidad | Fuente |
| --- | --- | --- | --- |
| apps/api | Java / Spring Boot / Maven | Servicios REST, lógica de negocio, JPA y seguridad | Cap. 4, T[20], fila 2 |
| apps/front | React / Vite | Portal público: catálogo, servicios, citas y acceso de clientes | Cap. 4, T[20], fila 3 |
| apps/admin | React / Vite | Panel de administración: dashboard, catálogo, citas y usuarios | Cap. 4, T[20], fila 4 |
| db/migrations | SQL / Flyway (propuesto en estructura) | Versionamiento del esquema y carga de datos | Cap. 4, T[20], fila 5 |
| tools/db-setup | Node.js | Configuración inicial, migraciones y validación del entorno | Cap. 4, T[20], fila 6 |

Filas: **6** en total (1 de encabezado y 5 de datos), idénticas en número a la extracción §B.3.

**Remisión:** la tabla anterior describe rutas de **carpetas del monorepositorio**, no endpoints. El contrato REST vigente, con sus 29 operaciones auditadas contra el monorepo, se especifica en [D-34 — Especificación de la API REST](../D-34-especificacion-de-api/D-34-especificacion-api-rest.md) y no se duplica aquí.

## 4. Despliegue

La fuente sitúa el sistema en un **entorno local de desarrollo**: la infografía dibuja las tres capas sin nodos de infraestructura ni entorno productivo, y el capítulo 4 declara que «no se adjuntaron comprobantes de despliegue a producción» (`P[229]`). Ningún puerto aparece en la infografía ni en el capítulo 4: los de la tabla 4.1 proceden todos del **contraste con el monorepo** y se etiquetan como tales.

### 4.1 Mapeo bloque de software → nodo local

**Tabla 4.1 — Bloques, nodos locales y puertos por defecto.**

| Bloque de software | Entorno / nodo | Puerto o URL por defecto (variable) | Infraestructura / migraciones | Fuente y tipo |
| --- | --- | --- | --- | --- |
| Frontend SPA pública (`apps/front`) | Local — dev server de Vite | `5173` (`VITE_PORT`) | Servidor de desarrollo; build estático en `dist/` (árbol de la infografía) | **Contraste monorepo** (`README.md` §URLs finales; `apps/front/vite.config.js`). **No consta** en infografía ni en cap. 4 |
| Panel de administración (`apps/admin`) | Local — dev server de Vite | `5174` (`VITE_PORT`) | Servidor de desarrollo; build estático en `dist/` | **Contraste monorepo** (`README.md` §URLs finales; `apps/admin/vite.config.js`). **No consta** en infografía ni en cap. 4 |
| Backend API REST (`apps/api`) | Local — proceso Spring Boot | `8080` (`SERVER_PORT`) | Aplica Flyway al arrancar; expone `/api/**` | **Contraste monorepo** (`application.yml`: `server.port`; `README.md` §URLs finales). **No consta** en infografía ni en cap. 4 |
| Base de datos PostgreSQL | Local — servicio PostgreSQL | `5432` (puerto JDBC por defecto) | Migraciones `V1`–`V4` y semillas `R__01`–`R__04` de `db/migrations` | Puerto: **contraste monorepo** (`application.yml`, URL JDBC por defecto). Migraciones: **infografía** y `P[223]` |
| Herramienta de setup BD (`tools/db-setup`) | Local — proceso Node.js previo al arranque | **No consta en la fuente** | «Ejecuta migraciones Flyway», «inserta datos iniciales», «verifica conexión y estructura» | Infografía (panel «Herramienta de Setup BD»); `P[224]` |

CORS: el backend admite los orígenes de los dos fronts (`5173` y `5174` por `CORS_ALLOWED_ORIGINS`), según el **contraste monorepo**; la infografía solo enuncia «seguridad y CORS» como capacidad del backend.

### 4.2 Contraste de despliegue (Render) — **no consta en la infografía**

Esta subsección recoge únicamente lo que el `README.md` y el `render.yaml` del monorepo declaran. **Nada de esto aparece en la infografía ni en el capítulo 4**; se incluye porque el campo `donde` del entregable y el contraste de la spec lo permiten, y queda separado para no atribuirlo a la fuente principal.

**Tabla 4.2 — Recursos declarados en el blueprint de Render.**

| Recurso | Tipo | Carpeta | Función declarada | Fuente (contraste) |
| --- | --- | --- | --- | --- |
| `servitec-api` | Web Service (Docker) | `apps/api` | Spring Boot; aplica Flyway y expone `/api/**`; health check en `/api/productos` | `README.md` §Despliegue en Render; `render.yaml` |
| `servitec-front` | Static Site | `apps/front` | React público (Vite); rewrite de todas las rutas a `index.html` | `README.md`; `render.yaml` |
| `servitec-admin` | Static Site | `apps/admin` | Panel de administración (Vite); rewrite a `index.html` | `README.md`; `render.yaml` |
| `servitec-db` | PostgreSQL gestionado | — | Base de datos del blueprint; las credenciales se inyectan como variables del servicio | `render.yaml` (`databases`); `README.md` |

No se reproducen URLs de servicios, credenciales ni valores de variables: solo nombres de recurso, tipo y carpeta.

## 5. Conceptos transversales declarados en la fuente

Solo se listan conceptos que la infografía dibuja o el capítulo 4 enuncia. No se añaden capas, patrones ni prácticas que no aparezcan.

**Tabla 5.1 — Conceptos transversales.**

| Concepto | Dónde consta | Fuente |
| --- | --- | --- |
| HTTP/REST | Flecha rotulada entre el bloque Frontend y el bloque Backend en «Arquitectura General del Proyecto»; «API REST Spring Boot» en el flujo | Infografía; `P[217]` |
| JDBC | Flecha rotulada entre el bloque Backend y el bloque Base de Datos | Infografía |
| JWT + Spring Security | «Autenticación JWT» y «Spring Security (JWT)»; «estructura preparada para JWT y roles»; `SecurityConfig`, `TokenService`, `JwtAuthoritiesConverter` | Infografía; `P[217]`, `P[220]`, `P[226]` |
| CORS | «Seguridad y CORS» en el bloque Backend; `CorsConfig` en `config/` | Infografía; `P[219]`, `P[226]` |
| Flyway | «PostgreSQL (Flyway)»; «Migraciones SQL (V1–V4)»; migraciones y semillas de `db/migrations` | Infografía; `P[223]`, `P[224]` |

## 6. Restricciones y decisiones declaradas

**Tabla 6.1 — Restricciones y decisiones tal como las enuncia la fuente.**

| Restricción / decisión (literal) | Epígrafe del capítulo 4 o panel | Fuente |
| --- | --- | --- |
| «La autorización utiliza una estructura preparada para JWT y roles; el funcionamiento efectivo de seguridad y conectividad debe corroborarse con pruebas.» | 4.1 Arquitectura integral del monorepositorio | `P[217]` |
| «El inventario describe la estructura aportada, no equivale a una auditoría completa del código fuente.» | Entradilla del capítulo 4 | `P[212]` |
| «Los archivos .env se deben conservar fuera del control de versiones cuando incluyan secretos; .env.example documenta la configuración sin credenciales.» | 4.4 Base de datos, migraciones y entorno | `P[224]` |
| Delivery y modalidades de pago «se mantienen fuera del alcance transaccional de esta etapa». | 4.6 Estado de los resultados y funciones futuras | `P[229]` |
| Mantener «pagos, reparto y facturación electrónica como fases posteriores hasta contar con integraciones verificables». | 4.8 Recomendaciones para el cierre del proyecto | `P[235]` |
| «La carpeta db/migrations contiene V1…V4» y cuatro scripts repetibles `R__01`–`R__04`. | 4.4 Base de datos, migraciones y entorno | `P[223]` |

**La fuente no documenta los motivos de sus decisiones técnicas ni registros de decisión (ADR): «No consta en la fuente».** Lo anterior son restricciones y estados declarados, no justificaciones. La única nota de criterio externa al capítulo 4 —que los puertos son configurables y no están fijados en el código— proviene del **contraste** con el `README.md` del monorepo (§4.1) y no se atribuye a la fuente principal.

## 7. Glosario

*Derivado del marco teórico de la investigación; no es contenido del sistema.*

| Término | Definición breve | Uso en este documento |
| --- | --- | --- |
| Monorepo | Repositorio único que agrupa varias aplicaciones y sus herramientas | Nombre del proyecto y unidad de despliegue descrita |
| SPA | Aplicación de una sola página servida como estáticos y ejecutada en el navegador | Naturaleza de `apps/front` |
| API REST | Interfaz HTTP con recursos y verbos, consumida por los clientes | Backend `apps/api` y canal del contexto |
| JDBC | API de Java para acceso a bases de datos relacionales | Canal backend → PostgreSQL |
| Flyway | Herramienta de versionado de esquema con migraciones numeradas y repetibles | `V1`–`V4` y `R__01`–`R__04` |
| Contenedor (C4) | Unidad desplegable o almacén que ejecuta código o guarda datos | Tabla 3.1 |
| Componente (C4) | Agrupación de código con responsabilidad propia dentro de un contenedor | Tabla 3.2 |
| Vista de despliegue | Correspondencia entre bloques de software y nodos de infraestructura, por entorno | §4 |
| Punto de vista (ISO 42010) | Convención que enmarca las preocupaciones de un interesado | §1 (declarado, sin conformidad formal) |

## 8. Trazabilidad, ausencias y divergencias

### 8.1 Trazabilidad pieza → fuente

| Pieza de este documento | Fuente exacta | Ubicación registrada en `_fuentes/` |
| --- | --- | --- |
| Figura 1 y paneles citados | `assets/servitec/01-arquitectura-monorepo.png` | Extracción §C (lectura panel por panel) |
| Tabla 2.1 (roles del contexto) | Cap. 4 `P[217]`; panel «Arquitectura General»; T[21] | Extracción §B.2 y §B.3 |
| Tabla 3.1 (contenedores) | Cap. 4 `P[214]`, `P[223]`, `P[224]`; T[20]; paneles de la infografía | Extracción §B.2, §B.3, §C |
| Tabla 3.2 (componentes y paquetes) | Árbol del panel izquierdo; `P[219]`, `P[220]`, `P[223]`, `P[224]`, `P[227]` | Extracción §B.2, §C |
| Tabla 3.3 (rutas del capítulo 4) | Cap. 4 **T[20]**, 6 filas × 3 columnas | Extracción §B.3 |
| Tabla 4.1 (despliegue local) | Puertos: `README.md` §URLs finales, `apps/*/vite.config.js`, `application.yml`; migraciones: infografía y `P[223]` | Extracción §D |
| Tabla 4.2 (Render) | `README.md` §Despliegue en Render; `render.yaml` | Extracción §D |
| Tablas 5.1 y 6.1 | Paneles de la infografía; `P[212]`, `P[217]`, `P[219]`, `P[220]`, `P[223]`, `P[224]`, `P[226]`, `P[229]`, `P[235]` | Extracción §B.2, §C |

**SHA-256 de la imagen.** Fuente y copia coinciden byte a byte (calculados con `hashlib.sha256`):

| Archivo | Bytes | SHA-256 |
| --- | --- | --- |
| `assets/servitec/01-arquitectura-monorepo.png` (fuente) | 2 537 756 | `21b1959a5a9bac9b222aca52ba3b95f084622b3c278a309d85c0bc7a70b771a6` |
| `_evidencias/D-30-arquitectura-monorepo.png` (copia) | 2 537 756 | `21b1959a5a9bac9b222aca52ba3b95f084622b3c278a309d85c0bc7a70b771a6` |

**SHA-256 del DOCX fuente:** `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68` (6 382 814 bytes).

**Monorepo hermano, HEAD anotado:** `824491c8c928f526c32a1a9c910139a267b8b7b9` (rama `feat/paul-cambios`). Leído de `.git/HEAD` → `.git/refs/heads/feat/paul-cambios`, sin `commondir` ni HEAD desprendido; el comando `git -C … rev-parse HEAD` fue denegado por el permiso de shell de la sesión y se declara el método en la extracción §D.

### 8.2 «No consta en la fuente»

- **Puertos** en la infografía: confirmado por lectura a resolución nativa; no hay ningún puerto ni URL dibujados.
- **Puertos** en el capítulo 4: 4.1–4.8 no mencionan puertos ni URLs de ejecución.
- **Versiones exactas** de Spring Boot, React y PostgreSQL en la infografía: aparecen sin número; solo «Java 17+» lleva versión.
- **Actores institucionales externos** y **proveedor de IA** como parte de la arquitectura: no nombrados en el capítulo 4.
- **Numeración de tablas** y **contenido SQL**: el capítulo 4 no numera sus tablas y declara que el contenido de las sentencias «no está disponible en los materiales» (`P[223]`).
- **Motivos de las decisiones técnicas**: no se enuncian.
- **Reportes de ejecución de pruebas**: `P[227]` advierte que sin ellos no debe afirmarse que los escenarios aprobaron; T[22] marca casi todo «Por verificar».
- **Despliegue en producción**: `P[229]` declara que no se adjuntaron comprobantes.
- **Canal dibujado del panel de administración** hacia la API: la infografía no traza esa flecha (tabla 3.1).

### 8.3 Divergencias detectadas (declaradas, no reconciliadas)

| # | Materia | Infografía | Capítulo 4 | `README.md` del monorepo | Tratamiento |
| --- | --- | --- | --- | --- | --- |
| D1 | Versión de Java | «Java 17+» | No consta | JDK 21 (LTS), con nota de que el equipo usa JDK 17 | Atribuida por fuente |
| D2 | Versión de Spring Boot | Sin versión | «Java Spring Boot» (`P[214]`) | Spring Boot 4.1.x | Atribuida por fuente |
| D3 | Versión de React | «React + Vite» sin número | «React + Vite» sin número | React 19 + Vite | Atribuida por fuente |
| D4 | Versión de PostgreSQL | «PostgreSQL (Flyway)» sin número | No consta | PostgreSQL 18 | Atribuida por fuente |
| D5 | Puertos | No constan | No constan | `8080` / `5173` / `5174` / `5432` | Solo entran como «contraste monorepo» (tabla 4.1) |
| D6 | Flyway en `db/migrations` | «Migraciones SQL (V1–V4)» | «SQL / Flyway (propuesto en estructura)» (T[20]) | Flyway «esquema + semilla implementados» | Se cita cada formulación; el matiz «propuesto en estructura» es del capítulo 4 |
| D7 | Estado de seguridad | JWT y Spring Security como capacidades | «estructura preparada … debe corroborarse con pruebas» (`P[217]`) | «implementado», pruebas en verde | Se recoge la cautela del capítulo 4; no se afirma más que cada fuente |
| D8 | Rutas del capítulo 4 frente a D-34 | Ejemplo `GET /api/productos` | T[20] enumera **carpetas** del monorepo, no endpoints | — | **No hay divergencia de endpoints**: el capítulo 4 no lista rutas de API. La tabla 3.3 es de carpetas; el contrato REST vive en D-34 |

## 9. Referencias

**Fuentes del proyecto (describen el sistema):**

1. Infografía `assets/servitec/01-arquitectura-monorepo.png` — «SERVITEC-Monorepo | Estructura del Proyecto»; copia idéntica en `_evidencias/D-30-arquitectura-monorepo.png`.
2. `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx`, capítulo 4 «Implementación técnica y estado actual del prototipo» — extraído en `_fuentes/D-30-extraccion-capitulo-4.md`.
3. `../SERVITEC-Monorepo` (`HEAD` `824491c8c928f526c32a1a9c910139a267b8b7b9`): `README.md` (§Estructura, §Stack, §Estado actual, §Entorno y ejecución rápida, §Despliegue en Render), `render.yaml`, `apps/api/src/main/resources/application.yml`, `apps/front/vite.config.js`, `apps/admin/vite.config.js`.
4. [D-34 — Especificación de la API REST](../D-34-especificacion-de-api/D-34-especificacion-api-rest.md) — remisión para el contrato REST.

**Marcos teóricos consultados (no describen el sistema):**

1. arc42 — <https://docs.arc42.org/home/> (secciones 3, 5 y 7: <https://docs.arc42.org/section-3/>, <https://docs.arc42.org/section-5/>, <https://docs.arc42.org/section-7/>).
2. G. Starke, *Documenting software architecture with arc42 — A brief introduction*, INNOQ, 2022 — <https://www.innoq.com/en/blog/2022/08/brief-introduction-to-arc42/>.
3. S. Brown, *The C4 model* — <https://c4model.com/>, <https://c4model.com/diagrams>, <https://c4model.com/diagrams/container>, <https://c4model.com/diagrams/deployment>.
4. P. Kruchten, *Architectural Blueprints — The 4+1 View Model of Software Architecture*, IEEE Software, 1995 — <https://arxiv.org/abs/2006.04975>.
5. ISO/IEC/IEEE 42010, *Architecture Descriptions* — <http://www.iso-architecture.org/42010/ads/> (consultada como vocabulario; el documento no declara conformidad).
