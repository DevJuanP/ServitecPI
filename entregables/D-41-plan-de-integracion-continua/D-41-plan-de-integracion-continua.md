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

Plan de integración continua depositado en D-41-plan-integracion-continua.md con workflow propuesto no instalado D-41-servitec-ci.yml (YAML válido por parseo, instalable como .github/workflows/servitec-ci.yml en SERVITEC-Monorepo) y manifiesto de constataciones en _fuentes/D-41-manifiesto-constataciones.md: flujo GitHub Flow (main + ramas cortas feat/**, PR con revisión cruzada, squash propuesto), pipeline con compuertas G1 tests backend con PostgreSQL efímero servitec_test, G2 front lint+build y G3 admin lint+build (comandos literales de los package.json del monorepo), ambientes local/test/Render remitidos a D-38; sin CI real constatable en ningún repo (glob oculto .github/workflows vacío en ambos) y captura del pipeline no ejecutable con motivo exacto: no existe workflow instalado ni run real que capturar, y el anexo no ha sido ejecutado (primera corrida real esperada roja en G1 por chat_messages ausente en el esquema Flyway v4, según D-40/DEC-077).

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
