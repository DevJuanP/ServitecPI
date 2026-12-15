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

Por la decisión IA, este entregable pasa a ser el «JSON de configuración del asistente exportado» (intenciones/prompt del proveedor elegido), no un skill exportado de Watson. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md): DeepSeek + respaldo local (DEEPSEEK_API_KEY/MODEL/URL), 8 operaciones de chat (25-32), respuesta de cinco campos, feedback, escalamiento, rate limit 20/min y 300/día (429), historial y persistencia chat_messages por Hibernate con V5__chat_feedback.sql, E-03 vigente y HU-44/HU-45 reauditadas; sin Watson ni Gemini como estado actual.

## Qué debe contener

Archivo exportado desde la herramienta, requisito explícito del enunciado.

## Dónde está hoy

JSON de configuración del asistente actualizado contra los tres repositorios finales (auditoría 2026-12-15: Fron-Servitec main@163cf4e9…, Servitec-admin-front main@da7b5c28…, Servitec-api main@8366a31d…; monorepo legado 33a17d8… solo procedencia histórica) y depositado en D-52-skill-asistente.json con esquema servitec.skill/v1 (no exportado desde consola: DEC-023): proveedor DeepSeek único con respaldo local (DEEPSEEK_API_KEY/MODEL/URL; defaults deepseek-ai/deepseek-v4.1-flash-1017 y https://api-cdn.deploy.com/api/v1/chat/completions; sin Watson ni Gemini), 6 intenciones I-01..I-06 con 52 enunciados literales de D-50 §4 (8/12/8/8/8/8) y 11 entidades, 8 operaciones de chat (25–32: mensaje, escalar, feedback, analytics solo ADMIN, historial GET/DELETE y legacy solo dueño), contrato de cinco campos (respuesta, recomendaciones, proveedor, mensajeId, usuarioId), feedback solo dueño/rol model, escalamiento que notifica a admin/asesores, rate limit en memoria 20/min y 300/día → 429 solo en POST /api/chat/mensaje, historial persistente en chat_messages creada por Hibernate (V5 solo ALTER TABLE IF EXISTS; perfil test validate; D-40 3.ª pasada 0/7 bloqueada por autenticación PostgreSQL, DEC-184), E-03 vigente y HU-44 hecha en código con observación / HU-45 parcial (D-20 reauditado); correspondencia, validación y hashes en _fuentes/D-52-manifiesto-fuentes-inventario.md.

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
