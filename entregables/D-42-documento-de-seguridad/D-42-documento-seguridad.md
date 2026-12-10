# D-42 — Documento de seguridad

| Campo | Valor |
|---|---|
| Entregable | D-42 — Documento de seguridad |
| Bloque / momento | Bloque 3 · Final |
| Dependencia | D-30 (documento de arquitectura), hecho |
| Contenido del curso | Cinco controles alineados a ISO/IEC 27001:2022 y matriz de riesgos |
| Fuentes de proyecto | Código del monorepo hermano (`../SERVITEC-Monorepo`), rama `feat/paul-cambios`, HEAD `824491c8c928f526c32a1a9c910139a267b8b7b9` constatado por lectura de `.git/HEAD` y su ref el 2026-12-10 (sin fetch); D-30 y su extracción del capítulo 4; D-34 §§2 y 4; D-05 y `_fuentes/D-05-tabla-20-extraida.md` (solo lectura) |
| Titular | Juan (backend/datos/CI) |

> **Nota de alcance (literal).** Este documento nace de una inspección **solo de lectura** del código. No se ejecutaron pruebas de penetración, no se levantó la aplicación ni se corrió la batería de D-39/D-40. Por tanto, **no se afirma conformidad con ISO/IEC 27001 ni seguridad general del sistema** (cautela P[217] recogida en D-30; D-40 quedó bloqueado con 0/7 casos ejecutados, DEC-077). Cuando se dice «implementado» se quiere decir «constatado en el código leído». No se reproduce ningún valor de secreto, hash, contraseña, token ni valor de `.env`: solo se describen su existencia y su condición.

## 1. Alcance, método y límites

**Qué se leyó.** En el monorepo: `SecurityConfig`, `AppProperties`, `CorsConfig`, `TokenService`, `JwtAuthoritiesConverter`, `AuthService`, `UserService`, `CitaService`, `NotificacionService`, `GlobalExceptionHandler`, los controladores que obtienen la identidad desde el JWT y los DTO con constraints (`RegisterRequest`, `AsesorCreateRequest`, `LoginRequest`, `ProductoRequest`, `AgregarCitaRequest`, `ContactoDto`), además de los nombres de propiedad de `application.yml`. Se repitieron los greps de ausencia sobre `src/main/java`: `@PreAuthorize`/`@Secured`/`@RolesAllowed`/`EnableMethodSecurity` (0), MFA/2FA/OTP/WebAuthn y rate limiting/captcha (0), CSP/HSTS (0).

**Qué no se hizo.**

- No se levantó el stack ni se ejecutó la aplicación, D-39 o D-40.
- No se leyeron archivos `.env*` ni se transcribió el secreto JWT por defecto, ningún hash BCrypt (incl. el hash demo presente en seed, no reproducido; ver D-33) ni credencial alguna.
- No se copió código del monorepo dentro de `entregables/`; las citas son por clase, método y línea.

**Remisiones.** La arquitectura (capas, puertos, despliegue) es materia de **D-30** y no se repite aquí. El contrato de acceso (quién emite y valida el token, qué rutas son públicas o por rol, expiración de 120 minutos y ausencia de logout en servidor) se desarrolla en **D-34 §§2 y 4**, con el que este documento es consistente. La ejecución de casos (incluidos P01 login y P02 acceso no autorizado) corresponde a **D-39** (plan) y **D-40** (reporte, bloqueado), no a esta inspección.

**Referencial teórico (sin afirmar conformidad).** ISO/IEC 27001:2022 (edición de 2022-10) exige en su cláusula 6.1.2/6.1.3 un proceso de riesgos documentado y repetible, con criterios de aceptación, identificación de activos y riesgos C/I/D, dueños de riesgo y controles derivados por comparación con el Anexo A; el Anexo A es referencial (93 controles en la edición 2022) y no obliga a implementarlos todos ni prescribe un formato de documento. De ahí que este entregable declare cinco controles constatados o parciales y el resto como brechas, en lugar de una Declaración de Aplicabilidad completa (ver §5 y referencias del §7).

## 2. Mapa de medidas constatadas

Estado = lectura del código al 2026-12-10. «Implementado» no significa probado (D-40 bloqueado).

