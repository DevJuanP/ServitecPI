# Plan de acción en paralelo — equipo de 5

> Fuente: `data-entregables.json` (44 entregables: 7 hechos, 12 parciales, 25 faltantes = 37 por cerrar),
> verificado contra `SERVITEC-Monorepo/` el 2026-12-09.
> Este plan **no reemplaza** al inventario: los estados se siguen editando en el JSON (regla «JSON primero» del README).
>
> **Curso:** PROYECTO INTEGRADOR (02423) — Carrera: Computación e Informática / Tecnologías de la Información ·
> Sexto ciclo · Periodo 2026 · 8 h semanales · 3 créditos · Requisitos: Gestión de Proyectos de TI (2410) y (58111).
> **Única fecha límite: la entrega final, la semana siguiente** (desde el 2026-12-09). No hay fechas AT1/AT2/AT3
> que controlen el cronograma: las fases de este plan se cumplen *antes* de esa entrega.
>
> **Equipo (5 integrantes, según lista adjunta):** Juan Alonso Esteban Pajuelo Chipana · Oscar Eduardo Carrillo
> Bautista · Yaxon Paul Calle Castillo · Sebastian Francisco Egusquiza Jimenez · Sebastian Alejandro Alegria Quispe.
> Ojo: versiones anteriores de este plan y el campo `falta` de D-61 hablan de «cuatro integrantes»; prevalece la lista.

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
| **Oscar Eduardo Carrillo Bautista** — Gestión e Informe | Redacción formal | D-01, D-02, D-04, D-03, D-13, D-10, D-70, D-72 · titular de D-60, D-61 y D-71 |
| **Sebastian Francisco Egusquiza Jimenez** — Scrum / Backlog | Tablero Trello y agilidad | D-20, D-26, D-21, D-22, D-23, D-24, D-25, D-27, D-28 · titular de D-39 (con Juan) y D-64 |
| **Juan Alonso Esteban Pajuelo Chipana** — Backend / Datos / CI | Técnico de servidor y repositorio | D-33, D-31, D-32, D-34, D-41, D-42 · apoya D-39 y D-51. Creó el tablero Trello vía MCP con su cuenta |
| **Sebastian Alejandro Alegria Quispe** — Frontend / Demo | Experiencia, datos demo y evidencia | D-63, D-37, D-62 · titular de D-40 (ejecución de pruebas) |
| **Yaxon Paul Calle Castillo** — Asistente IA | Chat con proveedor de IA por créditos (**no Watson**, decisión del equipo) | D-50, D-51, D-52, D-53, D-54 |

Los 37 pendientes quedan cubiertos: Oscar 11 · Sebastian F. 11 · Juan 6 · Sebastian A. 4 · Yaxon 5.
Si alguien domina otra área, se intercambian carriles completos, no entregables sueltos.

> **Decisión IA (2026-12-09):** no se usará IBM Watson (servicio de pago). Yaxon configura el asistente con un
> proveedor de IA por créditos; el objetivo es el **chat funcionando con datos del catálogo**. Los entregables
> D-50…D-54 conservan su nombre en el inventario (rúbrica), pero D-52 pasa a ser *«JSON de configuración del
> asistente exportado»* (intenciones/prompt del proveedor elegido) y D-50 debe documentar esa equivalencia.

## Fase 0 — Arranque (todos, una sola sesión)

Sin esto, el paralelismo se bloquea después:

- Congelar alcance y nomenclatura del curso **02423** (desbloquea D-01, D-10, D-70). ✅ Datos del curso
  registrados arriba; única fecha límite = entrega final de la semana siguiente.
- Crear el **tablero Trello**. ✅ **Creado el 2026-12-09** (vía MCP, cuenta de Juan):
  https://trello.com/b/3WLNFOm8/servitec-proyecto-integrador-02423 —
  listas: Product Backlog → DoR — Listo para Sprint → Sprint en curso → En revisión (Review) → Terminado (DoD).
  Lo opera Sebastian F.; cada integrante debe unirse con su cuenta de Trello.
- Verificar accesos: ✅ permisos de ramas del repo ya dados; ✅ cualquiera levanta el entorno local;
  ✅ **Watson descartado** (pago): Yaxon usa un proveedor de IA por créditos (ver «Decisión IA» arriba).
- Datos en capturas — **criterio corregido tras revisar las imágenes reales**: la presentación es un demo y
  los datos demo **se mantienen visibles** (usuarios `@servitec.pe`, credencial demo `admin@servitec.pe /
  Servitec123` del login: es intencional para poder exponer el sistema). Solo se retiran datos personales
  *reales* ajenos al demo: en `04-usuarios-roles.png` aparece un Gmail personal real de un integrante
  (`oscareduardocarrillo162@gmail.com`, fila «oscar») y registros basura de prueba en la agenda; eso se
  limpia en D-63, **no se difumina** el resto. Plin/Yape: solo importaría si una captura mostrara una cuenta
  real de pago; no es el caso en las 11 capturas actuales.
- D-11: ✅ **cerrado por decisión del equipo** — el SEPTE queda tal como está; su nota `falta` se limpió en
  el JSON el 2026-12-09.
- D-36: ⏳ pendiente de una decisión (explicada al equipo el 2026-12-09): la URL ya existe
  (`https://github.com/DevJuanP/SERVITEC-Monorepo`, rama activa `feat/paul-cambios` sobre `main`); falta
  decidir si se deja el historial tal cual o se consolida en `main` antes de la entrega.

## Fase 1 — Trabajo paralelo inmediato (nadie espera a nadie)

