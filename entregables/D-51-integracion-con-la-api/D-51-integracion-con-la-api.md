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

Yaxon es el titular, con apoyo de Juan: endpoint de recomendación conectado al chat, trabajando con datos del catálogo. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md): mapa real front/admin (chatBot.jsx con mensaje, historial y feedback; Chatbot.jsx solo mensaje y localStorage), 8 operaciones de chat (25-32), respuesta de cinco campos con mensajeId, rate limit 20/min y 300/día (429 solo en /mensaje), E-03 vigente y persistencia chat_messages por Hibernate con V5 solo ALTER TABLE IF EXISTS; monorepo legado solo como procedencia histórica.

## Qué debe contener

Extensión que consulta el sistema, con autenticación y mapeo de respuesta.

## Dónde está hoy

Integración front/admin↔API documentada y verificada por lectura (auditoría 2026-12-15) en D-51-integracion-api.md: tres repos finales (Fron-Servitec main@163cf4e9…, Servitec-admin-front main@da7b5c28…, Servitec-api main@8366a31d…); front público src/componentes/bot/chatBot.jsx → POST /api/chat/mensaje (op. 25), GET/DELETE /api/chat/historial (ops. 29-30) y POST /api/chat/feedback (op. 27) con JWT Bearer por interceptor (identidad sub/rol solo del JWT); admin src/components/Chatbot.jsx → POST /api/chat/mensaje (op. 25) con usuarioId en cuerpo ignorado, solo respuesta, fallback local e historial localStorage servitec_chatbot_historial; sin consumidor front de /api/chat/escalar (op. 26) ni /api/chat/analytics (op. 28, solo ADMIN); respuesta de cinco campos (respuesta, recomendaciones, proveedor, mensajeId, usuarioId); rate limit en memoria 20/min y 300/día → 429 solo en POST /mensaje (el front público no lo distingue y muestra error de conexión); sin endpoint dedicado de recomendación (recomendar() máx. 4 dentro de mensaje) y E-03 vigente (recomienda fuera de presupuesto si ninguno cabe); DeepSeek + respaldo local (sin Watson/Gemini; comentario obsoleto Gemini en admin Chatbot.jsx:150); chat_messages la crea Hibernate (ddl-auto update; 8 campos, índice) y V5__chat_feedback.sql solo ALTER TABLE IF EXISTS (perfil test validate; 10 tablas/57 campos runtime), persistencia no verificada en corrida; D-40 3.ª pasada 0/7 bloqueada por autenticación PostgreSQL (DEC-184); HU-44 hecha en código con observación (E-03) y HU-45 parcial (D-20); sin pruebas ejecutadas ni capturas/video (D-53); monorepo legado solo procedencia histórica; inventario y pin en _fuentes/D-51-manifiesto-fuentes-inventario.md.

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

- [D-53 — Evidencia de funcionamiento](../D-53-evidencia-de-funcionamiento/D-53-evidencia-de-funcionamiento.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-51-integracion-con-la-api/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
