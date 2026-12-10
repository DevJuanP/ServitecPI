# D-42 — Documento de seguridad

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | Final |
| Nivel en la cadena | 1 |
| Responsable (plan de acción) | Juan Alonso Esteban Pajuelo Chipana |
| Depende de | D-30 |
| Desbloquea a | — |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-42-documento-de-seguridad/` |

## Nota del plan de acción

No está bloqueado (depende solo de D-30, ya hecho): tarea flexible para absorber esperas.

## Qué debe contener

Cinco controles alineados a ISO/IEC 27001:2022 y matriz de riesgos.

## Dónde está hoy

Documento de seguridad depositado en D-42-documento-seguridad.md, con cinco controles del Anexo A de ISO/IEC 27001:2022 constatados por lectura del código del monorepo (8.5 autenticación segura JWT/BCrypt, 8.3 restricción de acceso por rol y propiedad, 8.24 criptografía HS256 con brecha por secreto por defecto en código no reproducido, 8.26 requisitos de aplicación con validación y CORS, 8.15 logging parcial de excepciones), sin pruebas de seguridad ejecutadas (D-40 bloqueado) ni afirmación de conformidad; matriz canónica en D-42-matriz-riesgos-seguridad.xlsx (8 riesgos: RS-01 heredado y reclasificado del registro D-05, RS-02 a RS-08 nuevos de seguridad; niveles por fórmula probabilidad×impacto; residuales abiertos) y remisiones a D-30 (arquitectura) y D-34 (contrato API); sin secretos transcritos.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-42-documento-de-seguridad/`), con un nombre que repita el identificador
(ej. `D-42-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-30 — Documento de arquitectura](../D-30-documento-de-arquitectura/D-30-documento-de-arquitectura.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-42-documento-de-seguridad/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
