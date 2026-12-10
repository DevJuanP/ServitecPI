# Entregables — ServitecPI

Ficha de seguimiento por entregable: **qué debe contener, en qué estado está**
(completado / iniciado / pendiente), **de qué depende** y **a qué desbloquea**
al cerrarse. Una carpeta por entregable, con un `.md` homónimo dentro.

> **Esto no reemplaza al inventario.** La fuente de verdad sigue siendo
> [`../data-entregables.json`](../data-entregables.json) (regla «JSON primero»
> del README raíz) y el documento real de cada entregable va en su propia carpeta
> dentro de esta misma `entregables/` (ver «Carpeta del documento» de cada ficha).
> Estas fichas se generan desde el
> JSON y desde `../plan-de-accion.md` (responsables y notas).

## Cómo se lee el estado

| JSON | En la ficha | Significado |
| --- | --- | --- |
| `hecho` | **Completado (terminado)** | El material existe y cumple el criterio; solo queda verificar el archivo en su carpeta `entregables/<id>/`. |
| `parcial` | **Iniciado (parcial)** | Existe a medias: falta una cifra, una evidencia o un reencuadre. |
| `falta` | **Pendiente (no iniciado)** | Hay que producirlo desde cero. |

## Resumen

| Estado | Cantidad |
| --- | --- |
| Completado (`hecho`) | 31 |
| Iniciado (`parcial`) | 2 |
| Pendiente (`falta`) | 11 |
| **Total** | **44** |

- **Raíces** (sin dependencias, atacables de inmediato): [D-01](D-01-ficha-de-propuesta/D-01-ficha-de-propuesta.md), [D-11](D-11-diagnostico-y-analisis-septe/D-11-diagnostico-y-analisis-septe.md), [D-30](D-30-documento-de-arquitectura/D-30-documento-de-arquitectura.md), [D-33](D-33-scripts-de-base-de-datos/D-33-scripts-de-base-de-datos.md), [D-35](D-35-prototipos-de-interfaz/D-35-prototipos-de-interfaz.md), [D-36](D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada.md), [D-38](D-38-guia-de-instalacion/D-38-guia-de-instalacion.md)
- **Raíces aún no cerradas** — conviene cerrarlas primero porque desbloquean el resto: ninguna
- **Ruta crítica** (11 eslabones, fija el plazo mínimo): D-11 → D-12 → D-20 → D-39 → D-40 → D-13 → D-10 → D-70 → D-60 → D-61 → D-64
- **Los que más desbloquean**: D-36 (5); D-20 (4); D-01 (3); D-11 (3); D-22 (3); D-34 (3)

## Los 44 entregables

