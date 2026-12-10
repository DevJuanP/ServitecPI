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

Criterio corregido tras revisar las capturas reales: los datos demo (`@servitec.pe`, credencial demo del login) se mantienen visibles a propósito para exponer el sistema. Solo se retiran el Gmail personal real que aparece en `04-usuarios-roles.png` y los registros basura de la agenda.

## Qué debe contener

Conjunto coherente que reemplace los registros de prueba actuales.

## Dónde está hoy

Relato depositado en D-63-relato-demo.md + SQL autoral D-63-carga-demo.sql + manifiesto en _fuentes/D-63-manifiesto-fuentes-inventario.md; seeds D-33 ya existentes remitidos (3 roles, 5 usuarios, 60 productos/300 características/2 tipos); agenda rehecha con fechas relativas al día de aplicación (5 citas + 1 notificación); SQL no ejecutado en esta corrida, aplicación pendiente del carril backend en el monorepo demo y grabación posterior en D-62; limpieza acotada a citas por literales exactos; sin datos personales reales ni credenciales transcritas.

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

- [D-62 — Video de respaldo](../D-62-video-de-respaldo/D-62-video-de-respaldo.md) — **Pendiente (no iniciado)** · JSON: `falta`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-63-datos-de-demostracion/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
