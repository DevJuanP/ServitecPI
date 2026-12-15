# D-32 — Diccionario de datos

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT2 |
| Nivel en la cadena | 2 |
| Responsable (plan de acción) | Juan Alonso Esteban Pajuelo Chipana |
| Depende de | D-31, D-33 |
| Desbloquea a | — |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-32-diccionario-de-datos/` |

## Qué debe contener

Nueve entidades con campo, tipo, longitud, nulo y regla de validación.

## Dónde está hoy

Diccionario de datos físico depositado en D-32-diccionario-de-datos.xlsx (hoja Diccionario: 57 campos de 10 tablas en runtime —9 tablas creadas por Flyway V1-V4 con 49 campos y chat_messages con 8 campos creada por Hibernate ddl-auto=update a partir de la entidad ChatMessage, no por Flyway—, con tipo PostgreSQL literal para el DDL V1-V4 y tipo derivado de la entidad JPA para chat_messages, longitud/precisión solo si consta en el DDL o la anotación, nulabilidad por cláusula real —32 NN explícitos, 10 PK sin NOT NULL literal en el DDL/entidad y 15 NULL—, DEFAULT si consta y reglas de validación derivadas solo de PK/FK/UQ/CHECK/NN; hoja Resumen con conteos por fórmula) y explicado/auditable en D-32-diccionario-datos.md (una tabla por entidad en orden Flyway V1-V4 y chat_messages, restricciones e índices a nivel tabla, aclaración Flyway vs Hibernate y V5__chat_feedback.sql condicional, discrepancias D-31 vs DDL/entidad a favor de la fuente y ambigüedades); fuente actual Servitec-api @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152 (auditoría 2026-12-15); sin _fuentes/ ni _evidencias/ (DDL canónico en D-33, sin copiar .sql ni código) y sin validaciones de aplicación inventadas.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-32-diccionario-de-datos/`), con un nombre que repita el identificador
(ej. `D-32-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-31 — Modelo de datos](../D-31-modelo-de-datos/D-31-modelo-de-datos.md) — **Completado (terminado)** · JSON: `hecho`
- [D-33 — Scripts de base de datos](../D-33-scripts-de-base-de-datos/D-33-scripts-de-base-de-datos.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-32-diccionario-de-datos/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
