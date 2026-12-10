# D-70 — Informe consolidado

> **Ruta crítica** del proyecto (D-11 → D-12 → D-20 → D-39 → D-40 → D-13 → D-10 → D-70 → D-60 → D-61 → D-64).

| Campo | Valor |
| --- | --- |
| **Estado** | Iniciado (parcial) · JSON: `parcial` |
| Bloque | 6 · Entrega final |
| Momento | Final |
| Nivel en la cadena | 7 |
| Responsable (plan de acción) | Oscar Eduardo Carrillo Bautista |
| Depende de | D-10, D-13 |
| Desbloquea a | D-60, D-71, D-72 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-70-informe-consolidado/` |

## Qué debe contener

Todas las secciones, figuras con pie y anexos, editable y PDF.

## Dónde está hoy

Fuente MD consolidada desde D-10 (371 líneas) con actualización quirúrgica de §§2.5/3.4/anexos para D-50…D-54/D-62/D-63, 6 figuras incrustadas con pie (procedencias en _fuentes/D-70-manifiesto-fuentes-inventario.md) y las 9 referencias APA de D-13 sin añadir: depositados D-70-informe-consolidado-fuente.md (64 422 bytes) y D-70-informe-consolidado.docx editable verificado por reapertura (183 párrafos, 9 tablas, 6 imágenes; 3 215 592 bytes). PDF pendiente de generación con causa literal en el manifiesto (pandoc/soffice no existen en la máquina vía subprocess; weasyprint/reportlab/fpdf no importan; python-docx 1.2.0 sí).

## Qué falta para cerrarlo

Generar D-70-informe-consolidado.pdf desde D-70-informe-consolidado-fuente.md con los comandos del manifiesto _fuentes/D-70-manifiesto-fuentes-inventario.md §2 (motivo literal: FileNotFoundError pandoc y soffice vía python -c + subprocess; ModuleNotFoundError reportlab/fpdf/weasyprint/markdown; import docx = 1.2.0).

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-70-informe-consolidado/`), con un nombre que repita el identificador
(ej. `D-70-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-10 — Informe del proyecto](../D-10-informe-del-proyecto/D-10-informe-del-proyecto.md) — **Completado (terminado)** · JSON: `hecho`
- [D-13 — Conclusiones y aparato crítico](../D-13-conclusiones-y-aparato-critico/D-13-conclusiones-y-aparato-critico.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-60 — PPT de sustentación](../D-60-ppt-de-sustentacion/D-60-ppt-de-sustentacion.md) — **Pendiente (no iniciado)** · JSON: `falta`
- [D-71 — Paquete de entrega](../D-71-paquete-de-entrega/D-71-paquete-de-entrega.md) — **Pendiente (no iniciado)** · JSON: `falta`
- [D-72 — Índice de anexos](../D-72-indice-de-anexos/D-72-indice-de-anexos.md) — **Iniciado (parcial)** · JSON: `parcial`

## Checklist de cierre

- [ ] Generar D-70-informe-consolidado.pdf desde D-70-informe-consolidado-fuente.md con los comandos del manifiesto _fuentes/D-70-manifiesto-fuentes-inventario.md §2 (motivo literal: FileNotFoundError pandoc y soffice vía python -c + subprocess; ModuleNotFoundError reportlab/fpdf/weasyprint/markdown; import docx = 1.2.0).
- [ ] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-70-informe-consolidado/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
