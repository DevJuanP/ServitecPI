# D-40 — Manifiesto de ejecución

> Registro comando a comando de la corrida de D-40 (2026-12-10). Ninguna salida de test se afirma sin haber ocurrido en esta sesión: la compuerta de herramientas del paso 2 denegó los comandos build y, conforme a la spec (rama Bloqueado-total), no se ejecutaron más comandos de build ni corridas parciales.

| Campo | Valor |
|---|---|
| Entregable | D-40 — Reporte de ejecución |
| Fecha de la corrida | 2026-12-10 (hora no constatada: ningún comando shell con permiso devolvió hora) |
| Rama de este repo | `entregable/D-40-reporte-de-ejecucion` (confirmada con `git status`: «On branch entregable/D-40-reporte-de-ejecucion», árbol limpio al inicio) |
| HEAD del monorepo (real ejecutado) | `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9`, constatado por lectura de archivos (método §1), no por `git rev-parse` (denegado). Es distinto del auditado en D-36/D-34/D-38 (`main@33a17d8…`); se registra el real, sin checkout |
| Roles (E7) | Ejecuta: Sebastian Alejandro (titular de D-40). Corrige defectos: Juan (fuera de esta corrida; no se corrigió código). Supervisa: Sebastian F. |
| Versiones java/mvn/node | **No constatadas**: `java -version` y `.\mvnw.cmd -version` denegados (§2). En el `pom.xml` leído constan Spring Boot 4.1.0 y `java.version=17` como configuración del proyecto (no como versión observada de la máquina); D-38/README exigen JDK 21 y anotan que el equipo usa 17 — discrepancia no corregida en esta corrida |
| BD de prueba | `servitec_test` vía perfil `test` (`application-test.yml` en `src/test/resources`: `jdbc:postgresql://localhost:5432/servitec_test`, Flyway `filesystem:../../db/migrations`, `ddl-auto: validate`). Existencia/migración de `servitec_test` en el PostgreSQL local: **no verificada** (sin shell ni `db:verify`, §3) |

## 1. Constataciones por lectura (sin shell), antes de cualquier corrida

Lecturas realizadas en esta corrida (repo ServitecPI y monorepo hermano `../SERVITEC-Monorepo`, solo lectura):

