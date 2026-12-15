# D-40 — Reporte de ejecución

| Campo | Valor |
|---|---|
| Entregable | D-40 — Reporte de ejecución (Proyecto Integrador 02423) |
| Responsables | Ejecuta: Sebastian Alejandro Alegria Quispe (titular). Corrige defectos: Juan (fuera de esta corrida). Supervisa: Sebastian F. |
| Fuentes | Tabla 17 real y criterios de D-39 (`D-39-plan-pruebas.md` §§3/5/8/10); endpoints de D-34; suite JUnit/MockMvc del repositorio final `../repos-finales/Servitec-api` (`main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`, auditoría 2026-12-15, `docs/repos-finales.md` §1–§3; 17 métodos en 4 clases); manifiesto `_fuentes/D-40-manifiesto-ejecucion.md` |
| Destino | `entregables/D-40-reporte-de-ejecucion/` |
| **Resultado de la corrida** | **Intento bloqueado (0/7 ejecutados con evidencia) — motivo actualizado en la 3.ª corrida (2026-12-15, DEC-184) contra Servitec-api `main@8366a31d1f2f7a724b063dafbe0a296d41fbe152`.** Compuertas Java 25.0.4.1 Temurin y Maven 3.9.16 OK vía `python -c` + subprocess (RC 0), PostgreSQL alcanzable en `localhost:5432` por TCP (sin `psql`/`pg_isready` en PATH). El smoke de contexto `BootstrapContextTest` (prechequeo E2/E6), ejecutado sobre una copia temporal de `Servitec-api` (clon intacto) con `SPRING_DATASOURCE_URL=jdbc:postgresql://localhost:5432/servitec_test` explícita, resultó **RC 1 / BUILD FAILURE / `Tests run: 1, Failures: 0, Errors: 1`** con error literal de autenticación PostgreSQL (`FATAL: la autentificación password falló para el usuario «<usuario>»`; sin línea `Database:` ni Flyway/Hibernate validate alcanzados); según D-39 §8 la batería se suspende. Por lectura del repo final, el perfil test (`ddl-auto: validate`, `application-test.yml:8`) exige `chat_messages`, que ninguna migración Flyway V1–V5 crea (`V5__chat_feedback.sql:1-8` solo `ALTER TABLE IF EXISTS`; la crea Hibernate con `ddl-auto=update` en ejecución principal, `application.yml:18`) y `ChatMessage.java:11-40` la mapea. Ningún veredicto Aprobado/Reprobado se afirma: los siete casos quedan **Bloqueado** (§3). Este reporte conserva las pasadas 2026-12-10 sobre el monorepo legado como procedencia histórica (§8 / manifiesto §§1–8), no como estado actual |

## 1. Cabecera de la ejecución (build / entorno)

En el patrón de los reportes de ciclo: build real, entorno, qué corrió y qué no, veredicto por caso, defectos, criterios de salida, riesgos. Todo conteo sale de lo ejecutado en esta sesión o se rotula «no constatado / no ejecutado».

