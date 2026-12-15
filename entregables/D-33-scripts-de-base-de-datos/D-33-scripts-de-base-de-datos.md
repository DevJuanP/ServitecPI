# D-33 — Scripts de base de datos

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT2 |
| Nivel en la cadena | 0 |
| Responsable (plan de acción) | Juan Alonso Esteban Pajuelo Chipana |
| Depende de | — (raíz) |
| Desbloquea a | D-31, D-32 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-33-scripts-de-base-de-datos/` |

## Qué debe contener

Esquema, datos de prueba y procedimientos en SQL.

## Dónde está hoy

Anexo SQL de 9 scripts literales en esta carpeta —V1__esquema_inicial.sql, V2__catalogo.sql, V3__citas.sql, V4__contacto_notificaciones.sql, V5__chat_feedback.sql, R__01_seed_roles.sql, R__02_seed_usuarios.sql, R__03_seed_catalogo.sql y R__04_seed_citas.sql— exportados byte-idénticos con nombres Flyway originales desde ../repos-finales/Servitec-api/db/migrations (repositorio https://github.com/Yax-CalleCas/Servitec-api, rama main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152, constatado por .git; procedencia histórica declarada: los 8 scripts previos se exportaron el 2026-12-10 desde ../SERVITEC-Monorepo/db/migrations, rama local feat/paul-cambios @ 824491c8c928f526c32a1a9c910139a267b8b7b9, y siguen byte-idénticos en Servitec-api; SHA-256 fuente=destino de los 9 archivos en D-33-manifiesto-scripts-sql.md), depositado en D-33-manifiesto-scripts-sql.md: V1–V4 definen el esquema Flyway de 9 tablas con sus índices y restricciones (incl. índice único parcial de agenda en V3); V5__chat_feedback.sql solo ejecuta ALTER TABLE IF EXISTS chat_messages ADD COLUMN IF NOT EXISTS feedback, feedback_comentario y feedback_en (idempotente; no crea la tabla) y R__01–R__04 cargan los datos de prueba (3 roles, 5 usuarios demo @servitec.pe, 60 productos, 300 características, 5 citas) con semillas repetibles idempotentes ON CONFLICT DO UPDATE / NOT EXISTS; chat_messages la crea Hibernate con ddl-auto=update (no Flyway) a partir de la entidad ChatMessage (8 campos, índice idx_chat_messages_usuario), de modo que en runtime son 10 tablas y 57 campos; sin procedimientos, funciones, triggers ni vistas en la fuente (verificado por lectura completa y grep); datos demo sin difuminar según AGENTS.md, sin secretos de infraestructura en los .sql (hash BCrypt demo solo dentro del script exportado, no reproducido en textos); sin ejecutar las migraciones en este entregable (aplicación por Flyway en D-38) y con la limpieza de datos de la BD viva remitida a D-63.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-33-scripts-de-base-de-datos/`), con un nombre que repita el identificador
(ej. `D-33-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- Ninguna. Es una **raíz**: se puede empezar de inmediato.

## Qué desbloquea al cerrarse

- [D-31 — Modelo de datos](../D-31-modelo-de-datos/D-31-modelo-de-datos.md) — **Completado (terminado)** · JSON: `hecho`
- [D-32 — Diccionario de datos](../D-32-diccionario-de-datos/D-32-diccionario-de-datos.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-33-scripts-de-base-de-datos/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
