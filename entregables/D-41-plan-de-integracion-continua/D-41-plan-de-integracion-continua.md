# D-41 — Plan de integración continua

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT2 |
| Nivel en la cadena | 1 |
| Responsable (plan de acción) | Juan Alonso Esteban Pajuelo Chipana |
| Depende de | D-36 |
| Desbloquea a | — |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-41-plan-de-integracion-continua/` |

## Qué debe contener

Ramas, pipeline, compuertas de calidad y ambientes; captura del pipeline.

## Dónde está hoy

Plan de integración continua actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec main@163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main@da7b5c28b94abc8a0e9afc4c48490ad95babf544 y Servitec-api main@8366a31d1f2f7a724b063dafbe0a296d41fbe152; docs/repos-finales.md) en D-41-plan-integracion-continua.md con workflow propuesto no instalado D-41-servitec-ci.yml (YAML válido por parseo, instalable tal cual como .github/workflows/servitec-ci.yml en los tres repos, con un job activado por github.repository: backend-test en Servitec-api, front-build en Fron-Servitec y admin-build en Servitec-admin-front) y manifiesto en _fuentes/D-41-manifiesto-constataciones.md (auditoría 2026-12-15 + anexo histórico 2026-12-10 del monorepo legado + SHA-256 de MD y YAML): flujo GitHub Flow propuesto (main + ramas cortas feat/**, PR con revisión cruzada, squash propuesto); compuertas G1 tests backend con Java 17 real (pom.xml:22; Dockerfile Java 21 solo imagen) y Maven wrapper 3.9.16 contra PostgreSQL efímero servitec_test (suite real de 17 métodos en 4 clases, no ejecutada; perfil test con ddl-auto=validate y Flyway V1–V5 que no crea chat_messages, por lo que la primera corrida se espera roja en G1 por lectura; D-40 3.ª pasada bloqueada antes por autenticación PostgreSQL), G2 Front lint (eslint) + build (Vite 7), G3 Admin lint (oxlint) + build (Vite 8), G4 revisión cruzada; excluidos Playwright del front (tests/users.test.ts sin config ni script, sin script test), tests de admin (no existen), tools/chat-eval (API viva, URL Render no verificada) y despliegue Render (solo API documentada por Dockerfile/README); sin db:verify ni render.yaml ni tools/db-setup en los repos finales; sin CI instalado en ninguno de los tres repos (glob oculto .github/workflows vacío) y captura del pipeline no ejecutable porque no existe workflow instalado ni run real que capturar; ningún resultado verde ni run afirmado; monorepo legado, apps/* y pines 33a17d8/824491c conservados solo como procedencia histórica en el manifiesto.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-41-plan-de-integracion-continua/`), con un nombre que repita el identificador
(ej. `D-41-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-36 — Aplicación desarrollada](../D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-41-plan-de-integracion-continua/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