| Medida | Evidencia (clase / método) | Estado |
|---|---|---|
| Cadena de seguridad stateless, JWT bearer, sin form login ni basic | `SecurityConfig.securityFilterChain` :44-81 (`.csrf(disable)` :45, `STATELESS` :47, form/basic deshabilitados :48-49, `oauth2ResourceServer.jwt` :76-78) | Implementado |
| Rutas públicas (registro/login, catálogo GET, tipos de cita) | `SecurityConfig` :55-56 | Implementado |
| Rutas solo ADMIN (productos ABM, usuarios, alta de asesores, cita admin) | `SecurityConfig` :57-64 | Implementado |
| Rutas por rol y autenticadas; `anyRequest().authenticated()` | `SecurityConfig` :65-75 | Implementado |
| Autorización por método (`@PreAuthorize` y afines) | Grep en `src/main/java`: 0 coincidencias | Ausente (la autorización vive en `SecurityConfig` y en chequeos de servicio) |
| Errores 401/403 genéricos `{"error": …}` sin detalle | `SecurityConfig.authenticationEntryPoint` / `accessDeniedHandler` / `writeError` :99-115 | Implementado |
| Identidad tomada del token (sujeto + claim de rol), nunca del cuerpo | `CitaController` :55-92, `UserController` :35-37, `NotificacionController` :29-35, `ChatController` :92-104 (ver D-34 §2) | Implementado |
| Propiedad: asesor acotado a su agenda; validación de propiedad por rol | `CitaService` :97-102 y `validarPropiedad` :196-210 | Implementado |
| Propiedad en notificaciones (403 si la notificación no es del titular del token) | `NotificacionService` :59-61 | Implementado |
| Emisión JWT HS256 (`sub`=userId, claim `rol`, `iat`, `exp`) | `TokenService.issue` :40-50; constructor :27-38 | Implementado |
| Validación JWT HS256 y conversión claim `rol` → `ROLE_<ROL>` | `SecurityConfig.jwtDecoder` :87-91; `JwtAuthoritiesConverter` :16-22 | Implementado |
| Expiración del token: 120 minutos (propiedad numérica, no secreta) | `application.yml` :46 `jwt-expiration-minutes: 120` | Implementado |
| Secreto JWT por variable de entorno, con **secreto por defecto presente en el código** si falta, está vacío o es corto | `application.yml` :45 (nombre `JWT_SECRET`, valor no reproducido); `AppProperties.Security.secretoEfectivo()` :21-27 (mínimo 32 bytes UTF-8); réplica del fallback en el constructor de `TokenService` :30,33 | **Parcial — brecha crítica** (sin valor en este documento) |
| Hash de contraseñas con BCrypt, sin costo explícito en el código | Bean `new BCryptPasswordEncoder()` `SecurityConfig` :93-96; usos `AuthService` :50, `UserService` :92; `matches` en `AuthService` :64 | Implementado (no se afirma un número de costo sin verificarlo en la documentación de Spring ese día) |
| Login con mensaje único «Credenciales inválidas» y rechazo a inactivos | `AuthService.login` :61-74 (401 en :63/:65, 403 en :67-69, token con rol de BD en :70-71) | Implementado |
| Registro público forzado al rol cliente; alta de asesor solo en ruta ADMIN | `AuthService.register` :42-43 (rol cliente), :50 (encode); `UserService` :86-87 y ruta `SecurityConfig` :62; encode en `UserService` :92 | Implementado |
| Validación de contraseña `min=6, max=72` | `RegisterRequest` :12 y `AsesorCreateRequest` :10 (`@NotBlank @Size(min=6,max=72)`) | Implementado (mínimo débil) |
| Bean validation en controladores y constraints en DTO | `@Valid` en `AuthController` :30,35, `ProductoController` :51,56, `CitaController` :66-90, `UserController` :58, `NotificacionController` :34; constraints en los DTO citados | Implementado |
| CORS por propiedad (`CORS_ALLOWED_ORIGINS`), métodos acotados, `/**` | `CorsConfig.corsConfigurationSource` :15-25; activado en `SecurityConfig` :46; defectos locales 5173/5174 en `application.yml` :48 | Implementado (con riesgo de configuración, ver C-04) |
| Headers: solo `frameOptions(sameOrigin)`; `cacheControl` deshabilitado explícito | `SecurityConfig` :50-53; grep CSP/HSTS: 0 | Parcial |
| Registro de excepciones (warn/error) y errores al cliente sin detalle interno | `GlobalExceptionHandler` :27-52 (`log.warn` :44, `log.error("Error no controlado", ex)` :50) | Parcial (solo excepciones) |
| Registro/auditoría de logins, denegaciones 401/403 y acciones sensibles | Handlers :99-115 responden sin loguear; grep de `log.` en servicios: solo operación de proveedores IA (`ChatService`/`WatsonService`) | Ausente |
| MFA/2FA, OTP, WebAuthn | Grep: 0 | Ausente |
| Rate limiting, bloqueo por intentos o captcha en login | `AuthService.login` sin contador ni retardo; grep: 0 | Ausente |
| Revocación de tokens / logout en servidor | Stateless sin cookies ni endpoint de logout (D-34 §2); el chequeo de cuenta activa ocurre solo en el login | Ausente |
| Rotación/custodia dedicada de la clave JWT | Fallback hardcodeado en tres sitios y lógica duplicada (`secretoEfectivo()` vs constructor de `TokenService`); sin rotación constatada | Ausente |
| Protección de rutas en el frontend (`ProtectedRoute`/`RoleRoute`) | Constan en el informe Grupo 10 vía D-30 §2: restricción de interfaz; la autoridad efectiva es el backend | Implementado solo como UX (nunca se cita como control) |

