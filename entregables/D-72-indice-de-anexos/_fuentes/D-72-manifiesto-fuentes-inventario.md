# D-72 — Manifiesto de fuentes e inventario de verificación

Manifiesto de verificación del documento `entregables/D-72-indice-de-anexos/D-72-indice-anexos.md`. Registra sondas, globs con literales, hashes de no-interferencia de D-70/D-71, barridos y conteos.

## 1. Compuerta de rama y denegaciones

- `.git/HEAD` leído: `ref: refs/heads/entregable/D-72-indice-de-anexos`. Compuerta superada.
- Literal de denegación constatado en esta corrida: un intento de shell con redirección hacia temporal, para volcar el PDF por blob, devolvió `Permission denied: shell`. Contingencia aplicada en ese orden: comando simple alternativo con `python -c` (lectura del blob vía `git cat-file -p` desde Python), que sí devolvió el hash. No se afirma como ejecutado lo denegado y no se reintentó en bucle. Esta denegación constatada habilita DEC-161.
- Resto de comandos de esta corrida: simples, de uno en uno, sin encadenar.

## 2. Relecturas de control

- Ficha generada D-72 (`D-72-indice-de-anexos.md`, 52 líneas; estado parcial línea 5; depende de D-70 línea 37; sin dependientes línea 41).
- `data-entregables.json` líneas 650-664: D-72 `parcial`, `contenido` = «Glosario, diagramas y especificaciones con numeración correlativa.», `donde` previo = «Quince evidencias listadas en el informe.», `falta` previo = «Renumerar todo de forma correlativa y añadir remisiones.», `dependeDe: [D-70]`, `destino: entregables/D-72-indice-de-anexos/`.
- Anexo B de D-10 (líneas 304-316) y de D-70 (líneas 352-365, nota obligada línea 365).
- Extracción D-10 §E (línea 92: 15 evidencias con sus `P[]` de inicio), §C-D y línea 9 (equivalencia −1).
- D-13 §4.1-4.2 (líneas 91-106: 0 términos en la fuente; 8 términos del curso).
- Manifiesto D-70 §§3 y 5; manifiesto D-71 §2 (líneas 20-23) y §4 (línea 69 del zip).
- `AGENTS.md` completo (líneas 7-25: carpeta por entregable, JSON primero, regeneración).

## 3. Globs de verificación ejecutados (uno por comando, con literal)

- `entregables/D-30-documento-de-arquitectura/**/*` = 4 archivos: `D-30-arquitectura-monorepo.md`, `_evidencias/D-30-arquitectura-monorepo.png`, `_fuentes/D-30-extraccion-capitulo-4.md` y la ficha `D-30-documento-de-arquitectura.md`. Consta.
- `entregables/D-31-modelo-de-datos/**/*` = 3 archivos: `D-31-modelo-datos.drawio`, `D-31-modelo-datos.md` y la ficha `D-31-modelo-de-datos.md`. Consta.
- `entregables/D-32-diccionario-de-datos/**/*` = 3 archivos: `D-32-diccionario-de-datos.xlsx`, `D-32-diccionario-datos.md` y la ficha `D-32-diccionario-de-datos.md`. Consta.
- `entregables/D-33-scripts-de-base-de-datos/**/*` = 10 archivos: manifiesto `D-33-manifiesto-scripts-sql.md`, ficha y 8 SQL (`V1__esquema_inicial.sql`, `V2__catalogo.sql`, `V3__citas.sql`, `V4__contacto_notificaciones.sql`, `R__01_seed_roles.sql`, `R__02_seed_usuarios.sql`, `R__03_seed_catalogo.sql`, `R__04_seed_citas.sql`). Consta.
- `entregables/D-34-especificacion-de-api/**/*` = 6 archivos: `D-34-openapi.yaml`, `D-34-especificacion-api-rest.md`, `_evidencias/D-34-swagger-ui-01.png`, `-02.png`, `-03.png` y la ficha. Consta.
- `entregables/D-35-prototipos-de-interfaz/_evidencias/*` = 10 PNG (`D-35-02` a `D-35-11` según lista de la fila 8 del documento). Consta, conteo 10.
- `entregables/D-28-evidencia-de-ceremonias/**/*` = acta `D-28-actas-review-retrospectiva.md`, ficha, verificación en `_fuentes/` y 10 PNG en `_evidencias/` (`D-28-01-tablero-completo.png` a `D-28-10-hu44-excepcion-sprint4.png`). Consta, conteo PNG 10.
- `entregables/D-40-reporte-de-ejecucion/**/*` = reporte, ficha, manifiesto en `_fuentes/` y 8 txt en `_evidencias/` (01 a 07 y 09-smoke; no existe 08 en el glob). Consta, conteo txt 8.
- `entregables/D-37-manual-de-usuario/_evidencias/D-37-04-usuarios-roles.png` = existe (copia saneada). Consta.
- Documentos D-50/D-51/D-52/D-53/D-54/D-62/D-63 citados en la tabla definitiva: todos existen por comprobación ruta a ruta (`D-50-diseno-asistente.md`, `D-51-integracion-api.md`, `D-52-skill-asistente.json`, `D-53-evidencia-funcionamiento.md`, `D-54-guion-pruebas-bot.md`, `D-62-guion-video-respaldo.md`, `D-63-relato-demo.md`, `D-63-carga-demo.sql`). Consta ninguno «no constatado en esta corrida».
- Fuente externa `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` = existe. `assets/servitec/01-arquitectura-monorepo.png` = existe. Consta.

Ninguna ruta de la tabla definitiva quedó marcada «no constatado en esta corrida».

