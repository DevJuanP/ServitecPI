# D-05 — Registro de riesgos

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 0 · Gestión del proyecto |
| Momento | AT1 |
| Nivel en la cadena | 1 |
| Responsable (plan de acción) | — (cerrado; solo verificación) |
| Depende de | D-01 |
| Desbloquea a | — |
| ¿Dependencias cerradas? | No — faltan: D-01 |
| Carpeta del documento | `entregables/D-05-registro-de-riesgos/` |

## Qué debe contener

Riesgo, probabilidad, impacto, respuesta y responsable.

## Dónde está hoy

Tabla 20 del informe (servitec - docs/SERVITEC_Informe_Final_Grupo10.docx): seis riesgos con probabilidad, impacto, mitigación y responsable, depositados en D-05-registro-de-riesgos.xlsx.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-05-registro-de-riesgos/`), con un nombre que repita el identificador
(ej. `D-05-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-01 — Ficha de propuesta](../D-01-ficha-de-propuesta/D-01-ficha-de-propuesta.md) — **Iniciado (parcial)** · JSON: `parcial`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-05-registro-de-riesgos/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
