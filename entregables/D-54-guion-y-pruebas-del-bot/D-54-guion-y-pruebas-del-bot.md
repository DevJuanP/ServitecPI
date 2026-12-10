# D-54 — Guión y pruebas del bot

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 4 · Watson Assistant (asistente IA) |
| Momento | Final |
| Nivel en la cadena | 4 |
| Responsable (plan de acción) | Yaxon Paul Calle Castillo |
| Depende de | D-50 |
| Desbloquea a | — |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-54-guion-y-pruebas-del-bot/` |

## Qué debe contener

Diálogos de ejemplo, casos límite y resultado esperado.

## Dónde está hoy

Guión y pruebas del bot depositados en D-54-guion-pruebas-bot.md: diez diálogos G-01 a G-10 con resultado esperado de diseño, incluyendo recomendación dentro de presupuesto, sinónimo portátil, presupuesto imposible E-03, slot filling E-08, sin coincidencia E-02 con derivación, FAQ E-01, consulta existente e inexistente en el seed, derivación a citas, sin sesión/E-06 e historial I-05 con confirmación no/sí condicionado por chat_messages; enunciados reutilizados de D-50/D-52 y oráculos de productos contra R__03_seed_catalogo.sql por línea. No ejecutados en vivo; manifiesto en _fuentes/D-54-manifiesto-fuentes-inventario.md.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-54-guion-y-pruebas-del-bot/`), con un nombre que repita el identificador
(ej. `D-54-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-50 — Diseño del asistente](../D-50-diseno-del-asistente/D-50-diseno-del-asistente.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-54-guion-y-pruebas-del-bot/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
