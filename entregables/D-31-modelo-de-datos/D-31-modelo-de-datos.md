# D-31 — Modelo de datos

| Campo | Valor |
| --- | --- |
| **Estado** | Iniciado (parcial) · JSON: `parcial` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT2 |
| Nivel en la cadena | 1 |
| Responsable (plan de acción) | Juan Alonso Esteban Pajuelo Chipana |
| Depende de | D-33 |
| Desbloquea a | D-32 |
| ¿Dependencias cerradas? | No — faltan: D-33 |
| Carpeta del documento | `entregables/D-31-modelo-de-datos/` |

## Qué debe contener

Diagrama entidad-relación con cardinalidades y claves.

## Dónde está hoy

Nueve entidades identificadas en el inventario del monorepo.

## Qué falta para cerrarlo

Dibujar el diagrama entidad-relación en draw.io con cardinalidades y claves.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-31-modelo-de-datos/`), con un nombre que repita el identificador
(ej. `D-31-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-33 — Scripts de base de datos](../D-33-scripts-de-base-de-datos/D-33-scripts-de-base-de-datos.md) — **Iniciado (parcial)** · JSON: `parcial`

## Qué desbloquea al cerrarse

- [D-32 — Diccionario de datos](../D-32-diccionario-de-datos/D-32-diccionario-de-datos.md) — **Pendiente (no iniciado)** · JSON: `falta`

## Checklist de cierre

- [ ] Dibujar el diagrama entidad-relación en draw.io con cardinalidades y claves.
- [ ] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-31-modelo-de-datos/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
