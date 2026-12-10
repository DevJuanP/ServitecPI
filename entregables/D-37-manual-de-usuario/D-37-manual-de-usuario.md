# D-37 — Manual de usuario

| Campo | Valor |
| --- | --- |
| **Estado** | Pendiente (no iniciado) · JSON: `falta` |
| Bloque | 3 · Entregables técnicos |
| Momento | Final |
| Nivel en la cadena | 1 |
| Responsable (plan de acción) | Sebastian Alejandro Alegria Quispe |
| Depende de | D-35, D-36 |
| Desbloquea a | — |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-37-manual-de-usuario/` |

## Nota del plan de acción

No está bloqueado en la práctica (D-35 y D-36 ya están hechos): se puede adelantar el borrador por rol y completarlo tras sanear los datos de demo (D-63).

## Qué debe contener

Recorrido por rol con capturas reales del sistema.

## Dónde está hoy

No existe manual de usuario.

## Qué falta para cerrarlo

Redactar para cliente, asesor y administrador con capturas saneadas.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-37-manual-de-usuario/`), con un nombre que repita el identificador
(ej. `D-37-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-35 — Prototipos de interfaz](../D-35-prototipos-de-interfaz/D-35-prototipos-de-interfaz.md) — **Completado (terminado)** · JSON: `hecho`
- [D-36 — Aplicación desarrollada](../D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [ ] Redactar para cliente, asesor y administrador con capturas saneadas.
- [ ] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-37-manual-de-usuario/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
