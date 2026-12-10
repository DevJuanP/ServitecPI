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
| Carpeta del documento | `docs/03-tecnico/D-32-diccionario-de-datos/` |

## Qué debe contener

Nueve entidades con campo, tipo, longitud, nulo y regla de validación.

## Dónde está hoy

No existe diccionario.

## Qué falta para cerrarlo

Documentar tabla por tabla a partir de las migraciones SQL.

## De qué depende

- [D-31 — Modelo de datos](../D-31-modelo-de-datos/D-31-modelo-de-datos.md) — **Iniciado (parcial)** · JSON: `parcial`
- [D-33 — Scripts de base de datos](../D-33-scripts-de-base-de-datos/D-33-scripts-de-base-de-datos.md) — **Iniciado (parcial)** · JSON: `parcial`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [ ] Documentar tabla por tabla a partir de las migraciones SQL.
- [ ] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `docs/03-tecnico/D-32-diccionario-de-datos/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
