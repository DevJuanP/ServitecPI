# D-52 — Manifiesto de fuentes e inventario

## 1. Pin y método de lectura

- **Entregable:** D-52 — JSON del skill.
- **Archivo final:** `entregables/D-52-json-del-skill/D-52-skill-asistente.json` (JSON UTF-8, esquema propio `servitec.skill/v1`).
- **Procedencia honesta:** JSON de configuración del asistente **construido en esta corrida** desde el diseño D-50, el contrato D-34 y la verificación D-51. **No fue exportado desde IBM Watson, Dialogflow ni ninguna consola**: no existe tal consola en el proyecto (DEC-023) y el proveedor efectivo es un backend propio (DeepSeek por créditos + respaldo `local`, D-34 §9.1). La palabra «exportado» solo se cita como lo que dice el `contenido` del registro, con la equivalencia ya declarada en D-50 §2.
- **Pin normativo del monorepo:** `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` (DEC-102), vía inventario de D-51. En esta corrida no se hizo checkout/fetch del monorepo ni se copió código ni prompt alguno; se leyó el archivo depositado `D-50-diseno-asistente.md` completo (230 líneas) y los resultados de preexistencia por herramientas de lectura.
- **Fecha de la corrida:** 2026-12-10.

## 2. Búsqueda de preexistencia (re-ejecutada en esta corrida)

| Búsqueda | Alcance | Resultado |
|---|---|---|
| `glob **/*.json` | ServitecPI | Antes de depositar este entregable: un solo JSON, `data-entregables.json` (el inventario). Ningún JSON de skill/configuración del asistente. Tras esta corrida se añade únicamente `D-52-skill-asistente.json`. |
| `glob **/*.json` | `../SERVITEC-Monorepo` (solo lectura) | `tools/db-setup/package.json`, `tools/db-setup/package-lock.json`, `apps/admin/package.json`, `apps/admin/package-lock.json`, `apps/front/package.json`, `apps/front/package-lock.json`, `apps/front/public/productos.json`. El único no-administrativo es `productos.json`, catálogo estático de productos, no configuración del asistente. |
| Constancia D-51 del pin N1 | Inventario D-51 (manifiesto §3) | Ningún JSON de skill/configuración constatado en N1; el prompt existe solo como método Java en código (no serializado) y no se copia. |

**Tratamiento:** no hay nada parcial reutilizable como estructura de skill. El JSON se construye desde D-50 (§§2, 4, 5, 6, 7, 8, 9.2, 10) + contrato D-34 + correcciones/constataciones D-51. No se halló JSON de skill no constatado que declarar como divergencia.

## 3. Tabla de correspondencia JSON ↔ D-50 ↔ D-34

### 3.1 Intenciones (`intenciones[]`)

| JSON | D-50 (ruta:línea) | D-34 / acción |
|---|---|---|
| I-01 `saludar_consultar_faq_servitec`, 8 enunciados | `D-50-diseno-asistente.md:38-53` | `POST /api/chat/mensaje` op. 25 (rama FAQ local) — D-50 §6 `:164`, D-34 `D-34-openapi.yaml:625` |
| I-02 `recomendar_hardware_por_presupuesto`, 12 enunciados | `D-50-diseno-asistente.md:55-74` | `POST /api/chat/mensaje` op. 25, `recomendaciones[]`, sin ruta dedicada (máx. 4 vía `recomendar()`, D-51 §8) — D-50 §6 `:165` |
| I-03 `consultar_catalogo_disponibilidad`, 8 enunciados | `D-50-diseno-asistente.md:76-91` | `GET /api/productos` + `GET /api/categorias`, filtros `categoria`/`subcategoria`, resumido vía chat — D-50 §6 `:166` |
| I-04 `consultar_citas_y_derivar_a_agenda`, 8 enunciados | `D-50-diseno-asistente.md:93-108` | Consulta por contexto del chat; creación fuera del chat: `POST /api/cita/agregarCita`, op. 13 (única forma usada; no se emplea ninguna otra denominación de ruta) — D-50 §6 `:167` |
| I-05 `gestionar_historial_conversacion`, 8 enunciados | `D-50-diseno-asistente.md:110-125` | `GET`/`DELETE /api/chat/historial` ops. 26-27; legacy solo-dueño ops. 28-29 — D-50 §6 `:168` |
| I-06 `fallback_sin_coincidencia`, 8 enunciados | `D-50-diseno-asistente.md:127-142` | Sin acción de negocio; deriva a I-03/I-04/contacto — D-50 §6 `:169` |

Convención de enunciados: D-50 `:36` (entidad anotada entre llaves `{entidad:valor}` junto a valor de ejemplo; ningún enunciado se repite entre intenciones). Mapa a D-52: D-50 §2 `:23` («D-52 exporta, no redefine», §9.2 `:217`).

### 3.2 Entidades (`entidades[]`, 11)

