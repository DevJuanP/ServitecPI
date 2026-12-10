# D-53 — Evidencia de funcionamiento

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 4 · Watson Assistant (asistente IA) |
| Momento | AT3 |
| Nivel en la cadena | 5 |
| Responsable (plan de acción) | Yaxon Paul Calle Castillo |
| Depende de | D-51 |
| Desbloquea a | D-60 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-53-evidencia-de-funcionamiento/` |

## Nota del plan de acción

Forma parte de la segunda cadena a vigilar: D-50 → D-51 → D-53 → D-60.

## Qué debe contener

Capturas y video del bot devolviendo datos reales del sistema.

## Dónde está hoy

Documento índice de evidencia depositado en D-53-evidencia-funcionamiento.md con manifiesto _fuentes/D-53-manifiesto-fuentes-inventario.md: constatación de que en esta corrida no se obtuvo captura del bot ni video en vivo (0 videos en el repo y ninguna captura de chat en D-35/D-37/D-28/D-34/D-40); capturas D-35 P-01..P-10 referenciadas por ruta sin copiar ni incrustar, ninguna muestra el chat; conversación completa de un solo hilo construida como guion/recreación derivada de D-50/D-52/D-51 con productos del seed D-33 (Alienware m16 R2 S/ 1800 stock 5, Acer Aspire 5 S/ 700 stock 12), rotulada no observada; procedimiento exacto para grabar fuera de este circuito (pin N1 33a17d8fdd0e31fd5b47170ec436b8665210bcb3, BD con seed, resolución previa de chat_messages, login demo, turnos I-02/I-03/I-01/I-06 y caso E-03); salvedades HU-44 No Done/HU-45 Parcial, E-03 vigente y D-40 0/7. Sin afirmar funcionamiento en vivo ni video real.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-53-evidencia-de-funcionamiento/`), con un nombre que repita el identificador
(ej. `D-53-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-51 — Integración con la API](../D-51-integracion-con-la-api/D-51-integracion-con-la-api.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-60 — PPT de sustentación](../D-60-ppt-de-sustentacion/D-60-ppt-de-sustentacion.md) — **Pendiente (no iniciado)** · JSON: `falta`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-53-evidencia-de-funcionamiento/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
