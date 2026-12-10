# D-71 — Manifiesto de fuentes e inventario (Paquete de entrega)

Titular: **Oscar Eduardo Carrillo Bautista** (`plan-de-accion.md:32`; ficha D-71). Paso final del cierre (`plan-de-accion.md:119`). Este manifiesto vive fuera del zip porque el SHA-256 del zip no puede ir dentro de si mismo.

## 1. Sondas y literales de la corrida

- **Compuerta de rama**: el intento compuesto `git status --branch --short; git rev-parse --abbrev-ref HEAD; git log --oneline -3` devolvio literalmente `{"error":{"type":"permission.rejected","message":"Permission denied: shell"},"content":[]}`. Contingencia inmediata: lectura de `.git/HEAD` → `ref: refs/heads/entregable/D-71-paquete-de-entrega` y `git status` simple → `On branch entregable/D-71-paquete-de-entrega` / `nothing to commit, working tree clean`. Rama correcta constatada.
- **Denegacion adicional**: `git check-attr -a -- entregables/D-70-informe-consolidado/D-70-informe-consolidado.pdf` devolvio el mismo literal `Permission denied: shell`; no se afirmo como ejecutado (ver DEC-156).
- **Descarga del pin (via 1, un intento por URL en orden; acierto en la primera, sin reintentos)**: script temporal `_descarga_d71.py` dentro de la carpeta D-71, invocado con `python -c "exec(open(r'entregables/D-71-paquete-de-entrega/_descarga_d71.py', encoding='utf-8').read())"`, escribiendo solo en temporal fuera de ambos repos: `TMPDIR C:\Users\juan2\AppData\Local\Temp\d71-pin-3wrm74t2` y `DOWNLOAD_OK https://github.com/DevJuanP/SERVITEC-Monorepo/archive/33a17d8fdd0e31fd5b47170ec436b8665210bcb3.zip 200 722166 418729b20bd75b0b6eafe2bff3e79a41a1acd1ce9f673407c1835a56c6663126`. Las URLs (b) y (c) no se intentaron porque la (a) acerto.
- **Arbol del pin**: `TREE_SHA_API a8517f08b753886a64cfeda6f666815971f6480d` (API GitHub en esta corrida).
- **Zipball**: `ZIPBALL testzip None`; `ZIPBALL members 350`; raiz unica `SERVITEC-Monorepo-33a17d8fdd0e31fd5b47170ec436b8665210bcb3`; 269 archivos + 81 entradas de directorio.
- **Barrido previo del zipball**: entradas `.env*` = 8 rutas (seccion 3); patrones de secreto por archivo+patron, sin valores: `README.md` PASSWORD_ASSIGN 1 y JWT_SECRET_ASSIGN 1; `dev-env.ps1` PASSWORD_ASSIGN 1 y JWT_SECRET_ASSIGN 1; `dev-env.sh` PASSWORD_ASSIGN 1 y JWT_SECRET_ASSIGN 1; `apps/api/src/main/resources/application.yml` JWT_YAML_DEFAULT 1; `apps/api/src/test/resources/application-test.yml` JWT_YAML_DEFAULT 1. Barrido amplio adicional (solo archivo+patron+conteo): `apps/api/mvnw` GENERIC_PWD_ASSIGN 1 (revisado enmascarado: referencias a variables `--http-user`/`--http-password`, falsos positivos sin literal); `AppProperties.java` y `TokenService.java` `secret = "<valor>"` (literales por defecto del secreto JWT, residual D-42 RS-01; se redactan como JWT_DEFAULT_LITERAL segun la salvedad de la spec seccion 8); `ApiIntegrationTest.java` constante de contrasena de prueba y payload escapado (se redactan como TEST_PASSWORD_*). Ningun valor se transcribe aqui.
- **Primer armado descartado (constancia, sin nueva descarga)**: el primer zip (`9574699` bytes, SHA-256 `b4bf42642f16fe233d4b9cb0550050d47deb0794550b7a8870204f13762a858f`) se descarto porque el barrido posterior, corregido para no cruzar fin de linea, detecto 1 payload de contrasena escapado sin redactar en `ApiIntegrationTest.java`. Se rehizo el zip desde los miembros ya filtrados (sin nueva descarga, sin tocar el monorepo), aplicando esa redaccion y retirando los literales de patron de la prosa del LEEME. El hash oficial es el de la seccion 5.
- **Temporales borrados**: `removed C:\Users\juan2\AppData\Local\Temp\d71-pin-3wrm74t2` (literal del script de armado). Los scripts temporales y JSON de resultados de esta carpeta se borran antes del commit con literales `removed …` (seccion 7). El clon local `../SERVITEC-Monorepo` quedo intacto: sin checkout/fetch/pull/commit en ninguna via.

