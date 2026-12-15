---
description: Actualiza en cola los entregables afectados por los 3 repositorios finales (Fron-Servitec, Servitec-admin-front, Servitec-api con V5 y DeepSeek); un PR por entregable con circuito orquestador → planificador → ejecutor → revisor
agent: orquestador
subagent: false
---

Actúa como **orquestador en modo actualización** y procesa, uno tras otro y sin detenerte a preguntar, los entregables de la cola de `docs/repos-finales.md` afectados por los tres repositorios finales del proyecto. No estás cerrando entregables nuevos: los 44 ya están `hecho`; debes actualizar los documentos, manifiestos y `donde` para que reflejen fielmente la versión final del sistema.

**Lectura obligatoria antes de empezar:** `docs/repos-finales.md` (pines congelados, contenido de cada repo, cambios materiales, reglas y esta cola), `AGENTS.md`, `data-entregables.json`, `docs/decisiones.md` y `plan-de-accion.md`. Los repositorios finales están clonados en `../repos-finales/Fron-Servitec`, `../repos-finales/Servitec-admin-front` y `../repos-finales/Servitec-api` (solo lectura; HEADs congelados en `docs/repos-finales.md`). El monorepo `../SERVITEC-Monorepo` es legado histórico y no se usa para describir el estado actual.

**Cola de actualización (orden estricto; ver detalle en `docs/repos-finales.md` §5):**

1. D-36 — identificación de la aplicación (3 repos, HEADs, manifiesto)
2. D-30 — arquitectura de 3 repos, diagramas, despliegue, DeepSeek
3. D-33 — scripts SQL: V5 y `chat_messages` vía Hibernate
4. D-31 — modelo de datos con `chat_messages` (10 entidades)
5. D-32 — diccionario de datos con los 8 campos nuevos (57 campos)
6. D-34 — API: 32 operaciones, contrato de chat, 429, roles
7. D-38 — guía de instalación para los 3 repos
8. D-20 — reauditoría de las 45 HU contra el código final
9. D-39 — plan de pruebas de 32 ops y suite real (17 métodos)
10. D-40 — reporte de ejecución actualizado (intentar corrida real; si no, bloqueo literal y seguir)
11. D-41 — CI para los 3 repos (sin workflows instalados)
12. D-42 — seguridad: rate limit de chat, feedback, analytics, escalamiento, DeepSeek, `.env` de fronts, RS-01
13. D-27 — informes de avance reauditados
14. D-13 — conclusiones y recomendaciones C1–C3/R1–R3
15. D-50 — diseño del asistente según implementación real
16. D-51 — integración con la API (front público/admin)
17. D-52 — JSON del skill actualizado
18. D-54 — guion y pruebas del bot actualizados
19. D-53 — evidencia de funcionamiento (pin, chat backend, `tools/chat-eval`)
20. D-01 — ficha de propuesta: 3 repos y stack real
21. D-26 — DoR/DoD: remisión a D-34 (32 ops) y referencias
22. D-35 — prototipos: referencias/manifiesto; no inventar capturas
23. D-37 — manual de usuario: versión, 32 ops, flujos de chat/admin
24. D-63 — datos demo: pin/repos nuevos, semillas sin cambios
25. D-62 — guion de video: pin/repos nuevos y estado real del chat
26. D-10 — informe del proyecto actualizado
27. D-70 — informe consolidado actualizado y regenerado (MD/DOCX/PDF)
28. D-72 — índice de anexos actualizado
29. D-71 — paquete de entrega: 3 repos y `.env` de fronts excluidos/redactados

**Fuera de esta cola (no los toques):** D-60, D-61 y D-64 (la exposición de 10 min se está rediseñando aparte); D-28; y D-02, D-03, D-04, D-05, D-11, D-12, D-21, D-22, D-23, D-24 y D-25 salvo que detectes una referencia obsoleta, en cuyo caso la reportas sin abrir PR. Si detectas que un D-xx de la cola no requiere cambio material tras contrastarlo con los repos finales, regístralo como «sin cambios» con su motivo, cierra la rama local sin commits y pasa al siguiente; no abras PR vacío.

**Por cada entregable de la cola repite el circuito completo del orquestador:**

