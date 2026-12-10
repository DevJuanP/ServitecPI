# D-40 — Reporte de ejecución

| Campo | Valor |
|---|---|
| Entregable | D-40 — Reporte de ejecución (Proyecto Integrador 02423) |
| Responsables | Ejecuta: Sebastian Alejandro Alegria Quispe (titular). Corrige defectos: Juan (fuera de esta corrida). Supervisa: Sebastian F. |
| Fuentes | Tabla 17 real y criterios de D-39 (`D-39-plan-pruebas.md` §§3/5/8/10); endpoints de D-34; suite JUnit/MockMvc del monorepo `../SERVITEC-Monorepo` leída en esta corrida; manifiesto `_fuentes/D-40-manifiesto-ejecucion.md` |
| Destino | `entregables/D-40-reporte-de-ejecucion/` |
| **Resultado de la corrida** | **Intento bloqueado (0/7 ejecutados con evidencia) — motivo actualizado en la 2.ª corrida (DEC-077).** Las herramientas SÍ funcionan vía `python -c` + subprocess (Java 25.0.4.1, Maven 3.9.16), pero el smoke de contexto `BootstrapContextTest` falla contra `servitec_test` (URL explícita: Flyway v4 «up to date», Hibernate validate «missing table [chat_messages]»); según D-39 §8 la batería se suspende. Ningún veredicto Aprobado/Reprobado se afirma: los siete casos quedan **Bloqueado** (§3). Este reporte es la constancia auditable de ambos intentos (DEC-076 superada por DEC-077 en el motivo), no una batería aprobada |

## 1. Cabecera de la ejecución (build / entorno)

En el patrón de los reportes de ciclo: build real, entorno, qué corrió y qué no, veredicto por caso, defectos, criterios de salida, riesgos. Todo conteo sale de lo ejecutado en esta sesión o se rotula «no constatado / no ejecutado».

| Campo | Valor constatado |
|---|---|
| Fecha | 2026-12-10 (consola del smoke: 10:02 y 10:03 −05:00, 2.ª corrida) |
| HEAD real ejecutado | `feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9` del monorepo, por lectura de `.git/HEAD` + `refs/heads/feat/paul-cambios` (en la 1.ª corrida `git rev-parse HEAD` fue denegado; el HEAD no cambió entre corridas). Distinto del auditado en D-36/D-34/D-38 (`main@33a17d8…`); se registra el real sin checkout |
| Versiones observadas (2.ª corrida) | **Java 25.0.4.1** (Temurin 25.0.4.1+1, vía `java -version` por subprocess, RC 0) y **Apache Maven 3.9.16** (`mvnw -version` vía `cmd /c`, RC 0). El wrapper compila con `release 17` según el `pom.xml` (`java.version` 17, Spring Boot 4.1.0); node: no constatado (sin uso en esta corrida) |
| Entorno previsto | Suite JUnit/MockMvc existente sobre la BD de prueba `servitec_test` (perfil `test`: Flyway `filesystem:../../db/migrations`, `ddl-auto: validate`), sin abrir puertos (DEC-070). Stack D-38 por puertos (:8080/:5173/:5174) **no levantado ni constatado** — desviación declarada |
| Qué corrió | Solo el **smoke** `BootstrapContextTest`, dos veces (misma clase, distinto env): 1.º intento sin fijar la URL → resolvió la BD principal `servitec` (Flyway 8 validadas, esquema v4 «up to date», sin aplicar migraciones) y falló Hibernate validate; 2.º intento con `SPRING_DATASOURCE_URL=jdbc:postgresql://localhost:5432/servitec_test` explícita → resolvió `servitec_test` (PostgreSQL 17.10, Flyway v4 «up to date») y falló igual por `chat_messages`. En ninguno corrió un test de negocio: el ApplicationContext ni siquiera cargó. Evidencia: `_evidencias/D-40-09-smoke-contexto.txt` |
| Qué no corrió | La batería (ApiIntegrationTest p01–p06, P07DatabaseFailureTest y complementarios p08–p13): suspendida por E2/E6 tras el smoke fallido (D-39 §8). El «14/14» del changelog del README (histórico 2026-10-18) **no** se cita como evidencia (prohibido por la spec) |