## 3. Los cinco controles

Orden fijo exigido por la spec (DEC-083). Cada subsección sigue el mismo patrón: objetivo, implementación constatada, justificación riesgo→control, límites/brechas del propio control y evidencia/remisión.

### C-01 — 8.5 Secure authentication (implementado con brechas)

- **Objetivo (Anexo A 2022, 8.5):** que solo quien acredita identidad válida acceda, con autenticación segura acorde al riesgo.
- **Implementación constatada:** cadena stateless con JWT bearer y sin login por formulario ni HTTP Basic (`SecurityConfig` :44-81); token HS256 con `sub`, claim `rol`, `iat` y `exp` a 120 minutos (`TokenService.issue` :40-50); login que no distingue «usuario desconocido» de «contraseña incorrecta» (mismo 401 «Credenciales inválidas», `AuthService` :63 y :65), rechaza cuentas inactivas (403, :67-69) y emite el token con el rol de la base de datos (:70-71); contraseñas hasheadas con BCrypt al registrar (:50) y al crear asesores (`UserService` :92), verificadas con `matches` (:64); el registro público fuerza el rol cliente (:42-43) y el alta de asesores exige la ruta ADMIN.
- **Justificación (riesgo→control):** sin autenticación verificable, cualquier cliente podría suplantar a otro usuario o a un asesor y leer/agendar citas ajenas; el JWT firmado + BCrypt + rol desde BD cierran la suplantación básica y evitan guardar contraseñas en claro.
- **Límites y brechas:** sin MFA constatado; sin rate limiting, bloqueo por intentos ni captcha (fuerza bruta sin fricción, RS-02); política de contraseña débil (mínimo 6, sin complejidad, RS-05); sin revocación: un token robado vale hasta expirar y la desactivación de la cuenta no lo invalida (RS-04 y RS-07); el estado «activo» se comprueba solo en el login.
- **Evidencia/remisión:** `SecurityConfig` :44-81 y :99-108; `TokenService.issue` :40-50; `AuthService.login` :61-74 y `register` :42-50; `UserService.crearAsesor` :92; contrato detallado en D-34 §2.

### C-02 — 8.3 Information access restriction (implementado en código, no corroborado por ejecución)

