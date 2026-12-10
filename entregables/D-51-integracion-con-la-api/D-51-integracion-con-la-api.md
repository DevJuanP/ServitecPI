# D-51 — Integración con la API

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 4 · Watson Assistant (asistente IA) |
| Momento | AT3 |
| Nivel en la cadena | 4 |
| Responsable (plan de acción) | Yaxon Paul Calle Castillo (titular, con apoyo de Juan Alonso Esteban Pajuelo Chipana) |
| Depende de | D-50, D-34 |
| Desbloquea a | D-53 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-51-integracion-con-la-api/` |

## Nota del plan de acción

Yaxon es el titular, con apoyo de Juan: endpoint de recomendación conectado al chat, trabajando con datos del catálogo.

## Qué debe contener

Extensión que consulta el sistema, con autenticación y mapeo de respuesta.

## Dónde está hoy

Integración extensión↔API documentada y verificada por lectura en D-51-integracion-api.md: front público (chatBot.jsx) → POST /api/chat/mensaje (op. 25 D-34) y GET/DELETE /api/chat/historial (ops. 26-27) con JWT Bearer por interceptor (identidad sub/rol solo del JWT), mapeo respuesta/recomendaciones[]→tarjetas y errores 401/403/conexión/sin-login cruzados con E-01..E-08 (D-50); sin endpoint dedicado de recomendación en el pin (se resuelve vía mensaje+recomendar(), máx. 4) y con brecha E-03 vigente (recomienda fuera de presupuesto si ninguno cabe); pin normativo remoto 33a17d8… (DeepSeek+local) con divergencias de clones locales declaradas (824491c… multi-proveedor; ca7dafa… sin backend de chat); salvedades: chat_messages ausente en Flyway V1-V4 y D-40 0/7, HU-44 No Done/HU-45 Parcial, sin corrida en vivo (capturas/video = D-53); inventario y pin en _fuentes/D-51-manifiesto-fuentes-inventario.md.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-51-integracion-con-la-api/`), con un nombre que repita el identificador
(ej. `D-51-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-50 — Diseño del asistente](../D-50-diseno-del-asistente/D-50-diseno-del-asistente.md) — **Completado (terminado)** · JSON: `hecho`
- [D-34 — Especificación de API](../D-34-especificacion-de-api/D-34-especificacion-de-api.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-53 — Evidencia de funcionamiento](../D-53-evidencia-de-funcionamiento/D-53-evidencia-de-funcionamiento.md) — **Pendiente (no iniciado)** · JSON: `falta`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-51-integracion-con-la-api/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
