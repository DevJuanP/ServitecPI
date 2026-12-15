# D-10 — Informe del proyecto

> **Ruta crítica** del proyecto (D-11 → D-12 → D-20 → D-39 → D-40 → D-13 → D-10 → D-70 → D-60 → D-61 → D-64).

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 1 · Informe formal |
| Momento | Final |
| Nivel en la cadena | 6 |
| Responsable (plan de acción) | Oscar Eduardo Carrillo Bautista |
| Depende de | D-11, D-12, D-13 |
| Desbloquea a | D-70 |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-10-informe-del-proyecto/` |

## Nota del plan de acción

Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec main@163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main@da7b5c28b94abc8a0e9afc4c48490ad95babf544 y Servitec-api main@8366a31d1f2f7a724b063dafbe0a296d41fbe152; docs/repos-finales.md, fila 26): arquitectura en tres repos (Fron-Servitec React 19+Vite 7, Servitec-admin-front React 19+Vite 8, Servitec-api Spring Boot 4.1.0 con java.version=17 y Dockerfile Java 21), 32 operaciones en 6 controladores con chat de 8 operaciones, respuesta de cinco campos, rate limit 20/min y 300/día→429, feedback, escalamiento y analytics solo ADMIN; V1–V5 + R__01–R__04 y chat_messages creada por Hibernate (10 tablas/57 campos; perfil test validate); D-40 3.ª pasada 0/7 bloqueada por autenticación PostgreSQL (DEC-184) y suite de 17 métodos/4 clases no ejecutada; D-20 reauditado (44 hechas/1 parcial; HU-44 con observación E-03 vigente, HU-45 parcial) y D-27 con 111/106/109/0; D-41 CI no instalado; D-42 12 riesgos RS-01…RS-12; capturas P-01…P-10 y extracción DOCX conservadas como procedencia histórica; D-53 0 capturas del bot/0 video y tools/chat-eval 7 casos no ejecutado; monorepo legado solo como procedencia histórica; sin pruebas verdes, despliegue, API viva ni secretos transcritos.

## Qué debe contener

Documento completo según plantilla Nivel 2: introducción, tres capítulos, cierre y anexos.

## Dónde está hoy

Informe del proyecto actualizado el 2026-12-15 contra los tres repositorios finales (Fron-Servitec main@163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main@da7b5c28b94abc8a0e9afc4c48490ad95babf544 y Servitec-api main@8366a31d1f2f7a724b063dafbe0a296d41fbe152; docs/repos-finales.md) y depositado en D-10-informe-proyecto.md: documento completo reencuadrado al curso 02423 según plantilla Nivel 2 (introducción, tres capítulos, cierre y anexos), con mapeo explícito a la estructura real del informe Grupo 10 (capítulos 1-4 y anexo complementario, no tres capítulos literales; extracción de headings/índice/tablas/figuras en _fuentes/D-10-extraccion-estructura-informe.md, conservada como procedencia histórica y ampliada en §I). Capítulo 1 desde D-11 y §1.4/D-12; Capítulo 2 desde D-12 objetivos/beneficiarios, D-20 reauditado (44 HU hechas en código: 42 exactas y 2 con observación HU-18*/HU-44 con E-03 vigente; HU-45 parcial), D-21/D-26 y síntesis actualizadas de D-30 (tres repos, figuras SVG), D-31/D-32 (10 tablas/57 campos; chat_messages creada por Hibernate), D-33 (V1–V5 + R__01–R__04), D-34 (32 operaciones/6 controladores; chat de 8 operaciones, respuesta de 5 campos, rate limit 20/min y 300/día→429, feedback, escalamiento, analytics solo ADMIN; DeepSeek + respaldo local), D-35 (10 capturas del depósito histórico 2026-12-10 declaradas versión previa) y D-39 (suite 17 métodos/4 clases no ejecutada). Capítulo 3 desde la fuente §§4.1-4.8 (procedencia histórica, incluida la tabla T21 del monorepo) y la evidencia actualizada D-22 a D-42 con su estado real (D-27 Done estricto 0, 111/106/109; D-26/D-27 HU-44 No Done por excepción y HU-45 Parcial; D-40 3.ª pasada 2026-12-15 bloqueada 0/7 por autenticación PostgreSQL DEC-184, perfil test validate frente a chat_messages fuera de Flyway; D-41 CI propuesto no instalado en los tres repos; D-42 12 riesgos RS-01…RS-12, sin conformidad; D-36 tres repos, D-37 manual actualizado con capturas versión previa, D-38 instalación tres repos Java 17 pom/Docker 21; D-50/D-51/D-52/D-54 asistente y D-53 0 capturas del bot y 0 video, tools/chat-eval 7 casos no ejecutado con URL Render no verificada; D-63 SQL no ejecutado y seeds sin cambios; sin despliegue ni API viva afirmados). Cierre desde D-13 actualizado: C1-C3/R1-R3 de redacción nueva del curso rotulados y SR-1-SR-5 de §4.8 conservados como conjunto distinto; referencias APA y glosario operativo desde D-13; anexos preliminares remitidos a D-72 con figuras enlazadas a D-30 sin duplicar binarios. Sin DOCX/PDF en esta corrida: D-70 consolidará editable y PDF; sin cambios en pruebas, capturas ni binarios.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-10-informe-del-proyecto/`), con un nombre que repita el identificador
(ej. `D-10-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-11 — Diagnóstico y análisis SEPTE](../D-11-diagnostico-y-analisis-septe/D-11-diagnostico-y-analisis-septe.md) — **Completado (terminado)** · JSON: `hecho`
- [D-12 — Objetivos y justificación](../D-12-objetivos-y-justificacion/D-12-objetivos-y-justificacion.md) — **Completado (terminado)** · JSON: `hecho`
- [D-13 — Conclusiones y aparato crítico](../D-13-conclusiones-y-aparato-critico/D-13-conclusiones-y-aparato-critico.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- [D-70 — Informe consolidado](../D-70-informe-consolidado/D-70-informe-consolidado.md) — **Completado (terminado)** · JSON: `hecho`

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-10-informe-del-proyecto/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
