# D-62 — Video de respaldo

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 5 · Exposición |
| Momento | Final |
| Nivel en la cadena | 2 |
| Responsable (plan de acción) | Sebastian Alejandro Alegria Quispe |
| Depende de | D-36, D-63 |
| Desbloquea a | D-64 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-62-video-de-respaldo/` |

## Nota del plan de acción

Depende de D-36 y D-63 (ambos hechos); D-62 es guion de respaldo sin video y D-64 lo usa. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md §1, fila 25): guion de 13 planos + título/cierre (10:00/versión corta 8:00) con rutas y etiquetas del código final (portal /, /productos, /productos/:categoria, /productos/detalle/:id, /citas, /locales, /delivery, /negocio; panel /login, /, /catalogo, /citas, /citas/nueva, /usuarios), roles admin/asesor/cliente, estados Pendiente/Aprobada/Realizada/Cancelada, chat público flotante con historial y feedback/chatbot del panel en Dashboard, 8 operaciones de chat (25-32) con respuesta de cinco campos, rate limit 20/min y 300/día→429, chat_messages creada por Hibernate con V5 solo ALTER TABLE IF EXISTS (perfil test validate; D-40 3.ª pasada 0/7 por autenticación PostgreSQL DEC-184); conserva las capturas P-01…P-10 del depósito histórico 2026-12-10 declaradas versión previa sin copiar ni recapturar; SQL D-63 no ejecutado; E-03 vigente (HU-44 hecha en código con observación; HU-45 parcial; D-20 reauditado); sin video, capturas ni grabación afirmados; monorepo legado solo como procedencia histórica.

## Qué debe contener

Grabación del recorrido funcional completo.

## Dónde está hoy

Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md §1, fila 25): guion de grabación plano a plano depositado en D-62-guion-video-respaldo.md con manifiesto en _fuentes/D-62-manifiesto-fuentes-inventario.md; sin video obtenido (0 videos re-verificados en 6 patrones glob; sin _evidencias/); 13 planos + título/cierre conservados (10:00/versión corta 8:00) con rutas y etiquetas alineadas al código final de los tres repos y al D-37 actualizado, oráculos Alienware/Acer R__03:25,32 y agenda C-01…C-05/N-01 de D-63; storyboard remitido por ruta a las capturas P-01…P-10 del depósito histórico 2026-12-10 (versión previa, sin copiar ni recapturar; P-05 saneada de D-37 únicamente); preflight con los tres pines y HEADs, SQL D-63 no ejecutado (aplicación pendiente del carril backend en el entorno demo de Servitec-api, Flyway V1–V5 + R__01–R__04), chat_messages creada por Hibernate (ddl-auto=update) con V5__chat_feedback.sql solo ALTER TABLE IF EXISTS y perfil test validate, D-40 3.ª pasada 2026-12-15 0/7 bloqueada por autenticación PostgreSQL (DEC-184; missing table es histórico 2026-12-10), smoke/chat-eval no ejecutados y URL Render no verificada, verificación offline y contingencia en clase; salvedades E-03 vigente (HU-44 hecha en código con observación; HU-45 parcial; D-20 reauditado 2026-12-15), datos demo @servitec.pe sin difuminar y credencial no transcripta; monorepo legado solo como procedencia histórica; sin funciones en vivo, pruebas, capturas ni grabación afirmadas.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-62-video-de-respaldo/`), con un nombre que repita el identificador
(ej. `D-62-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-36 — Aplicación desarrollada](../D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada.md) — **Completado (terminado)** · JSON: `hecho`
- [D-63 — Datos de demostración](../D-63-datos-de-demostracion/D-63-datos-de-demostracion.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-64 — Ensayo cronometrado](../D-64-ensayo-cronometrado/D-64-ensayo-cronometrado.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-62-video-de-respaldo/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
