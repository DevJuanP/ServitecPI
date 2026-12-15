# D-63 — Datos de demostración

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 5 · Exposición |
| Momento | Final |
| Nivel en la cadena | 1 |
| Responsable (plan de acción) | Sebastian Alejandro Alegria Quispe |
| Depende de | D-36 |
| Desbloquea a | D-62 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-63-datos-de-demostracion/` |

## Nota del plan de acción

Criterio corregido tras revisar las capturas reales: los datos demo (@servitec.pe, credencial demo del login) se mantienen visibles a propósito para exponer el sistema. Solo se retiran el Gmail personal real que aparece en 04-usuarios-roles.png y los registros basura de la agenda. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md, fila 24): el relato y el manifiesto describen la fuente actual Servitec-api (main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152), Flyway V1–V5 + R__01–R__04 con seeds confirmados sin cambios y chat_messages creada por Hibernate (10 tablas/57 campos; V5 solo ALTER TABLE IF EXISTS); el SQL autoral conserva su cuerpo y solo actualiza la cabecera (monorepo legado solo como procedencia histórica); la captura P-05 se declara histórica sin recapturar y el saneamiento en BD sigue remitido al carril backend, sin afirmar ejecución, demo en vivo ni capturas nuevas; datos demo sin difuminar y sin transcribir contraseña ni correo personal.

## Qué debe contener

Conjunto coherente que reemplace los registros de prueba actuales.

## Dónde está hoy

Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md, fila 24): relato depositado en D-63-relato-demo.md + SQL autoral D-63-carga-demo.sql (solo cabecera actualizada; cuerpo de limpieza/carga intacto) + manifiesto en _fuentes/D-63-manifiesto-fuentes-inventario.md; seeds D-33 remitidos y confirmados sin cambios (R__01–R__04 byte-idénticos, 3 roles, 5 usuarios demo @servitec.pe, 60 productos/300 características/2 tipos de cita; V1–V5 en Servitec-api/db/migrations; chat_messages creada por Hibernate, 10 tablas/57 campos en runtime; V5 no altera citas ni notificaciones); agenda rehecha con fechas relativas al día de aplicación (5 citas + 1 notificación) y limpieza acotada a citas/notificaciones por literales exactos; SQL no ejecutado contra ninguna BD en esta auditoría, aplicación pendiente del carril backend en el entorno demo de Servitec-api y grabación posterior en D-62; excepción P-05 (captura histórica) y dato personal real ajeno al demo descritos sin transcribir; credencial demo referida, no transcripta; monorepo legado solo como procedencia histórica.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-63-datos-de-demostracion/`), con un nombre que repita el identificador
(ej. `D-63-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-36 — Aplicación desarrollada](../D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-62 — Video de respaldo](../D-62-video-de-respaldo/D-62-video-de-respaldo.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-63-datos-de-demostracion/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
