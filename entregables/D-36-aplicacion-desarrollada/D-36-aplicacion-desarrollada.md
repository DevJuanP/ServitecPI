# D-36 — Aplicación desarrollada

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | Final |
| Nivel en la cadena | 0 |
| Responsable (plan de acción) | — (cerrado; solo verificación) |
| Depende de | — (raíz) |
| Desbloquea a | D-37, D-41, D-62, D-63, D-71 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-36-aplicacion-desarrollada/` |

## Nota del plan de acción

Actualizado 2026-12-15: la aplicación se identifica en tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api), rama main, un commit cada uno; el monorepo DevJuanP/SERVITEC-Monorepo y la rama feat/paul-cambios citados en la nota anterior quedan como procedencia histórica.

## Qué debe contener

Código fuente en repositorio con historial de commits y rama estable.

## Dónde está hoy

Identificación de la aplicación en los tres repositorios finales: https://github.com/Yax-CalleCas/Fron-Servitec (main @ 163cf4e9d0d055ffaa932dc70186d17554291760, 84 archivos tracked, 1 commit), https://github.com/Yax-CalleCas/Servitec-admin-front (main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544, 58 archivos tracked, 1 commit) y https://github.com/Yax-CalleCas/Servitec-api (main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152, 109 archivos tracked, 1 commit), depositada en D-36-aplicacion-desarrollada-identificacion.md con manifiesto nuevo _fuentes/D-36-manifiesto-repos-finales.md (auditoría 2026-12-15); el monorepo legado ../SERVITEC-Monorepo (main @ 33a17d8fdd0e31fd5b47170ec436b8665210bcb3) y _fuentes/D-36-manifiesto-monorepo.md se conservan solo como procedencia histórica; sin código copiado porque el código vive en ../repos-finales/ (AGENTS.md).

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-36-aplicacion-desarrollada/`), con un nombre que repita el identificador
(ej. `D-36-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- Ninguna. Es una **raíz**: se puede empezar de inmediato.

## Qué desbloquea al cerrarse

- [D-37 — Manual de usuario](../D-37-manual-de-usuario/D-37-manual-de-usuario.md) — **Completado (terminado)** · JSON: `hecho`
- [D-41 — Plan de integración continua](../D-41-plan-de-integracion-continua/D-41-plan-de-integracion-continua.md) — **Completado (terminado)** · JSON: `hecho`
- [D-62 — Video de respaldo](../D-62-video-de-respaldo/D-62-video-de-respaldo.md) — **Completado (terminado)** · JSON: `hecho`
- [D-63 — Datos de demostración](../D-63-datos-de-demostracion/D-63-datos-de-demostracion.md) — **Completado (terminado)** · JSON: `hecho`
- [D-71 — Paquete de entrega](../D-71-paquete-de-entrega/D-71-paquete-de-entrega.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-36-aplicacion-desarrollada/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