## 2. Piezas duenas: esperado vs recomputado

| Pieza | Origen | Esperado (manifiesto dueno) | Recomputado en esta corrida | Resultado |
|---|---|---|---|---|
| DOCX D-70 | `entregables/D-70-informe-consolidado/D-70-informe-consolidado.docx` | 3215592 B, `dc485858b342e634024c037acff7c3a1660d3ad0c88b8133f873e6ded26f0b22` | 3215592 B, `dc485858b342e634024c037acff7c3a1660d3ad0c88b8133f873e6ded26f0b22` | Cuadra |
| PDF D-70 | `entregables/D-70-informe-consolidado/D-70-informe-consolidado.pdf` | 3288962 B, `9b2fc957c7a3cfa4ff69e85aa7fb463c9420f140afd4465e2ae4ad2d170cc7fc` (23 pags. segun manifiesto D-70 lineas 99-101) | Disco: 3289556 B, `a79b334e7033da7e10a3416e08f917abd04dcc5a8ccecd81c5be9a031c41e6dd`; blob `HEAD:` 3288962 B, `9b2fc957c7a3cfa4ff69e85aa7fb463c9420f140afd4465e2ae4ad2d170cc7fc` | Cuadra el blob de HEAD; ver nota CRLF |
| MD fuente D-70 | `entregables/D-70-informe-consolidado/D-70-informe-consolidado-fuente.md` | 64422 B, `001222f7fa418b593db59d48ebad2ca60c8b6a655d67e1d1657da5831635acb0` | 64422 B, `001222f7fa418b593db59d48ebad2ca60c8b6a655d67e1d1657da5831635acb0` | Cuadra |
| PPTX D-60 | `entregables/D-60-ppt-de-sustentacion/D-60-ppt-de-sustentacion.pptx` | 3026009 B, 15 laminas, `a52a45da3b899094eab056cc9e22bd38389645988cbad107cb1f2fff29e407bc` | 3026009 B, `a52a45da3b899094eab056cc9e22bd38389645988cbad107cb1f2fff29e407bc` | Cuadra |
| Guion D-61 | `entregables/D-61-guion-del-orador/D-61-guion-orador.md` | Sin valor cerrado en la spec (la shell fue denegada en planificacion) | 17264 B, `0cccb5aa7d440b619d2525c0b6d7195cf9770054c9cfb88b07e43166262567e8` | Computado y registrado aqui |

**Nota CRLF del PDF (literal)**: el archivo en disco aloja 594 `
` (594 `
`) frente a 0 `
` (594 `
`) en el blob de `HEAD:`; diferencia exacta de 594 bytes = conversion CRLF del checkout en Windows. El manifiesto D-70 (linea 101) ya constato que el blob commiteado cuadra con su verificacion. Por eso el zip empaqueta los **bytes del blob de HEAD** (`git cat-file -p HEAD:…`, sin escrituras): son la version depositada que cuadra con el manifiesto dueno. Empaquetar los bytes de disco habria metido una version alterada por el checkout. `git status` quedo limpio en todo momento.

## 3. Origen del codigo: via 1, pin N1, exclusiones y redacciones

