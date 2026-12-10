# D-39 — Plan de pruebas

> **Ruta crítica** del proyecto (D-11 → D-12 → D-20 → D-39 → D-40 → D-13 → D-10 → D-70 → D-60 → D-61 → D-64).

| Campo | Valor |
| --- | --- |
| **Estado** | Iniciado (parcial) · JSON: `parcial` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT2 |
| Nivel en la cadena | 3 |
| Responsable (plan de acción) | Sebastian Francisco Egusquiza Jimenez (titular, con Juan Alonso Esteban Pajuelo Chipana) |
| Depende de | D-20, D-34 |
| Desbloquea a | D-40 |
| ¿Dependencias cerradas? | No — faltan: D-20, D-34 |
| Carpeta del documento | `entregables/D-39-plan-de-pruebas/` |

## Nota del plan de acción

Sebastian F. es el titular y Juan aporta los casos técnicos (matriz de trazabilidad HU↔caso).

## Qué debe contener

Casos, matriz de trazabilidad historia contra caso, criterios de entrada y salida.

## Dónde está hoy

Siete casos definidos (P01 a P07) en la Tabla 17.

## Qué falta para cerrarlo

Añadir la matriz de trazabilidad y los criterios de salida.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-39-plan-de-pruebas/`), con un nombre que repita el identificador
(ej. `D-39-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-20 — Product Backlog](../D-20-product-backlog/D-20-product-backlog.md) — **Pendiente (no iniciado)** · JSON: `falta`
- [D-34 — Especificación de API](../D-34-especificacion-de-api/D-34-especificacion-de-api.md) — **Iniciado (parcial)** · JSON: `parcial`

## Qué desbloquea al cerrarse

- [D-40 — Reporte de ejecución](../D-40-reporte-de-ejecucion/D-40-reporte-de-ejecucion.md) — **Pendiente (no iniciado)** · JSON: `falta`

## Checklist de cierre

- [ ] Añadir la matriz de trazabilidad y los criterios de salida.
- [ ] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-39-plan-de-pruebas/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