| Persona | Hace | Desbloquea |
|---|---|---|
| Oscar | Cierra **D-01** → **D-02** (acta de constitución) y **D-04** (matriz poder/interés) → **D-03** (presupuesto + contingencia 10%) | Cierra el bloque 0 (Gestión) |
| Sebastian F. | **D-20**: expande las 7 HU del informe a 40+, trabajando *desde el sistema ya construido*. En paralelo, borrador de **D-26** (DoR/DoD) | D-21, D-39, D-50 |
| Juan | **D-33**: verifica migraciones V1–V4 → **D-31** (ER en draw.io) → **D-32** redactado *desde el mismo SQL*, sin esperar al dibujo | D-34, D-39 |
| Sebastian A. | **D-63**: limpia la BD (hoy `holaaa`, `aaaaa`, `asdasd`, más el Gmail personal detectado en Fase 0) y carga el relato demo → apoya a Juan con **D-34** (los 5 controladores REST ya existen) | D-37, D-40, D-53, D-62 |
| Yaxon | Configura el proveedor de IA por créditos y deja borrador de intenciones (adelanto de **D-50**), sin esperar al cierre formal de D-20/D-34 | D-51 |

Notas de la revisión: D-37 y D-42 **no están bloqueados** (D-37 depende de D-35/D-36 y D-42 de D-30, todos
hechos); quedan como tareas flexibles para absorber esperas, una vez saneados los datos de demo.

## Fase 2 — Construcción en paralelo

| Persona | Hace |
|---|---|
| Oscar | **D-39** con Sebastian F. (matriz de trazabilidad HU↔caso; Sebastian F. titular, Juan aporta los casos técnicos) · borrador adelantado de **D-13** (bibliografía APA 7) sin esperar a D-40 |
| Sebastian F. | **D-21** Release Plan (4 sprints × 2 semanas) → **precarga las tarjetas de D-22, D-23, D-24 y D-25 de una vez** en Trello |
| Juan | Cierra **D-34** · **D-41** CI (flujo de ramas + pipeline) · **D-42** seguridad (5 controles ISO/IEC 27001:2022 + matriz de riesgos) |
| Yaxon | **D-50** diseño del asistente (6 intenciones, recomendación por presupuesto) → arranca **D-51** junto a Juan |
| Sebastian A. | Borrador de **D-37** (Manual de usuario): esqueleto por rol y capturas, se completa tras D-63 |

**Truco clave:** D-22→D-23→D-24→D-25 es la única cadena que no se puede paralelizar (el tablero avanza
sprint a sprint). Si las tarjetas de los 4 sprints se preparan aquí, moverlas después es trabajo mecánico.
D-27 y D-28 dependen formalmente de D-25, así que sus borradores por sprint se preparan en esta fase y
se cierran formalmente al terminar el cuarto sprint.
Nota de plazo: como la única fecha límite es la entrega final de la semana siguiente, los «4 sprints de 2 semanas»
de D-21 son la **planificación documentada**; la evidencia en Trello (D-22…D-28) se produce condensada en los
días previos, sprint a sprint, sin esperar 8 semanas reales.

## Fase 3 — Ejecución y evidencia (continua, no al final)

| Persona | Hace |
|---|---|
| Sebastian F. | Hace transitar el tablero sprint a sprint y **captura la evidencia en cada cierre**: informes de avance (**D-27**) y actas/capturas de ceremonias (**D-28**) |
| Sebastian A. | Ejecuta **D-40** (casos P01–P07 con evidencia); Juan corrige los defectos que aparezcan |
| Yaxon | Cierra **D-51** (endpoint de recomendación conectado al chat) → **D-53** (capturas/video con datos demo reales) |
| Sebastian A. | Cierra **D-37** Manual de usuario por rol (con las capturas ya saneadas de D-63) |
| Oscar | Consolida los borradores de **D-10 / D-13** |

## Fase 4 — Cierre (secuencial, en este orden)

1. Yaxon: **D-52** (exportar el JSON de configuración del asistente del proveedor elegido) y **D-54** (guion de pruebas del bot: 10 diálogos, incl. sin coincidencia).
2. Oscar: **D-70** informe consolidado → en paralelo, **D-72** índice de anexos (ambos dependen de D-70/D-10/D-13, no entre sí).
3. **D-60** PPT de sustentación — depende de D-70 **y** de D-53, por eso va después de ambos.
4. Sebastian A. graba **D-62** video de respaldo (sobre los datos demo ya limpios de D-63); Oscar redacta **D-61** guion del orador y reparte los tramos entre los 5.
5. Todos: **D-64** dos ensayos cronometrados (Sebastian F. lleva el cronómetro).
6. **D-71** paquete de entrega — siempre último (depende de D-70, D-36 y D-60; se arma tras los ensayos como control final).

## Reglas para que el paralelismo no se rompa

1. **Borrador adelantado, cierre formal:** se puede escribir un entregable antes de que exista su
   dependencia; no se marca `hecho` hasta cerrarla y depositar el archivo en `docs/`.
2. **Evidencia continua:** capturas de Trello, del bot y de pruebas se toman al ejecutar
   (D-27, D-28, D-40, D-53), no al final. Es lo que más tiempo pierde si se acumula.
3. **Revisión cruzada:** quien no escribió un entregable lo revisa contra su criterio de aceptación
   antes de marcarlo `hecho`.
4. **Sync diario de 15 min:** un solo tema — qué dependencia se desbloqueó hoy y cuál bloquea a quién.
5. **Cuello de botella vigilado:** D-20 (Sebastian F.) inicia la ruta crítica; si el backlog no avanza rápido en
   la Fase 1, Oscar lo apoya antes de seguir con D-03.
6. **Trabajar desde lo existente:** migraciones V1–V4, controladores, pruebas P01–P13 en verde y las
   capturas de `assets/servitec/` ya existen; el plan documenta y cierra, no reconstruye.
