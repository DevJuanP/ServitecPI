# D-50 — Diseño del asistente

| Campo | Valor |
| --- | --- |
| **Estado** | Pendiente (no iniciado) · JSON: `falta` |
| Bloque | 4 · Watson Assistant (asistente IA) |
| Momento | AT3 |
| Nivel en la cadena | 3 |
| Responsable (plan de acción) | Yaxon Paul Calle Castillo |
| Depende de | D-20, D-34 |
| Desbloquea a | D-51, D-52, D-54 |
| ¿Dependencias cerradas? | No — faltan: D-20, D-34 |
| Carpeta del documento | `entregables/D-50-diseno-del-asistente/` |

## Nota del plan de acción

Decisión IA (2026-12-09): no se usará IBM Watson (servicio de pago). Yaxon configura un proveedor de IA por créditos; D-50 debe documentar esa equivalencia (el nombre «Watson» se conserva solo por la rúbrica).

## Qué debe contener

Intenciones, entidades, acciones, flujo conversacional y mensajes de error.

## Dónde está hoy

Antecedente: chatbot por palabras clave del informe Grupo 13.

## Qué falta para cerrarlo

Diseñar seis intenciones con foco en recomendación de hardware por presupuesto.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-50-diseno-del-asistente/`), con un nombre que repita el identificador
(ej. `D-50-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-20 — Product Backlog](../D-20-product-backlog/D-20-product-backlog.md) — **Pendiente (no iniciado)** · JSON: `falta`
- [D-34 — Especificación de API](../D-34-especificacion-de-api/D-34-especificacion-de-api.md) — **Iniciado (parcial)** · JSON: `parcial`

## Qué desbloquea al cerrarse

- [D-51 — Integración con la API](../D-51-integracion-con-la-api/D-51-integracion-con-la-api.md) — **Pendiente (no iniciado)** · JSON: `falta`
- [D-52 — JSON del skill](../D-52-json-del-skill/D-52-json-del-skill.md) — **Pendiente (no iniciado)** · JSON: `falta`
- [D-54 — Guión y pruebas del bot](../D-54-guion-y-pruebas-del-bot/D-54-guion-y-pruebas-del-bot.md) — **Pendiente (no iniciado)** · JSON: `falta`

## Checklist de cierre

- [ ] Diseñar seis intenciones con foco en recomendación de hardware por presupuesto.
- [ ] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-50-diseno-del-asistente/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