| Campo | Valor constatado |
|---|---|
| Fecha | 3.ª corrida: 2026-12-15 (consola del smoke: 05:51:06–05:51:08 −05:00). Pasadas históricas: 2026-12-10 (consola: 10:02 y 10:03 −05:00) |
| HEAD real ejecutado | `Servitec-api` (repo final) `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`, leído en `.git/HEAD` (`ref: refs/heads/main`) y `.git/refs/heads/main`; ejecutado sobre copia temporal fuera de `../repos-finales/` (clones intactos: sin `target/`, `git status` vacío). Procedencia histórica: pasadas 2026-12-10 sobre el monorepo legado `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9` (`apps/api`) |
| Versiones observadas | 3.ª corrida: **Java 25.0.4.1** (Temurin 25.0.4.1+1) y **Apache Maven 3.9.16** vía `python -c` + subprocess, RC 0; `pom.xml:10,22` Spring Boot 4.1.0 / `java.version` 17; node no constatado ni usado. Histórico 2026-12-10: mismos valores Java 25.0.4.1 / Maven 3.9.16 |
| Entorno previsto | `Servitec-api` perfil `test` (`application-test.yml`): `servitec_test` (`:3`), `ddl-auto: validate` (`:8`), Flyway `${SPRING_FLYWAY_LOCATIONS:filesystem:db/migrations}` (`:12`); sin abrir puertos (DEC-070). Stack D-38 por puertos (:8080/:5173/:5174) **no levantado ni constatado** — desviación declarada. Monorepo legado histórico: ruta `../../db/migrations` |
| Qué corrió | 3.ª corrida (2026-12-15): compuertas java/mvnw y verificación TCP de PostgreSQL (127.0.0.1:5432 connect_ex=0; `psql`/`pg_isready` ausentes del PATH); copia temporal de `Servitec-api` en `<TEMP>/opencode/D-40-run-2026-12-15/Servitec-api` (clon intacto); **smoke** `BootstrapContextTest` con `SPRING_DATASOURCE_URL=jdbc:postgresql://localhost:5432/servitec_test` explícita → RC 1, BUILD FAILURE, `Tests run: 1, Failures: 0, Errors: 1`, error de autenticación PostgreSQL (`FATAL: la autentificación password falló para el usuario «<usuario>»`), sin línea `Database:` ni Flyway/Hibernate validate alcanzados. Evidencia: `_evidencias/D-40-10-corrida-servitec-api-2026-12-15.txt`. Histórico 2026-12-10: dos intentos de smoke sobre monorepo legado (1.º resolvió `servitec` principal y se paró; 2.º contra `servitec_test` falló por `Schema validation: missing table [chat_messages]`, Flyway v4 «up to date»), `_evidencias/D-40-09-smoke-contexto.txt`. En ninguno corrió un test de negocio |
| Qué no corrió | La batería (`ApiIntegrationTest` p01–p06/p08–p13 y `P07DatabaseFailureTest`): suspendida por E2/E6 tras el smoke fallido (D-39 §8). `ChatRateLimitServiceTest` (3 métodos unitarios de C-04, sin Spring) no forma parte de la batería Tabla 17 ni de la evidencia P01–P07. El «14/14» del changelog del README (histórico 2026-10-18) **no** se cita como evidencia |

## 2. Método (DEC-070/071/072/073/075)

