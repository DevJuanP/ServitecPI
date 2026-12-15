# D-40 — Reporte de ejecución

> **Ruta crítica** del proyecto (D-11 → D-12 → D-20 → D-39 → D-40 → D-13 → D-10 → D-70 → D-60 → D-61 → D-64).

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT3 |
| Nivel en la cadena | 4 |
| Responsable (plan de acción) | Sebastian Alejandro Alegria Quispe (titular) |
| Depende de | D-39 |
| Desbloquea a | D-13 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-40-reporte-de-ejecucion/` |

## Nota del plan de acción

Sebastian A. ejecuta los casos P01–P07 con evidencia; Juan corrige los defectos que aparezcan. Actualizado 2026-12-15 contra el repositorio final Servitec-api (main@8366a31d1f2f7a724b063dafbe0a296d41fbe152; suite real de 17 métodos en 4 clases; sin pruebas afirmadas en verde sin salida): el intento de corrida se registra con su resultado literal; monorepo legado (feat/paul-cambios 824491c8…) solo como procedencia histórica de las pasadas 2026-12-10.

## Qué debe contener

Resultados de los casos, defectos, severidad y evidencia de cierre.

## Dónde está hoy

Reporte de ejecución depositado en D-40-reporte-ejecucion.md: intento de ejecución bloqueado — actualizado en la 3.ª corrida (2026-12-15, DEC-184) contra el repositorio final Servitec-api (main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152; suite real de 17 métodos en 4 clases: ApiIntegrationTest 12, P07DatabaseFailureTest 1, BootstrapContextTest 1, ChatRateLimitServiceTest 3): compuertas Java 25.0.4.1 Temurin y Apache Maven 3.9.16 OK vía python -c + subprocess (RC 0), PostgreSQL alcanzable en localhost:5432 por TCP (psql/pg_isready no disponibles en PATH); el smoke de contexto BootstrapContextTest (prechequeo E2/E6) se ejecutó sobre una copia temporal de Servitec-api (clon de solo lectura intacto, sin target/) con SPRING_DATASOURCE_URL explícita a servitec_test y perfil test (ddl-auto validate; Flyway V1–V5 + R__01–R__04; V5 solo ALTER TABLE IF EXISTS y chat_messages la crea Hibernate con ddl-auto=update, no Flyway) y resultó RC 1 con BUILD FAILURE, Tests run: 1, Failures: 0, Errors: 1 y error literal de autenticación PostgreSQL «FATAL: la autentificación password falló para el usuario «<usuario>»» (sin línea Database: ni Flyway/Hibernate validate alcanzados); batería ApiIntegrationTest/P07DatabaseFailureTest suspendida según D-39 §8 sin ejecutarla; casos ejecutados con evidencia 0/7, bloqueados P01-P07; sin veredictos aprobados afirmados sin salida; 0 defectos registrados (0 registrados ≠ sin defectos); S1 No cumple (0 ejecutados, 7 bloqueados), S2 No cumple (0/6 críticos), S3 No constatado (0 críticos registrados por ausencia de corrida), S4 No cumple (Directas 0/7 evidenciadas; Parciales sin complementaria; Sin caso directo «no verificada en D-40» las 32), S5 registrada por el depósito sin declarar release cerrado, S6 sin aprobados afirmados y evidencias de intento releíbles en _evidencias/D-40-01…07 + 09-smoke-contexto (2026-12-10, histórico) + 10-corrida-servitec-api-2026-12-15 (2026-12-15), S7 HU-44/HU-45 excepción intacta; batería pendiente de que el acceso a servitec_test funcione y su esquema incorpore chat_messages (o migración equivalente) para que el validate pase y el smoke E6 pueda correr; alcance HD2 por categoría en el reporte sin reclasificar el Done estricto de D-27 (monorepo legado feat/paul-cambios 824491c8 solo como procedencia histórica de las pasadas 2026-12-10).

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-40-reporte-de-ejecucion/`), con un nombre que repita el identificador
(ej. `D-40-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-39 — Plan de pruebas](../D-39-plan-de-pruebas/D-39-plan-de-pruebas.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-13 — Conclusiones y aparato crítico](../D-13-conclusiones-y-aparato-critico/D-13-conclusiones-y-aparato-critico.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-40-reporte-de-ejecucion/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
