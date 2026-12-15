# D-50 — Diseño del asistente

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 4 · Watson Assistant (asistente IA) |
| Momento | AT3 |
| Nivel en la cadena | 3 |
| Responsable (plan de acción) | Yaxon Paul Calle Castillo |
| Depende de | D-20, D-34 |
| Desbloquea a | D-51, D-52, D-54 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-50-diseno-del-asistente/` |

## Nota del plan de acción

Decisión IA (2026-12-09): no se usará IBM Watson (servicio de pago). Yaxon configura un proveedor de IA por créditos; D-50 debe documentar esa equivalencia (el nombre «Watson» se conserva solo por la rúbrica). Actualización 2026-12-15: D-50 alineado con los tres repositorios finales (Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152): chat con 8 operaciones (25-32), contrato de cinco campos (respuesta, recomendaciones, proveedor, mensajeId, usuarioId), rate limit 20/min y 300/día (429), feedback, escalamiento, analytics solo ADMIN, persistencia chat_messages por Hibernate más V5__chat_feedback.sql y E-03 vigente; sin Watson ni Gemini como estado actual.

## Qué debe contener

Intenciones, entidades, acciones, flujo conversacional y mensajes de error.

## Dónde está hoy

Diseño del asistente depositado en D-50-diseno-asistente.md, actualizado 2026-12-15 por lectura de los tres repositorios finales (Fron-Servitec main @ 163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544, Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152): seis intenciones cerradas I-01..I-06 (52 enunciados literales: 8/12/8/8/8/8), tabla global de entidades con rol desde el JWT, contrato POST /api/chat/mensaje (op. 25) con cinco campos respuesta/recomendaciones/proveedor/mensajeId/usuarioId, ocho operaciones de chat (ops. 25-32: mensaje, escalar, feedback, analytics solo ADMIN, historial GET/DELETE, legacy solo dueño), rate limit en memoria 20/min y 300/día por usuario con 429, escalamiento que notifica a admin/asesores, feedback solo dueño y rol model, persistencia chat_messages creada por Hibernate (8 campos, índice idx_chat_messages_usuario) con V5__chat_feedback.sql solo ALTER TABLE IF EXISTS (10 tablas y 57 campos en runtime), DeepSeek único proveedor externo con respaldo local (modelo y URL de application.yml, sin Watson ni Gemini en los repos finales), E-03 vigente en recomendar(), reauditoría D-20 (HU-44 hecha en código con observación; HU-45 parcial), flujo por turnos con slot filling de presupuesto_pen y mensajes E-01..E-08; equivalencia D-50 diseña / D-52 exporta el JSON (DEC-023); salvedades: D-39/D-40 sin pruebas ejecutadas (D-40 3.ª pasada 2026-12-15 bloqueada 0/7 por autenticación PostgreSQL; por lectura perfil test validate frente a chat_messages fuera de Flyway, DEC-184), sin afirmación de despliegue ni API viva; procedencia histórica conservada: monorepo legado 33a17d8fdd0e31fd5b47170ec436b8665210bcb3 / rama feat/paul-cambios 824491c8c928f526c32a1a9c910139a267b8b7b9 y antecedente Grupo 13; inventario y pin en _fuentes/D-50-manifiesto-fuentes-inventario.md (§§8-9 actualización 2026-12-15).

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-50-diseno-del-asistente/`), con un nombre que repita el identificador
(ej. `D-50-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-20 — Product Backlog](../D-20-product-backlog/D-20-product-backlog.md) — **Completado (terminado)** · JSON: `hecho`
- [D-34 — Especificación de API](../D-34-especificacion-de-api/D-34-especificacion-de-api.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-51 — Integración con la API](../D-51-integracion-con-la-api/D-51-integracion-con-la-api.md) — **Completado (terminado)** · JSON: `hecho`
- [D-52 — JSON del skill](../D-52-json-del-skill/D-52-json-del-skill.md) — **Completado (terminado)** · JSON: `hecho`
- [D-54 — Guión y pruebas del bot](../D-54-guion-y-pruebas-del-bot/D-54-guion-y-pruebas-del-bot.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-50-diseno-del-asistente/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
