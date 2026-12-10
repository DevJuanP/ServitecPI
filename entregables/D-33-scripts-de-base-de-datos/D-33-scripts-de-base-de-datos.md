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
| Carpeta del documento | `entregables/D-33-scripts-de-base-de-datos/` |

## Qué debe contener

Esquema, datos de prueba y procedimientos en SQL.

## Dónde está hoy

Migraciones V1 a V4 y seeds R__01 a R__04 existen en db/migrations.

## Qué falta para cerrarlo

Verificar el contenido de las migraciones y exportarlas al anexo.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-33-scripts-de-base-de-datos/`), con un nombre que repita el identificador
(ej. `D-33-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- Ninguna. Es una **raíz**: se puede empezar de inmediato.

## Qué desbloquea al cerrarse

- [D-31 — Modelo de datos](../D-31-modelo-de-datos/D-31-modelo-de-datos.md) — **Iniciado (parcial)** · JSON: `parcial`
- [D-32 — Diccionario de datos](../D-32-diccionario-de-datos/D-32-diccionario-de-datos.md) — **Pendiente (no iniciado)** · JSON: `falta`

## Checklist de cierre

- [ ] Verificar el contenido de las migraciones y exportarlas al anexo.
- [ ] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-33-scripts-de-base-de-datos/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