- Fuente de la suite (repo final `Servitec-api`, auditoría 2026-12-15): **17 métodos en 4 clases** — `ApiIntegrationTest` 12 (`ApiIntegrationTest.java:59-298`: p01–p06 críticos y complementarios p08–p13), `P07DatabaseFailureTest` 1 (`:30-38`, método B simulado con `@MockitoBean ProductoService` y `DataAccessResourceFailureException`), `BootstrapContextTest` 1 (`:11-13`, smoke E2/E6) y `service/ChatRateLimitServiceTest` 3 (`service/ChatRateLimitServiceTest.java:14-43`, unitarios de chat C-04 fuera de la batería Tabla 17). `ApiIntegrationTest` lleva `@SpringBootTest` + `@AutoConfigureMockMvc` + `@ActiveProfiles("test")` + `@Transactional` (`:31-35`) y usa cuentas demo `@servitec.pe` (contraseña demo no transcrita).
- Método primario predeclarado: tras el smoke `BootstrapContextTest`, una corrida única `.\mvnw.cmd test -Dtest=ApiIntegrationTest,P07DatabaseFailureTest` sobre una copia temporal de `Servitec-api` (no el clon de solo lectura), con `SPRING_DATASOURCE_URL=jdbc:postgresql://localhost:5432/servitec_test` explícita en el env del subprocess y fallback predeclarado (`mvnw test` a secas) solo si `-Dtest=` era rechazado (no aplicó). En la 3.ª corrida (2026-12-15) las compuertas `java -version`/`mvnw -version` funcionaron vía `python -c` + subprocess (Java 25.0.4.1, Maven 3.9.16, RC 0), pero el smoke **falló** con RC 1 / `Tests run: 1, Failures: 0, Errors: 1` por autenticación PostgreSQL contra `servitec_test` (sin alcanzar Flyway ni Hibernate validate). La batería nunca se lanzó (D-39 §8: fallo de E2/E6 suspende P01–P06 y P07-B, que también necesita contexto). Nota histórica: las pasadas 2026-12-10 usaron `apps/api` del monorepo legado (smoke fallido por `missing table [chat_messages]` con Flyway v4).
- Mapeo método→caso: `p01LoginValido`→P01, `p02AccesoNoAutorizado`→P02, `p03CrearCitaDisponible`→P03, `p04ConflictoDeHorario`→P04, `p05CancelarCita`→P05, `p06CatalogoPorCategoria`→P06; `p07BaseDeDatosCaida`→P07 por método B simulado (mock del servicio, DEC-071); p08–p13 complementarios proporcionales, no casos nuevos.
- Alcance evidenciado si hubiera corrido: API + BD de prueba `servitec_test` vía MockMvc (sistema distinto a la interfaz web aunque los escenarios coincidan con la Tabla 17). No se afirma entorno por puertos ni interfaz web.
- Regla de veredicto (DEC-072): cada caso se juzga contra su literal de la Tabla 17 + observable de endpoint D-34; los subchequeos derivados no ejercitados afectan solo a S4. Excepción: el «registrado» de P07 exige asiento ERROR en consola (DEC-071).
- Errores de entorno/herramienta ⇒ **Bloqueado**, nunca Reprobado, y no son defectos de producto (§4).

## 3. Resultados por caso

**Motivo exacto de bloqueo (idéntico en los siete casos, actualizado en la 3.ª corrida 2026-12-15, DEC-184):** el smoke de contexto previo a la batería (`BootstrapContextTest`) falla al cargar el ApplicationContext. En la 3.ª corrida contra el repo final (`Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`, copia temporal, `SPRING_DATASOURCE_URL=jdbc:postgresql://localhost:5432/servitec_test` explícita) la consola dio RC 1, BUILD FAILURE y `Tests run: 1, Failures: 0, Errors: 1` con error literal `FATAL: la autentificación password falló para el usuario «<usuario>»` (PSQLException de autenticación antes de Flyway/Hibernate; sin línea `Database:` ni líneas Flyway de validación/migración ni línea Hibernate `missing table` en la salida; ninguna versión de esquema se infiere de esta corrida). Por lectura del repo final: el perfil `test` usa `ddl-auto: validate` (`application-test.yml:8`) y Flyway `filesystem:db/migrations` (`:12`); las migraciones son V1–V5 + R__01–R__04 y `V5__chat_feedback.sql:1-8` solo hace `ALTER TABLE IF EXISTS chat_messages ADD COLUMN ...` (ninguna migración de `db/migrations/` crea la tabla: solo se nombra en `V5:2,5`), que la crea Hibernate con `ddl-auto: update` en ejecución principal (`application.yml:18`); la entidad `ChatMessage` (`ChatMessage.java:11-40`, 8 campos, índice `idx_chat_messages_usuario`) la exige en `validate`, así que en una BD de prueba migrada solo por Flyway el validate fallaría por `missing table [chat_messages]`. JUnit/Surefire registra error del smoke, no de ningún caso P: por D-39 §8 (suspensión si fallan E2/E6) ningún método core se ejecutó. Procedencia histórica 2026-12-10 (monorepo legado): el smoke contra `servitec_test` dio Flyway v4 «up to date» (8 migraciones validadas) y `Schema validation: missing table [chat_messages]`; el 1.er intento histórico, sin fijar URL, resolvió la BD principal `servitec` (solo validó Flyway «up to date» y se paró). Detalle actual comandos/literales en `_evidencias/D-40-10-corrida-servitec-api-2026-12-15.txt`, histórico en `D-40-09-smoke-contexto.txt` y manifiesto (§9 y §§1–8).

