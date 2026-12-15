# D-26 — DoR y DoD

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 2 · Artefactos Scrum |
| Momento | AT2 |
| Nivel en la cadena | 3 |
| Responsable (plan de acción) | Sebastian Francisco Egusquiza Jimenez |
| Depende de | D-20 |
| Desbloquea a | — |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-26-dor-y-dod/` |

## Nota del plan de acción

Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md, fila 21): DR5 y §9 remiten a D-34 con 32 operaciones y contrato real de chat; §9 y §12 actualizadas a D-39 hecho (matriz HU↔caso y criterios de salida definidos; suite real de 17 métodos en 4 clases no ejecutada), D-40 hecho (3.ª pasada 2026-12-15 bloqueada 0/7 por autenticación PostgreSQL; perfil test validate frente a chat_messages fuera de Flyway), D-42 actualizado (12 riesgos RS-01…RS-12 con residuales abiertos, sin conformidad), D-38 actualizado a tres repos y D-20/D-27 reauditados; excepciones HU-44 (hecha en código con observación; E-03 vigente) y HU-45 (parcial) intactas; sin operaciones Trello ni pruebas ejecutadas; monorepo legado solo como procedencia histórica.

## Qué debe contener

Criterios de entrada de una historia y definición de terminado.

## Dónde está hoy

Acuerdo DoR y DoD depositado en D-26-acuerdo-dor-dod.md: DoR formal (DR1–DR8) que eleva el mini-DoR provisional de D-22 a D-25 y DoD por niveles (historia HD1–HD6, incremento del sprint ID1–ID4, cierre de release R1–R4) coherente con el Scrum Guide 2020 (DoD como compromiso del Incremento; DoR como práctica complementaria de refinamiento); excepciones declaradas HU-44 (hecha en código con observación; E-03 vigente) y HU-45 (parcial); sin despliegue a producción en el DoD del prototipo (P[229]/D-03) y sin mover ninguna tarjeta HU (cierres formales en D-27/D-28). Reflejado en el tablero Trello [resultados reales verificados por relectura: descripción del board actualizada «No» —Invalid arguments for tool "trello_trelloWriteBoard": action: Expected "create" (la acción update no está habilitada; sin segundo tablero)—; tarjeta documento en «DoR — Listo para Sprint» https://trello.com/c/D8IPAasg/50-d-26-acuerdo-dor-y-dod-vigente-documento-no-es-hu (no es HU ni suma puntos)]; estado del tablero verificado según _fuentes/D-26-verificacion-trello.md (conteos reales antes/después: PB 0→0, DoR 0→1, Sprint en curso 13→13, En revisión 36→36, Terminado 0→0; total 49→50). Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec main @ 163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544 y Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152; docs/repos-finales.md, fila 21): DR5 y §9 remiten a D-34 con 32 operaciones (6 controladores; chat con mensaje, escalar, feedback, analytics solo ADMIN, historial y limpieza; respuesta de cinco campos con mensajeId; rate limit 20/min y 300/día→429; DeepSeek y respaldo local); §9 y §12 actualizadas a D-39 hecho (matriz Directa 7 / Parcial 6 / Sin caso directo 32; suite de 17 métodos en 4 clases no ejecutada), D-40 hecho (3.ª pasada 2026-12-15 bloqueada 0/7 por autenticación PostgreSQL; por lectura, perfil test con validate frente a chat_messages fuera de Flyway), D-42 actualizado (12 riesgos RS-01…RS-12 con residuales abiertos, sin conformidad) y D-38 actualizado; excepciones HU-44/HU-45 y estructura DR/HD/ID/R sin cambios; sin operaciones Trello, pruebas, smoke ni despliegue afirmados en esta actualización; monorepo legado solo como procedencia histórica.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-26-dor-y-dod/`), con un nombre que repita el identificador
(ej. `D-26-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-20 — Product Backlog](../D-20-product-backlog/D-20-product-backlog.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-26-dor-y-dod/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
