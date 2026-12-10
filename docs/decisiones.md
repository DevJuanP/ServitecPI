# Decisiones — registro autónomo del orquestador

Este archivo es el registro oficial de las decisiones que toma el equipo de agentes
(orquestador, planificador, ejecutor y revisor) **sin detenerse a preguntar al usuario**
mientras trabaja en completar los entregables de `entregables/`.

## Política de autonomía

- El objetivo es **no detenerse hasta que todos los entregables estén completos** y
  depositados en `entregables/D-xx-<slug>/`, con su cierre registrado en
  `data-entregables.json` (`estado: hecho`) y las salidas regeneradas.
- Cuando surja una decisión —una ambigüedad en la spec o en `falta`, un formato por
  elegir, una fuente incompleta con sustituto razonable, un conflicto menor entre
  fuentes, un orden de trabajo dentro de un entregable—, **decide con el mejor criterio
  disponible** (la spec del planificador, `AGENTS.md`, el JSON, la fuente real y los
  precedentes ya depositados), **registra la decisión en este archivo y continúa**.
  No esperes respuesta del usuario para seguir.
- Las decisiones ya registradas aquí **obligan** a los pasos siguientes: no las
  contradigas en silencio. Si una decisión anterior debe cambiar, anexa una entrada
  nueva que la reemplace y explique el motivo; nunca reescribas el historial.
- Detenerse sigue siendo obligatorio únicamente ante bloqueos materiales imposibles de
  resolver con criterio propio: FAIL persistente del revisor tras las rondas de
  corrección, fuente inexistente sin sustituto razonable, PR no mergeable, árbol sucio
  o rama/PR preexistente. Ante un bloqueo de esos, **registra primero la entrada de
  bloqueo en este archivo** (cuando haya una rama de trabajo donde commitearla) y
  repórtala en el chat con el D-xx, el paso y la rama/PR pendiente.

## Cómo se registra

- **Solo se anexa.** Cada decisión es una entrada nueva al final del registro, con
  correlativo `DEC-001`, `DEC-002`, … Nunca se borra ni se reescribe una entrada previa.
- Una entrada por decisión. Si en un entregable se tomaron varias, se anexa una por cada una.
- Quién escribe: el **ejecutor**, dentro de la misma rama `entregable/D-xx-<slug>` del
  entregable en curso, antes del commit de cierre (el orquestador no edita archivos y
  el planificador/revisor no modifican nada; ellos entregan la decisión en su reporte
  y el ejecutor la anexa tal cual).
- El revisor verifica que las entradas del entregable existan, sigan el formato y
  estén anexadas sin tocar entradas anteriores; su ausencia o un historial reescrito
  es FAIL.
- El orquestador anuncia cada decisión en el chat al relatar el paso correspondiente
  (con su correlativo `DEC-xxx`) y la cita en el cuerpo del PR y en el cierre visible.

## Formato de cada entrada

Copiar la plantilla al final del archivo, asignar el siguiente correlativo y completar
todos los campos:

```markdown
## DEC-001 — Título breve de la decisión

- **Fecha:** 2026-12-10
- **Entregable:** D-xx — Nombre del entregable (o «general» si aplica a toda la corrida)
- **Decidió:** orquestador | planificador | ejecutor | revisor
- **Contexto:** qué pregunta o ambigüedad apareció y dónde (spec, ficha, fuente, diff…).
- **Decisión:** qué se decidió, en concreto.
- **Alternativas descartadas:** qué otra cosa se pudo hacer y por qué no.
- **Motivo / fuente:** criterio aplicado y evidencia (spec, `AGENTS.md`, JSON, fuente real, precedente…).
- **Impacto:** qué archivos/entregables afecta y cómo se revertiría si hiciera falta.
```

## Registro

## DEC-001 — Se crea este registro y la política de autonomía sin pausa para preguntar

- **Fecha:** 2026-12-10
- **Entregable:** general
- **Decidió:** orquestador (por instrucción del usuario)
- **Contexto:** Al ejecutar el comando `/completar-todos`, el orquestador necesita cerrar
  los 44 entregables sin detenerse a consultar cada decisión que surja en el camino.
- **Decisión:** Crear `docs/decisiones.md` como registro obligatorio de toda decisión
  autónoma; ante una decisión, decidir con el mejor criterio disponible, anexar la
  entrada `DEC-xxx` en este archivo (vía el ejecutor, en la misma rama del entregable
  en curso) y continuar sin esperar respuesta del usuario.
- **Alternativas descartadas:** (a) Detener la corrida y preguntar en cada ambigüedad —
  interrumpe el trabajo y contradice el objetivo de completar todos los entregables.
  (b) Dejar las decisiones solo en el chat — no queda evidencia versionada ni obliga a
  los pasos siguientes. (c) Que las decisiones solo las escriba el usuario a mano —
  el usuario no está presente durante la corrida.
- **Motivo / fuente:** Instrucción directa del usuario del 2026-12-10; reglas del repo
  en `AGENTS.md` («JSON primero»: el cierre de cada entregable se refleja en
  `data-entregables.json` y en las salidas regeneradas).
- **Impacto:** Afecta al comando `.opencode/commands/completar-todos.md` y a los agentes
  orquestador, planificador, ejecutor (permiso de edición acotado a este archivo) y
  revisor. Reversible: basta retirar esos anexos; las entradas ya versionadas quedan
  como historial.