- **Objetivo (Anexo A 2022, 8.3):** limitar el acceso a la información según la política de acceso definida, por rol y por propiedad de los datos.
- **Implementación constatada:** `requestMatchers` por método y ruta con `permitAll` acotado a registro/login y lecturas públicas de catálogo, `hasRole("ADMIN")` para el ABM de productos y la gestión de usuarios, `hasAnyRole("ADMIN","ASESOR")` para la lectura de citas y la aprobación, `authenticated()` para el resto y `anyRequest().authenticated()` como cierre (`SecurityConfig` :54-75); 401 «No autenticado» y 403 «Acceso denegado» genéricos (:99-115); identidad siempre desde el token —sujeto y claim de rol— en `CitaController` :55-92, `UserController` :35-37, `NotificacionController` :29-35 y `ChatController` :92-104; propiedad en servicios: el asesor crea citas solo en su propia agenda (`CitaService` :97-102), `validarPropiedad` permite al admin todo, al asesor solo sus citas y al cliente solo cancelar la suya (:196-210), y `NotificacionService` devuelve 403 si la notificación no pertenece al titular del token (:59-61).
- **Justificación (riesgo→control):** los datos sensibles del sistema son citas y cuentas por usuario; sin restricción por rol y propiedad, un cliente podría ver o cancelar citas ajenas y un asesor, las de otro asesor. Este control es la barrera directa contra ese acceso indebido (RS-03).
- **Límites y brechas:** no hay seguridad por método (`@PreAuthorize` y afines: grep 0), así que toda la autorización depende de que las rutas estén bien declaradas en `SecurityConfig` y de los chequeos de propiedad en servicios; la corrección está constatada solo por lectura —D-40 está bloqueado (0/7) y P01/P02 no verificaron login ni roles con evidencia—, por lo que el riesgo RS-03 queda «abierto-no verificado». `ProtectedRoute`/`RoleRoute` en el frontend son solo defensa de interfaz (UX) y **no** se cuentan como control: la autoridad efectiva es el backend.
- **Evidencia/remisión:** `SecurityConfig` :54-75 y :99-115; `CitaService` :97-102, :196-210; `NotificacionService` :59-61; controladores citados; ejecución en D-39/D-40.

### C-03 — 8.24 Use of cryptography (parcial, con brecha crítica)

- **Objetivo (Anexo A 2022, 8.24):** usar criptografía con gestión de claves acorde a la política adoptada, protegiendo confidencialidad e integridad.
- **Implementación constatada:** firma y validación HMAC HS256 del JWT —decoder `NimbusJwtDecoder.withSecretKey(...).macAlgorithm(HS256)` (`SecurityConfig.jwtDecoder` :87-91) y encoder `NimbusJwtEncoder` con clave `HmacSHA256` (`TokenService` :35-36, header HS256 :48)—; hash de contraseñas con BCrypt sin costo explícito (`SecurityConfig` :93-96; usos en `AuthService` :50/:64 y `UserService` :92); mínimo de 32 bytes UTF-8 para el secreto efectivo (`AppProperties.secretoEfectivo()` :21-27).
- **Justificación (riesgo→control):** el token es la única credencial de sesión en un esquema stateless; si la firma HS256 no existiera o las contraseñas se guardaran en claro, bastaría leer la base o el tránsito para suplantar usuarios. La criptografía constatada protege ambos frentes *cuando la clave es realmente secreta*.
- **Límites y brechas (crítica):** existe un **secreto por defecto hardcodeado** —presente en la constante de `AppProperties` (:12), replicado en el constructor de `TokenService` (:30, :33) y como defecto equivalente en `application.yml` (:45)— al que se recurre si `JWT_SECRET` falta, está vacío o es demasiado corto (valor no reproducido en este documento). Si el entorno no define un `JWT_SECRET` propio y fuerte, cualquiera que lea el repositorio puede forjar tokens válidos; desde estos textos **no consta** si algún despliegue en particular lo define. A ello se suma la lógica duplicada de fallback en dos sitios y la ausencia de rotación de clave constatada. Del lado de los datos demo solo cabe decir «hash demo presente en seed, no reproducido» (D-33).
- **Evidencia/remisión:** `SecurityConfig.jwtDecoder` :87-91; `TokenService` :27-38, :48; `AppProperties` :14-27; `SecurityConfig.passwordEncoder` :93-96. Riesgo asociado: RS-01.

### C-04 — 8.26 Application security requirements (parcial)

