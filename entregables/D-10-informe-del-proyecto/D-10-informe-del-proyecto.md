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

## Qué debe contener

Documento completo según plantilla Nivel 2: introducción, tres capítulos, cierre y anexos.

## Dónde está hoy

Informe del proyecto depositado en D-10-informe-proyecto.md: documento completo reencuadrado al curso 02423 según plantilla Nivel 2 (introducción, tres capítulos, cierre y anexos), con mapeo explícito a la estructura real del informe Grupo 10 (capítulos 1-4 y anexo complementario, no tres capítulos literales; extracción de headings/índice/tablas/figuras en _fuentes/D-10-extraccion-estructura-informe.md). Capítulo 1 desde D-11 y §1.4/D-12; Capítulo 2 desde D-12 objetivos/beneficiarios, D-20/D-21/D-26 y síntesis remitidas de D-30 a D-35/D-39; Capítulo 3 desde la fuente §§4.1-4.8 y la evidencia D-22 a D-42 con su estado real (D-27 Done estricto 0, código sin excepción 106/111; D-40 batería bloqueada 0/7; D-41 CI propuesto no instalado; D-42 seguridad por lectura con residuales abiertos, sin conformidad ni despliegue a producción afirmados). Cierre desde D-13: C1-C3/R1-R3 de redacción nueva del curso rotulados y SR-1-SR-5 de §4.8 conservados como conjunto distinto; referencias APA y glosario operativo desde D-13; anexos preliminares remitidos a D-72 con figuras enlazadas a D-30 sin duplicar binarios. Sin DOCX/PDF en esta corrida: D-70 consolidará editable y PDF.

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