- **Via alcanzada: 1** (zipball del pin por HTTPS). URL efectiva (a): `https://github.com/DevJuanP/SERVITEC-Monorepo/archive/33a17d8fdd0e31fd5b47170ec436b8665210bcb3.zip`, estado 200, 722166 bytes, SHA-256 `418729b20bd75b0b6eafe2bff3e79a41a1acd1ce9f673407c1835a56c6663126`.
- **Pin normativo**: commit `33a17d8fdd0e31fd5b47170ec436b8665210bcb3` (corto `33a17d8`), rama `main`, arbol `a8517f08b753886a64cfeda6f666815971f6480d` (fuente: API GitHub en esta corrida). Coincide con D-36 y DEC-102.
- **Conteos**: zipball 350 miembros (269 archivos) → excluidos 8 archivos `.env*` → 261 archivos en el snapshot + `PIN.txt` = 262 miembros bajo `02-Desarrollos/`. Sin `.git`, `node_modules`, `dist`, `build`, `target`, `.playwright-mcp`, `test-results`, `__pycache__`, `*.class` ni `*.log` en el zipball (ninguno aparecio; la regla dura igual se aplico por componente de ruta).
- **Rutas excluidas del zipball (solo rutas, jamas valores)**:

- `SERVITEC-Monorepo-33a17d8fdd0e31fd5b47170ec436b8665210bcb3/.env`
- `SERVITEC-Monorepo-33a17d8fdd0e31fd5b47170ec436b8665210bcb3/.env.example`
- `SERVITEC-Monorepo-33a17d8fdd0e31fd5b47170ec436b8665210bcb3/apps/admin/.env`
- `SERVITEC-Monorepo-33a17d8fdd0e31fd5b47170ec436b8665210bcb3/apps/admin/.env.example`
- `SERVITEC-Monorepo-33a17d8fdd0e31fd5b47170ec436b8665210bcb3/apps/front/.env`
- `SERVITEC-Monorepo-33a17d8fdd0e31fd5b47170ec436b8665210bcb3/apps/front/.env.example`
- `SERVITEC-Monorepo-33a17d8fdd0e31fd5b47170ec436b8665210bcb3/tools/db-setup/.env`
- `SERVITEC-Monorepo-33a17d8fdd0e31fd5b47170ec436b8665210bcb3/tools/db-setup/.env.example`

- **Redacciones en la copia del snapshot** (fuera de `db/migrations/`; solo archivo + patron + conteo, sin valores). Total: 13 ocurrencias.

| Archivo (relativo a la raiz del snapshot) | Patron | Conteo |
|---|---|---|
| `README.md` | PASSWORD_ASSIGN | 1 |
| `README.md` | JWT_SECRET_ASSIGN | 1 |
| `apps/api/src/main/java/com/servitec/config/AppProperties.java` | JWT_DEFAULT_LITERAL | 1 |
| `apps/api/src/main/java/com/servitec/security/TokenService.java` | JWT_DEFAULT_LITERAL | 2 |
| `apps/api/src/main/resources/application.yml` | JWT_YAML_DEFAULT | 1 |
| `apps/api/src/test/java/com/servitec/ApiIntegrationTest.java` | TEST_PASSWORD_CONSTANT | 1 |
| `apps/api/src/test/resources/application-test.yml` | JWT_YAML_DEFAULT | 1 |
| `dev-env.ps1` | PASSWORD_ASSIGN | 1 |
| `dev-env.ps1` | JWT_SECRET_ASSIGN | 1 |
| `dev-env.sh` | PASSWORD_ASSIGN | 1 |
| `dev-env.sh` | JWT_SECRET_ASSIGN | 1 |
| `apps/api/src/test/java/com/servitec/ApiIntegrationTest.java` | TEST_PASSWORD_PAYLOAD_ESCAPED | 1 |

- Los seeds `db/migrations/R__*.sql` se conservaron verbatim (incluyen el hash demo ya depositado en D-33; **excepcion declarada** de los barridos de texto). Ningun valor de secreto ni la credencial demo se transcribe en este manifiesto, en el LEEME, en el JSON ni en las DEC (solo nombres de variables y conteos).

## 4. Inventario completo del zip final

Archivo depositado: `entregables/D-71-paquete-de-entrega/D-71-paquete-de-entrega.zip` — 9574680 bytes, SHA-256 `94d83da1a57d95091491705ab14ee1536e148dd7ca242d3e5e29659239f33143`.

