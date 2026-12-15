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

## Nota del plan de acción

Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md, fila 22): las 10 capturas P-01…P-10 (assets/servitec 02–11, copias byte-idénticas en _evidencias/) se conservan sin editar ni recapturar y se declaran del depósito histórico 2026-12-10, correspondientes a una versión previa no verificada contra los HEADs finales; el documento y el manifiesto añaden la correspondencia de rutas en el código final (admin /login, /, /catalogo, /citas, /usuarios; portal /productos, /citas, /locales, /delivery, /negocio), declaran las vistas sin captura (chat público y chatbot admin, /citas/nueva, login/registro de cliente y demás), mantienen la cobertura parcial de estados y las salvedades de P-05/D-63 y datos demo sin difuminar; sin capturas nuevas ni imágenes modificadas; hashes del manifiesto conservados y verificados/recalculados según ejecución.

## Qué debe contener

Pantallas del alcance con estados vacío, error y carga.

## Dónde está hoy

Diez capturas estáticas de interfaz (P-01…P-10; archivos 02–11 de assets/servitec/) depositadas como copias byte-idénticas en _evidencias/ con prefijo D-35, con inventario, clasificación y SHA-256 en _fuentes/D-35-manifiesto-capturas.md (depósito 2026-12-10), declaradas en la actualización 2026-12-15 como versión previa de la interfaz y no recapturadas contra los tres repositorios finales (Fron-Servitec main@163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main@da7b5c28b94abc8a0e9afc4c48490ad95babf544, Servitec-api main@8366a31d1f2f7a724b063dafbe0a296d41fbe152): D-35-prototipos-interfaz.md conserva P-01…P-10 y añade la correspondencia de rutas en el código final (admin /login, /, /catalogo, /citas, /usuarios; portal /productos, /citas, /locales, /delivery, /negocio), declara sin captura el chat/asistente, /citas/nueva, registro/login de cliente y demás vistas finales, y mantiene la cobertura parcial de estados (vacío solo evidenciado en 08-formulario-cita.png; sin evidencia visual de error ni carga); assets/servitec/ contiene 11 PNG históricos + 2 SVG nuevos de D-30 (13 archivos) y 01-arquitectura-monorepo.png queda como infografía histórica de D-30; sin capturas nuevas ni imágenes modificadas; excepción de datos de 04-usuarios-roles.png sin difuminar y remitida a D-63; el resto de datos demo se mantiene visible a propósito; evidencia estática, sin afirmar funcionamiento en vivo ni pruebas ejecutadas.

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

- [D-37 — Manual de usuario](../D-37-manual-de-usuario/D-37-manual-de-usuario.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-35-prototipos-de-interfaz/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