- **Objetivo (Anexo A 2022, 8.26):** definir y aplicar requisitos de seguridad para las aplicaciones en su desarrollo y uso.
- **Implementación constatada:** validación de entrada con bean validation —`@Valid` en `AuthController` :30,35, `ProductoController` :51,56, `CitaController` :66-90, `UserController` :58 y `NotificacionController` :34, más constraints (`@NotBlank`, `@Email`, `@Size`, `@Positive`…) en `RegisterRequest`, `LoginRequest`, `ProductoRequest`, `AgregarCitaRequest`, `ContactoDto` y `AsesorCreateRequest`—; CORS por propiedad con orígenes cerrados (defectos locales 5173/5174 vía `CORS_ALLOWED_ORIGINS`), métodos acotados y registro en `/**` (`CorsConfig` :15-25, activado en `SecurityConfig` :46); errores al cliente sin detalle interno (`GlobalExceptionHandler` :27-52: validación 400 con el primer campo, integridad 409 genérico, no controlado 500 «Error interno del servidor»); headers mínimos (`frameOptions(sameOrigin)` y `cacheControl` deshabilitado, `SecurityConfig` :50-53).
- **Justificación (riesgo→control):** la aplicación expone una API JSON consumida por dos frontends; sin validación de entrada, un payload mal formado llegaría a la lógica y a la base; sin CORS acotado y sin errores genéricos, un origen no autorizado o un atacante aprendería más de lo debido (RS-06 es el residuo de configuración de esta superficie).
- **Límites y brechas:** no se constatan requisitos de seguridad *aprobados y documentados fuera del código* —se reconstruyen desde la implementación (validación, CORS, errores), no desde una política previa—; `allowedHeaders("*")` convive con `allowCredentials(true)` (:19-20), riesgo que depende de que los orígenes permanezcan siempre en la lista cerrada de los dos fronts; sin CSP ni HSTS constatados (grep 0) y con `cacheControl` deshabilitado de forma explícita; sin WAF ni rate limiting constatables.
- **Evidencia/remisión:** controladores y DTO citados; `CorsConfig` :15-25; `GlobalExceptionHandler` :27-52; `SecurityConfig` :50-53. Riesgo asociado: RS-06.

### C-05 — 8.15 Logging (parcial débil)

- **Objetivo (Anexo A 2022, 8.15):** producir, guardar, proteger y analizar registros de actividad para apoyar la operación y la detección de eventos.
- **Implementación constatada:** solo el registro de excepciones —`log.warn` ante violación de integridad y `log.error("Error no controlado", ex)` ante una excepción no controlada (`GlobalExceptionHandler` :44 y :50)—, respondiendo al cliente mensajes genéricos.
- **Justificación (riesgo→control):** ante un ingreso indebido o un ataque, sin bitácora no hay forma de saber qué pasó ni cuándo; el registro de excepciones es, hoy, la única traza que permitiría siquiera empezar una investigación tras un error grave (RS-08).
- **Límites y brechas:** no hay log de autenticación (éxitos ni fracasos), ni de denegaciones 401/403 —los handlers de `SecurityConfig` :99-115 responden sin loguear— ni de acciones administrativas; el grep de `log.` en el resto de servicios solo halla registro de operación de proveedores de IA (`ChatService`/`WatsonService`). Tampoco se constatan almacenamiento protegido, retención ni análisis/revisión de registros. Por ello este control **no se afirma cumplido**: es parcial y débil, y deja la detección de eventos de seguridad sin evidencia.
- **Evidencia/remisión:** `GlobalExceptionHandler` :42-52; `SecurityConfig` :99-115; grep de `log.*` en servicios. Riesgo asociado: RS-08.

## 4. Matriz de riesgos de seguridad

Escala declarada antes de puntuar (DEC-086): **Probabilidad** e **Impacto** en {Bajo=1, Medio=2, Alto=3} —vocabulario de D-05— por juicio declarado caso a caso, sin frecuencias medidas. **Nivel = Probabilidad × Impacto** (1–9): Bajo ≤2, Medio 3–4, Alto ≥6. La tabla siguiente y la hoja `Matriz_Riesgos` del XLSX provienen del mismo inventario único (DEC-082): el XLSX manda en matriz, niveles y conteos —allí el Nivel y la Banda son fórmulas vivas—; si hubiera divergencia, se regenera desde el inventario.

