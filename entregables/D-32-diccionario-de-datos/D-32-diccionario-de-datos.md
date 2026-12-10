# D-32 — Diccionario de datos

| Campo | Valor |
| --- | --- |
| **Estado** | Pendiente (no iniciado) · JSON: `falta` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT2 |
| Nivel en la cadena | 2 |
| Responsable (plan de acción) | Juan Alonso Esteban Pajuelo Chipana |
| Depende de | D-31, D-33 |
| Desbloquea a | — |
| ¿Dependencias cerradas? | No — faltan: D-31, D-33 |
| Carpeta del documento | `entregables/D-32-diccionario-de-datos/` |

## Qué debe contener

Nueve entidades con campo, tipo, longitud, nulo y regla de validación.

## Dónde está hoy

No existe diccionario.

## Qué falta para cerrarlo

Documentar tabla por tabla a partir de las migraciones SQL.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-32-diccionario-de-datos/`), con un nombre que repita el identificador
(ej. `D-32-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-31 — Modelo de datos](../D-31-modelo-de-datos/D-31-modelo-de-datos.md) — **Iniciado (parcial)** · JSON: `parcial`
- [D-33 — Scripts de base de datos](../D-33-scripts-de-base-de-datos/D-33-scripts-de-base-de-datos.md) — **Iniciado (parcial)** · JSON: `parcial`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [ ] Documentar tabla por tabla a partir de las migraciones SQL.
- [ ] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-32-diccionario-de-datos/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
