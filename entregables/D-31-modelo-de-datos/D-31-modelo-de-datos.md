# D-31 — Modelo de datos

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT2 |
| Nivel en la cadena | 1 |
| Responsable (plan de acción) | Juan Alonso Esteban Pajuelo Chipana |
| Depende de | D-33 |
| Desbloquea a | D-32 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-31-modelo-de-datos/` |

## Qué debe contener

Diagrama entidad-relación con cardinalidades y claves.

## Dónde está hoy

Diagrama entidad-relación físico depositado en D-31-modelo-datos.drawio (fuente editable draw.io, XML plano mxfile: 10 tablas en runtime —9 creadas por Flyway V1-V4— más chat_messages creada por Hibernate ddl-auto=update, 9 relaciones FK reales con cardinalidades (mín,máx) y claves PK/FK/UQ; chat_messages con 8 campos e índice idx_chat_messages_usuario, sin FK declarada) y explicado/auditable en D-31-modelo-datos.md (inventario por tabla desde V1-V4 de D-33 y V5__chat_feedback.sql, entidad ChatMessage de Servitec-api @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152 y aclaración Flyway vs Hibernate: V5 solo agrega feedback/feedback_comentario/feedback_en si la tabla existe; 10 tablas y 57 campos; tabla R-01..R-09 con evidencia DDL línea a línea y bloque Mermaid de lectura); sin PNG/SVG exportado (no se rotula un dibujo manual como draw.io).

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-31-modelo-de-datos/`), con un nombre que repita el identificador
(ej. `D-31-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-33 — Scripts de base de datos](../D-33-scripts-de-base-de-datos/D-33-scripts-de-base-de-datos.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-32 — Diccionario de datos](../D-32-diccionario-de-datos/D-32-diccionario-de-datos.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-31-modelo-de-datos/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
