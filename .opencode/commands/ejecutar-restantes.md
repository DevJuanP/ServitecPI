---
description: Ejecuta en cola, uno tras otro, los entregables ya listos D-05, D-12, D-30, D-35, D-36 y D-38 — cada uno en su rama, con PR a main, merge squash y borrado de rama local/remota (D-11 ya fue hecho en el piloto y queda fuera)
agent: orquestador
subagent: false
---

Actúa como **orquestador** y ejecuta **en cola, estrictamente en este orden y de uno en uno**, los entregables ya listos:

1. **D-05 — Registro de riesgos** → rama `entregable/D-05-registro-de-riesgos`. Punto de partida: Tabla 20 del informe, en `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx`.
2. **D-12 — Objetivos y justificación** → rama `entregable/D-12-objetivos-y-justificacion`. Punto de partida: objetivo general y objetivos específicos SMART en `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx`.
3. **D-30 — Documento de arquitectura** → rama `entregable/D-30-documento-de-arquitectura`. Punto de partida: `assets/servitec/01-arquitectura-monorepo.png` e informe Grupo 10, capítulo 4.
4. **D-35 — Prototipos de interfaz** → rama `entregable/D-35-prototipos-de-interfaz`. Punto de partida: capturas del sistema en `assets/servitec/*.png`.
5. **D-36 — Aplicación desarrollada** → rama `entregable/D-36-aplicacion-desarrollada`. Punto de partida: el repo hermano `../SERVITEC-Monorepo/apps/` (`api`, `front`, `admin`).
6. **D-38 — Guía de instalación** → rama `entregable/D-38-guia-de-instalacion`. Punto de partida: `../SERVITEC-Monorepo/README.md` y `../SERVITEC-Monorepo/tools/db-setup/README.md`.

**D-11 queda fuera**: ya se hizo en el piloto y está mergeado. Si llegan argumentos, ignóralos salvo que contradigan esta cola, en cuyo caso repórtalo en el chat y sigue con esta lista.

Por **cada** entregable de la cola, repite el circuito completo antes de pasar al siguiente:

1. **Precondiciones**: `main` limpio y actualizado (`git fetch`, `git switch main`, `git pull --ff-only`). Si ya existe la rama del entregable o un PR abierto para él, detén toda la cola y repórtalo.
2. Crea su rama `entregable/D-xx-<slug>` citada arriba, desde `main`.
3. Llama al subagente **planificador** solo para ese D-xx. Debe investigar en internet cómo se suele entregar ese tipo de entregable (formato de archivo habitual y estructura interna) y qué teoría académica aplica, además de leer el JSON, `AGENTS.md`, la fuente real y los precedentes depositados.
4. **Relata en el chat, antes de seguir**: publica un resumen visible con el D-xx en curso, los archivos que el planificador decidió entregar, el formato de cada uno, las fuentes exactas que usará el ejecutor y una línea de lo que la investigación encontró. El usuario sigue la cola desde tu chat; no pases al ejecutor sin haberlo publicado. No esperes aprobación: publica y continúa.
5. Llama al subagente **ejecutor** con la spec completa. Deposita el entregable y commitea solo en esa rama. Tú no editas archivos.
6. Llama al subagente **revisor** y publica su veredicto en el chat. Con FAIL, reenvía los defectos al ejecutor en la misma rama y vuelve a revisar (máximo 2 rondas). Si tras las rondas sigue en FAIL, **detén toda la cola**: no abras PR, no mergees, no saltes al siguiente entregable; deja la rama intacta y reporta el bloqueo.
7. Con PASS: push de la rama, `gh pr create` contra `main` (cuerpo: spec e investigación del planificador, fuentes, veredicto del revisor, alcance del diff) y espera los checks si existen. Verifica que el PR está mergeable y sin conflictos.
8. Merge con `gh pr merge --squash --delete-branch` (un PR = un entregable = un squash en `main`). Confirma que el PR quedó `MERGED`, vuelve a `main` con `git pull --ff-only`, borra la rama remota si aún existiera y la local con `git branch -D` solo tras confirmar el merge. Verifica que no queden rastros (`git branch --list` y `git ls-remote --heads origin` sin esa rama).
9. Publica el cierre del entregable en el chat (URL del PR, SHA en `main`, archivos depositados, ramas borradas) y recién entonces continúa con el siguiente de la cola.

Si en cualquier entregable el planificador activa una condición de parada (fuente ausente o incompleta), el árbol está sucio, el PR no es mergeable o GitHub rechaza el merge: **detén la cola completa**, deja la evidencia tal como está (sin mergear a ciegas) y reporta en el chat qué entregable quedó a medias, en qué paso y qué rama/PR quedó pendiente.

Al terminar la cola, publica un resumen final con los seis entregables: PR y SHA de merge de cada uno, archivos depositados y confirmación de que ninguna rama `entregable/*` quedó viva ni en local ni en remoto.
