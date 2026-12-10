# D-35 — Prototipos de interfaz

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT2 |
| Nivel en la cadena | 0 |
| Responsable (plan de acción) | — (cerrado; solo verificación) |
| Depende de | — (raíz) |
| Desbloquea a | D-37 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-35-prototipos-de-interfaz/` |

## Qué debe contener

Pantallas del alcance con estados vacío, error y carga.

## Dónde está hoy

Diez capturas de interfaz del sistema construido (archivos 02–11 de assets/servitec/; el 01-arquitectura-monorepo.png pertenece a D-30 y se excluye), depositadas como copias byte-idénticas en _evidencias/D-35-<nn>-<slug>.png bajo el prefijo D-35, incorporadas en D-35-prototipos-interfaz.md (orden por rol/flujo P-01…P-10) y con inventario, clasificación visual y SHA-256 en _fuentes/D-35-manifiesto-capturas.md. Conteo real verificado: 11 PNG en assets/servitec/ (corrige el «17» previo). Cobertura parcial de estados: vacío solo evidenciado en 08-formulario-cita.png; sin evidencia visual de error ni de carga en la fuente. Excepción de datos: 04-usuarios-roles.png va tal cual (Gmail personal real de la fila «oscar» visible), pendiente de saneamiento en D-63 sin difuminar; el resto de datos demo se mantiene visible a propósito.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-35-prototipos-de-interfaz/`), con un nombre que repita el identificador
(ej. `D-35-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- Ninguna. Es una **raíz**: se puede empezar de inmediato.

## Qué desbloquea al cerrarse

- [D-37 — Manual de usuario](../D-37-manual-de-usuario/D-37-manual-de-usuario.md) — **Pendiente (no iniciado)** · JSON: `falta`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-35-prototipos-de-interfaz/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