| Caso | Escenario (literal Tabla 17) | Método previsto | Resultado actual | Veredicto | Defecto | Evidencia |
|---|---|---|---|---|---|---|
| P01 | Inicio de sesión con credenciales válidas («Acceso según rol») | `p01LoginValido` | No ejecutado | **Bloqueado** | — (error de entorno, no defecto) | `_evidencias/D-40-01-p01-login.txt` + `D-40-10-corrida-servitec-api-2026-12-15.txt` |
| P02 | Intento de acceso no autorizado («Rechazo de acceso») | `p02AccesoNoAutorizado` | No ejecutado | **Bloqueado** | — | `_evidencias/D-40-02-p02-acceso-no-autorizado.txt` + `D-40-10-corrida-servitec-api-2026-12-15.txt` |
| P03 | Crear cita disponible («Registro en BD y confirmación en interfaz») | `p03CrearCitaDisponible` | No ejecutado; sin captura de interfaz (hueco declarado) | **Bloqueado** | — | `_evidencias/D-40-03-p03-crear-cita.txt` + `D-40-10-corrida-servitec-api-2026-12-15.txt` |
| P04 | Conflicto de horario («Evitar duplicidad de citas») | `p04ConflictoDeHorario` | No ejecutado | **Bloqueado** | — | `_evidencias/D-40-04-p04-conflicto-horario.txt` + `D-40-10-corrida-servitec-api-2026-12-15.txt` |
| P05 | Cancelar una cita («Estado actualizado en BD») | `p05CancelarCita` | No ejecutado | **Bloqueado** | — | `_evidencias/D-40-05-p05-cancelar-cita.txt` + `D-40-10-corrida-servitec-api-2026-12-15.txt` |
| P06 | Consultar catálogo por categoría («Listado coherente con BD») | `p06CatalogoPorCategoria` | No ejecutado | **Bloqueado** | — | `_evidencias/D-40-06-p06-catalogo-categoria.txt` + `D-40-10-corrida-servitec-api-2026-12-15.txt` |
| P07 | API sin conexión a BD («Error controlado y registrado») | `p07BaseDeDatosCaida` (método B simulado) | No ejecutado (suspendido antes, con el resto de la batería); el asiento ERROR «Error no controlado» buscado en la consola capturada del smoke **no corresponde a P07** (es el error del handler ante el fallo inyectado, que nunca se invocó); en la 3.ª corrida el método tampoco se ejecutó | **Bloqueado** (avance parcial: ninguno; ni siquiera el método B llegó a correr) | — | `_evidencias/D-40-07-p07-api-sin-bd.txt` + `D-40-09` (histórica) + `D-40-10-corrida-servitec-api-2026-12-15.txt` |

Resumen numérico (de la herramienta, no a mano): **planificados 7 · ejecutados con evidencia 0 · aprobados 0 · reprobados 0 · bloqueados 7**. Tasa de aprobados: sin denominador (0 ejecutados); no se afirma ninguna tasa.

### Alcance y subchequeos no cubiertos (por caso; afectan a S4, no al veredicto — DEC-072)

Ningún subchequeo llegó a ejercitarse porque ningún método corrió; se dejan registrados para la corrida pendiente:

