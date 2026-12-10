# ServitecPI

Espacio de trabajo del Proyecto Integrador. Aquí vive todo lo del curso: el inventario de
entregables y el plan de acción para cerrarlos.

## Abrir

Doble clic en `index.html`. No necesita servidor ni dependencias: las páginas abren con `file://`.

| Archivo | Qué es |
| --- | --- |
| `index.html` | Todo el proyecto: resumen, línea de tiempo, detalle y mapa de dependencias. |
| `plan-de-accion.md` | Plan por fases del equipo: carriles por persona, paralelismo y ruta crítica. |
| `entregables/` | Ficha `.md` por entregable: qué debe contener, estado, de qué depende y a qué desbloquea. Se genera desde el JSON con `entregables/generar-entregables.py`; ver su `README.md`. |
| `docs/` | **Los documentos de los entregables.** Aquí van los archivos reales, por bloque. |
| `data-entregables.json` | Fuente de verdad. Aquí se editan los datos. |
| `build.py` | Genera el HTML desde el JSON. |
| `add-deps.py` | Define las dependencias y valida que no haya ciclos. |
| `add-destinos.py` | Calcula la ruta de `docs/` de cada entregable. |
| `assets/estilos.css` | Hoja de estilos. |
| `assets/servitec/` | Capturas del sistema, saneadas y renombradas. |

## Regla: JSON primero

Los datos no se editan en el HTML. Se edita `data-entregables.json` y se regenera:

```
python build.py
```

Eso evita que el estado de un entregable diga una cosa en el inventario y otra en el plan.

Si se añade un entregable nuevo, `python add-destinos.py` le calcula su ruta en `docs/` a partir
del nombre y del bloque.

## Estado actual

| Estado | Cantidad |
| --- | --- |
| Listo | 7 |
| Parcial | 12 |
| Pendiente | 25 |
| **Total** | **44** |

Los siete listos son D-05, D-11, D-12, D-30, D-35, D-36 y D-38. Por eso no aparecen en ninguna
etapa de la línea de tiempo como trabajo pendiente: no requieren trabajo, solo verificación.

## Documentos: dónde va cada entregable

Los entregables no son solo registros en este inventario. Cada uno va a ser un **documento real**,
y todos viven dentro de `docs/`, ordenados por bloque y luego por entregable.

### La regla de las carpetas vacías

Git no versiona carpetas vacías. Una carpeta sin archivos no existe para el repositorio, así que
crearla ahora no serviría de nada: no se subiría y además daría la falsa impresión de que el
entregable ya existe.

Por eso **ahora no se crea ninguna carpeta**. La estructura queda documentada aquí y en el
inventario, que es la fuente de verdad. En el momento en que se deposite el primer archivo de un
entregable, su carpeta se crea y git la empieza a versionar sola. No hace falta `.gitkeep` ni
archivos vacíos de relleno.

### La estructura

```
docs/
├── 00-gestion/            Bloque 0 · viabilidad y actas
├── 01-informe/            Bloque 1 · el informe formal
├── 02-scrum/              Bloque 2 · artefactos Scrum
├── 03-tecnico/            Bloque 3 · arquitectura, datos y pruebas
├── 04-watson/             Bloque 4 · el asistente
├── 05-exposicion/         Bloque 5 · PPT, guion y ensayos
└── 06-entrega-final/      Bloque 6 · consolidado y paquete
```

Dos niveles: primero el bloque, después el entregable. El nombre de la carpeta del entregable
lleva su identificador delante para que se ordenen solos y no se confundan entre bloques.

Ejemplo, el Product Backlog:

```
docs/02-scrum/D-20-product-backlog/
```

### Los 44 destinos

