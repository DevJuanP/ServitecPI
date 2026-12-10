# D-50 — Manifiesto de fuentes e inventario

## 1. Pin del monorepo (re-fijado en esta corrida, solo lectura)

- Repositorio: `https://github.com/DevJuanP/SERVITEC-Monorepo` (`../SERVITEC-Monorepo/`).
- Baseline auditada por D-34/D-36: rama `main` @ `33a17d8fdd0e31fd5b47170ec436b8665210bcb3`.
- **HEAD actual de `main` re-fijado el 2026-12-10** leyendo `../SERVITEC-Monorepo/.git/refs/heads/main`: `ca7dafa26ae7246a4d416661e3f6025db5dbc209`. **Cambió respecto de la baseline de la spec**; se consigna el valor nuevo con esta fecha, sin checkout.
- Rama de trabajo constatada: `.git/HEAD` → `refs/heads/feat/paul-cambios`; `.git/refs/heads/feat/paul-cambios` = `824491c8c928f526c32a1a9c910139a267b8b7b9` (coincide con la spec §3.3).
- Repo ServitecPI: `.git/HEAD` → `refs/heads/entregable/D-50-diseno-del-asistente`; `git status` inicial: rama correcta, árbol limpio. No se hizo checkout ni se tocó el monorepo.

## 2. Fuentes por pieza (ruta:línea)

| Pieza | Fuente exacta |
|---|---|
| HU-39..45 (alcance) | `entregables/D-20-product-backlog/D-20-borrador-historias.md:75-81` |
| Contrato API chat | `entregables/D-34-especificacion-de-api/D-34-especificacion-api-rest.md:117-121` (ops. 25–29) y `:352-390` (§9); schemas en `D-34-openapi.yaml:1185-1224` (según spec §3.2) |
| Baseline DeepSeek único | D-34 `:373-376`; identificación D-36 (`data-entregables.json` D-36) |
| Categorías/subcategorías seed | `entregables/D-33-scripts-de-base-de-datos/R__03_seed_catalogo.sql:1-22` |
| Tipos de cita seed | `R__03_seed_catalogo.sql:92-94` (`Presencial`, `Virtual`) |
| Productos ejemplo seed | `R__03_seed_catalogo.sql:25` (Alienware m16 R2, S/ 1800), `:32` (Acer Aspire 5, S/ 700), `:50` (Monitor Gamer 24", S/ 750) |
| Backend chat | `../SERVITEC-Monorepo/apps/api/src/main/java/com/servitec/controller/ChatController.java`, `service/ChatService.java` (`responderMensaje` :160; `consultarGemini` :253; `consultarDeepSeek` :428; `WatsonService` :125 — verificados por grep de solo lectura), `service/WatsonService.java`, `model/ChatMessage.java`, `repository/ChatMessageRepository.java`, `dto/chat/RespuestaChatDto.java`, `dto/chat/RecomendacionDto.java` |
| Front chat | `apps/front/src/componentes/bot/chatBot.jsx`; `apps/admin/src/components/Chatbot.jsx` (existencia citada en spec §3.3; no leído en detalle en esta corrida) |
| Migraciones | `../SERVITEC-Monorepo/db/migrations/` = V1, V2, V3, V4, R__01..R__04 (+README); grep `chat_messages` en `db/` = **0 coincidencias** (verificado en esta corrida) |
| Tests de chat | grep `ChatService\|/api/chat` en `apps/api/src/test` = **0 coincidencias** (verificado en esta corrida) |
| Variables de configuración | solo nombres (`CHAT_PROVIDER`, `DEEPSEEK_*`, `GEMINI_*`, `WATSON_*`) según spec §3.3; **sin valores reproducidos** |

Sin código copiado al repo ServitecPI: este manifiesto registra solo rutas, firmas y líneas.

## 3. Spot-check HU-39..45 en el XLSX (ejecutado)

- Primero se leyó el borrador depositado (`D-20-borrador-historias.md:75-81`).
- Comando simple ejecutado sobre `D-20-product-backlog.xlsx` (lectura de `xl/sharedStrings.xml` vía `zipfile`): se constataron las cadenas `HU-39`, `HU-44`, `HU-45` y las notas «HU-44 (con observación): el presupuesto se respeta cuando existe al menos un producto dentro de él; si ninguno cabe, hoy se recomienda igual fuera del presupuesto», «HU-45 (parcial): el asistente declara su límite ante un tema desconocido, pero la derivación a agendar una cita no ocurre en todos los casos» y «44 historias hechas y HU-45 parcial». Concordante con el borrador.

## 4. Antecedente Grupo 13 (extracción mínima ejecutada)

- Archivo: `servitec - docs/Gupo 13 - EFSRT IV - Entregbale Final.docx`.
- Extracción mínima (zip/XML, solo menciones a «chat»; sin transcribir el documento): «Chatbot de apoyo básico para consultas de primer nivel» y referencia al «chatbot basado en palabras clave» como punto de partida hacia una API de IA generativa. No se atribuyen al antecedente intenciones, entidades ni textos de D-50: el diseño se apoya en HU-39..45 (D-20) y el contrato D-34.

## 5. Errores literales de herramientas

- Un comando simple fue denegado en esta corrida: `git rev-parse HEAD` → `Permission denied: shell` (literal: `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}`). No se afirma como ejecutado. Comandos simples posteriores (p. ej. `git status --porcelain`, lecturas del XLSX/DOCX y `python build.py`) sí se ejecutaron; la variante aplicada está en DEC-100.

## 6. Discrepancia declarada DeepSeek vs. rama constatada

La baseline D-34 (main @33a17d8 en su auditoría) declara DeepSeek único (enum `deepseek|local`) y que Gemini/Watson «ya no existen en el código». En la rama constatada `feat/paul-cambios` @824491c aún existen `consultarGemini`, la referencia a `WatsonService` y `WatsonService.java`. D-50 adopta como normativo el contrato D-34 y declara la rama como estado divergente (ver salvedad 1 del diseño). Además, `main` avanzó a `ca7dafa…`: si esa rama ya cerró la brecha, corresponde constatarlo en D-51/D-36, no en este diseño documental.

## 7. Regeneración de salidas

- `python build.py` → «Generado: index.html» (ejecutado en el cierre, orden obligatorio).
- `python entregables/generar-entregables.py` → «OK: 44 fichas + README.md (32 completados, 2 iniciados, 10 pendientes)» (ejecutado después de `build.py`).
- Ficha `D-50-diseno-del-asistente.md` e `index.html` no se editan a mano; ambos se regeneraron con los comandos anteriores.
