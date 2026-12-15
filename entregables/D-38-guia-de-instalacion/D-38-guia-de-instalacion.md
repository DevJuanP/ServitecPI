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

Guía de instalación local y despliegue de SERVITEC para los tres repositorios finales (Fron-Servitec main@163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main@da7b5c28b94abc8a0e9afc4c48490ad95babf544 y Servitec-api main@8366a31d1f2f7a724b063dafbe0a296d41fbe152, auditoría 2026-12-15) en D-38-guia-instalacion.md: requisitos Java 17+ (Dockerfile con Java 21), Maven wrapper, PostgreSQL y Flyway V1–V5 + R__01–R__04, chat_messages creada por Hibernate (ddl-auto=update), variables de API y claves VITE_* de fronts (sin valores de `.env`), arranque local en puertos 8080/5173/5174, Docker/Render de la API y solución de problemas; manifiesto actualizado en _fuentes/D-38-manifiesto-fuentes.md con anexo histórico del monorepo legado; sin secretos ni código copiado; remite a D-30 (arquitectura/puertos), D-34 (32 operaciones/API) y D-36 (identificación URL/rama/HEAD).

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