| Ruta interna | Bytes |
|---|---|
| `00-LEEME.md` | 4351 |
| `01-Informe/D-70-informe-consolidado-fuente.md` | 64422 |
| `01-Informe/D-70-informe-consolidado.docx` | 3215592 |
| `01-Informe/D-70-informe-consolidado.pdf` | 3288962 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/PIN.txt` | 1417 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/.dockerignore` | 123 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/.gitignore` | 791 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/README.md` | 15046 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/.gitignore` | 253 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/.oxlintrc.json` | 231 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/README.md` | 1009 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/index.html` | 386 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/package-lock.json` | 54731 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/package.json` | 556 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/public/favicon.svg` | 9522 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/public/icons.svg` | 5031 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/public/placeholder-producto.svg` | 372 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/App.css` | 65 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/App.jsx` | 2111 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/assets/hero.png` | 13057 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/assets/react.svg` | 4126 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/assets/vite.svg` | 8709 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/auth/AuthContext.jsx` | 2365 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/auth/ProtectedRoute.jsx` | 1083 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/auth/RoleRoute.jsx` | 747 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/Chatbot.css` | 6452 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/Chatbot.jsx` | 11644 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/ConfirmDialog.css` | 1005 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/ConfirmDialog.jsx` | 1236 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/DataTable.css` | 1525 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/DataTable.jsx` | 1626 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/EstadoBadge.css` | 600 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/EstadoBadge.jsx` | 710 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/FranjaPicker.css` | 2495 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/FranjaPicker.jsx` | 3317 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/Modal.css` | 1640 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/Modal.jsx` | 1279 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/PageHeader.css` | 968 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/PageHeader.jsx` | 513 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/ProductoForm.css` | 1920 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/components/ProductoForm.jsx` | 8267 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/index.css` | 1568 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/layouts/AdminLayout.css` | 10414 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/layouts/AdminLayout.jsx` | 7609 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/main.jsx` | 734 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/pages/catalogo/Catalogo.css` | 7211 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/pages/catalogo/Catalogo.jsx` | 11848 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/pages/citas/Citas.css` | 11915 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/pages/citas/Citas.jsx` | 21623 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/pages/citas/NuevaCita.css` | 5149 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/pages/citas/NuevaCita.jsx` | 13038 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/pages/dashboard/Dashboard.css` | 11218 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/pages/dashboard/Dashboard.jsx` | 19766 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/pages/login/Login.css` | 2159 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/pages/login/Login.jsx` | 3062 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/pages/usuarios/Usuarios.css` | 7984 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/pages/usuarios/Usuarios.jsx` | 10779 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/servicios/api.js` | 1583 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/servicios/auth.js` | 1443 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/servicios/citas.js` | 2300 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/servicios/productos.js` | 918 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/servicios/usuarios.js` | 621 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/src/styles/tokens.css` | 1490 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/admin/vite.config.js` | 616 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/.mvn/wrapper/maven-wrapper.jar` | 63093 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/.mvn/wrapper/maven-wrapper.properties` | 277 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/Dockerfile` | 840 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/README.md` | 1336 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/mvnw` | 11336 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/mvnw.cmd` | 7697 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/pom.xml` | 4416 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/ServitecApplication.java` | 428 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/config/AppProperties.java` | 1098 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/config/CorsConfig.java` | 983 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/config/RestTemplateConfig.java` | 913 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/config/SecurityConfig.java` | 6515 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/controller/AuthController.java` | 1223 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/controller/ChatController.java` | 4295 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/controller/CitaController.java` | 4095 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/controller/NotificacionController.java` | 1398 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/controller/ProductoController.java` | 2403 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/controller/UserController.java` | 2111 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/CitaDto.java` | 439 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/CitaUsuarioDto.java` | 411 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/ContactoDto.java` | 317 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/MensajeResponse.java` | 76 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/TipoCitaDto.java` | 154 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/UsuarioResumenDto.java` | 273 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/auth/LoginRequest.java` | 180 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/auth/LoginResponse.java` | 194 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/auth/RegisterRequest.java` | 454 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/auth/RegisterResponse.java` | 196 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/chat/RecomendacionDto.java` | 394 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/chat/RespuestaChatDto.java` | 319 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/cita/AgregarCitaAdminRequest.java` | 560 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/cita/AgregarCitaRequest.java` | 512 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/cita/CitaActionRequest.java` | 195 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/cita/CitaActionResponse.java` | 97 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/cita/CitaCreadaResponse.java` | 132 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/cita/CitasResponse.java` | 142 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/cita/CompletarCitaRequest.java` | 355 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/cita/DisponibilidadResponse.java` | 150 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/cita/DisponibilidadSemanaResponse.java` | 223 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/cita/FranjaDto.java` | 92 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/cita/TipoCitasResponse.java` | 159 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/notificacion/LeerRequest.java` | 164 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/notificacion/NotificacionDto.java` | 306 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/notificacion/NotificacionesResponse.java` | 142 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/producto/CategoriasResponse.java` | 328 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/producto/ProductoDto.java` | 488 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/producto/ProductoRequest.java` | 879 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/producto/ProductoResponse.java` | 108 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/user/AsesorCreateRequest.java` | 375 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/user/AsesorCreateResponse.java` | 326 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/user/AsesoresResponse.java` | 168 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/user/ClientesResponse.java` | 168 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/user/MyInfoResponse.java` | 438 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/dto/user/UserListResponse.java` | 512 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/exception/ApiException.java` | 358 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/exception/GlobalExceptionHandler.java` | 2579 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/model/Caracteristica.java` | 1277 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/model/Categoria.java` | 585 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/model/ChatMessage.java` | 1424 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/model/Cita.java` | 3921 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/model/Notificacion.java` | 2012 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/model/Producto.java` | 1652 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/model/Rol.java` | 961 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/model/Subcategoria.java` | 1005 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/model/TipoCita.java` | 598 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/model/Usuario.java` | 2491 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/repository/CaracteristicaRepository.java` | 657 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/repository/CategoriaRepository.java` | 284 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/repository/ChatMessageRepository.java` | 1004 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/repository/CitaRepository.java` | 1208 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/repository/NotificacionRepository.java` | 492 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/repository/ProductoRepository.java` | 2286 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/repository/RolRepository.java` | 272 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/repository/SubcategoriaRepository.java` | 414 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/repository/TipoCitaRepository.java` | 280 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/repository/UsuarioRepository.java` | 582 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/security/JwtAuthoritiesConverter.java` | 784 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/security/TokenService.java` | 1933 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/service/AuthService.java` | 3122 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/service/ChatService.java` | 40337 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/service/CitaMapper.java` | 1670 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/service/CitaService.java` | 12042 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/service/NotificacionService.java` | 2851 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/service/ProductoService.java` | 6413 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/java/com/servitec/service/UserService.java` | 4805 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/resources/application.properties` | 69 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/main/resources/application.yml` | 1429 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/test/java/com/servitec/ApiIntegrationTest.java` | 15426 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/test/java/com/servitec/BootstrapContextTest.java` | 289 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/test/java/com/servitec/P07DatabaseFailureTest.java` | 1435 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/api/src/test/resources/application-test.yml` | 558 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/.gitignore` | 253 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/.planning/codebase/ARCHITECTURE.md` | 13089 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/.planning/codebase/CONCERNS.md` | 19178 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/.planning/codebase/CONVENTIONS.md` | 11266 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/.planning/codebase/INTEGRATIONS.md` | 10462 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/.planning/codebase/STACK.md` | 6419 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/.planning/codebase/STRUCTURE.md` | 11233 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/.planning/codebase/TESTING.md` | 6111 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/README.md` | 856 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/README_PRESENTACION.md` | 8739 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/eslint.config.js` | 763 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/index.html` | 365 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/package-lock.json` | 146773 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/package.json` | 1086 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/public/hero-tecnico.jpg` | 209427 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/public/productos.json` | 29821 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/App.css` | 272 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/App.jsx` | 275 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/assets/banner-hero.svg` | 938 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/assets/producto-placeholder.svg` | 400 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/componentes/Producto/Producto.css` | 1389 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/componentes/Producto/Producto.jsx` | 781 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/componentes/bot/chatBot.css` | 10015 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/componentes/bot/chatBot.jsx` | 13617 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/componentes/footer/Footer.jsx` | 2338 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/componentes/footer/footer.css` | 2195 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/componentes/header/Header.jsx` | 6749 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/componentes/header/Notificaciones.css` | 3912 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/componentes/header/Notificaciones.jsx` | 5376 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/componentes/header/header.css` | 5252 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/layout/HeroPagina.css` | 8529 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/layout/HeroPagina.jsx` | 2807 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/layout/Layout.jsx` | 346 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/Badge.css` | 927 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/Badge.jsx` | 257 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/Button.css` | 2823 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/Button.jsx` | 1617 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/Card.css` | 1563 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/Card.jsx` | 997 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/Input.css` | 1884 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/Input.jsx` | 1421 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/ProductoCard.css` | 4101 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/ProductoCard.jsx` | 2536 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/Table.tsx` | 653 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/TableBody.tsx` | 665 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/TableCell.tsx` | 218 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/TableFooter.tsx` | 552 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/TableHead.tsx` | 172 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/TableHeader.tsx` | 555 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/components/ui/TableRow.tsx` | 287 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/design-system/reset.css` | 1079 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/design-system/variables.css` | 3494 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/index.css` | 412 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/lib/utils.ts` | 135 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/main.jsx` | 1890 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/citas/FormularioCitas.jsx` | 11138 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/citas/citas.css` | 5818 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/citas/components/CalendarioSemanal.css` | 3550 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/citas/components/CalendarioSemanal.jsx` | 4634 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/citas/components/FranjaPicker.css` | 3006 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/citas/components/FranjaPicker.jsx` | 3359 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/citas/components/MisCitas.css` | 2298 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/citas/components/MisCitas.jsx` | 3732 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/delivery/Delivery.css` | 10385 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/delivery/Delivery.jsx` | 8572 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/home/Home.jsx` | 20404 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/home/home.css` | 25038 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/locales/Locales.css` | 1290 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/locales/Locales.jsx` | 2530 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/logReg/login.jsx` | 3575 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/logReg/loginRegister.css` | 2075 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/logReg/register.jsx` | 4352 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/mapSite/MapSite.css` | 2336 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/mapSite/MapSite.jsx` | 3456 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/negocio/Negocio.css` | 9361 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/negocio/Negocio.jsx` | 8279 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/pago/Pago.css` | 1471 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/pago/Pago.jsx` | 3485 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/productos/ProductoDetalle.css` | 6183 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/productos/ProductoDetalle.jsx` | 6280 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/productos/Productos.css` | 9528 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/productos/Productos.jsx` | 14130 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/servicios/Servicios.css` | 9850 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/servicios/Servicios.jsx` | 8669 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/pages/users/Users.jsx` | 1973 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/servicios/api.js` | 610 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/src/servicios/productos.js` | 3198 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/tests/users.test.ts` | 894 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/apps/front/vite.config.js` | 687 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/db/migrations/README.md` | 2466 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/db/migrations/R__01_seed_roles.sql` | 352 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/db/migrations/R__02_seed_usuarios.sql` | 1132 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/db/migrations/R__03_seed_catalogo.sql` | 22902 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/db/migrations/R__04_seed_citas.sql` | 2962 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/db/migrations/V1__esquema_inicial.sql` | 628 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/db/migrations/V2__catalogo.sql` | 1221 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/db/migrations/V3__citas.sql` | 962 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/db/migrations/V4__contacto_notificaciones.sql` | 1155 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/dev-env.ps1` | 1270 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/dev-env.sh` | 1267 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/render.yaml` | 3065 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/tools/db-setup/README.md` | 11232 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/tools/db-setup/package-lock.json` | 5696 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/tools/db-setup/package.json` | 561 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/tools/db-setup/src/config.mjs` | 6167 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/tools/db-setup/src/env.mjs` | 3001 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/tools/db-setup/src/flyway.mjs` | 2232 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/tools/db-setup/src/generate-env.mjs` | 5817 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/tools/db-setup/src/index.mjs` | 11319 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/tools/db-setup/src/postgres.mjs` | 6022 |
| `02-Desarrollos/SERVITEC-Monorepo-33a17d8/tools/db-setup/src/verify.mjs` | 2140 |
| `03-Presentacion/D-60-ppt-de-sustentacion.pptx` | 3026009 |
| `03-Presentacion/D-61-guion-orador.md` | 17264 |

## 5. Verificacion mecanica (por reapertura del zip final)

- `ZipFile.testzip()` → `None`.
- Miembros: 268 en total, 268 unicos (sin duplicados). Conteos por prefijo: raiz 1 (`00-LEEME.md`), `01-Informe/` 3, `02-Desarrollos/` 262 (261 del snapshot + `PIN.txt`), `03-Presentacion/` 2.
- Barrido por nombre dentro del zip: **0** coincidencias para basename `.env*` y componentes `.git`, `node_modules`, `dist`, `build`, `target`, `.playwright-mcp`, `test-results`, `__pycache__`, `*.class`, `*.log` (literal `[]`).
- Barrido de texto de patrones cerrados (asignaciones de claves API, contrasenas y secreto JWT no vacias, default YAML no vacio, literales por defecto del secreto JWT, constante/payload de contrasena de prueba y marcador de clave privada), fuera de `db/migrations/`: **0** coincidencias (literal `[]`). Excepcion declarada: seeds `db/migrations/R__*.sql` (ver seccion 3). El literal de la credencial demo no se buscó transcribiéndolo: los barridos por patron de asignacion cubren sus formas de asignacion fuera de los seeds, y ningun valor se imprime en esta corrida.
- SHA-256 de artefactos principales (dentro del zip), computados por reapertura: LEEME `00-LEEME.md` (4351 B) `ffb3c40b8a0060e83b467f69df451791616686c57a8669482fb74ca56e1e57ad`; `PIN.txt` (1417 B) `1bce3f0761f0874586df8b67ea1d82ff577fd1a35322d151bb552adf02fba544`; DOCX `dc485858b342e634024c037acff7c3a1660d3ad0c88b8133f873e6ded26f0b22`; PDF `9b2fc957c7a3cfa4ff69e85aa7fb463c9420f140afd4465e2ae4ad2d170cc7fc`; MD fuente `001222f7fa418b593db59d48ebad2ca60c8b6a655d67e1d1657da5831635acb0`; PPTX `a52a45da3b899094eab056cc9e22bd38389645988cbad107cb1f2fff29e407bc`; guion D-61 `0cccb5aa7d440b619d2525c0b6d7195cf9770054c9cfb88b07e43166262567e8`.
- SHA-256 del zip final entero: `94d83da1a57d95091491705ab14ee1536e148dd7ca242d3e5e29659239f33143` (9574680 bytes). El LEEME interno no contiene un hash de si mismo.

## 6. Salvedades obligatorias

Pin y metodo realmente obtenidos (via 1, URL (a) efectiva, seccion 3); exclusiones `.env*` y redacciones aplicadas con motivo (los `.env` van versionados en el pin y se excluyen a proposito: deben recrearse solo con nombres de variables); seeds `db/migrations/R__*` dentro del snapshot por diseno demo, sin transcribir la credencial; **sin dump de BD viva** fuera del snapshot; **sin afirmar demo/video en vivo** (HU-44 No Done, HU-45 Parcial, E-03 vigente, `chat_messages` ausente y bateria D-40 0/7, segun D-70); residuo D-42 RS-01 (secreto JWT por defecto en el codigo origen) redactado en la copia y citado solo como residual, sin valor. Sin `_evidencias/` y sin codigo suelto fuera del zip.

## 7. Procedimiento de regeneracion

Reproducible desde este manifiesto rehaciendo, con scripts temporales borrados tras su uso: (1) descarga del zipball del pin a `tempfile.mkdtemp()` por las URLs ordenadas de la spec (un intento cada una, User-Agent propio, timeout 120 s); (2) barrido previo (`testzip`, raiz unica, inventario `.env*`, patrones por archivo sin valores); (3) filtrado por la regla dura y redacciones de la seccion 3; (4) generacion de `00-LEEME.md` y `PIN.txt`; (5) armado con `zipfile` stdlib (`ZIP_DEFLATED`, `arcname` explicito con `/`, orden LEEME → `01/` → `02/` → `03/`, fecha fija 2026-12-10) y verificacion por reapertura de la seccion 5; (6) borrado de temporales (literal `removed …`). El monorepo local no se toca en ninguna via.

**Regeneracion del sitio (JSON primero)**: se ejecuta tras cerrar la entrada D-71 del JSON, en este orden obligatorio: `python build.py`, luego `python entregables/generar-entregables.py`. Literales de esta corrida: `python build.py` → `Generado: index.html`; despues `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (43 completados, 1 iniciados, 0 pendientes)`.
