# D-13 — Conclusiones y aparato crítico

> **Ruta crítica** del proyecto (D-11 → D-12 → D-20 → D-39 → D-40 → D-13 → D-10 → D-70 → D-60 → D-61 → D-64).

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 1 · Informe formal |
| Momento | Final |
| Nivel en la cadena | 5 |
| Responsable (plan de acción) | Oscar Eduardo Carrillo Bautista |
| Depende de | D-40 |
| Desbloquea a | D-10, D-70 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-13-conclusiones-y-aparato-critico/` |

## Nota del plan de acción

Se puede adelantar el borrador (bibliografía APA 7) sin esperar a D-40; el cierre formal sí depende de D-40. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md): conclusiones C1–C3 y recomendaciones R1–R3 corregidas al estado real (32 operaciones; chat con rate limit 20/min y 300/día→429 solo en /api/chat/mensaje; chat_messages creada por Hibernate y V5 solo ALTER TABLE; suite de 17 métodos/4 clases no ejecutada; D-40 0/7 bloqueado; CI ausente en los tres repos); monorepo legado solo como procedencia histórica.

## Qué debe contener

Tres conclusiones, tres recomendaciones, glosario y bibliografía APA 7.

## Dónde está hoy

Conclusiones y aparato crítico depositados en D-13-conclusiones-aparato-critico.md, actualizado 2026-12-15 por lectura de los tres repositorios finales (Fron-Servitec main@163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main@da7b5c28b94abc8a0e9afc4c48490ad95babf544 y Servitec-api main@8366a31d1f2f7a724b063dafbe0a296d41fbe152; auditoría 2026-12-15, docs/repos-finales.md): la fuente Grupo 10 no contiene secciones finales de conclusiones, recomendaciones, glosario ni bibliografía en el cuerpo (solo índice P[35]–P[38]; extracción literal intacta en _fuentes/D-13-extraccion-conclusiones-glosario-bibliografia.md), por lo que el entregable deposita tres conclusiones (C1–C3) y tres recomendaciones (R1–R3) de redacción nueva del curso 02423 (2026-12-10; estado actualizado 2026-12-15) derivadas de la evidencia (D-27: Done estricto 0, código sin excepción 106/111, ritmo 26,50 frente a la referencia supuesta 27,75; D-20 reauditado: 44 HU hechas en código y 1 parcial, HU-44 con E-03 vigente, HU-45 parcial; D-40: intento bloqueado 0/7 en su 3.ª pasada 2026-12-15 contra Servitec-api por autenticación PostgreSQL, y por lectura perfil test ddl-auto=validate frente a chat_messages creada por Hibernate y fuera de Flyway V1–V5; D-39: suite real de 17 métodos/4 clases no ejecutada; D-42: 12 riesgos con rate limit de chat en memoria 20/min y 300/día→429 solo en POST /api/chat/mensaje que no cubre login; D-41: CI propuesto no instalado en ninguno de los tres repos; D-28: actas como registro documental condensado), conservando las cinco recomendaciones de §4.8 del capítulo 4 como conjunto distinto de la fuente; glosario de la fuente inexistente (0 términos) con glosario operativo del curso de 8 ampliaciones rotuladas; bibliografía rehecha en APA 7 con 9 referencias académicas/estándares verificadas y correspondencia cita↔referencia en §6.2, sin referencias de librerías conservadas (la bibliografía actual relevada fue 0); sin afirmar pruebas aprobadas, Done > 0, metas medidas, ceremonias celebradas ni conformidad; monorepo legado solo como procedencia histórica; sin manifiesto/hashes propios.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-13-conclusiones-y-aparato-critico/`), con un nombre que repita el identificador
(ej. `D-13-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-40 — Reporte de ejecución](../D-40-reporte-de-ejecucion/D-40-reporte-de-ejecucion.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-10 — Informe del proyecto](../D-10-informe-del-proyecto/D-10-informe-del-proyecto.md) — **Completado (terminado)** · JSON: `hecho`
- [D-70 — Informe consolidado](../D-70-informe-consolidado/D-70-informe-consolidado.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-13-conclusiones-y-aparato-critico/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
