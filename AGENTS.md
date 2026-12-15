# AGENTS.md — ServitecPI

Instrucciones para cualquier agente que trabaje en este repo (Proyecto Integrador 02423 · SERVITEC).

## Dónde va cada entregable (regla principal)

- Cada entregable vive en su propia carpeta: **`entregables/D-<xx>-<slug>/`** (ej. `entregables/D-20-product-backlog/`).
- En esa misma carpeta van **la ficha de seguimiento** (`<carpeta>.md`, generada: no se edita a mano)
  y **el documento real + los datos/evidencia** necesarios para producirlo.
- Nombre de los archivos de trabajo repitiendo el identificador: `D-20-product-backlog.xlsx`, `.pdf`, etc.
- Si un entregable reúne insumos y evidencias de distinto tipo, crear dentro de su carpeta
  `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados). Git no versiona carpetas vacías:
  crearlas solo cuando se deposite el primer archivo.
- El campo `destino` del JSON (ej. `entregables/D-20-product-backlog/`) **es** esa carpeta. No usar
  la estructura antigua `docs/<bloque>/…`: quedó reemplazada el 2026-12-09 (rama `feat/entregables`).
- Si se añade un entregable al JSON, correr `python add-destinos.py` para calcular su `destino`.

## Fuente de verdad («JSON primero»)

- La verdad es **`data-entregables.json`**. Nunca se editan a mano `index.html` ni las fichas en `entregables/`.
- Tras editar el JSON, regenerar:
  - `python build.py` → `index.html`
  - `python entregables/generar-entregables.py` → fichas e índice de `entregables/`
- Un entregable solo pasa a `hecho` cuando su archivo final está depositado en
  `entregables/<id>/` y tuvo revisión cruzada de alguien que no lo redactó.

## Plan de trabajo

- Plan por fases y responsables: **`plan-de-accion.md`** (Oscar: gestión/informe · Sebastian F.: Scrum/Trello ·
  Juan: backend/datos/CI · Sebastian A.: frontend/demo · Yaxon: asistente IA).
- Tablero Trello: https://trello.com/b/3WLNFOm8/servitec-proyecto-integrador-02423
- Única fecha límite: **entrega final** (sin fechas intermedias AT1/AT2/AT3 que controlen el cronograma).
- **Asistente IA: no se usa IBM Watson** (es de pago). Yaxon lo configura con un proveedor de IA por
  créditos; el objetivo es el chat funcionando con datos del catálogo. D-52 = JSON de configuración del
  asistente exportado; D-50 documenta la equivalencia con la rúbrica.
- Datos demo visibles a propósito para la sustentación (`@servitec.pe`, credencial demo del login):
  no difuminar. Solo retirar datos personales reales ajenos al demo (ver D-63 en el plan).

## Código de la aplicación

El estado actual del sistema vive en **tres repositorios finales** (clonados en `../repos-finales/`,
solo lectura para los agentes):

- Portal público: `https://github.com/Yax-CalleCas/Fron-Servitec` → `../repos-finales/Fron-Servitec` (`main @ 163cf4e9d0d055ffaa932dc70186d17554291760`).
- Panel de administración: `https://github.com/Yax-CalleCas/Servitec-admin-front` → `../repos-finales/Servitec-admin-front` (`main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544`).
- API + migraciones: `https://github.com/Yax-CalleCas/Servitec-api` → `../repos-finales/Servitec-api` (`main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152`).

La auditoría de esos repos, los hechos verificados y la cola/orden de actualización viven en
**`docs/repos-finales.md`** (leerlo antes de tocar cualquier entregable). El monorepo
`../SERVITEC-Monorepo` (`DevJuanP/SERVITEC-Monorepo`, pin `33a17d8…`) es **legado histórico**: solo se
conserva como procedencia declarada en documentos anteriores; no se usa para describir la versión actual.

Este repo guarda inventario, fichas y documentos del curso. No mezclar los repositorios de código en
commits de este repo ni copiar su código dentro de `entregables/`. Los 44 entregables ya están `hecho`:
las corridas de actualización mantienen `estado: hecho`, actualizan `donde` y documentos, y regeneran
`index.html` y las fichas con `python build.py` y `python entregables/generar-entregables.py`.
