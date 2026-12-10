# D-21 — Release Plan

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 2 · Artefactos Scrum |
| Momento | AT2 |
| Nivel en la cadena | 3 |
| Responsable (plan de acción) | Sebastian Francisco Egusquiza Jimenez |
| Depende de | D-20 |
| Desbloquea a | D-22 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-21-release-plan/` |

## Nota del plan de acción

Los «4 sprints × 2 semanas» son la planificación documentada: la evidencia en Trello se produce condensada en los días previos a la entrega, sprint a sprint.

## Qué debe contener

Cuatro sprints de dos semanas, objetivo por release y cronograma por semana.

## Dónde está hoy

Plan de release depositado en D-21-release-plan.xlsx (4 sprints/releases de 2 semanas, semanas 1-8): 45 historias HU-01 a HU-45 asignadas una sola vez desde D-20-product-backlog.xlsx (111 puntos Fibonacci: Sprint 1, 28; Sprint 2, 27; Sprint 3, 29; Sprint 4, 27), con objetivo por release, cronograma semana a semana y velocidad de referencia de 27,75 puntos/sprint rotulada como supuesto derivado (111/4), no observada; extracción del backlog en _fuentes/D-21-extraccion-product-backlog-D20.md.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-21-release-plan/`), con un nombre que repita el identificador
(ej. `D-21-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-20 — Product Backlog](../D-20-product-backlog/D-20-product-backlog.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-22 — Sprint Backlog 1](../D-22-sprint-backlog-1/D-22-sprint-backlog-1.md) — **Pendiente (no iniciado)** · JSON: `falta`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-21-release-plan/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