| ID | Origen | Amenaza → vulnerabilidad | Activo | Dim C/I/D | Prob | Imp | Nivel (P×I) | Banda | Control(es) Anexo A | Estado residual | Responsable (rol) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RS-01 | Heredado (D-05) | Credenciales expuestas en el repositorio, reclasificado: forja de tokens si rige el secreto por defecto presente en código/configuración | Firma JWT / configuración | C | Medio (2) | Alto (3) | 6 | Alto | 8.24 | Abierto — control parcial constatado en código, sin prueba ejecutada que lo corrobore | Backend (rol) |
| RS-02 | Nuevo | Fuerza bruta o relleno de credenciales en el login sin rate limiting, bloqueo ni MFA | Cuentas | C | Medio (2) | Alto (3) | 6 | Alto | 8.5 | Abierto — control parcial constatado en código, sin prueba ejecutada que lo corrobore | Backend (rol) |
| RS-03 | Nuevo | Acceso indebido por rol o propiedad no corroborado por ejecución (correcto solo por lectura; D-40 bloqueado) | Datos de citas y usuarios | C/I | Bajo (1) | Alto (3) | 3 | Medio | 8.3 | Abierto-no verificado — control parcial constatado en código, sin prueba ejecutada que lo corrobore | Backend (rol) |
| RS-04 | Nuevo | Robo o replay de token Bearer en la ventana de 120 minutos sin revocación ni logout en servidor | Sesión / cuentas | C/I | Medio (2) | Alto (3) | 6 | Alto | 8.5 | Abierto — control parcial constatado en código, sin prueba ejecutada que lo corrobore | Backend (rol) |
| RS-05 | Nuevo | Contraseña débil admitida: mínimo 6 caracteres sin complejidad exigida | Cuentas | C | Medio (2) | Medio (2) | 4 | Medio | 8.5 | Abierto — control parcial constatado en código, sin prueba ejecutada que lo corrobore | Backend (rol) |
| RS-06 | Nuevo | CORS con allowedHeaders "*" y credenciales permitidas si los orígenes se configuran mal | API / orígenes | C/I | Bajo (1) | Medio (2) | 2 | Bajo | 8.26 | Abierto condicional a la configuración — control parcial constatado en código, sin prueba ejecutada que lo corrobore | Backend con frontend (rol) |
| RS-07 | Nuevo | Cuenta desactivada que conserva un token ya emitido hasta que expire (activo comprobado solo en el login) | Cuentas | C/I | Bajo (1) | Medio (2) | 2 | Bajo | 8.5; brecha 5.18 | Abierto — control parcial constatado en código, sin prueba ejecutada que lo corrobore | Backend (rol) |
| RS-08 | Nuevo | Sin auditoría de eventos de seguridad (logins, denegaciones 401/403, acciones administrativas): detección tardía | Registros / trazabilidad | I/D | Medio (2) | Alto (3) | 6 | Alto | 8.15 | Abierto — control parcial constatado en código, sin prueba ejecutada que lo corrobore | Backend (rol) |

**Lectura de la matriz.** Ocho riesgos: 1 heredado y reclasificado (RS-01) y 7 nuevos de seguridad (RS-02…RS-08); por banda, 4 Altos (RS-01, RS-02, RS-04, RS-08), 2 Medios (RS-03, RS-05) y 2 Bajos (RS-06, RS-07) por la fórmula P×I. Ningún residual está cerrado: todos quedan abiertos porque la constatación es por lectura y no hay prueba ejecutada que los corrobore (DEC-085). Los conteos vivos por banda, origen y control están en la hoja `Resumen` del XLSX (`D-42-matriz-riesgos-seguridad.xlsx`); el método y la verificación de fórmulas, en su hoja `Metodologia`.

## 5. Brechas fuera de los cinco controles

Controles del Anexo A 2022 que el contenido no incluye entre los cinco y que aquí se declaran como brechas honestas, no como controles afirmados:

| Control | Qué falta | Por qué no se afirma |
|---|---|---|
| 5.15 Access control | Una política de control de acceso documentada de la que deriven las reglas | Solo se constata la implementación en `SecurityConfig`/servicios (cubierta por C-02 como 8.3); no hay documento de política leído |
| 5.17 Authentication information | Un proceso de gestión de la información de autenticación (asignación, cambio, revocación) | Cambios y revocación no constatados; el login es stateless sin logout (ver C-01) |
| 5.18 Access rights | Revisión periódica y retiro de derechos de acceso | No se constata revisión ni retiro; la desactivación ni siquiera invalida el token emitido (RS-07) |
| 8.2 Privileged access rights | Gestión del ciclo de cuentas privilegiadas (ADMIN/asesor) | El alta de asesores está protegida por ruta ADMIN, pero no se constata un ciclo completo de privilegios |
| 8.13 Information backup | Respaldo de información con evidencia de corridas | Sin evidencia de respaldos ejecutados en las fuentes leídas |
| 8.16 Monitoring | Monitoreo de actividades/eventos de seguridad | Ausencia de auditoría constatada (C-05/RS-08) |
| 8.29 Security testing in development and acceptance | Pruebas de seguridad ejecutadas | Pendientes: planificadas en D-39 y bloqueadas en D-40 (0/7, DEC-077) |

Además quedan **dentro** de los cinco controles, como límites ya declarados: MFA (C-01), rate limiting/WAF (C-01/C-04), rotación de la clave JWT (C-03) y protección/análisis de logs (C-05). Ninguna de estas piezas se da por existente sin evidencia en el código leído.

