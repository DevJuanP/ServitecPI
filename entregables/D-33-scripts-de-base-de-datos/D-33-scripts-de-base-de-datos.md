# D-33 — Scripts de base de datos

| Campo | Valor |
| --- | --- |
| **Estado** | Iniciado (parcial) · JSON: `parcial` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT2 |
| Nivel en la cadena | 0 |
| Responsable (plan de acción) | Juan Alonso Esteban Pajuelo Chipana |
| Depende de | — (raíz) |
| Desbloquea a | D-31, D-32 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `docs/03-tecnico/D-33-scripts-de-base-de-datos/` |

## Qué debe contener

Esquema, datos de prueba y procedimientos en SQL.

## Dónde está hoy

Migraciones V1 a V4 y seeds R__01 a R__04 existen en db/migrations.

## Qué falta para cerrarlo

Verificar el contenido de las migraciones y exportarlas al anexo.

## De qué depende

- Ninguna. Es una **raíz**: se puede empezar de inmediato.

## Qué desbloquea al cerrarse

- [D-31 — Modelo de datos](../D-31-modelo-de-datos/D-31-modelo-de-datos.md) — **Iniciado (parcial)** · JSON: `parcial`
- [D-32 — Diccionario de datos](../D-32-diccionario-de-datos/D-32-diccionario-de-datos.md) — **Pendiente (no iniciado)** · JSON: `falta`

## Checklist de cierre

- [ ] Verificar el contenido de las migraciones y exportarlas al anexo.
- [ ] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `docs/03-tecnico/D-33-scripts-de-base-de-datos/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