| ID | Entregable | Carpeta |
| --- | --- | --- |
| D-01 | Ficha de propuesta | `docs/00-gestion/D-01-ficha-de-propuesta/` |
| D-02 | Acta de constitución | `docs/00-gestion/D-02-acta-de-constitucion/` |
| D-03 | Informe de viabilidad | `docs/00-gestion/D-03-informe-de-viabilidad/` |
| D-04 | Registro de interesados | `docs/00-gestion/D-04-registro-de-interesados/` |
| D-05 | Registro de riesgos | `docs/00-gestion/D-05-registro-de-riesgos/` |
| D-10 | Informe del proyecto | `docs/01-informe/D-10-informe-del-proyecto/` |
| D-11 | Diagnóstico y análisis SEPTE | `docs/01-informe/D-11-diagnostico-y-analisis-septe/` |
| D-12 | Objetivos y justificación | `docs/01-informe/D-12-objetivos-y-justificacion/` |
| D-13 | Conclusiones y aparato crítico | `docs/01-informe/D-13-conclusiones-y-aparato-critico/` |
| D-20 | Product Backlog | `docs/02-scrum/D-20-product-backlog/` |
| D-21 | Release Plan | `docs/02-scrum/D-21-release-plan/` |
| D-22 | Sprint Backlog 1 | `docs/02-scrum/D-22-sprint-backlog-1/` |
| D-23 | Sprint Backlog 2 | `docs/02-scrum/D-23-sprint-backlog-2/` |
| D-24 | Sprint Backlog 3 | `docs/02-scrum/D-24-sprint-backlog-3/` |
| D-25 | Sprint Backlog 4 | `docs/02-scrum/D-25-sprint-backlog-4/` |
| D-26 | DoR y DoD | `docs/02-scrum/D-26-dor-y-dod/` |
| D-27 | Informes de avance | `docs/02-scrum/D-27-informes-de-avance/` |
| D-28 | Evidencia de ceremonias | `docs/02-scrum/D-28-evidencia-de-ceremonias/` |
| D-30 | Documento de arquitectura | `docs/03-tecnico/D-30-documento-de-arquitectura/` |
| D-31 | Modelo de datos | `docs/03-tecnico/D-31-modelo-de-datos/` |
| D-32 | Diccionario de datos | `docs/03-tecnico/D-32-diccionario-de-datos/` |
| D-33 | Scripts de base de datos | `docs/03-tecnico/D-33-scripts-de-base-de-datos/` |
| D-34 | Especificación de API | `docs/03-tecnico/D-34-especificacion-de-api/` |
| D-35 | Prototipos de interfaz | `docs/03-tecnico/D-35-prototipos-de-interfaz/` |
| D-36 | Aplicación desarrollada | `docs/03-tecnico/D-36-aplicacion-desarrollada/` |
| D-37 | Manual de usuario | `docs/03-tecnico/D-37-manual-de-usuario/` |
| D-38 | Guía de instalación | `docs/03-tecnico/D-38-guia-de-instalacion/` |
| D-39 | Plan de pruebas | `docs/03-tecnico/D-39-plan-de-pruebas/` |
| D-40 | Reporte de ejecución | `docs/03-tecnico/D-40-reporte-de-ejecucion/` |
| D-41 | Plan de integración continua | `docs/03-tecnico/D-41-plan-de-integracion-continua/` |
| D-42 | Documento de seguridad | `docs/03-tecnico/D-42-documento-de-seguridad/` |
| D-50 | Diseño del asistente | `docs/04-watson/D-50-diseno-del-asistente/` |
| D-51 | Integración con la API | `docs/04-watson/D-51-integracion-con-la-api/` |
| D-52 | JSON del skill | `docs/04-watson/D-52-json-del-skill/` |
| D-53 | Evidencia de funcionamiento | `docs/04-watson/D-53-evidencia-de-funcionamiento/` |
| D-54 | Guión y pruebas del bot | `docs/04-watson/D-54-guion-y-pruebas-del-bot/` |
| D-60 | PPT de sustentación | `docs/05-exposicion/D-60-ppt-de-sustentacion/` |
| D-61 | Guión del orador | `docs/05-exposicion/D-61-guion-del-orador/` |
| D-62 | Video de respaldo | `docs/05-exposicion/D-62-video-de-respaldo/` |
| D-63 | Datos de demostración | `docs/05-exposicion/D-63-datos-de-demostracion/` |
| D-64 | Ensayo cronometrado | `docs/05-exposicion/D-64-ensayo-cronometrado/` |
| D-70 | Informe consolidado | `docs/06-entrega-final/D-70-informe-consolidado/` |
| D-71 | Paquete de entrega | `docs/06-entrega-final/D-71-paquete-de-entrega/` |
| D-72 | Índice de anexos | `docs/06-entrega-final/D-72-indice-de-anexos/` |

### Nombre de los archivos

El archivo dentro de cada carpeta repite el identificador, para que no pierda contexto si se mueve
o se comparte suelto:

```
D-20-product-backlog.xlsx
D-20-product-backlog.pdf
D-20-product-backlog.v2.xlsx
```