- D-39 `D-39-plan-pruebas.md` §§3, 5, 8 y 10 completos, y `_fuentes/D-39-extraccion-tabla17.md` referenciado; D-34 §§2.1/7.2 (ruta #19 `GET /api/user` ADMIN) por búsqueda en `D-34-especificacion-api-rest.md`.
- `ApiIntegrationTest.java` completo: `p01LoginValido` (l60-66), `p02AccesoNoAutorizado` (l69-76), `p03CrearCitaDisponible` (l79-94), `p04ConflictoDeHorario` (l97-111), `p05CancelarCita` (l114-127), `p06CatalogoPorCategoria` (l130-142); complementarios `p08ControlDeStock` (l145-166), `p09ConsultarCitas` (l169-184), `p10ConsultarDisponibilidad` (l187-203), `p11CicloDeEstados` (l206-234), `p12AltaDeAsesores` (l237-267), `p13CancelarPorAsesorYNotificacion` (l270-298). Clase con `@SpringBootTest` + `@ActiveProfiles("test")` + `@Transactional` (rollback por método). No se transcribe ningún valor de contraseña del código en este manifiesto ni en las evidencias.
- `P07DatabaseFailureTest.java` (l30-38): mockea `ProductoService.publicos(null, null)` para lanzar `DataAccessResourceFailureException` y espera `GET /api/productos` → 500 con `$.error` no vacío. `BootstrapContextTest.java` (l11-14): `contextLoads()` con perfil `test`.
- `application-test.yml` (en `apps/api/src/test/resources/`, no en `src/main/resources`): datasource `servitec_test`, Flyway filesystem `../../db/migrations`, `ddl-auto: validate`.
- `pom.xml` de `apps/api`: parent Spring Boot 4.1.0, `java.version` 17, artefacto `servitec-api 0.0.1-SNAPSHOT`.
- `GlobalExceptionHandler.java` l48-52: ante `Exception` registra `log.error("Error no controlado", ex)` y devuelve 500 `{"error":"Error interno del servidor"}`.
- HEAD del monorepo por archivos: `.git/HEAD` → `ref: refs/heads/feat/paul-cambios`; `.git/refs/heads/feat/paul-cambios` → `824491c8c928f526c32a1a9c910139a267b8b7b9`.
- `tools/db-setup/`: **sin `node_modules`** (entradas: `src/`, `.env`, `.env.example`, `package-lock.json`, `package.json`, `README.md`). Scripts en `package.json` l10-16: `setup`, `db:create`, `db:migrate`, `db:verify`, `db:reset`. No se leyó ningún valor de `.env*` (solo existencia).
- `apps/api/`: existen `mvnw` y `mvnw.cmd`; **no existe `target/`** (sin reportes Surefire previos reutilizables en disco).
- Raíz del monorepo: `.env`/`.env.example`/`dev-env.ps1` — solo existencia constatada en planificación; ningún valor leído, `dev-env.ps1` no cargado.

Método declarado para el HEAD: lectura directa de `.git/HEAD` y de `.git/refs/heads/feat/paul-cambios` porque `git rev-parse HEAD` fue denegado por la shell (§2).

### Cierre anticipado E4 (antes de la primera corrida — no hubo corrida)

Cerrado por lectura el 2026-12-10, antes de cualquier intento de build, por caso (método · endpoint D-34 · datos del propio test · observable exigible). Los datos se describen desde el código leído, sin valores inventados ni secretos transcritos:

| Caso | Método | Endpoint | Datos (del propio test) | Observable exigible |
|---|---|---|---|---|
| P01 | `p01LoginValido` | `POST /api/auth/login` (#2) | Cuenta cliente demo `@servitec.pe` del test | 200 «Login exitoso», token no vacío, rol `cliente` |
| P02 | `p02AccesoNoAutorizado` | `GET /api/user` (#19) | Sin token; luego cuenta cliente demo | 401 sin token; 403 con token cliente |
| P03 | `p03CrearCitaDisponible` | `POST /api/cita/agregarCita` (#13) | Cliente demo; asesor por correo demo; tipoCitaId 1; franja fija ISO del test | 201 «Cita registrada con éxito», `cita.estado=Pendiente`, `findById` presente |
| P04 | `p04ConflictoDeHorario` | `POST /api/cita/agregarCita` (#13) ×2 | Mismos datos que P03, repetidos | Primer POST 201; segundo 409 |
| P05 | `p05CancelarCita` | `POST /api/cita/cancelarCita` (#16) | Cita creada por el propio método | 200 «Cita cancelada»; mismo id con estado `Cancelada` en repo |
| P06 | `p06CatalogoPorCategoria` | `GET /api/productos?categoria=laptops` (#4) | Categoría `laptops` | 200; tamaño = `findPublico("laptops", null)`; todo `categoria.name=laptops`, `stock>0` |
| P07 | `p07BaseDeDatosCaida` | `GET /api/productos` (#4) | `ProductoService` mockeado (`DataAccessResourceFailureException`) | 500 con `$.error` no vacío **y** asiento ERROR «Error no controlado» en consola (método B simulado, DEC-071) |

E5 (trazabilidad y críticos P01–P06 congelados, DEC-069) no se modified: ningún cambio de categoría ni de conjunto crítico en esta corrida.

## 2. Compuerta de herramientas (paso 2) — comandos exactos y denegaciones literales

Un comando por llamada, sin compuestos. Cada denegación se transcribe literal y **no se reintentó el mismo comando**:

| # | Comando exacto | Workdir | Resultado literal |
|---|---|---|---|
| 1 | `git status` | ServitecPI | Permitido: «On branch entregable/D-40-reporte-de-ejecucion / nothing to commit, working tree clean» |
| 2 | `git rev-parse HEAD` | `../SERVITEC-Monorepo` | **Denegado:** `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}` |
| 3 | `java -version` | ServitecPI | **Denegado:** `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}` |
| 4 | `.\mvnw.cmd -version` | `../SERVITEC-Monorepo/apps/api` | **Denegado:** `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}` |

Consecuencia (spec paso 2): al estar (b) `java -version` y (c) `mvnw -version` denegados, se entra en la **rama Bloqueado-total**: no más comandos build, sin corridas parciales fingidas. Los pasos 4 (smoke `BootstrapContextTest`) y 5 (corrida de la batería) **no se intentaron**, por aplicación directa de esa regla. Tampoco se probaron variantes bash `./mvnw` (sería reintentar la compuerta (c) por otra forma).

## 3. Compuerta de entorno E2/E3 en forma aplicable (paso 3)

- No se levantó el stack D-38 (API :8080, front :5173, admin :5174): MockMvc no abre puertos y la spec declara esta desviación (no constatable levantar servicios en sesión subagente).
- `tools/db-setup/node_modules`: **no existe** (lectura §1) y `npm` no se intentó por la regla anterior; no se hizo `npm install` (prohibido en esta corrida). Por tanto `npm run db:verify` **no se ejecutó**: E2/E3 por la vía `db:verify` = «no verificado por este medio», motivo: ausencia de `node_modules` + compuerta build denegada. La evidencia sustituta prevista (smoke del paso 4 con Flyway `validate` y consultas sembradas) tampoco pudo ejecutarse por la misma denegación.
- `dev-env.ps1` no cargado. No se fijó `SPRING_DATASOURCE_URL` en ninguna sesión: ningún comando build llegó a ejecutarse.
- Servicios en :8080/:5173/:5174 y escucha de PostgreSQL en 5432: **no constatados** (sin shell permitida para comprobarlos; no se afirma que estén arriba ni abajo).

## 4. Pasos 4 y 5: no ejecutados (motivo)

- Paso 4 (smoke `.\mvnw.cmd test -Dtest=BootstrapContextTest`): no intentado — rama Bloqueado-total del paso 2.
- Paso 5 (corrida única `.\mvnw.cmd test -Dtest=ApiIntegrationTest,P07DatabaseFailureTest`): no intentado — ídem. Sin fallback, sin re-corridas, sin comandos compuestos.
- Por tanto **no existen** `target/surefire-reports/*.txt` ni `TEST-*.xml` de esta corrida que extraer. No se depositó XML crudo (la spec lo prohíbe por el bloque `properties` JVM) ni ningún artefacto de corridas anteriores: se constató por lectura que `apps/api/target/` no existe en disco.

## 5. Extracción de evidencia (paso 6)

No hubo salida Surefire que extraer. Las evidencias `_evidencias/D-40-01…07-*.txt` son el **registro del intento bloqueado** por caso: comando intentado, denegación literal, HEAD real leído y veredicto Bloqueado. Declaración de sanitización: ningún `.txt` contiene tokens, cabeceras `Authorization`, contraseñas ni rutas absolutas de usuario; los correos demo `@servitec.pe`, visibles a propósito (AGENTS.md), no llegaron a imprimirse porque ningún test corrió. No se creó `D-40-08-complementarios.txt` (p08–p13 no corrieron) ni captura PNG de P03 (sin stack constatado; hueco declarado en P03 y en su `.txt`).

## 6. P07: constancia de la vía real no ejecutada (paso 7)

Las tres condiciones exigidas por DEC-071 para el método A no se dan ni se constatan en esta sesión:

1. **Instancia PostgreSQL separada** de la demo `servitec`: no consta ninguna; el PostgreSQL local compartido sirve a la BD demo principal.
2. **API corriendo contra esa instancia separada**: no consta ninguna API corriendo (sin shell para comprobar puertos).
3. **Control seguro de parada/reinicio**: no existe ese control; detener el servicio local afectaría los datos demo de sustentación.

Por ello no se intentó parada alguna de BD ni de servicios, y no se tocó `servitec_test` fuera del (no ejecutado) comportamiento normal del perfil `test`. El método B simulado tampoco pudo ejecutarse (compuerta denegada): el asiento ERROR buscado consta como «no presente en consola capturada» en `D-40-07-p07-api-sin-bd.txt`.

## 7. Tabla E1–E7 en forma aplicable (DEC-070)

| Criterio | Estado en esta corrida | Motivo / evidencia |
|---|---|---|
| E1 Plan vigente (D-39 hecho) | Cumple | D-39 `hecho` en el JSON; dependencia de D-40 satisfecha |
| E2 Entorno (forma aplicable: BD de prueba alcanzable/migrada) | **No verificado** | `db:verify` no ejecutable (sin `node_modules`) y compuerta build denegada; stack por puertos no levantado (desviación declarada) |
| E3 Datos demo (cuentas, catálogo, tipos, franjas) | **No verificado** | Sin `db:verify` ni smoke; los métodos leídos usan cuentas demo `@servitec.pe` y una franja/tipo fijos del propio test |
| E4 Casos completados antes de correr | Cumple (cierre por lectura §1) | Tabla método/endpoint/datos/observable cerrada el 2026-12-10 antes de cualquier intento build; ninguna corrida llegó a ejecutarse |
| E5 Trazabilidad/críticos congelados (DEC-069) | Cumple | Sin cambios de categoría ni de conjunto crítico P01–P06 |
| E6 Smoke previo | **No cumplido** | No ejecutado: compuerta denegada (paso 2); no es una ejecución parcial |
| E7 Roles registrados | Cumple | Ejecuta Sebastian Alejandro; corrige Juan (fuera de esta corrida); supervisa Sebastian F. (reporte §1) |

## 8. Hashes y cierre

- Hashes SHA-256 de las evidencias: **no calculados** — ningún comando de hash fue ejecutado en esta corrida (la compuerta denegó los comandos build y la rama Bloqueado-total prohíbe comandos build adicionales; no se inventa ningún hash).
- Regeneración: **permitida y ejecutada** en el paso de cierre, en este orden: `python build.py` → «Generado: index.html»; `python entregables/generar-entregables.py` → «OK: 44 fichas + README.md (27 completados, 5 iniciados, 12 pendientes)». Por tanto el JSON pudo pasar a `hecho` (variante B) con las salidas consistentes; la ficha `D-40-reporte-de-ejecucion.md` y `index.html` no se editaron a mano. (El `DEC-076` anexo cubre la rama de bloqueo de la corrida; la contingencia de regeneración denegada de ese texto no ocurrió.)
- Nada del monorepo se versionó: no se creó ni se modificó ningún archivo allí (su eventual `target/` no existe; esta corrida no lo generó).
