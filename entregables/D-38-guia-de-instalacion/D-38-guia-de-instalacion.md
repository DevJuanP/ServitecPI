# D-38 — Guía de instalación

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | Final |
| Nivel en la cadena | 0 |
| Responsable (plan de acción) | — (cerrado; solo verificación) |
| Depende de | — (raíz) |
| Desbloquea a | — |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-38-guia-de-instalacion/` |

## Qué debe contener

Requisitos, configuración, despliegue y solución de problemas.

## Dónde está hoy

Guía de instalación local y despliegue de SERVITEC en D-38-guia-instalacion.md, redactada desde README.md y tools/db-setup/README.md del monorepo (feat/paul-cambios@824491c8c928f526c32a1a9c910139a267b8b7b9, según D-36), con manifiesto de fuentes en _fuentes/D-38-manifiesto-fuentes.md; sin valores de secretos ni código copiado; remite a D-30 (arquitectura/puertos), D-34 (29 operaciones/API) y D-36 (identificación URL/rama/HEAD).

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-38-guia-de-instalacion/`), con un nombre que repita el identificador
(ej. `D-38-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- Ninguna. Es una **raíz**: se puede empezar de inmediato.

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-38-guia-de-instalacion/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