- **P01:** el método solo evidenciaría el acceso válido con rol `cliente`; «credenciales incorrectas denegadas» (HU-01) es subchequeo no cubierto por el método.
- **P02:** el método solo evidenciaría 401 sin token (rechazo esperado D-34 §2.1, nunca reprobación) y 403 cliente→`GET /api/user`. El intento del asesor a Catálogo/Usuarios y la vista solo-sus-citas (HU-38) no están cubiertos por el método core.
- **P03:** la «confirmación en interfaz» web queda como hueco declarado de esta corrida: no se constató stack/front arriba, no se capturó nada y jamás se reutilizan capturas de `assets/` como evidencia de corrida. El subchequeo de consulta OBJ2 vía `p09ConsultarCitas` tampoco corrió.
- **P04:** el método evidenciaría 201 y luego 409 en la misma franja.
- **P05:** el método core evidenciaría 200 y estado `Cancelada` en el mismo registro; la doble cancelación 409 vive solo en el complementario `p13`, no ejecutado.
- **P06:** el método evidenciaría coherencia contra `findPublico("laptops", null)` (tamaño, categoría y `stock>0`).
- **P07 (método B, alcance simulado):** aunque hubiera corrido, jamás se afirmaría «BD detenida»: el mock prueba el camino de error controlado ante un fallo simulado a nivel de servicio, no la parada real de BD/pool/recuperación. En esta corrida ni siquiera ese alcance mínimo consta: sin método ejecutado y sin asiento ERROR, el veredicto es Bloqueado. La vía real (método A) no se intentó: no se constatan instancia separada de la demo, API contra ella ni control seguro de parada/reinicio, y detener el PostgreSQL local compartido está prohibido (manifiesto §6).

## 4. Defectos

| ID | Caso/método | Severidad | Descripción (esperado vs. real) | HU afectada (categoría) | Estado |
|---|---|---|---|---|---|
| — | — | — | **Ningún defecto registrado.** No hubo ejecución, luego ningún defecto de producto es constatable en esta corrida | — | — |

Escala aplicada (DEC-073): Crítico = definición S3 de D-39 (impide la función del caso; confirma solape/duplicidad; concede acceso a rol indebido; pierde/borra una cita o falsea su estado; P07 sin error controlado). No crítico = falla en complementario/subchequeo sin tumbar el literal del caso. El bloqueo de esta corrida es un **error de entorno/esquema/acceso**: en la 3.ª corrida (2026-12-15) el smoke E6 falla por autenticación PostgreSQL contra `servitec_test` (error literal antes de alcanzar Flyway/Hibernate); y por lectura del repo final, el esquema Flyway V1–V5 no contiene `chat_messages` (la crea Hibernate `ddl-auto=update` principal; el perfil test usa `validate`, `application-test.yml:8`), por lo que en una BD de prueba limpia el validate fallaría. Según DEC-073 no entra en la tabla de defectos de producto y consta como motivo de Bloqueado: hallazgo de entorno/esquema a resolver en `servitec_test` por el equipo, no defecto de caso porque ningún caso llegó a ejecutarse. **0 defectos registrados ≠ sin defectos**: significa únicamente que ningún defecto pudo constatarse sin ejecutar. Las correcciones de código que aparezcan en la corrida pendiente las hace Juan, fuera de esta corrida; todo defecto futuro nacerá Abierto.

## 5. Criterios de salida S1–S7 (tal cual resultan)

