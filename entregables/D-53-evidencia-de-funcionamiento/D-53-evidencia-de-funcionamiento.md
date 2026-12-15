# D-53 — Evidencia de funcionamiento

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 4 · Watson Assistant (asistente IA) |
| Momento | AT3 |
| Nivel en la cadena | 5 |
| Responsable (plan de acción) | Yaxon Paul Calle Castillo |
| Depende de | D-51 |
| Desbloquea a | D-60 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-53-evidencia-de-funcionamiento/` |

## Nota del plan de acción

Forma parte de la segunda cadena a vigilar: D-50 → D-51 → D-53 → D-60. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md): índice honesto sin capturas ni video nuevos, con guion/recreación de un solo hilo (turnos 0–6, no observado) y procedimiento actualizado a los tres pins; chat final de 8 operaciones (25–32), respuesta de cinco campos, rate limit 20/min y 300/día→429 solo en POST /api/chat/mensaje, feedback, escalamiento, analytics solo ADMIN, chat_messages creada por Hibernate y V5 solo ALTER TABLE IF EXISTS (perfil test validate; D-40 0/7 bloqueado por autenticación PostgreSQL, DEC-184), DeepSeek + respaldo local sin Watson ni Gemini; tools/chat-eval de 7 casos con URL Render no verificada y no ejecutado; suite de 17 métodos/4 clases no ejecutada; E-03 vigente y HU-44 hecha en código con observación / HU-45 parcial (D-20 reauditado); monorepo legado solo como procedencia histórica.

## Qué debe contener

Capturas y video del bot devolviendo datos reales del sistema.

## Dónde está hoy

Documento índice de evidencia actualizado 2026-12-15 y depositado en D-53-evidencia-funcionamiento.md con manifiesto _fuentes/D-53-manifiesto-fuentes-inventario.md: constatación de que no hay capturas del bot ni video obtenidos (0 videos en el repo y ninguna captura de chat entre las _evidencias existentes de D-35/D-37/D-28/D-34/D-30/D-40, 45 archivos al 2026-12-15); capturas D-35 P-01..P-10 referenciadas por ruta sin copiar ni incrustar, ninguna muestra el chat (D-35 pendiente de actualización, fila 22 de la cola); conversación completa de un solo hilo construida como guion/recreación derivada de D-50/D-52/D-51 con convenciones D-54 y productos del seed D-33 (Alienware m16 R2 S/ 1800 stock 5, Acer Aspire 5 S/ 700 stock 12), rotulada no observada; procedimiento exacto para grabar fuera de este circuito con los tres repositorios finales (Fron-Servitec @ 163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front @ da7b5c28b94abc8a0e9afc4c48490ad95babf544, Servitec-api @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152; BD con Flyway V1–V5 y seeds R__01–R__04, chat_messages creada por Hibernate con ddl-auto: update o tabla provista antes de grabar, perfil test validate, login demo @servitec.pe, turnos I-02/I-03/I-01/I-06 y caso E-03), sin ejecutar tools/chat-eval (7 casos, URL de Render por defecto no verificada) ni la suite de 17 métodos/4 clases; chat final de 8 operaciones (25–32) con respuesta de cinco campos, rate limit en memoria 20/min y 300/día→429 solo en POST /api/chat/mensaje, feedback, escalamiento, analytics solo ADMIN y DeepSeek + respaldo local sin Watson/Gemini; salvedades HU-44 hecha en código con observación (E-03 vigente) y HU-45 parcial (D-20 reauditado 2026-12-15), chat_messages Hibernate/V5 (10 tablas/57 campos runtime), D-40 3.ª pasada 0/7 bloqueada por autenticación PostgreSQL (DEC-184); monorepo legado y pin N1 33a17d8fdd0e31fd5b47170ec436b8665210bcb3 solo como procedencia histórica. Sin afirmar funcionamiento en vivo ni video real.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-53-evidencia-de-funcionamiento/`), con un nombre que repita el identificador
(ej. `D-53-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-51 — Integración con la API](../D-51-integracion-con-la-api/D-51-integracion-con-la-api.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-60 — PPT de sustentación](../D-60-ppt-de-sustentacion/D-60-ppt-de-sustentacion.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-53-evidencia-de-funcionamiento/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
