# D-51 — Integración con la API

| Campo | Valor |
| --- | --- |
| **Estado** | Pendiente (no iniciado) · JSON: `falta` |
| Bloque | 4 · Watson Assistant (asistente IA) |
| Momento | AT3 |
| Nivel en la cadena | 4 |
| Responsable (plan de acción) | Yaxon Paul Calle Castillo (titular, con apoyo de Juan Alonso Esteban Pajuelo Chipana) |
| Depende de | D-50, D-34 |
| Desbloquea a | D-53 |
| ¿Dependencias cerradas? | No — faltan: D-50, D-34 |
| Carpeta del documento | `entregables/D-51-integracion-con-la-api/` |

## Nota del plan de acción

Yaxon es el titular, con apoyo de Juan: endpoint de recomendación conectado al chat, trabajando con datos del catálogo.

## Qué debe contener

Extensión que consulta el sistema, con autenticación y mapeo de respuesta.

## Dónde está hoy

No existe integración.

## Qué falta para cerrarlo

Construir el endpoint de recomendación y conectarlo a la extensión.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-51-integracion-con-la-api/`), con un nombre que repita el identificador
(ej. `D-51-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-50 — Diseño del asistente](../D-50-diseno-del-asistente/D-50-diseno-del-asistente.md) — **Pendiente (no iniciado)** · JSON: `falta`
- [D-34 — Especificación de API](../D-34-especificacion-de-api/D-34-especificacion-de-api.md) — **Iniciado (parcial)** · JSON: `parcial`

## Qué desbloquea al cerrarse

- [D-53 — Evidencia de funcionamiento](../D-53-evidencia-de-funcionamiento/D-53-evidencia-de-funcionamiento.md) — **Pendiente (no iniciado)** · JSON: `falta`

## Checklist de cierre

- [ ] Construir el endpoint de recomendación y conectarlo a la extensión.
- [ ] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-51-integracion-con-la-api/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