## 4. Hashes pre-cierre de no-interferencia (D-70/D-71 intactos)

Recomputados antes de escribir nada (la fuente MD cuadró, por lo que no hubo bloqueo):

| Pieza | Esperado | Recomputado pre-cierre | Resultado |
| --- | --- | --- | --- |
| MD fuente D-70 `D-70-informe-consolidado-fuente.md` | `001222f7fa418b593db59d48ebad2ca60c8b6a655d67e1d1657da5831635acb0` (64422 B) | `001222f7fa418b593db59d48ebad2ca60c8b6a655d67e1d1657da5831635acb0` (64422 B) | Cuadra |
| DOCX D-70 | `dc485858b342e634024c037acff7c3a1660d3ad0c88b8133f873e6ded26f0b22` (3215592 B) | `dc485858b342e634024c037acff7c3a1660d3ad0c88b8133f873e6ded26f0b22` (3215592 B) | Cuadra |
| PDF D-70 por blob de HEAD | `9b2fc957c7a3cfa4ff69e85aa7fb463c9420f140afd4465e2ae4ad2d170cc7fc` (3288962 B) | `9b2fc957c7a3cfa4ff69e85aa7fb463c9420f140afd4465e2ae4ad2d170cc7fc` (3288962 B) | Cuadra el blob de HEAD (nota CRLF de D-71 §2; en disco el PDF difiere por conversión CRLF) |
| Zip D-71 | `94d83da1a57d95091491705ab14ee1536e148dd7ca242d3e5e29659239f33143` (9574680 B) | `94d83da1a57d95091491705ab14ee1536e148dd7ca242d3e5e29659239f33143` (9574680 B) | Cuadra |

## 5. Conteos verificados en el documento principal

- Tabla definitiva: 18 filas, N.º 1-18 sin duplicados ni huecos, en el orden por categorías fijado (glosario → diagramas → especificaciones → evidencias y capturas → documentación nueva).
- Sub-enumeración de la fila 7: Evidencia 1-15 ↔ `P[]` de inicio completa contra la extracción D-10 §E (P[242], P[244], P[246], P[248], P[251], P[253], P[256], P[258], P[261], P[263], P[266], P[268], P[271], P[273], P[276]). Solo número ↔ `P[]` constatado; cero descripciones de imágenes; límite de pies no transcritos declarado.
- Tabla aparte de anexos estructurales A-D (4 filas, sin correlativos) y tabla aparte de Figuras 1-6 (6 filas, sin renumerar). Coincidencia Figura 1 ↔ fila 2 advertida.

## 6. Barridos obligatorios sobre ambos archivos nuevos

Método: búsqueda literal sobre `D-72-indice-anexos.md` y este manifiesto. Resultado: sin coincidencias afirmativas en ninguno de los patrones siguientes.

- Correo personal real del original D-35: no reproducido; la fila 9 remite solo a la ruta saneada D-37, sin incrustar el original.
- Patrón de credenciales con asignación (dos puntos o igual): sin coincidencias; no se transcribe ninguna credencial ni secreto.
- Nombre de variable de secreto de firma de tokens: sin coincidencias.
- Afirmaciones sin negar de bot en funcionamiento, video ya producido, pruebas dadas por superadas, CI ya instalado o despliegue afirmado en producción: sin coincidencias afirmativas; las únicas menciones llevan su negación o salvedad de la fuente (p. ej. «sin capturas del bot ni video», «sin video depositado», «diálogos … no ejecutados en vivo», «bloqueo 0/7»).
- Datos demo visibles por diseño: este índice no incrusta credencial alguna; nada que difuminar ni que citar.

## 7. Regeneración y cierre JSON

- `data-entregables.json` entrada D-72: `estado: parcial → hecho`, `falta: ""`, `donde` con el alcance real del Paso 6 de la spec. `contenido`, `dependeDe` y `destino` intactos; ninguna otra entrada tocada.
- Salidas regeneradas en orden estricto, sin editar fichas ni `index.html` a mano. Literales:
  - `python build.py` → `Generado: index.html`
  - `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (44 completados, 0 iniciados, 0 pendientes)`

## 8. Hashes post-cierre de no-interferencia

- MD fuente D-70: `001222f7fa418b593db59d48ebad2ca60c8b6a655d67e1d1657da5831635acb0` — coincide con §4.
- DOCX D-70: `dc485858b342e634024c037acff7c3a1660d3ad0c88b8133f873e6ded26f0b22` — coincide con §4.
- PDF D-70 por blob de HEAD: `9b2fc957c7a3cfa4ff69e85aa7fb463c9420f140afd4465e2ae4ad2d170cc7fc` (3288962 B) — coincide con §4.
- Zip D-71: `94d83da1a57d95091491705ab14ee1536e148dd7ca242d3e5e29659239f33143` — coincide con §4. Pre-cierre y post-cierre idénticos.
- `git status` / `git diff --name-only`: carpeta D-72 (2 archivos nuevos), `data-entregables.json`, `index.html`, ficha D-72 y `entregables/README.md` regenerados, `docs/decisiones.md`, y una única línea generada por propagación en la ficha de D-70 (`D-70-informe-consolidado.md`: el estado de su dependiente D-72 pasa de parcial a hecho al regenerar). Cero cambios en la fuente MD, DOCX, PDF o zip de D-70/D-71 (hashes intactos arriba) y cero cambios en la carpeta `entregables/D-71-*/`. La única línea bajo `D-70-*/` es esa ficha generada por propagación, no editada a mano ni parte de la cadena de hashes.