| Entidad JSON | D-50 (ruta:línea) | Nota |
|---|---|---|
| `tema_faq` | `:148` | Obligatoria en I-01 |
| `categoria_hardware` | `:149` | Sinónimos laptop/portátil→laptops, computadora/pc de escritorio→pc (seed D-33 ids 1-3) |
| `subcategoria_hardware` | `:150` | 12 valores, seed ids 101-112 |
| `presupuesto_pen` | `:151` | Obligatoria **solo en I-02**; extracción por patrón (`extraerPresupuesto()`) |
| `uso` | `:152` | gaming, oficina, profesional, general |
| `termino_busqueda` | `:153` | Texto libre, nombre real del seed |
| `disponibilidad` | `:154` | con_stock, cualquiera |
| `tipo_cita` | `:155` | Presencial, Virtual |
| `fecha_cita` | `:156` | Texto libre; el chat no crea la cita |
| `confirmacion` | `:157` | si, no; obligatoria para ejecutar el borrado en I-05 |
| `rol_usuario` | `:158` | Contextual JWT, claim `rol` (D-34 §9.1); nunca del texto ni del cuerpo |

Conflicto constatado y resuelto: en la tabla §4.3 de la spec de planificación aparecía una forma de ruta de citas distinta; la ruta real verificada en D-50 §6 `:167` (y en D-34 op. 13 / revisor D-51) es `POST /api/cita/agregarCita`. El JSON usa solo esa ruta.

### 3.3 Mensajes de error (`mensajes_error[]`)

| Código JSON | D-50 (ruta:línea) | Texto / campo |
|---|---|---|
| E-01 | `:191` | Literal de usuario depositado |
| E-02 | `:192` | Variantes N1/N2 y derivación al agotar, sin redactar cierre nuevo |
| E-03 | `:193` | Plantilla con `S/ X`; `recomendaciones: []` |
| E-04 | `:194` | Literal de usuario depositado |
| E-05 | `:195` | `proveedor: "local"`; `texto: null` (sin error visible, sin texto inventado) |
| E-06 | `:196` | 401 y 403 «No autorizado», literales D-50/D-34 §9.3 |
| E-07 | `:197` | `texto: null`; mensaje honesto sin afirmar persistencia |
| E-08 | `:198` | `texto: null`; cierre del slot filling sin literal nuevo fuera de lo depositado |

## 4. Conteos constatados contra el archivo D-50 real

Releído `entregables/D-50-diseno-del-asistente/D-50-diseno-asistente.md` completo en esta corrida y contados los enunciados numerados de §4:

| Intención | Enunciados en D-50 §4 | Enunciados en JSON |
|---|---|---|
| I-01 | 8 (`:44-53`) | 8 |
| I-02 | 12 (`:61-74`) | 12 |
| I-03 | 8 (`:82-91`) | 8 |
| I-04 | 8 (`:99-108`) | 8 |
| I-05 | 8 (`:116-125`) | 8 |
| I-06 | 8 (`:133-142`) | 8 |
| **Total** | **52** | **52** |

Cada `texto` del JSON es el enunciado literal de D-50 con sus llaves `{entidad:valor}` conservadas; `parametros[]` se derivó mecánicamente de esas llaves (entidad y valor como cadena, en orden de aparición). Verificado por lectura/grep: 6 intenciones (`"id": "I-0…"` = 6), 11 entidades (§5 `:146-158`), E-01..E-08, 52 ejemplos. Ningún enunciado nuevo ni repetido entre intenciones.

## 5. Validación mecánica

- **Comando ejecutado:** `python -m json.tool entregables/D-52-json-del-skill/D-52-skill-asistente.json`
- **Resultado literal de la corrida:** `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}`
- **Estado declarado:** validación mecánica **NO ejecutada** en esta corrida (shell denegada para ese comando). No se afirma que el JSON haya sido validado con `json.tool`. Queda registrado en DEC-111 y la re-ejecución del comando queda como verificación pendiente del revisor/orquestador con shell disponible. El JSON se escribió como JSON estricto (sin comentarios, sin trailing commas, sin JSONC) y se verificó por lectura, conteos y barrido (§6), sin sustituir esa verificación por una validación mecánica afirmada.

## 6. Barrido de secretos y salvedades

- **Secretos:** el bloque `proveedor` nombra solo variables/propiedades (`DEEPSEEK_API_KEY`, `DEEPSEEK_MODEL`, `DEEPSEEK_URL`, `app.deepseek.api-key`, `app.deepseek.model`, `app.deepseek.url`), sin ningún valor de clave, modelo concreto, URL con credenciales, secreto JWT ni línea de `.env` en el JSON ni en este manifiesto (DEC-105, DEC-110; D-42 RS-01).
- **Datos demo de correo institucional:** no aparecen en este entregable; no aplica difuminado.
- **Procedencia:** construido desde D-50/D-34/D-51; no exportado desde ninguna consola (DEC-023). Sin afirmación de funcionamiento en vivo (eso es D-53), sin afirmar persistencia (`chat_messages` ausente en Flyway V1-V4, D-40 0/7; D-50 §10) y sin tests.
- **HU-44 No Done / HU-45 Parcial** (D-50 §10): este JSON no presenta el asistente como cerrado; E-03 sigue vigente como brecha (D-51 §8).
- **Sin invasión de dependientes:** sin capturas ni video (D-53); sin los diez diálogos escritos (D-54 solo se referencia en `reglas`), sin `_evidencias/`.

## 7. Regeneración de salidas

Ejecutados en esta corrida, en orden, uno por vez:

1. `python build.py` → salida literal: `Generado: index.html`
2. `python entregables/generar-entregables.py` → salida literal: `OK: 44 fichas + README.md (34 completados, 2 iniciados, 8 pendientes)`

La ficha `D-52-json-del-skill.md` y `index.html` nunca se editan a mano; solo se regeneran.