## 2. Método (DEC-070/071/072/073/075)

- Método primario predeclarado: una corrida única `.\mvnw.cmd test -Dtest=ApiIntegrationTest,P07DatabaseFailureTest` tras el smoke `BootstrapContextTest`, con fallback predeclarado (`mvnw test` a secas) solo si `-Dtest=` era rechazado. En la 2.ª corrida las compuertas `java -version`/`mvnw -version` **sí funcionaron** vía `python -c` + subprocess (sin compuestos en la shell exterior), el smoke se ejecutó dos veces (env heredado; luego con URL explícita a `servitec_test`) y **falló en ambas**: el contexto no carga por Hibernate validate (tabla `chat_messages` ausente con el esquema Flyway v4). La batería nunca se lanzó (D-39 §8: fallo de E2/E6 suspende P01–P06 y P07-B, que también necesita contexto).
- Mapeo método→caso: `p01LoginValido`→P01, `p02AccesoNoAutorizado`→P02, `p03CrearCitaDisponible`→P03, `p04ConflictoDeHorario`→P04, `p05CancelarCita`→P05, `p06CatalogoPorCategoria`→P06; `p07BaseDeDatosCaida`→P07 por método B simulado (mock del servicio, DEC-071); p08–p13 complementarios proporcionales, no casos nuevos.
- Alcance evidenciado si hubiera corrido: API + BD de prueba `servitec_test` vía MockMvc (sistema distinto a la interfaz web aunque los escenarios coincidan con la Tabla 17). No se afirma entorno por puertos ni interfaz web.
- Regla de veredicto (DEC-072): cada caso se juzga contra su literal de la Tabla 17 + observable de endpoint D-34; los subchequeos derivados no ejercitados afectan solo a S4. Excepción: el «registrado» de P07 exige asiento ERROR en consola (DEC-071).
- Errores de entorno/herramienta ⇒ **Bloqueado**, nunca Reprobado, y no son defectos de producto (§4).

## 3. Resultados por caso

**Motivo exacto de bloqueo (idéntico en los siete casos, actualizado en la 2.ª corrida):** el smoke de contexto previo a la batería falla al cargar el ApplicationContext — `Schema validation: missing table [chat_messages]` (Hibernate `ddl-auto: validate`) — incluso contra `servitec_test` con la URL explícita, cuyo esquema Flyway está en v4 «up to date» (8 migraciones validadas, ninguna aplicada en esta corrida). JUnit/Surefire lo registra como error del smoke (`Tests run: 1, Errors: 1`), no de ningún caso P: por D-39 §8 (suspensión si fallan E2/E6) ningún método core se ejecutó. Salvedad declarada: el 1.er intento de smoke, sin fijar la URL, resolvió la BD principal `servitec` (solo validó Flyway «up to date» y falló el mismo validate, sin correr tests ni aplicar migraciones); al constatarse esa resolución se paró y el 2.º intento fijó `servitec_test` explícita. Detalle comando a comando en el manifiesto (2.ª pasada) y extracto en `D-40-09`.

