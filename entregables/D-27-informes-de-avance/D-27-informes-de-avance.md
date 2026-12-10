# D-27 — Informes de avance

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 2 · Artefactos Scrum |
| Momento | AT3 |
| Nivel en la cadena | 8 |
| Responsable (plan de acción) | Sebastian Francisco Egusquiza Jimenez |
| Depende de | D-22, D-25 |
| Desbloquea a | — |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-27-informes-de-avance/` |

## Nota del plan de acción

Los borradores por sprint se preparan en la Fase 2; el cierre formal es al terminar el cuarto sprint (D-25).

## Qué debe contener

Uno por sprint: planificado contra ejecutado y puntos entregados sobre comprometidos.

## Dónde está hoy

Cuatro informes de avance depositados en D-27-informes-de-avance.xlsx (hojas Resumen, Informe_S1…S4 y Metodologia): comprometido 45 HU/111 pts (28/27/29/27 por fórmula SUM); ejecutado en código sin excepción 106 pts (28/27/29/22) y 109 incl. HU-44 con observación; entregado (Done estricto HD1-HD6) 0 pts por fórmula — HD2 sin resultados por historia (D-39 sin matriz, D-40 no ejecutado) y HD6/D-28 pendiente, declarado como condición de cierre de release (R1/R2); HU-44 (3 pts) No Done por excepción y HU-45 (2 pts) Parcial, sin contar como entregadas (DEC-041); ritmo de código auditado 26,50 pts/sprint frente a la referencia supuesta 27,75 de D-21 (no observada); lote Sprint 4 (12 HU + Goal4) en «En revisión (Review)» verificado por relectura según _fuentes/D-27-verificacion-trello.md [conteos reales antes/después: PB 0→0, DoR 1→1, Sprint en curso 13→0, En revisión 36→49, Terminado 0→0; total 50→50]; extracción de estados en _fuentes/D-27-extraccion-estados-D20-D21.md.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-27-informes-de-avance/`), con un nombre que repita el identificador
(ej. `D-27-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-22 — Sprint Backlog 1](../D-22-sprint-backlog-1/D-22-sprint-backlog-1.md) — **Completado (terminado)** · JSON: `hecho`
- [D-25 — Sprint Backlog 4](../D-25-sprint-backlog-4/D-25-sprint-backlog-4.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-27-informes-de-avance/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
