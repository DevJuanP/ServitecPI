# D-37 — Manual de usuario

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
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

Manual de usuario depositado en D-37-manual-usuario.md: recorrido por rol (cliente, asesor y administrador) con las 10 capturas reales de D-35 reutilizadas en _evidencias/ con prefijo D-37 (9 copias byte-idénticas verificadas por SHA-256 contra D-35 y 1 copia —la de usuarios— saneada solo en la celda de correo personal real de la fila indicada, sin difuminar los datos demo @servitec.pe; manifiesto en _fuentes/D-37-manifiesto-capturas.md); los flujos sin captura propia (registro/login de cliente, mis citas pobladas y cancelación, notificaciones, chat/asistente y vistas propias del asesor) se rotulan «sin captura depositada» y se respaldan solo en HU-01..45 (D-20) y las 29 operaciones de D-34, con los límites HU-44/HU-45 del asistente declarados; estados de error y carga sin evidencia visual según D-35; prerrequisitos de acceso remitidos a D-38 y versión auditada a D-36.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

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

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-37-manual-de-usuario/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
