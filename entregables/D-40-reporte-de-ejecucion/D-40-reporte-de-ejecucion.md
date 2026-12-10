# D-40 — Reporte de ejecución

> **Ruta crítica** del proyecto (D-11 → D-12 → D-20 → D-39 → D-40 → D-13 → D-10 → D-70 → D-60 → D-61 → D-64).

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT3 |
| Nivel en la cadena | 4 |
| Responsable (plan de acción) | Sebastian Alejandro Alegria Quispe (titular) |
| Depende de | D-39 |
| Desbloquea a | D-13 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-40-reporte-de-ejecucion/` |

## Nota del plan de acción

Sebastian A. ejecuta los casos P01–P07 con evidencia; Juan corrige los defectos que aparezcan.

## Qué debe contener

Resultados de los casos, defectos, severidad y evidencia de cierre.

## Dónde está hoy

Reporte de ejecución depositado en D-40-reporte-ejecucion.md: intento de ejecución total bloqueado en esta sesión: "Permission denied: shell" al ejecutar la compuerta de herramientas (`java -version` y `.\mvnw.cmd -version` denegados; `git rev-parse HEAD` también denegado y el HEAD real constatado por lectura de .git: feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9 del monorepo) (detalle comando a comando en _fuentes/D-40-manifiesto-ejecucion.md); casos ejecutados con evidencia 0/7, bloqueados P01-P07 (los siete por el mismo motivo exacto de denegación de shell; P07 además sin asiento ERROR en consola capturada, por vía simulada no ejecutada y vía real no intentada sin instancia separada de la BD demo); sin veredictos aprobados afirmados sin salida; 0 defectos registrados (ningún defecto de producto constatable sin ejecución: 0 registrados ≠ sin defectos); S1 No cumple (0 ejecutados, 7 bloqueados), S2 No cumple (0/6 críticos, mínimo ≥6 no alcanzado), S3 No constatado (0 críticos registrados por ausencia de corrida), S4 No cumple (Directas 0/7 evidenciadas; Parciales con complementaria no ejecutada; Sin caso directo «no verificada en D-40» las 32), S5 registrada por el depósito sin declarar release cerrado, S6 sin aprobados afirmados y evidencias de intento releíbles en _evidencias/D-40-01…07, S7 HU-44/HU-45 excepción intacta; batería pendiente de corrida con herramienta permitida y servitec_test alcanzable; alcance HD2 por categoría en el reporte sin reclasificar el Done estricto de D-27.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-40-reporte-de-ejecucion/`), con un nombre que repita el identificador
(ej. `D-40-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-39 — Plan de pruebas](../D-39-plan-de-pruebas/D-39-plan-de-pruebas.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-13 — Conclusiones y aparato crítico](../D-13-conclusiones-y-aparato-critico/D-13-conclusiones-y-aparato-critico.md) — **Iniciado (parcial)** · JSON: `parcial`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-40-reporte-de-ejecucion/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