| Criterio | Regla (DEC-074) | Resultado de esta corrida |
|---|---|---|
| **S1** Ejecución completa 7/7 con evidencia | Cumple iff ningún caso Bloqueado (7 Aprobado/Reprobado con evidencia; P07 método B = «Cumple*» con desviación) | **No cumple.** Planificados 7 · ejecutados con evidencia 0 · aprobados 0 · reprobados 0 · bloqueados 7 (todos suspendidos por el smoke E2/E6 fallido: 3.ª corrida 2026-12-15 con error de autenticación PostgreSQL; histórico 2026-12-10 por `missing table [chat_messages]`; conteos sin cambio). Bloqueado ≠ aprobado |
| **S2** Críticos OBJ2 P01–P06 | Cumple iff 6/6 aprobados (reportar tasa total y mínimo ≥6 ejecutados) | **No cumple.** 0/6 aprobados; 0 ejecutados (mínimo ≥6 no alcanzado). Sin tasa afirmable |
| **S3** Defectos | Cumple iff cero críticos abiertos en la tabla | **No constatado.** 0 críticos registrados porque 0 casos corrieron; no equivale a «Cumple»: con la batería sin ejecutar, la ausencia de críticos no es evidencia de ausencia de defectos |
| **S4** Alcance HD2 por categoría | Cumple iff las 7 Directas evidenciadas; Parciales según complementaria; Sin por verificación proporcional | **No cumple.** Directas 0/7 evidenciadas (todas «No evidenciada» con el Bloqueado como motivo); Parciales: complementaria no ejecutada en las 6; Sin-caso: «no verificada D-40» en las 32 (§6) |
| **S5** Condición de release R2 | El depósito del reporte registra la condición; no declara release cerrado ni mueve el Done de D-27 | **Registrada por este depósito**, sea cual sea el resultado. No se declara release cerrado ni se reclasifica ninguna HU de D-27 |
| **S6** Evidencia indexada | Todo Aprobado referencia un `_evidencias/` existente y releíble; sin archivo, degrada a Bloqueado | **Sin degradaciones necesarias** (ningún aprobado afirmado). Los siete `.txt` de intento bloqueado existen y son releíbles, más la evidencia histórica `D-40-09-smoke-contexto.txt` (2026-12-10) y la nueva `D-40-10-corrida-servitec-api-2026-12-15.txt` (2026-12-15) (índice en §7) |
| **S7** Excepción HU-44/HU-45 | HU-44/HU-45 constan como excepción cualquiera sea S1–S3 | **Cumple como constancia:** HU-44/HU-45 siguen excepción intacta, sin verificación alguna en esta corrida (§6) |

## 6. Alcance HD2 por HU (sin reclasificar D-27; DEC-069/DEC-074)

Ninguna fila autoriza editar D-27 ni mover tarjetas de Trello: la reclasificación del Done exige su propia evidencia y DEC, fuera de este entregable. Nota: D-20 fue reauditado contra los repos finales (DEC-180), pero D-40 no reclasifica sus filas ni mueve el Done estricto de D-27.

**Directas (7): «Evidenciada en batería» solo si su primario aprobó sin defecto crítico. Como los 7 casos están Bloqueado, las 7 quedan «No evidenciada»:**

| HU | Caso | Estado S4 en D-40 |
|---|---|---|
| HU-01 | P01 | No evidenciada (P01 Bloqueado) |
| HU-12 | P02 | No evidenciada (P02 Bloqueado) |
| HU-03 | P03 | No evidenciada (P03 Bloqueado) |
| HU-07 | P04 | No evidenciada (P04 Bloqueado) |
| HU-05 | P05 | No evidenciada (P05 Bloqueado) |
| HU-02 | P06 | No evidenciada (P06 Bloqueado) |
| HU-16 | P06 | No evidenciada (P06 Bloqueado) |

**Parciales (6): estado de su verificación complementaria — todas «no ejecutada» en esta corrida:**

| HU | Primario | Complementaria prevista | Estado |
|---|---|---|---|
| HU-10 | P01 | `p09` consulta `myInfo` (alcance parcial declarado) | No ejecutada |
| HU-11 | P01 (+P02 vinculada) | Sin expiración provocada en ningún método | **No ejecutada** (ningún método la provoca) |
| HU-25 | P04 (+P03 vinculada) | `p10` cuenta franjas, pero no prueba que la ocupada no se ofrezca ⇒ parcial aun si corriera | No ejecutada |
| HU-30 | P03 (+P05 vinculada) | `p09` consulta + estado tras cancelar (`p13` solo cuenta si ambos corren sin fallo) | No ejecutada |
| HU-35 | P05 | `p13` (solo rama cancelada) | No ejecutada |
| HU-38 | P02 | Rechazo P02 + alcance de agenda `p09`; la parte Catálogo/Usuarios del asesor no entra en ningún método ⇒ no verificada aun si corriera | No ejecutada |