## 6. Trazabilidad con D-05 (registro de riesgos)

La Tabla 20 de D-05 (`_fuentes/D-05-tabla-20-extraida.md`, solo lectura; D-05 intacto) registra seis riesgos de gestión del proyecto. Su relación con esta matriz (DEC-084) es:

- **Heredado y reclasificado → RS-01.** «Credenciales expuestas en el repositorio» (Impacto Alto, Probabilidad Media, responsable backend) pasa a escenario de seguridad con evidencia nueva del código: el secreto JWT por defecto presente en `AppProperties`, `TokenService` y `application.yml` (C-03), que permitiría forjar tokens si rige en el entorno. Cambia así de riesgo de proyecto a riesgo de seguridad, conservando origen, activo (firma/configuración) y responsable por rol.
- **No heredados (siguen vigentes solo en D-05).** «Datos reales no disponibles», «Demora en la integración frontend–API», «Solapamiento de citas», «Entregas sin evidencias» y «Cambios de alcance» son riesgos de gestión del proyecto: D-42 no los modifica ni los duplica.
- **Nuevos (RS-02…RS-08).** Nacidos de la lectura del código de seguridad: fuerza bruta sin rate limiting, acceso por rol/propiedad no corroborado por ejecución, replay de token sin revocación, contraseña débil admitida, CORS permisivo condicionado a la configuración, token válido tras la desactivación y ausencia de auditoría.

## 7. Referencias

**Fuentes del proyecto (implementación constatada).**

- Monorepo hermano `../SERVITEC-Monorepo`, rama `feat/paul-cambios`, HEAD `824491c8c928f526c32a1a9c910139a267b8b7b9` (constatado por `.git/HEAD` y su ref, relectura 2026-12-10, sin fetch): `SecurityConfig`, `AppProperties`, `CorsConfig`, `TokenService`, `JwtAuthoritiesConverter`, `AuthService`, `UserService`, `CitaService`, `NotificacionService`, `GlobalExceptionHandler`, DTO y controladores citados en cada control; de `application.yml` solo se citan nombres de propiedad y el valor numérico de expiración (120).
- D-30 — Documento de arquitectura (y `_fuentes/D-30-extraccion-capitulo-4.md`): capas y rutas; su §2 respalda la lectura de `ProtectedRoute`/`RoleRoute` como interfaz y las cautelas P[217]/P[226] vía informe Grupo 10.
- D-34 — Especificación de API, §§2 y 4: emisión/validación del token, expiración de 120 minutos, ausencia de logout en servidor e identidad desde el JWT.
- D-05 — Registro de riesgos y `_fuentes/D-05-tabla-20-extraida.md` (Tabla 20, solo lectura): origen de RS-01 y de los cinco riesgos no heredados.
- D-33 — Scripts de base de datos: la única mención admisible aquí es «hash demo presente en seed, no reproducido».
- D-39 / D-40: plan y reporte de ejecución (bloqueado, 0/7; DEC-077), remitidos como evidencia pendiente, nunca como prueba superada.

**Fuentes web (referencial consultado, distinguido de la implementación constatada).**

- ISO — página oficial de la norma (edición 3, 2022-10; exige tratamiento de riesgos y Declaración de Aplicabilidad, sin prescribir formato de documento): https://www.iso.org/standard/27001
- IseoBlue — lista de los 93 controles del Anexo A 2022 con su numeración, usada para verificar los títulos 8.5 *Secure authentication*, 8.3 *Information access restriction*, 8.24 *Use of cryptography*, 8.26 *Application security requirements* y 8.15 *Logging*: https://iseoblue.com/iso-27001/annex-a/iso-27001-controls-list/
- Texto de la norma contrastado en espejo para los controles excluidos (5.15, 5.17, 5.18, 8.2, 8.13): solo como referencia de numeración para §5.
- NexoDocs — guía de matriz de riesgos (columnas mínimas, escala P×I declarada, criterio de aceptación, dueño y formato Excel práctico): referencial de método para §4 y `Metodologia`; el desvío frente a su recomendación Word/PDF + SoA completa está declarado en DEC-082 (este curso pide `.md` + `.xlsx`, exactamente cinco controles y matriz).

La numeración y los títulos del Anexo A citados son los verificados en esas fuentes; todo lo afirmado sobre SERVITEC procede exclusivamente de la lectura del código y de los entregables D-30/D-34/D-05 arriba citados.
