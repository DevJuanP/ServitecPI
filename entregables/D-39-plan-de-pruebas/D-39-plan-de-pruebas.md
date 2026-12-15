# D-39 — Plan de pruebas

> **Ruta crítica** del proyecto (D-11 → D-12 → D-20 → D-39 → D-40 → D-13 → D-10 → D-70 → D-60 → D-61 → D-64).

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | AT2 |
| Nivel en la cadena | 3 |
| Responsable (plan de acción) | Sebastian Francisco Egusquiza Jimenez (titular, con Juan Alonso Esteban Pajuelo Chipana) |
| Depende de | D-20, D-34 |
| Desbloquea a | D-40 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-39-plan-de-pruebas/` |

## Nota del plan de acción

Sebastian F. es el titular y Juan aporta los casos técnicos (matriz de trazabilidad HU↔caso). Actualizado 2026-12-15 contra los tres repositorios finales (Servitec-api: 32 operaciones; suite real de 17 métodos en 4 clases, no ejecutada en la auditoría; sin resultados afirmados; monorepo legado solo como procedencia histórica).

## Qué debe contener

Casos, matriz de trazabilidad historia contra caso, criterios de entrada y salida.

## Dónde está hoy

Plan de pruebas actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec main@163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main@da7b5c28b94abc8a0e9afc4c48490ad95babf544 y Servitec-api main@8366a31d1f2f7a724b063dafbe0a296d41fbe152; auditoría 2026-12-15, docs/repos-finales.md), en D-39-plan-pruebas.md y D-39-plan-de-pruebas.xlsx (hojas Matriz_HU con 45 HU, Casos_P P01-P07, Chat_Complementario C-01-C-04, Suite_JUnit con 17 métodos de 4 clases, Resumen con fórmulas COUNTIF/COUNTIFS y Metodologia; precedencia XLSX para matriz/conteos y MD para casos/criterios): batería cerrada de la Tabla 17 real (§3.2.4, P01-P07) sin cambios en cobertura (Directa 7, Parcial 6, Sin caso directo 32; críticos OBJ2 P01-P06; P07 resiliencia fuera de OBJ2) y con escenario/resultado/evidencia literales; API final con 32 operaciones en 6 controladores (Auth 2, Catálogo 6, Citas 9, Usuarios 5, Notificaciones 2, Chat 8: #25 POST /api/chat/mensaje con respuesta, recomendaciones, proveedor, mensajeId y usuarioId; #26 escalar; #27 feedback; #28 analytics solo ADMIN; #29-#32 historial y compatibilidad), rate limit 20/min y 300/día (429), V5__chat_feedback.sql y chat_messages creada por Hibernate ddl-auto=update (8 campos; 10 tablas/57 campos en runtime); suite real de 17 métodos/4 clases (ApiIntegrationTest 12: p01-p06 y p08-p13; BootstrapContextTest 1; P07DatabaseFailureTest 1 simulado con mock; ChatRateLimitServiceTest 3) NO ejecutada en la auditoría y sin resultados afirmados; perfil test con ddl-auto=validate y Flyway V1-V5 que no crea chat_messages (bloqueo de contexto leído; D-40 hecho registra intento bloqueado 0/7, sin aprobación); C-01-C-04 son verificaciones complementarias de chat fuera de la batería/OBJ2 y no alteran conteos; E-03 vigente en ChatService.recomendar (HU-44/HU-45 excepción intacta, D-20 reauditado 44 hechas/1 parcial); front Playwright tests/users.test.ts sin config/script, admin sin tests, sin workflows CI, tools/chat-eval 7 casos con URL Render no verificada; sin manifiesto ni hashes propios; monorepo legado, T[22] y rama preexistente solo como procedencia histórica; sin secretos ni código copiado.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-39-plan-de-pruebas/`), con un nombre que repita el identificador
(ej. `D-39-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-20 — Product Backlog](../D-20-product-backlog/D-20-product-backlog.md) — **Completado (terminado)** · JSON: `hecho`
- [D-34 — Especificación de API](../D-34-especificacion-de-api/D-34-especificacion-de-api.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-40 — Reporte de ejecución](../D-40-reporte-de-ejecucion/D-40-reporte-de-ejecucion.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-39-plan-de-pruebas/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