**Sin caso directo (32): «No verificada en D-40»** — HU-04, 06, 08, 09, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24, 26, 27, 28, 29, 31, 32, 33, 34, 36, 37, 39, 40, 41, 42, 43 (más HU-44/45 en su fila de excepción). Los complementarios que habrían dado verificación proporcional (`p08`→HU-19/20 stock/validación, `p09`→HU-04 agenda, `p11`→HU-28/29 ciclo aprobar-completar, `p12`→HU-15 alta de asesores) **no corrieron**: no se afirma verificación proporcional alguna, ni pasa ni falla.

**Excepción (fila propia):** HU-44 y HU-45 — «Excepción intacta (S7)», sin verificación en esta corrida aunque el resto de la batería hubiera pasado.

## 7. Índice de evidencias (S6)

| Archivo | Contenido |
|---|---|
| `_evidencias/D-40-01-p01-login.txt` | Intento P01 bloqueado: comandos, denegación literal, observable esperado |
| `_evidencias/D-40-02-p02-acceso-no-autorizado.txt` | Intento P02 bloqueado (401 esperado ≠ reprobado) |
| `_evidencias/D-40-03-p03-crear-cita.txt` | Intento P03 bloqueado + hueco de interfaz declarado |
| `_evidencias/D-40-04-p04-conflicto-horario.txt` | Intento P04 bloqueado |
| `_evidencias/D-40-05-p05-cancelar-cita.txt` | Intento P05 bloqueado |
| `_evidencias/D-40-06-p06-catalogo-categoria.txt` | Intento P06 bloqueado |
| `_evidencias/D-40-07-p07-api-sin-bd.txt` | Intento P07 bloqueado; asiento ERROR de P07 no producido (el método nunca se invocó) |
| `_evidencias/D-40-09-smoke-contexto.txt` | **2.ª pasada 2026-12-10 sobre monorepo legado (procedencia histórica):** prechequeo E2/E6; compuertas java/maven OK vía subprocess y ambos intentos del smoke con sus líneas Database/Hikari/Flyway y el error «missing table [chat_messages]» (1.º contra `servitec` principal heredada; 2.º contra `servitec_test` explícita), sanitizado |
| `_evidencias/D-40-10-corrida-servitec-api-2026-12-15.txt` | **3.ª pasada 2026-12-15 contra Servitec-api `main@8366a31…`:** comandos, versiones, RC, líneas Database/Flyway/Hikari (no emitidas por fallo previo de autenticación), error de autenticación literal y Surefire literales, sanitizado |
| `_fuentes/D-40-manifiesto-ejecucion.md` | Comandos exactos y denegaciones, HEAD por lectura, E1–E7, cierre E4, constancia método A no ejecutado, sanitización; §§1–8 procedencia histórica 2026-12-10 y §9–§10 pasada vigente 2026-12-15 |

No depositados, a propósito (DEC-075): ningún XLSX/DOCX/PDF, ningún XML crudo de Surefire (bloque `properties` con rutas/usuario), ningún código Java, ninguna captura reutilizada de `assets/`. `D-40-08-complementarios.txt` no existe porque p08–p13 no corrieron. Hashes SHA-256: no calculados — sin binarios nuevos ni manifiesto hashes; conforme §8 manifiesto.

## 8. Riesgos, pendientes y cierre