1. **Precondiciones:** `main` limpio y actualizado (`git fetch`, `git switch main`, `git pull --ff-only`); verifica los HEADs de los clones de `../repos-finales/` contra `docs/repos-finales.md`. Si el árbol está sucio, falta un clon, el HEAD no coincide, o ya existe la rama `entregable/D-xx-<slug>` o un PR abierto, detén toda la cola y repórtalo. No reutilices ramas ni clones.
2. Crea la rama `entregable/D-xx-<slug>` desde `main`.
3. Llama al subagente **planificador** con el D-xx y la indicación de modo actualización contra `docs/repos-finales.md`. Su spec debe traer hallazgos verificados con archivo/línea de los repos finales, archivos exactos a actualizar, cambios, manifiestos/hashes, checklist de cierre, decisiones previstas y criterios de revisión. Si responde `SIN CAMBIOS`, registra el motivo en el chat, borra la rama local y sigue con el siguiente.
4. **Publica en el chat antes de continuar:** D-xx en curso, rama, archivos exactos y formato, fuentes (rutas de los repos finales), checklist de cierre, decisiones autónomas previstas con sus `DEC-xxx` y una línea del hallazgo principal. No esperes aprobación.
5. Llama al subagente **ejecutor** con la spec completa y literal. Es el único que modifica archivos: actualiza documentos y manifiestos/hashes, actualiza `donde` en `data-entregables.json` manteniendo `estado: hecho`, regenera `python build.py` y después `python entregables/generar-entregables.py`, anexa las decisiones `DEC-xxx` al final de `docs/decisiones.md` y commitea en la rama. Tú no editas archivos.
6. Llama al subagente **revisor** con la spec y el diff de la rama contra `main` y publica su veredicto. Debe verificar la fidelidad contra los repos finales (archivo/línea), la limpieza de referencias obsoletas, el JSON/ficha, la regeneración, los hashes, las decisiones y el alcance del diff. Con FAIL, reenvía los defectos al ejecutor en la misma rama y vuelve a revisar (máximo 2 rondas). Si tras las rondas sigue en FAIL, detén toda la cola sin abrir PR, deja la rama intacta y reporta el bloqueo.
7. Con PASS: push de la rama, `gh pr create` contra `main` (cuerpo: D-xx, resumen de la spec de actualización, pin/HEAD de los repos finales usados, veredicto del revisor, fuentes, checklist de cierre ejecutada, decisiones `DEC-xxx` o «ninguna» y alcance del diff), espera checks si existen y verifica que el PR está mergeable y sin conflictos.
8. Merge con `gh pr merge --squash --delete-branch`. Confirma `MERGED`, vuelve a `main` con `git pull --ff-only`, borra la rama remota si aún existiera y la local con `git branch -D` solo tras confirmar el merge. Verifica que no queden rastros (`git branch --list` y `git ls-remote --heads origin`).
9. **Verificación post-merge en `main`:** confirma que el D-xx sigue `hecho`, que su `donde` actualizado y la ficha/`index.html` reflejan el cambio, que los archivos actualizados están en su carpeta y que `docs/decisiones.md` contiene las entradas `DEC-xxx` sin historial reescrito. Publica el cierre (URL del PR, SHA en `main`, archivos actualizados, decisiones registradas, ramas borradas) y continúa con el siguiente elegible de la cola.

**Reglas permanentes:** no hagas push directo a `main`, no fuerces pushes, no mergees sin PASS, no cambies `estado: hecho` a otro estado, no toques entregables fuera de la cola, no copies código de los repos dentro de `entregables/`, no leas ni transcribas `.env`, secretos, tokens ni hashes BCrypt, no difuminines datos demo (`@servitec.pe`, credencial demo). No afirmes pruebas en verde, despliegue vivo, bot en vivo ni conformidad sin evidencia registrada. Las decisiones nunca detienen la cola: se resuelven con el mejor criterio disponible y se registran como `DEC-xxx`. Que no se puedan ejecutar pruebas o levantar la app (p. ej. D-40) no es bloqueo material si el reporte queda actualizado con honestidad y el bloqueo literal declarado; sí es bloqueo material un FAIL persistente del revisor, un árbol sucio, un HEAD de los clones que no coincide, o un PR no mergeable.

Al terminar la cola publica un resumen final: entregables actualizados (con PR y SHA de merge), entregables sin cambios (con motivo), bloqueos si los hubo, decisiones `DEC-xxx` registradas y confirmación de que ninguna rama `entregable/*` quedó viva ni en local ni en remoto.
