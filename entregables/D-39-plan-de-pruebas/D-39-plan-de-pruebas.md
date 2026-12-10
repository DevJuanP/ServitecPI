# D-39 — Plan de pruebas

> **Ruta crítica** del proyecto (D-11 → D-12 → D-20 → D-39 → D-40 → D-13 → D-10 → D-70 → D-60 → D-61 → D-64).

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT2 |
| Nivel en la cadena | 3 |
| Responsable (plan de acción) | Sebastian Francisco Egusquiza Jimenez (titular, con Juan Alonso Esteban Pajuelo Chipana) |
| Depende de | D-20, D-34 |
| Desbloquea a | D-40 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-39-plan-de-pruebas/` |

## Nota del plan de acción

Sebastian F. es el titular y Juan aporta los casos técnicos (matriz de trazabilidad HU↔caso).

## Qué debe contener

Casos, matriz de trazabilidad historia contra caso, criterios de entrada y salida.

## Dónde está hoy

Plan de pruebas depositado en D-39-plan-pruebas.md y matriz canónica en D-39-plan-de-pruebas.xlsx (hojas Matriz_HU con 45 HU, Casos_P P01-P07, Resumen con fórmulas COUNTIF/COUNTIFS y Metodologia; ambos generados desde un inventario único, precedencia XLSX para matriz/conteos y MD para casos/criterios): batería cerrada de la Tabla 17 real (§3.2.4, caption literal «Tabla 17. Plan de pruebas técnicas (casos y evidencia)», P01 inicio de sesión con credenciales válidas, P02 intento de acceso no autorizado, P03 crear cita disponible, P04 conflicto de horario, P05 cancelar una cita, P06 consultar catálogo por categoría, P07 API sin conexión a BD) con escenario, resultado esperado y evidencia literales («Captura / log por adjuntar» P01-P06, «Log por adjuntar» P07; P[198]) y desarrollo mínimo derivado rotulado en _fuentes/D-39-extraccion-tabla17.md (Tabla 17 real primaria; T[22] de §4.5 como contraste distinto); matriz HU↔caso con cobertura Directa 7, Parcial 6 y Sin caso directo 32 (verificación proporcional HD2 por criterio/endpoint D-34, sin crear casos P08+; P07 API sin conexión a BD sin HU y fuera de OBJ2, ejecutado aislado sin bloquear P01-P06 pero requerido 7/7); casos críticos OBJ2 P01-P06; criterios de entrada E1-E7, suspensión y salida S1-S7 (7/7 ejecutados en D-40, 6/6 críticos aprobados, 0 defectos críticos abiertos, HU-44/HU-45 siguen excepción); sin resultados ejecutados: D-40 queda pendiente con su evidencia por caso especificada. Rama preexistente feat/D-39-plan-de-pruebas@a96b4270144b6ec5c46fd1a2b362e488ced648bb: inspeccionada y no reutilizada por ser ancestro de main cuyo HEAD es el cierre de D-34 (0 commits por delante; sin merge/checkout/copia).

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-39-plan-de-pruebas/`), con un nombre que repita el identificador
(ej. `D-39-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-20 — Product Backlog](../D-20-product-backlog/D-20-product-backlog.md) — **Completado (terminado)** · JSON: `hecho`
- [D-34 — Especificación de API](../D-34-especificacion-de-api/D-34-especificacion-de-api.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-40 — Reporte de ejecución](../D-40-reporte-de-ejecucion/D-40-reporte-de-ejecucion.md) — **Pendiente (no iniciado)** · JSON: `falta`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-39-plan-de-pruebas/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
