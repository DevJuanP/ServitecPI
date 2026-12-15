# D-30 — Documento de arquitectura

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT2 |
| Nivel en la cadena | 0 |
| Responsable (plan de acción) | — (cerrado; solo verificación) |
| Depende de | — (raíz) |
| Desbloquea a | D-34, D-42 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-30-documento-de-arquitectura/` |

## Qué debe contener

Diagramas de contexto, componentes y despliegue.

## Dónde está hoy

Documento vigente D-30-arquitectura-monorepo.md (contenido actualizado 2026-12-15 a los tres repositorios finales Fron-Servitec, Servitec-admin-front y Servitec-api; el nombre del archivo se conserva por remisiones) con figuras vectoriales editables _evidencias/D-30-arquitectura-repos-finales.svg y _evidencias/D-30-despliegue-docker-render.svg (copias idénticas de assets/servitec/12-arquitectura-repos-finales.svg y assets/servitec/13-despliegue-docker-render.svg), manifiesto de pines, hechos y hashes en _fuentes/D-30-manifiesto-repos-finales.md, y extracción histórica del capítulo 4 en _fuentes/D-30-extraccion-capitulo-4.md; la infografía previa del monorepo permanece en _evidencias/D-30-arquitectura-monorepo.png solo como procedencia histórica.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-30-documento-de-arquitectura/`), con un nombre que repita el identificador
(ej. `D-30-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- Ninguna. Es una **raíz**: se puede empezar de inmediato.

## Qué desbloquea al cerrarse

- [D-34 — Especificación de API](../D-34-especificacion-de-api/D-34-especificacion-de-api.md) — **Completado (terminado)** · JSON: `hecho`
- [D-42 — Documento de seguridad](../D-42-documento-de-seguridad/D-42-documento-de-seguridad.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-30-documento-de-arquitectura/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