- **Pendiente principal — el acceso/esquema de `servitec_test`:** en la 3.ª corrida (2026-12-15) PostgreSQL responde por TCP en `localhost:5432`, pero el smoke `BootstrapContextTest` falló con RC 1 / `Tests run: 1, Errors: 1` por autenticación PostgreSQL (`FATAL: la autentificación password falló para el usuario «<usuario>»`) con la URL explícita a `servitec_test`, sin llegar a Flyway ni al validate. Además, por lectura del repo final, el perfil `test` (`ddl-auto: validate`, `application-test.yml:8`) exige `chat_messages`, que ninguna migración Flyway V1–V5 crea (`V5__chat_feedback.sql:1-8` solo `ALTER TABLE IF EXISTS`; la crea Hibernate con `ddl-auto=update` en ejecución principal, `application.yml:18`); el esquema Flyway observado históricamente en `servitec_test` era v4 «up to date». Resolverlo es trabajo del equipo en `Servitec-api`/entorno (configuración de acceso de ejecución, migración equivalente o provisión del esquema `servitec_test`), no de D-40; no se ejecutaron migraciones manuales ni se tocó `servitec`. Solo entonces el smoke E6 podrá pasar y la corrida única de la batería (§2) ejecutarse; hasta entonces, S1/S2/S4 siguen incumplidas y S3 no constatado. La 1.ª y 2.ª corridas (2026-12-10, monorepo legado) quedan como procedencia histórica.
- La corrida pendiente deberá respetar las reglas ya escritas: una sola ejecución sin re-corridas selectivas, P07 método B con asiento ERROR evidenciable (o Bloqueado si el asiento falta), captura de interfaz de P03 solo si el stack está arriba sin exponer credenciales, y defectos nuevos con severidad S3 que corrige Juan.
- La corrida vigente se ejecutó sobre `Servitec-api` (`main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`, repo final) mediante copia temporal fuera de `../repos-finales/`; los clones de `../repos-finales/` permanecen intactos (sin `target/`, `git status` vacío). El HEAD del monorepo legado `feat/paul-cambios @ 824491c8…` queda solo como procedencia histórica de las pasadas 2026-12-10.
- Versiones observadas en la 3.ª corrida: la máquina corre **JDK 25.0.4.1** (Temurin) y Apache Maven 3.9.16; el `pom.xml:22` fija `java.version` 17 y el `Dockerfile` usa Java 21 (docs/repos-finales.md §2.3). La discrepancia queda registrada sin corregir: en la 3.ª corrida el fallo fue de autenticación de BD antes de cargar el contexto; en la 2.ª histórica, el smoke llegó a levantar Spring Boot 4.1.0 sobre Java 25 y a conectar a PostgreSQL, luego el bloqueo no es de versión de JDK.
- **Cierre de este entregable (variante B de la spec):** D-40 se cierra como `hecho` porque el archivo final —este reporte honesto del intento bloqueado, con evidencias releíbles— queda depositado y es revisable (criterio de `AGENTS.md`: hecho = archivo depositado + revisión cruzada, no batería aprobada). La batería pendiente queda declarada, no oculta. La regeneración de salidas se ejecutó en el cierre: `python build.py` → «Generado: index.html»; `python entregables/generar-entregables.py` → «OK: 44 fichas + README.md (44 completados, 0 iniciados, 0 pendientes)» (literal en manifiesto §10); la ficha, el README y el `index.html` no se editaron a mano. Si la regeneración hubiera sido denegada, habría aplicado la contingencia DEC-076/DEC-185.
- **Procedencia histórica:** las pasadas 2026-12-10 (monorepo legado `feat/paul-cambios @ 824491c8…`, `apps/api`) se conservan en el manifiesto (§§1–§8) y en `D-40-09-smoke-contexto.txt`; no describen el estado actual.
- **Denegación literal de shell (DEC-185):** en una verificación final, el comando compuesto `git diff -- entregables/D-40-reporte-de-ejecucion/_evidencias/D-40-02-p02-acceso-no-autorizado.txt | head -60` devolvió `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}`; se aplicó la contingencia de lectura/comandos simples/`python -c` por separado y los pasos obligatorios (corrida, edición, regeneración y commit) se completaron sin editar a mano los generados.
