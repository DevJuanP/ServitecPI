# D-52 — JSON del skill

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
| Carpeta del documento | `entregables/D-52-json-del-skill/` |

## Nota del plan de acción

Por la decisión IA, este entregable pasa a ser el «JSON de configuración del asistente exportado» (intenciones/prompt del proveedor elegido), no un skill exportado de Watson.

## Qué debe contener

Archivo exportado desde la herramienta, requisito explícito del enunciado.

## Dónde está hoy

JSON de configuración del asistente depositado en D-52-skill-asistente.json con esquema propio declarado servitec.skill/v1, construido desde D-50/D-34/D-51 (no exportado desde ninguna consola Watson/Dialogflow: DEC-023, proveedor DeepSeek por créditos con respaldo local según D-34 §9.1, pin normativo N1 33a17d8…): 6 intenciones I-01..I-06 con 52 enunciados literales de D-50 §4 (8/12/8/8/8/8) con parámetros anotados, 11 entidades D-50 §5, acciones a ops. 25–29 (sin ruta dedicada de recomendación vía POST /api/chat/mensaje, máx. 4), mensajes E-01..E-08 y reglas de contrato (JWT nunca del cuerpo, recomendaciones puede vacía, presupuesto_pen obligatoria, E-03 honesto); correspondencia, validación y salvedades (HU-44 No Done, HU-45 Parcial, chat_messages ausente) en _fuentes/D-52-manifiesto-fuentes-inventario.md.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-52-json-del-skill/`), con un nombre que repita el identificador
(ej. `D-52-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-50 — Diseño del asistente](../D-50-diseno-del-asistente/D-50-diseno-del-asistente.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-52-json-del-skill/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