| ID | Entregable | Estado | Bloque | Momento | Depende de | Desbloquea a |
| --- | --- | --- | --- | --- | --- | --- |
| [D-01](D-01-ficha-de-propuesta/D-01-ficha-de-propuesta.md) | Ficha de propuesta | Completado (terminado) | 0 · Gestión del proyecto | AT1 | — (raíz) | [D-02](D-02-acta-de-constitucion/D-02-acta-de-constitucion.md), [D-04](D-04-registro-de-interesados/D-04-registro-de-interesados.md), [D-05](D-05-registro-de-riesgos/D-05-registro-de-riesgos.md) |
| [D-02](D-02-acta-de-constitucion/D-02-acta-de-constitucion.md) | Acta de constitución | Completado (terminado) | 0 · Gestión del proyecto | AT1 | [D-01](D-01-ficha-de-propuesta/D-01-ficha-de-propuesta.md) | [D-03](D-03-informe-de-viabilidad/D-03-informe-de-viabilidad.md) |
| [D-03](D-03-informe-de-viabilidad/D-03-informe-de-viabilidad.md) | Informe de viabilidad | Completado (terminado) | 0 · Gestión del proyecto | AT1 | [D-02](D-02-acta-de-constitucion/D-02-acta-de-constitucion.md) | — |
| [D-04](D-04-registro-de-interesados/D-04-registro-de-interesados.md) | Registro de interesados | Completado (terminado) | 0 · Gestión del proyecto | AT1 | [D-01](D-01-ficha-de-propuesta/D-01-ficha-de-propuesta.md) | — |
| [D-05](D-05-registro-de-riesgos/D-05-registro-de-riesgos.md) | Registro de riesgos | Completado (terminado) | 0 · Gestión del proyecto | AT1 | [D-01](D-01-ficha-de-propuesta/D-01-ficha-de-propuesta.md) | — |
| [D-10](D-10-informe-del-proyecto/D-10-informe-del-proyecto.md) | Informe del proyecto | Completado (terminado) | 1 · Informe formal | Final | [D-11](D-11-diagnostico-y-analisis-septe/D-11-diagnostico-y-analisis-septe.md), [D-12](D-12-objetivos-y-justificacion/D-12-objetivos-y-justificacion.md), [D-13](D-13-conclusiones-y-aparato-critico/D-13-conclusiones-y-aparato-critico.md) | [D-70](D-70-informe-consolidado/D-70-informe-consolidado.md) |
| [D-11](D-11-diagnostico-y-analisis-septe/D-11-diagnostico-y-analisis-septe.md) | Diagnóstico y análisis SEPTE | Completado (terminado) | 1 · Informe formal | AT1 | — (raíz) | [D-10](D-10-informe-del-proyecto/D-10-informe-del-proyecto.md), [D-12](D-12-objetivos-y-justificacion/D-12-objetivos-y-justificacion.md), [D-20](D-20-product-backlog/D-20-product-backlog.md) |
| [D-12](D-12-objetivos-y-justificacion/D-12-objetivos-y-justificacion.md) | Objetivos y justificación | Completado (terminado) | 1 · Informe formal | AT1 | [D-11](D-11-diagnostico-y-analisis-septe/D-11-diagnostico-y-analisis-septe.md) | [D-10](D-10-informe-del-proyecto/D-10-informe-del-proyecto.md), [D-20](D-20-product-backlog/D-20-product-backlog.md) |
| [D-13](D-13-conclusiones-y-aparato-critico/D-13-conclusiones-y-aparato-critico.md) | Conclusiones y aparato crítico | Completado (terminado) | 1 · Informe formal | Final | [D-40](D-40-reporte-de-ejecucion/D-40-reporte-de-ejecucion.md) | [D-10](D-10-informe-del-proyecto/D-10-informe-del-proyecto.md), [D-70](D-70-informe-consolidado/D-70-informe-consolidado.md) |
| [D-20](D-20-product-backlog/D-20-product-backlog.md) | Product Backlog | Completado (terminado) | 2 · Artefactos Scrum | AT1 | [D-11](D-11-diagnostico-y-analisis-septe/D-11-diagnostico-y-analisis-septe.md), [D-12](D-12-objetivos-y-justificacion/D-12-objetivos-y-justificacion.md) | [D-21](D-21-release-plan/D-21-release-plan.md), [D-26](D-26-dor-y-dod/D-26-dor-y-dod.md), [D-39](D-39-plan-de-pruebas/D-39-plan-de-pruebas.md), [D-50](D-50-diseno-del-asistente/D-50-diseno-del-asistente.md) |
| [D-21](D-21-release-plan/D-21-release-plan.md) | Release Plan | Completado (terminado) | 2 · Artefactos Scrum | AT2 | [D-20](D-20-product-backlog/D-20-product-backlog.md) | [D-22](D-22-sprint-backlog-1/D-22-sprint-backlog-1.md) |
| [D-22](D-22-sprint-backlog-1/D-22-sprint-backlog-1.md) | Sprint Backlog 1 | Completado (terminado) | 2 · Artefactos Scrum | AT2 | [D-21](D-21-release-plan/D-21-release-plan.md) | [D-23](D-23-sprint-backlog-2/D-23-sprint-backlog-2.md), [D-27](D-27-informes-de-avance/D-27-informes-de-avance.md), [D-28](D-28-evidencia-de-ceremonias/D-28-evidencia-de-ceremonias.md) |
| [D-23](D-23-sprint-backlog-2/D-23-sprint-backlog-2.md) | Sprint Backlog 2 | Completado (terminado) | 2 · Artefactos Scrum | AT2 | [D-22](D-22-sprint-backlog-1/D-22-sprint-backlog-1.md) | [D-24](D-24-sprint-backlog-3/D-24-sprint-backlog-3.md) |
| [D-24](D-24-sprint-backlog-3/D-24-sprint-backlog-3.md) | Sprint Backlog 3 | Completado (terminado) | 2 · Artefactos Scrum | AT2 | [D-23](D-23-sprint-backlog-2/D-23-sprint-backlog-2.md) | [D-25](D-25-sprint-backlog-4/D-25-sprint-backlog-4.md) |
| [D-25](D-25-sprint-backlog-4/D-25-sprint-backlog-4.md) | Sprint Backlog 4 | Completado (terminado) | 2 · Artefactos Scrum | AT2 | [D-24](D-24-sprint-backlog-3/D-24-sprint-backlog-3.md) | [D-27](D-27-informes-de-avance/D-27-informes-de-avance.md), [D-28](D-28-evidencia-de-ceremonias/D-28-evidencia-de-ceremonias.md) |
| [D-26](D-26-dor-y-dod/D-26-dor-y-dod.md) | DoR y DoD | Completado (terminado) | 2 · Artefactos Scrum | AT2 | [D-20](D-20-product-backlog/D-20-product-backlog.md) | — |
| [D-27](D-27-informes-de-avance/D-27-informes-de-avance.md) | Informes de avance | Completado (terminado) | 2 · Artefactos Scrum | AT3 | [D-22](D-22-sprint-backlog-1/D-22-sprint-backlog-1.md), [D-25](D-25-sprint-backlog-4/D-25-sprint-backlog-4.md) | — |
| [D-28](D-28-evidencia-de-ceremonias/D-28-evidencia-de-ceremonias.md) | Evidencia de ceremonias | Completado (terminado) | 2 · Artefactos Scrum | AT3 | [D-22](D-22-sprint-backlog-1/D-22-sprint-backlog-1.md), [D-25](D-25-sprint-backlog-4/D-25-sprint-backlog-4.md) | — |
| [D-30](D-30-documento-de-arquitectura/D-30-documento-de-arquitectura.md) | Documento de arquitectura | Completado (terminado) | 3 · Entregables técnicos | AT2 | — (raíz) | [D-34](D-34-especificacion-de-api/D-34-especificacion-de-api.md), [D-42](D-42-documento-de-seguridad/D-42-documento-de-seguridad.md) |
| [D-31](D-31-modelo-de-datos/D-31-modelo-de-datos.md) | Modelo de datos | Completado (terminado) | 3 · Entregables técnicos | AT2 | [D-33](D-33-scripts-de-base-de-datos/D-33-scripts-de-base-de-datos.md) | [D-32](D-32-diccionario-de-datos/D-32-diccionario-de-datos.md) |
| [D-32](D-32-diccionario-de-datos/D-32-diccionario-de-datos.md) | Diccionario de datos | Completado (terminado) | 3 · Entregables técnicos | AT2 | [D-31](D-31-modelo-de-datos/D-31-modelo-de-datos.md), [D-33](D-33-scripts-de-base-de-datos/D-33-scripts-de-base-de-datos.md) | — |
| [D-33](D-33-scripts-de-base-de-datos/D-33-scripts-de-base-de-datos.md) | Scripts de base de datos | Completado (terminado) | 3 · Entregables técnicos | AT2 | — (raíz) | [D-31](D-31-modelo-de-datos/D-31-modelo-de-datos.md), [D-32](D-32-diccionario-de-datos/D-32-diccionario-de-datos.md) |
| [D-34](D-34-especificacion-de-api/D-34-especificacion-de-api.md) | Especificación de API | Completado (terminado) | 3 · Entregables técnicos | AT2 | [D-30](D-30-documento-de-arquitectura/D-30-documento-de-arquitectura.md) | [D-39](D-39-plan-de-pruebas/D-39-plan-de-pruebas.md), [D-50](D-50-diseno-del-asistente/D-50-diseno-del-asistente.md), [D-51](D-51-integracion-con-la-api/D-51-integracion-con-la-api.md) |
| [D-35](D-35-prototipos-de-interfaz/D-35-prototipos-de-interfaz.md) | Prototipos de interfaz | Completado (terminado) | 3 · Entregables técnicos | AT2 | — (raíz) | [D-37](D-37-manual-de-usuario/D-37-manual-de-usuario.md) |
| [D-36](D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada.md) | Aplicación desarrollada | Completado (terminado) | 3 · Entregables técnicos | Final | — (raíz) | [D-37](D-37-manual-de-usuario/D-37-manual-de-usuario.md), [D-41](D-41-plan-de-integracion-continua/D-41-plan-de-integracion-continua.md), [D-62](D-62-video-de-respaldo/D-62-video-de-respaldo.md), [D-63](D-63-datos-de-demostracion/D-63-datos-de-demostracion.md), [D-71](D-71-paquete-de-entrega/D-71-paquete-de-entrega.md) |
| [D-37](D-37-manual-de-usuario/D-37-manual-de-usuario.md) | Manual de usuario | Completado (terminado) | 3 · Entregables técnicos | Final | [D-35](D-35-prototipos-de-interfaz/D-35-prototipos-de-interfaz.md), [D-36](D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada.md) | — |
| [D-38](D-38-guia-de-instalacion/D-38-guia-de-instalacion.md) | Guía de instalación | Completado (terminado) | 3 · Entregables técnicos | Final | — (raíz) | — |
| [D-39](D-39-plan-de-pruebas/D-39-plan-de-pruebas.md) | Plan de pruebas | Completado (terminado) | 3 · Entregables técnicos | AT2 | [D-20](D-20-product-backlog/D-20-product-backlog.md), [D-34](D-34-especificacion-de-api/D-34-especificacion-de-api.md) | [D-40](D-40-reporte-de-ejecucion/D-40-reporte-de-ejecucion.md) |
| [D-40](D-40-reporte-de-ejecucion/D-40-reporte-de-ejecucion.md) | Reporte de ejecución | Completado (terminado) | 3 · Entregables técnicos | AT3 | [D-39](D-39-plan-de-pruebas/D-39-plan-de-pruebas.md) | [D-13](D-13-conclusiones-y-aparato-critico/D-13-conclusiones-y-aparato-critico.md) |
| [D-41](D-41-plan-de-integracion-continua/D-41-plan-de-integracion-continua.md) | Plan de integración continua | Completado (terminado) | 3 · Entregables técnicos | AT2 | [D-36](D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada.md) | — |
| [D-42](D-42-documento-de-seguridad/D-42-documento-de-seguridad.md) | Documento de seguridad | Completado (terminado) | 3 · Entregables técnicos | Final | [D-30](D-30-documento-de-arquitectura/D-30-documento-de-arquitectura.md) | — |
| [D-50](D-50-diseno-del-asistente/D-50-diseno-del-asistente.md) | Diseño del asistente | Pendiente (no iniciado) | 4 · Watson Assistant (asistente IA) | AT3 | [D-20](D-20-product-backlog/D-20-product-backlog.md), [D-34](D-34-especificacion-de-api/D-34-especificacion-de-api.md) | [D-51](D-51-integracion-con-la-api/D-51-integracion-con-la-api.md), [D-52](D-52-json-del-skill/D-52-json-del-skill.md), [D-54](D-54-guion-y-pruebas-del-bot/D-54-guion-y-pruebas-del-bot.md) |
| [D-51](D-51-integracion-con-la-api/D-51-integracion-con-la-api.md) | Integración con la API | Pendiente (no iniciado) | 4 · Watson Assistant (asistente IA) | AT3 | [D-50](D-50-diseno-del-asistente/D-50-diseno-del-asistente.md), [D-34](D-34-especificacion-de-api/D-34-especificacion-de-api.md) | [D-53](D-53-evidencia-de-funcionamiento/D-53-evidencia-de-funcionamiento.md) |
| [D-52](D-52-json-del-skill/D-52-json-del-skill.md) | JSON del skill | Pendiente (no iniciado) | 4 · Watson Assistant (asistente IA) | Final | [D-50](D-50-diseno-del-asistente/D-50-diseno-del-asistente.md) | — |
| [D-53](D-53-evidencia-de-funcionamiento/D-53-evidencia-de-funcionamiento.md) | Evidencia de funcionamiento | Pendiente (no iniciado) | 4 · Watson Assistant (asistente IA) | AT3 | [D-51](D-51-integracion-con-la-api/D-51-integracion-con-la-api.md) | [D-60](D-60-ppt-de-sustentacion/D-60-ppt-de-sustentacion.md) |
| [D-54](D-54-guion-y-pruebas-del-bot/D-54-guion-y-pruebas-del-bot.md) | Guión y pruebas del bot | Pendiente (no iniciado) | 4 · Watson Assistant (asistente IA) | Final | [D-50](D-50-diseno-del-asistente/D-50-diseno-del-asistente.md) | — |
| [D-60](D-60-ppt-de-sustentacion/D-60-ppt-de-sustentacion.md) | PPT de sustentación | Pendiente (no iniciado) | 5 · Exposición | Final | [D-70](D-70-informe-consolidado/D-70-informe-consolidado.md), [D-53](D-53-evidencia-de-funcionamiento/D-53-evidencia-de-funcionamiento.md) | [D-61](D-61-guion-del-orador/D-61-guion-del-orador.md), [D-64](D-64-ensayo-cronometrado/D-64-ensayo-cronometrado.md), [D-71](D-71-paquete-de-entrega/D-71-paquete-de-entrega.md) |
| [D-61](D-61-guion-del-orador/D-61-guion-del-orador.md) | Guión del orador | Pendiente (no iniciado) | 5 · Exposición | Final | [D-60](D-60-ppt-de-sustentacion/D-60-ppt-de-sustentacion.md) | [D-64](D-64-ensayo-cronometrado/D-64-ensayo-cronometrado.md) |
| [D-62](D-62-video-de-respaldo/D-62-video-de-respaldo.md) | Video de respaldo | Pendiente (no iniciado) | 5 · Exposición | Final | [D-36](D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada.md), [D-63](D-63-datos-de-demostracion/D-63-datos-de-demostracion.md) | [D-64](D-64-ensayo-cronometrado/D-64-ensayo-cronometrado.md) |
| [D-63](D-63-datos-de-demostracion/D-63-datos-de-demostracion.md) | Datos de demostración | Pendiente (no iniciado) | 5 · Exposición | Final | [D-36](D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada.md) | [D-62](D-62-video-de-respaldo/D-62-video-de-respaldo.md) |
| [D-64](D-64-ensayo-cronometrado/D-64-ensayo-cronometrado.md) | Ensayo cronometrado | Pendiente (no iniciado) | 5 · Exposición | Final | [D-60](D-60-ppt-de-sustentacion/D-60-ppt-de-sustentacion.md), [D-61](D-61-guion-del-orador/D-61-guion-del-orador.md), [D-62](D-62-video-de-respaldo/D-62-video-de-respaldo.md) | — |
| [D-70](D-70-informe-consolidado/D-70-informe-consolidado.md) | Informe consolidado | Iniciado (parcial) | 6 · Entrega final | Final | [D-10](D-10-informe-del-proyecto/D-10-informe-del-proyecto.md), [D-13](D-13-conclusiones-y-aparato-critico/D-13-conclusiones-y-aparato-critico.md) | [D-60](D-60-ppt-de-sustentacion/D-60-ppt-de-sustentacion.md), [D-71](D-71-paquete-de-entrega/D-71-paquete-de-entrega.md), [D-72](D-72-indice-de-anexos/D-72-indice-de-anexos.md) |
| [D-71](D-71-paquete-de-entrega/D-71-paquete-de-entrega.md) | Paquete de entrega | Pendiente (no iniciado) | 6 · Entrega final | Final | [D-70](D-70-informe-consolidado/D-70-informe-consolidado.md), [D-36](D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada.md), [D-60](D-60-ppt-de-sustentacion/D-60-ppt-de-sustentacion.md) | — |
| [D-72](D-72-indice-de-anexos/D-72-indice-de-anexos.md) | Índice de anexos | Iniciado (parcial) | 6 · Entrega final | Final | [D-70](D-70-informe-consolidado/D-70-informe-consolidado.md) | — |

## Cómo actualizar

1. Se deposita el documento y/o sus datos en la carpeta del entregable (`entregables/<id>/`,
   nombre con el identificador; subcarpetas `_fuentes/`/`_evidencias/` si hacen falta).
2. Se edita el estado (y lo que falte) en `../data-entregables.json` — nunca a mano en estas fichas.
3. Se regenera: `python entregables/generar-entregables.py` (desde la raíz de `ServitecPI/`).
4. Se regenera también el inventario HTML: `python build.py`.

Un entregable solo pasa a `hecho` cuando su archivo final está en su carpeta
`entregables/<id>/` (ver «Carpeta del documento» en cada ficha).
