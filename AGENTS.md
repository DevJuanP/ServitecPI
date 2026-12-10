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

El sistema (front, admin, API, migraciones) vive en el repo hermano `../SERVITEC-Monorepo`;
este repo guarda inventario, fichas y documentos del curso. No mezclar ambos en un mismo commit.
