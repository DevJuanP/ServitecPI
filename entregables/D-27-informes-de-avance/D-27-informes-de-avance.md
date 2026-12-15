# D-27 — Informes de avance

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 2 · Artefactos Scrum |
| Momento | AT3 |
| Nivel en la cadena | 8 |
| Responsable (plan de acción) | Sebastian Francisco Egusquiza Jimenez |
| Depende de | D-22, D-25 |
| Desbloquea a | — |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-27-informes-de-avance/` |

## Nota del plan de acción

Los borradores por sprint se preparan en la Fase 2; el cierre formal es al terminar el cuarto sprint (D-25). Actualizado 2026-12-15 por lectura de los repositorios finales y coherencia con D-20/D-39/D-40 (mismos conteos 111/106/109/0; sin operaciones Trello ni pruebas ejecutadas; detalle en D-27-informes-de-avance.xlsx y _fuentes/).

## Qué debe contener

Uno por sprint: planificado contra ejecutado y puntos entregados sobre comprometidos.

## Dónde está hoy

Cuatro informes de avance depositados en D-27-informes-de-avance.xlsx (hojas Resumen, Informe_S1…S4 y Metodologia; actualizado en sitio el 2026-12-15 por lectura de los repositorios finales y coherencia con D-20/D-39/D-40): comprometido 45 HU/111 pts (28/27/29/27 por fórmula SUM); ejecutado en código sin excepción 106 pts (28/27/29/22) y 109 incl. HU-44 con observación (reauditoría D-20 2026-12-15 contra Fron-Servitec main@163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main@da7b5c28b94abc8a0e9afc4c48490ad95babf544 y Servitec-api main@8366a31d1f2f7a724b063dafbe0a296d41fbe152: 44 HU hechas en código —42 exactas, HU-18* sin endpoint dedicado y HU-44 con observación— y HU-45 parcial; E-03 vigente en ChatService.recomendar(); 32 operaciones, chat con escalamiento/feedback/analytics/rate limit 20/min y 300/día con 429/DeepSeek y respaldo local; suite real de 17 métodos/4 clases no ejecutada en la auditoría); entregado (Done estricto HD1-HD6) 0 pts por fórmula: D-39 actualizado 2026-12-15 define matriz HU↔caso (Directa 7 / Parcial 6 / Sin caso directo 32) sin ejecución registrada, D-40 registra la 3.ª pasada (2026-12-15) bloqueada 0/7 por autenticación PostgreSQL (perfil test validate frente a chat_messages fuera de Flyway) y HD6/Review no consta cumplido por HU (D-28 solo inspección documental); declarado como condición de cierre de release (R1/R2); HU-44 (3 pts) No Done por excepción (E-03) y HU-45 (2 pts) Parcial (sin derivación automática a cita; escalamiento solo explícito POST /api/chat/escalar), sin contar como entregadas (DEC-041); ritmo de código auditado 26,50 pts/sprint frente a la referencia supuesta 27,75 de D-21 (no observada); lote Sprint 4 (12 HU + Goal4) en «En revisión (Review)» verificado por relectura 2026-12-10 según _fuentes/D-27-verificacion-trello.md [conteos reales antes/después: PB 0→0, DoR 1→1, Sprint en curso 13→0, En revisión 36→49, Terminado 0→0; total 50→50; sin operaciones Trello en la actualización 2026-12-15]; extracción de estados en _fuentes/D-27-extraccion-estados-D20-D21.md (sección histórica 2026-12-10 + actualización 2026-12-15).

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-27-informes-de-avance/`), con un nombre que repita el identificador
(ej. `D-27-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-22 — Sprint Backlog 1](../D-22-sprint-backlog-1/D-22-sprint-backlog-1.md) — **Completado (terminado)** · JSON: `hecho`
- [D-25 — Sprint Backlog 4](../D-25-sprint-backlog-4/D-25-sprint-backlog-4.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-27-informes-de-avance/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