| Caso | Escenario (literal Tabla 17) | Método previsto | Resultado actual | Veredicto | Defecto | Evidencia |
|---|---|---|---|---|---|---|
| P01 | Inicio de sesión con credenciales válidas («Acceso según rol») | `p01LoginValido` | No ejecutado | **Bloqueado** | — (error de entorno, no defecto) | `_evidencias/D-40-01-p01-login.txt` |
| P02 | Intento de acceso no autorizado («Rechazo de acceso») | `p02AccesoNoAutorizado` | No ejecutado | **Bloqueado** | — | `_evidencias/D-40-02-p02-acceso-no-autorizado.txt` |
| P03 | Crear cita disponible («Registro en BD y confirmación en interfaz») | `p03CrearCitaDisponible` | No ejecutado; sin captura de interfaz (hueco declarado) | **Bloqueado** | — | `_evidencias/D-40-03-p03-crear-cita.txt` |
| P04 | Conflicto de horario («Evitar duplicidad de citas») | `p04ConflictoDeHorario` | No ejecutado | **Bloqueado** | — | `_evidencias/D-40-04-p04-conflicto-horario.txt` |
| P05 | Cancelar una cita («Estado actualizado en BD») | `p05CancelarCita` | No ejecutado | **Bloqueado** | — | `_evidencias/D-40-05-p05-cancelar-cita.txt` |
| P06 | Consultar catálogo por categoría («Listado coherente con BD») | `p06CatalogoPorCategoria` | No ejecutado | **Bloqueado** | — | `_evidencias/D-40-06-p06-catalogo-categoria.txt` |
| P07 | API sin conexión a BD («Error controlado y registrado») | `p07BaseDeDatosCaida` (método B simulado) | No ejecutado (suspendido antes, con el resto de la batería); el asiento ERROR «Error no controlado» buscado en la consola capturada del smoke **no corresponde a P07** (es el error del handler ante el fallo inyectado, que nunca se invocó) | **Bloqueado** (avance parcial: ninguno; ni siquiera el método B llegó a correr) | — | `_evidencias/D-40-07-p07-api-sin-bd.txt` + `D-40-09` |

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

Escala aplicada (DEC-073): Crítico = definición S3 de D-39 (impide la función del caso; confirma solape/duplicidad; concede acceso a rol indebido; pierde/borra una cita o falsea su estado; P07 sin error controlado). No crítico = falla en complementario/subchequeo sin tumbar el literal del caso. El bloqueo de esta corrida es un **error de entorno/esquema** (smoke E6 fallido por validate contra un esquema v4 sin la tabla de la entidad del chat): según DEC-073 no entra en la tabla de defectos de producto y consta como motivo de Bloqueado. Que el código compile y el contexto exija una tabla que ninguna migración aplicada crea es un hallazgo de entorno a resolver por el equipo (migración/esquema de la rama) antes de la corrida de la batería; no se registra como defecto de caso porque ningún caso llegó a ejecutarse. **0 defectos registrados ≠ sin defectos**: significa únicamente que ningún defecto pudo constatarse sin ejecutar. Las correcciones de código que aparezcan en la corrida pendiente las hace Juan, fuera de esta corrida; todo defecto futuro nacerá Abierto.

## 5. Criterios de salida S1–S7 (tal cual resultan)

| Criterio | Regla (DEC-074) | Resultado de esta corrida |
|---|---|---|
| **S1** Ejecución completa 7/7 con evidencia | Cumple iff ningún caso Bloqueado (7 Aprobado/Reprobado con evidencia; P07 método B = «Cumple*» con desviación) | **No cumple.** Planificados 7 · ejecutados con evidencia 0 · aprobados 0 · reprobados 0 · bloqueados 7 (todos suspendidos por el smoke E2/E6 fallido; conteos sin cambio respecto de la 1.ª corrida). Bloqueado ≠ aprobado |
| **S2** Críticos OBJ2 P01–P06 | Cumple iff 6/6 aprobados (reportar tasa total y mínimo ≥6 ejecutados) | **No cumple.** 0/6 aprobados; 0 ejecutados (mínimo ≥6 no alcanzado). Sin tasa afirmable |
| **S3** Defectos | Cumple iff cero críticos abiertos en la tabla | **No constatado.** 0 críticos registrados porque 0 casos corrieron; no equivale a «Cumple»: con la batería sin ejecutar, la ausencia de críticos no es evidencia de ausencia de defectos |
| **S4** Alcance HD2 por categoría | Cumple iff las 7 Directas evidenciadas; Parciales según complementaria; Sin por verificación proporcional | **No cumple.** Directas 0/7 evidenciadas (todas «No evidenciada» con el Bloqueado como motivo); Parciales: complementaria no ejecutada en las 6; Sin-caso: «no verificada D-40» en las 32 (§6) |
| **S5** Condición de release R2 | El depósito del reporte registra la condición; no declara release cerrado ni mueve el Done de D-27 | **Registrada por este depósito**, sea cual sea el resultado. No se declara release cerrado ni se reclasifica ninguna HU de D-27 |
| **S6** Evidencia indexada | Todo Aprobado referencia un `_evidencias/` existente y releíble; sin archivo, degrada a Bloqueado | **Sin degradaciones necesarias** (ningún aprobado afirmado). Los siete `.txt` de intento bloqueado existen y son releíbles (índice en §7) |
| **S7** Excepción HU-44/HU-45 | HU-44/HU-45 constan como excepción cualquiera sea S1–S3 | **Cumple como constancia:** HU-44/HU-45 siguen excepción intacta, sin verificación alguna en esta corrida (§6) |

