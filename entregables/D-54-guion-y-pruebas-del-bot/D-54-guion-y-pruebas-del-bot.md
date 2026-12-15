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

## Nota del plan de acción

Por la decisión IA, el guion se mantiene en Markdown con manifiesto en _fuentes/ (no es suite ejecutable). Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md): diez diálogos de diseño G-01..G-10 conservados con resultado esperado y conducta actual verificada por lectura, más seis casos nuevos G-11..G-16 (escalamiento op. 26 y por texto, feedback op. 27 con validaciones, rate limit 20/min y 300/día→429 solo en /api/chat/mensaje, analytics op. 28 solo ADMIN, historial persistente ops. 29–32 con chat_messages creada por Hibernate y V5 solo ALTER TABLE IF EXISTS, proveedor local vs DeepSeek sin Watson ni Gemini); E-03 vigente (HU-44 hecha en código con observación; HU-45 parcial, D-20 reauditado); suite de 17 métodos/4 clases no ejecutada y D-40 0/7 bloqueado por autenticación PostgreSQL (DEC-184); monorepo legado solo como procedencia histórica; sin diálogos ejecutados ni capturas.

## Qué debe contener

Diálogos de ejemplo, casos límite y resultado esperado.

## Dónde está hoy

Guión y pruebas del bot actualizados 2026-12-15 contra los tres repositorios finales (auditoría Fron-Servitec main @ 163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544, Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152; docs/repos-finales.md; monorepo legado 33a17d8… solo procedencia histórica) y depositados en D-54-guion-pruebas-bot.md: se conservan los diez diálogos de diseño G-01..G-10 (enunciados D-50/D-52, oráculos del seed R__03_seed_catalogo.sql por línea) con resultado esperado y conducta actual verificada por lectura, y se añaden seis casos G-11..G-16 para las funciones reales: escalamiento a atención humana (op. 26 y por texto, notifica a admin/asesores), feedback de respuestas del bot (op. 27, mensajeId obligatorio, valor 1/-1, solo dueño y rol model, 400/404), rate limit en memoria 20/min y 300/día → 429 solo en POST /api/chat/mensaje, analytics solo ADMIN (op. 28, 403 a no admin), historial persistente en chat_messages (ops. 29–32, entidad de 8 campos e índice, creada por Hibernate ddl-auto=update; V5__chat_feedback.sql solo ALTER TABLE IF EXISTS; perfil test validate; 10 tablas/57 campos; D-40 3.ª pasada 0/7 bloqueada por autenticación PostgreSQL, DEC-184) y proveedor local vs DeepSeek (DEEPSEEK_API_KEY/MODEL/URL; sin Watson ni Gemini como estado actual); contrato de respuesta de cinco campos (respuesta, recomendaciones, proveedor, mensajeId, usuarioId); E-03 vigente y reauditoría D-20 (HU-44 hecha en código con observación; HU-45 parcial); sin pruebas ni diálogos ejecutados en esta corrida y sin afirmar API viva; manifiesto actualizado con inventario, conteos y hashes en _fuentes/D-54-manifiesto-fuentes-inventario.md.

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
