# ServitecPI

Espacio de trabajo del Proyecto Integrador. Aquí vive todo lo del curso: el inventario de
entregables y el plan de acción para cerrarlos.

## Abrir

Doble clic en `index.html`. No necesita servidor ni dependencias: las páginas abren con `file://`.

| Archivo | Qué es |
| --- | --- |
| `index.html` | Todo el proyecto: resumen, línea de tiempo, detalle y mapa de dependencias. |
| `data-entregables.json` | Fuente de verdad. Aquí se editan los datos. |
| `build.py` | Genera el HTML desde el JSON. |
| `add-deps.py` | Define las dependencias y valida que no haya ciclos. |
| `assets/estilos.css` | Hoja de estilos. |
| `assets/servitec/` | Capturas del sistema, saneadas y renombradas. |

## Regla: JSON primero

Los datos no se editan en el HTML. Se edita `data-entregables.json` y se regenera:

```
python build.py
```

Eso evita que el estado de un entregable diga una cosa en el inventario y otra en el plan.

## Estado actual

| Estado | Cantidad |
| --- | --- |
| Listo | 7 |
| Parcial | 12 |
| Pendiente | 25 |
| **Total** | **44** |

Los siete listos son D-05, D-11, D-12, D-30, D-35, D-36 y D-38. Por eso no aparecen en ninguna
fase del plan: no requieren trabajo, solo verificación.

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
