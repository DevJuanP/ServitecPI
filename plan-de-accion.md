# Plan de acción en paralelo — 4 personas

> Fuente: `data-entregables.json` (44 entregables: 7 hechos, 12 parciales, 25 faltantes = 37 por cerrar),
> verificado contra `SERVITEC-Monorepo/` el 2026-12-09.
> Este plan **no reemplaza** al inventario: los estados se siguen editando en el JSON (regla «JSON primero» del README).

## Criterio general

No se espera a que termine cada dependencia para *empezar* el siguiente entregable. Se trabaja con
**borradores adelantados** desde el código y el informe ya existentes, y un entregable solo se marca
`hecho` en el JSON cuando su dependencia está cerrada y su archivo está en su carpeta `docs/`.

**Ruta crítica** (11 eslabones): `D-11 → D-12 → D-20 → D-39 → D-40 → D-13 → D-10 → D-70 → D-60 → D-61 → D-64`

Como D-11 y D-12 ya están hechos, la ruta crítica efectiva empieza en **D-20**. Todo lo demás tiene
holgura: hay que proteger la cadena D-20 → D-39 → D-40 → D-13 → D-10 → D-70 y no dejarla para el final.
La segunda cadena a vigilar es la del asistente: `D-50 → D-51 → D-53 → D-60`.

## Asignación por carriles

| Persona | Carril | Entregables (titular) |
|---|---|---|
| **P1 — Gestión e Informe** | Redacción formal | D-01, D-02, D-04, D-03, D-13, D-10, D-70, D-72 · titular de D-60, D-61 y D-71 |
| **P2 — Scrum / Backlog** | Tablero y agilidad | D-20, D-26, D-21, D-22, D-23, D-24, D-25, D-27, D-28 · titular de D-39 (con P3) y D-64 |
| **P3 — Backend / Datos** | Técnico de servidor | D-33, D-31, D-32, D-34, D-41, D-42 · apoya D-39 y D-51 |
| **P4 — Frontend / Watson / Demo** | Experiencia y evidencia | D-63, D-37, D-50, D-51, D-52, D-53, D-54, D-62 · titular de D-40 |

Ajustar P3/P4 según quién domine Spring Boot vs. React/Watson. Los 37 pendientes quedan cubiertos:
31 titulares directos + D-39 (P2), D-40 (P4), D-60/D-61/D-71 (P1) y D-64 (P2) en el cierre.

## Fase 0 — Arranque (todos, una sola sesión)

Sin esto, el paralelismo se bloquea después:

- Congelar alcance y nomenclatura del curso **02423** (desbloquea D-01, D-10, D-70).
- Crear el **tablero Trello** con listas y etiquetado DoR/DoD (dueño: P2).
- Verificar accesos el día 1: GitHub (para CI), herramienta Watson, BD local. Si Watson falla, P4 se
  pasa a D-37/D-62 mientras se resuelve, sin detener al equipo.
- Sanear antes de capturar nada: difuminar correos/teléfonos/Plin-Yape de las capturas y retirar las
  credenciales demo impresas en el login de administración.
- Revisar la inconsistencia de D-11 y D-36: figuran `hecho`, pero su nota `falta` aún pide trabajo
  (cifras/gráficos SEPTE y URL del repositorio). Confirmar si están cerrados o bajarlos a `parcial`.

## Fase 1 — Trabajo paralelo inmediato (nadie espera a nadie)

| Persona | Hace | Desbloquea |
|---|---|---|
| P1 | Cierra **D-01** → **D-02** (acta de constitución) y **D-04** (matriz poder/interés) → **D-03** (presupuesto + contingencia 10%) | Cierra el bloque 0 (Gestión) |
| P2 | **D-20**: expande las 7 HU del informe a 40+, trabajando *desde el sistema ya construido*. En paralelo, borrador de **D-26** (DoR/DoD) | D-21, D-39, D-50 |
| P3 | **D-33**: verifica migraciones V1–V4 → **D-31** (ER en draw.io) → **D-32** redactado *desde el mismo SQL*, sin esperar al dibujo | D-34, D-39 |
| P4 | **D-63**: limpia la BD (hoy `holaaa`, `aaaaa`, `asdasd`) y carga el relato demo → apoya a P3 con **D-34** (los 5 controladores REST ya existen) | D-37, D-40, D-53, D-62 |

