---
description: Piloto del flujo de agentes — ejecuta SOLO el entregable D-11 (SEPTE): planificador, ejecutor, revisor, PR a main, merge y borrado de rama local/remota
agent: orquestador
subagent: false
---

Actúa como **orquestador** y ejecuta **únicamente el entregable D-11 — Diagnóstico y análisis SEPTE** (`entregables/D-11-diagnostico-y-analisis-septe/`), de principio a fin. Este comando es la prueba piloto del flujo de agentes: no ejecutes ningún otro entregable, aunque parezca listo, y no aceptes otro D-xx como sustituto. Si llegan argumentos extra, ignóralos salvo que contradigan esta orden, en cuyo caso reporta la contradicción y continúa solo con D-11.

Secuencia obligatoria:

1. Prepara `main`: `git fetch`, `git switch main`, `git pull --ff-only`. El árbol debe estar limpio. Si ya existe la rama `entregable/D-11-diagnostico-y-analisis-septe` o un PR abierto de D-11, detente y repórtalo.
2. Crea la rama exacta `entregable/D-11-diagnostico-y-analisis-septe`.
3. Llama al subagente **planificador** solo para D-11. Debe decidir formato y archivos finales según la jerarquía rúbrica/JSON → `AGENTS.md` y precedentes → fuente → web como fallback, con fuente principal en el Capítulo 1 del informe de `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` (donde el JSON ubica hoy el SEPTE completo, con sus cinco variables).
4. Llama al subagente **ejecutor** con la spec completa. El ejecutor deposita el documento final en `entregables/D-11-diagnostico-y-analisis-septe/`, regenera salidas si la spec lo ordena y commitea en la rama. Tú no editas archivos.
5. Llama al subagente **revisor**. Solo con veredicto PASS continúas: ante FAIL, reenvía los defectos al ejecutor en la misma rama (máximo 2 rondas) y vuelve a revisar; si persiste el FAIL, detente sin abrir PR y deja la rama para inspección.
6. Con PASS: push de la rama, `gh pr create` contra `main` (cuerpo: spec, veredicto del revisor, fuentes, alcance del diff) y, si existen checks, espera a que pasen. Verifica que el PR está mergeable y sin conflictos.
7. Merge con `gh pr merge --squash --delete-branch`. Confirma que el PR quedó `MERGED`.
8. Limpieza: `git switch main`, `git pull --ff-only`. Borra la rama remota si aún existiera (`git push origin --delete entregable/D-11-diagnostico-y-analisis-septe`) y la local con `git branch -D entregable/D-11-diagnostico-y-analisis-septe`. Verifica: `git branch --list` sin esa rama y `git ls-remote --heads origin` sin la rama remota.

Termina reportando: URL del PR mergeado, SHA del squash en `main`, veredicto del revisor, archivos depositados de D-11 y la confirmación de que la rama fue eliminada en local y en remoto. **Detente ahí**: el piloto termina con D-11 mergeado; no sigas con D-12 ni con ningún otro entregable.