## 6. Alcance HD2 por HU (sin reclasificar D-27; DEC-069/DEC-074)

Ninguna fila autoriza editar D-27 ni mover tarjetas de Trello: la reclasificación del Done exige su propia evidencia y DEC, fuera de este entregable.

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
| `_evidencias/D-40-09-smoke-contexto.txt` | **Prechequeo E2/E6 (2.ª corrida):** compuertas java/maven OK vía subprocess y ambos intentos del smoke con sus líneas Database/Hikari/Flyway y el error «missing table [chat_messages]» (1.º contra `servitec` principal heredada; 2.º contra `servitec_test` explícita), sanitizado |
| `_fuentes/D-40-manifiesto-ejecucion.md` | Comandos exactos y denegaciones, HEAD por lectura, E1–E7, cierre E4, constancia método A no ejecutado, sanitización |

No depositados, a propósito (DEC-075): ningún XLSX/DOCX/PDF, ningún XML crudo de Surefire (bloque `properties` con rutas/usuario), ningún código Java, ninguna captura reutilizada de `assets/`. `D-40-08-complementarios.txt` no existe porque p08–p13 no corrieron. Hashes SHA-256: no calculados en esta corrida (manifiesto §8).

## 8. Riesgos, pendientes y cierre

- **Pendiente principal — el esquema de `servitec_test` (y el de la rama):** la BD de prueba responde y Flyway la deja en v4 «up to date», pero Hibernate validate exige la tabla `chat_messages` que ese esquema no tiene. Resolverlo es trabajo del monorepo/entorno (migración de la entidad del chat aplicada a `servitec_test` por quien corresponda — en esta corrida estaba prohibido migrar: `db:migrate` no se ejecutó), no de D-40. Solo entonces el smoke E6 podrá pasar y la corrida única de la batería (§2) ejecutarse. Hasta entonces, S1/S2/S4 siguen incumplidas y S3 no constatado. La 1.ª corrida quedó superada en el motivo (DEC-077): ya no es denegación de shell de java/mvn — esas compuertas pasan vía subprocess — sino este fallo de smoke constatado con salida real.
- La corrida pendiente deberá respetar las reglas ya escritas: una sola ejecución sin re-corridas selectivas, P07 método B con asiento ERROR evidenciable (o Bloqueado si el asiento falta), captura de interfaz de P03 solo si el stack está arriba sin exponer credenciales, y defectos nuevos con severidad S3 que corrige Juan.
- El HEAD real de partida cambió respecto de las auditorías previas (`feat/paul-cambios @ 824491c8…` frente a `main@33a17d8…`): la corrida pendiente debe registrar el HEAD que efectivamente ejecute.
- Versiones observadas en la 2.ª corrida: la máquina corre **JDK 25.0.4.1** (Temurin) y compila con `release 17` del `pom.xml`; D-38/README exigen JDK 21 (y el repo anotaba que el equipo usa 17). La discrepancia queda registrada sin corregir: el smoke llegó a levantar Spring Boot 4.1.0 sobre Java 25 y a conectar a PostgreSQL, luego el bloqueo no es de versión de JDK.
- **Cierre de este entregable (variante B de la spec):** D-40 se cierra como `hecho` porque el archivo final —este reporte honesto del intento bloqueado, con evidencias releíbles— queda depositado y es revisable (criterio de `AGENTS.md`: hecho = archivo depositado + revisión cruzada, no batería aprobada). La batería pendiente queda declarada, no oculta. Si la regeneración de salidas hubiera sido denegada, el cierre en `hecho` debería esperar a las salidas consistentes (DEC-076).