Notas de la revisión: D-37 y D-42 **no están bloqueados** (D-37 depende de D-35/D-36 y D-42 de D-30, todos
hechos); quedan como tareas flexibles para absorber esperas, una vez saneados los datos de demo.

## Fase 2 — Construcción en paralelo

| Persona | Hace |
|---|---|
| P1 | **D-39** con P2 (matriz de trazabilidad HU↔caso; P2 titular, P3 aporta los casos técnicos) · borrador adelantado de **D-13** (bibliografía APA 7) sin esperar a D-40 |
| P2 | **D-21** Release Plan (4 sprints × 2 semanas) → **precarga las tarjetas de D-22, D-23, D-24 y D-25 de una vez** en Trello |
| P3 | Cierra **D-34** · **D-41** CI (flujo de ramas + pipeline) · **D-42** seguridad (5 controles ISO/IEC 27001:2022 + matriz de riesgos) |
| P4 | **D-50** diseño del asistente (6 intenciones, recomendación por presupuesto) → arranca **D-51** junto a P3 |

**Truco clave:** D-22→D-23→D-24→D-25 es la única cadena que no se puede paralelizar (el tablero avanza
sprint a sprint). Si las tarjetas de los 4 sprints se preparan aquí, moverlas después es trabajo mecánico.
D-27 y D-28 dependen formalmente de D-25, así que sus borradores por sprint se preparan en esta fase y
se cierran formalmente al terminar el cuarto sprint.

## Fase 3 — Ejecución y evidencia (continua, no al final)

| Persona | Hace |
|---|---|
| P2 | Hace transitar el tablero sprint a sprint y **captura la evidencia en cada cierre**: informes de avance (**D-27**) y actas/capturas de ceremonias (**D-28**) |
| P4 | Ejecuta **D-40** (casos P01–P07 con evidencia); P3 corrige los defectos que aparezcan |
| P4 | Cierra **D-51** (endpoint de recomendación conectado a la extensión) → **D-53** (capturas/video con datos demo reales) · **D-37** Manual de usuario por rol |
| P1 | Consolida los borradores de **D-10 / D-13** |

## Fase 4 — Cierre (secuencial, en este orden)

1. P4: **D-52** (exportar el JSON del skill) y **D-54** (guion de pruebas del bot: 10 diálogos, incl. sin coincidencia).
2. P1: **D-70** informe consolidado → en paralelo, **D-72** índice de anexos (ambos dependen de D-70/D-10/D-13, no entre sí).
3. **D-60** PPT de sustentación — depende de D-70 **y** de D-53, por eso va después de ambos.
4. P4 graba **D-62** video de respaldo (sobre los datos demo ya limpios de D-63); P1 redacta **D-61** guion del orador y reparte los tramos entre los 4.
5. Todos: **D-64** dos ensayos cronometrados (P2 lleva el cronómetro).
6. **D-71** paquete de entrega — siempre último (depende de D-70, D-36 y D-60; se arma tras los ensayos como control final).

## Reglas para que el paralelismo no se rompa

1. **Borrador adelantado, cierre formal:** se puede escribir un entregable antes de que exista su
   dependencia; no se marca `hecho` hasta cerrarla y depositar el archivo en `docs/`.
2. **Evidencia continua:** capturas de Trello, del bot y de pruebas se toman al ejecutar
   (D-27, D-28, D-40, D-53), no al final. Es lo que más tiempo pierde si se acumula.
3. **Revisión cruzada:** quien no escribió un entregable lo revisa contra su criterio de aceptación
   antes de marcarlo `hecho`.
4. **Sync diario de 15 min:** un solo tema — qué dependencia se desbloqueó hoy y cuál bloquea a quién.
5. **Cuello de botella vigilado:** D-20 (P2) inicia la ruta crítica; si el backlog no avanza rápido en
   la Fase 1, P1 lo apoya antes de seguir con D-03.
6. **Trabajar desde lo existente:** migraciones V1–V4, controladores, pruebas P01–P13 en verde y las
   capturas de `assets/servitec/` ya existen; el plan documenta y cierra, no reconstruye.