Si un entregable reúne muchos archivos de distinto tipo, se separan en dos subcarpetas:

```
D-28-evidencia-de-ceremonias/
├── _fuentes/       insumos: actas, notas, datos de entrada
└── _evidencias/    capturas y resultados finales
```

El guion bajo las pone primero en el listado y las distingue de los archivos del entregable.

### Cómo se relaciona con el inventario

El inventario dice **qué estado tiene** cada entregable; `docs/` guarda **el documento**.

- Un entregable no pasa a `hecho` en `data-entregables.json` hasta que su archivo está en su carpeta.
- La columna `donde` del JSON describe qué existe hoy; la carpeta es el destino final.
- Al cerrar el proyecto, `06-entrega-final/` reúne lo consolidado. Mientras avanzamos, cada
  entregable se queda en su bloque y no se mueve: juntar todo es el último paso, no el primero.

### Por dónde empezar

Las carpetas que conviene llenar primero son las de las siete raíces del plan, porque desbloquean
trabajo posterior: `D-01`, `D-11`, `D-30`, `D-33`, `D-35`, `D-36` y `D-38`. Cinco ya están listos,
así que sus carpetas solo esperan el archivo definitivo.

## Estructura del entregable

Cada fila del JSON tiene estos campos:

```
id         identificador estable (D-01 a D-72)
nombre     nombre del entregable
bloque     0 a 6, según la agrupación del curso
estado     hecho | parcial | falta
momento    AT1 | AT2 | AT3 | Final
contenido  qué debe tener
donde      dónde está hoy, si existe
falta      qué hay que hacer con él
dependeDe  lista de ids que deben estar cerrados antes
destino    ruta de la carpeta en docs/ donde va el documento
```

## Dependencias

El campo `dependeDe` define un grafo dirigido sin ciclos. Hay 7 raíces y 54 enlaces.

Las siete raíces no dependen de nadie y se pueden atacar de inmediato:
D-01, D-11, D-30, D-33, D-35, D-36 y D-38.

Coinciden con los siete entregables ya listos salvo D-01 y D-33, que están parciales:
son los dos que conviene cerrar primero porque desbloquean trabajo posterior.

Si se cambia una dependencia, hay que volver a correr `python add-deps.py` para validar
que no se haya creado un ciclo.

## Línea de tiempo

Es el **único plan del proyecto**. Está en `index.html`, sección 02, y cubre los 44 entregables.

Tiene **11 etapas** (0 a 10). Cada etapa agrupa los entregables que pueden hacerse a la vez
porque comparten los mismos prerequisitos. Los que ya están listos aparecen en **verde con la
etiqueta LISTO**; los de la ruta crítica, en rojo.

Las etapas se calculan solas a partir del grafo: una etapa es un nivel de profundidad. Solo
sus títulos y notas están escritos a mano, en el diccionario `ETAPAS` de `build.py`.

Hay tres secuencias que se leen de corrido y conviene planificar como bloque:

- Los cuatro sprints: D-21 → D-22 → D-23 → D-24 → D-25
- Pruebas: D-39 → D-40
- Asistente: D-51 → D-53

La ruta crítica tiene once eslabones, de D-11 a D-64. Es la que fija el plazo mínimo del
proyecto: no se puede comprimir porque cada eslabón necesita el anterior cerrado.

El **mapa de dependencias** (sección 04) justifica ese orden: la línea de tiempo dice cuándo,
el mapa dice por qué.

## Nota sobre carpetas ajenas

Esta carpeta puede contener repositorios que **no forman parte** de este proyecto, como
`SERVITEC-Monorepo` o `vibra-db`, clonados aparte. Tienen su propio historial git y no se tocan
desde aquí.

## Fuente canónica

Todo el estado se levantó contra `SERVITEC_Informe_Final_Grupo10.docx` (EFSRT V, 2026). Los otros
tres informes de Servitec son historial y no se citan: describen una arquitectura anterior con
Node y MongoDB.

## Pendientes inmediatos

Antes de capturar cualquier figura nueva:

1. Difuminar correos, teléfonos y cuentas de Plin y Yape.
2. Quitar las credenciales de demostración impresas en el login de administración.
3. Reemplazar los registros de prueba de la agenda (`holaaa`, `aaaaa`, `asdasd`).
4. Medir o declarar como supuesto los 45 minutos y el 15 % de cancelación.
