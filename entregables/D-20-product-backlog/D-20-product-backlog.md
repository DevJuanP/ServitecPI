# D-20 — Product Backlog

> **Ruta crítica** del proyecto (D-11 → D-12 → D-20 → D-39 → D-40 → D-13 → D-10 → D-70 → D-60 → D-61 → D-64).

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 2 · Artefactos Scrum |
| Momento | AT1 |
| Nivel en la cadena | 2 |
| Responsable (plan de acción) | Sebastian Francisco Egusquiza Jimenez |
| Depende de | D-11, D-12 |
| Desbloquea a | D-21, D-26, D-39, D-50 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-20-product-backlog/` |

## Qué debe contener

Cuarenta historias o más con identificador, prioridad, puntos y criterios de aceptación.

## Dónde está hoy

45 historias (HU-01 a HU-45) en D-20-product-backlog.xlsx (hojas Carátula, Product Backlog, Resumen y Funciones fuera del backlog), con prioridad, puntos Fibonacci y criterios de aceptación; reauditoría de código 2026-12-15 contra los tres repositorios finales (rama main: Fron-Servitec @ 163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front @ da7b5c28b94abc8a0e9afc4c48490ad95babf544, Servitec-api @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152): 44 hechas en código (42 exactas y 2 con observación: HU-18* sin endpoint dedicado y HU-44 con E-03 vigente —si ningún producto cabe en presupuesto recomienda igual fuera; DeepSeek + respaldo local—) y 1 parcial (HU-45: sin derivación automática a cita; escalamiento solo explícito en POST /api/chat/escalar); funciones nuevas fuera del backlog en hoja propia (escalamiento, feedback, analytics solo admin, rate limit 20/min y 300/día con 429, DeepSeek y respaldo local, persistencia chat_messages por Hibernate y V5); notas 1–8; borrador histórico conservado como procedencia; auditoría por lectura sin ejecutar pruebas ni smoke; sin manifiesto/hashes propios.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-20-product-backlog/`), con un nombre que repita el identificador
(ej. `D-20-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-11 — Diagnóstico y análisis SEPTE](../D-11-diagnostico-y-analisis-septe/D-11-diagnostico-y-analisis-septe.md) — **Completado (terminado)** · JSON: `hecho`
- [D-12 — Objetivos y justificación](../D-12-objetivos-y-justificacion/D-12-objetivos-y-justificacion.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-21 — Release Plan](../D-21-release-plan/D-21-release-plan.md) — **Completado (terminado)** · JSON: `hecho`
- [D-26 — DoR y DoD](../D-26-dor-y-dod/D-26-dor-y-dod.md) — **Completado (terminado)** · JSON: `hecho`
- [D-39 — Plan de pruebas](../D-39-plan-de-pruebas/D-39-plan-de-pruebas.md) — **Completado (terminado)** · JSON: `hecho`
- [D-50 — Diseño del asistente](../D-50-diseno-del-asistente/D-50-diseno-del-asistente.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-20-product-backlog/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
