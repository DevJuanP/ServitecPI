# D-34 — Especificación de API

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT2 |
| Nivel en la cadena | 1 |
| Responsable (plan de acción) | Juan Alonso Esteban Pajuelo Chipana |
| Depende de | D-30 |
| Desbloquea a | D-39, D-50, D-51 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-34-especificacion-de-api/` |

## Nota del plan de acción

Sebastian A. apoya a Juan: los 5 controladores REST ya existen en el monorepo; falta documentarlos.

## Qué debe contener

Endpoints, método, contrato de entrada y salida, códigos de error.

## Dónde está hoy

Especificación de las 29 operaciones REST en D-34-especificacion-api-rest.md y su fuente canónica D-34-openapi.yaml (OpenAPI 3.1), con evidencias Swagger en _evidencias/; auditado contra los controladores del monorepo (main@33a17d8); el asistente IA aparece con DeepSeek como único proveedor.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-34-especificacion-de-api/`), con un nombre que repita el identificador
(ej. `D-34-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-30 — Documento de arquitectura](../D-30-documento-de-arquitectura/D-30-documento-de-arquitectura.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-39 — Plan de pruebas](../D-39-plan-de-pruebas/D-39-plan-de-pruebas.md) — **Completado (terminado)** · JSON: `hecho`
- [D-50 — Diseño del asistente](../D-50-diseno-del-asistente/D-50-diseno-del-asistente.md) — **Pendiente (no iniciado)** · JSON: `falta`
- [D-51 — Integración con la API](../D-51-integracion-con-la-api/D-51-integracion-con-la-api.md) — **Pendiente (no iniciado)** · JSON: `falta`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-34-especificacion-de-api/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
