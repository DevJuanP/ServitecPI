# D-42 — Documento de seguridad

| Campo | Valor |
| --- | --- |
| **Estado** | Iniciado (parcial) · JSON: `parcial` |
| Bloque | 3 · Entregables técnicos |
| Momento | Final |
| Nivel en la cadena | 1 |
| Responsable (plan de acción) | Juan Alonso Esteban Pajuelo Chipana |
| Depende de | D-30 |
| Desbloquea a | — |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `docs/03-tecnico/D-42-documento-de-seguridad/` |

## Nota del plan de acción

No está bloqueado (depende solo de D-30, ya hecho): tarea flexible para absorber esperas.

## Qué debe contener

Cinco controles alineados a ISO/IEC 27001:2022 y matriz de riesgos.

## Dónde está hoy

JWT, BCrypt, roles y CORS mencionados en el informe.

## Qué falta para cerrarlo

Redactar los cinco controles con justificación y matriz de riesgos.

## De qué depende

- [D-30 — Documento de arquitectura](../D-30-documento-de-arquitectura/D-30-documento-de-arquitectura.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [ ] Redactar los cinco controles con justificación y matriz de riesgos.
- [ ] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `docs/03-tecnico/D-42-documento-de-seguridad/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
