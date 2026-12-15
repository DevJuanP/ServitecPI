# D-37 — Manifiesto de capturas (copia y saneamiento)

> **Actualización 2026-12-15:** las 10 copias de `_evidencias/` son las mismas del depósito 2026-12-10 y no se modificaron; corresponden a una versión previa de la interfaz, no recapturada contra los HEADs finales. Fuente actual: tres repositorios finales (pines en §4). Las secciones §§1–3 se conservan como constancia histórica del depósito y del saneamiento.

| Campo | Valor |
| --- | --- |
| Entregable | D-37 — Manual de usuario (bloque 3 · AT2) |
| Origen único | `entregables/D-35-prototipos-de-interfaz/_evidencias/D-35-<nn>-<slug>.png` (ya byte-idénticas a `assets/servitec/`, según el manifiesto de D-35) |
| Destino | `entregables/D-37-manual-de-usuario/_evidencias/D-37-<nn>-<slug>.png` (mismo `nn-slug` del asset original 02–11, con prefijo D-37) |
| Fecha de depósito | 2026-12-10 |
| Método de hash | `hashlib.sha256` sobre el contenido binario completo de cada archivo, recalculado sobre origen y destino |
| Método de copia (9 fieles) | `shutil.copyfile` — copia binaria directa, sin recomprimir, redimensionar, recortar ni tocar píxeles |
| Método de saneamiento (1 excepción) | Pillow `ImageDraw.rectangle([508, 596, 709, 617], fill=(255, 255, 255))` sobre una copia de trabajo en RGB abierta desde la fuente D-35 (la fuente nunca se escribe); rectángulo opaco sólido, sin blur ni pixelado; mismas dimensiones que la fuente (1914 × 903 px) |
| Comprobación ejecutada | Tamaño y SHA-256 recalculados en origen D-35 y destino D-37 para las 10 parejas; los SHA-256 de origen coinciden con el §1 del manifiesto de D-35 en los 10 casos. Relectura visual de la copia saneada y diferencia de píxeles contra la fuente (ver §2) |

## 1. Inventario por pareja P-xx (D-35) / origen / destino

| P (D-35) | Origen D-35 | Bytes origen | SHA-256 origen | Destino D-37 | Bytes destino | SHA-256 destino | ¿Idénticos? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P-01 | D-35-06-login-admin.png | 82373 | a33b5918ee565eb95c1814daf4b6cb2d79290c3361de3ee324f2641965cea391 | D-37-06-login-admin.png | 82373 | a33b5918ee565eb95c1814daf4b6cb2d79290c3361de3ee324f2641965cea391 | sí |
| P-02 | D-35-02-dashboard-admin.png | 66369 | 7550de95a53847299ebdcc0851489c331e1d3c726cc399a81eada2cd97f12d4a | D-37-02-dashboard-admin.png | 66369 | 7550de95a53847299ebdcc0851489c331e1d3c726cc399a81eada2cd97f12d4a | sí |
| P-03 | D-35-03-catalogo-inventario.png | 98775 | 7636b438d7972fa32ba78a156ca1ee4171636b6b4025d6104c350f5f15caf445 | D-37-03-catalogo-inventario.png | 98775 | 7636b438d7972fa32ba78a156ca1ee4171636b6b4025d6104c350f5f15caf445 | sí |
| P-04 | D-35-05-agenda-citas.png | 99992 | cbec7aeff8a718273ba0991275f95009ed305d5e40b14c6adff2c23a105c7afc | D-37-05-agenda-citas.png | 99992 | cbec7aeff8a718273ba0991275f95009ed305d5e40b14c6adff2c23a105c7afc | sí |
| P-05 | D-35-04-usuarios-roles.png | 93786 | 19c5de1d41040e53c2dcfb7624dd0f619256a0b3f0849f0580266ca4a3b2a0ac | D-37-04-usuarios-roles.png | 82890 | 88d5121aaf1b4ed0c7244e70f7de2f18b750a34737976ed725d7ccba2b5335f2 | no (saneada, ver §2) |
| P-06 | D-35-07-catalogo-combos.png | 340996 | 95da06a8b2227d570f2aafd34ea1d3642d50b4afe4d41c14fbdaaee7b6f4d0f9 | D-37-07-catalogo-combos.png | 340996 | 95da06a8b2227d570f2aafd34ea1d3642d50b4afe4d41c14fbdaaee7b6f4d0f9 | sí |
| P-07 | D-35-08-formulario-cita.png | 45613 | f68cfc4f8251d0e95b711a4bef7da1459e2ac943115157f03847767b2eba3ec3 | D-37-08-formulario-cita.png | 45613 | f68cfc4f8251d0e95b711a4bef7da1459e2ac943115157f03847767b2eba3ec3 | sí |
| P-08 | D-35-09-ubicacion-local.png | 990105 | 2f35efda50955bfb8e833ffb87eb7bc884b452f521160b5d41f09b267c1b24f5 | D-37-09-ubicacion-local.png | 990105 | 2f35efda50955bfb8e833ffb87eb7bc884b452f521160b5d41f09b267c1b24f5 | sí |
| P-09 | D-35-10-delivery.png | 163845 | 1fa8670b6c8755c4c6e08871827b63d81594a9abd1711bfa7a877be7b18a3448 | D-37-10-delivery.png | 163845 | 1fa8670b6c8755c4c6e08871827b63d81594a9abd1711bfa7a877be7b18a3448 | sí |
| P-10 | D-35-11-modelo-negocio.png | 275115 | 18ca8a4e70d184546b67ce853ebe4343392bf5b135180407a085dbbd3adc3077 | D-37-11-modelo-negocio.png | 275115 | 18ca8a4e70d184546b67ce853ebe4343392bf5b135180407a085dbbd3adc3077 | sí |

Resultado: 9 de 10 copias byte-idénticas (mismo tamaño y mismo SHA-256 recalculado); 1 distinta por diseño (la saneada de P-05). Sin divergencias entre los hash recalculados y el §1 del manifiesto de D-35.

## 2. Saneamiento de la copia de usuarios (P-05, única excepción)

- **Archivo:** `_evidencias/D-37-04-usuarios-roles.png`, copia de trabajo abierta desde la fuente D-35 `D-35-04-usuarios-roles.png` (la fuente no se modificó).
- **Dimensiones:** 1914 × 903 px, idénticas a la fuente (sin recorte ni redimensión). Modo de la fuente: RGBA; la copia de trabajo se convirtió a RGB antes de dibujar.
- **SHA-256 antes (fuente):** `19c5de1d41040e53c2dcfb7624dd0f619256a0b3f0849f0580266ca4a3b2a0ac` (93786 bytes).
- **SHA-256 después (destino saneado):** `88d5121aaf1b4ed0c7244e70f7de2f18b750a34737976ed725d7ccba2b5335f2` (82890 bytes).
- **Rectángulo aplicado:** `[508, 596, 709, 617]` (coordenadas inclusivas de Pillow), descrito como «celda CORREO de la fila «oscar»» de la tabla Usuarios. Se fijó por localización visual de la imagen completa: cubre todos los glifos de ese correo con un margen de 5 px, sin invadir la columna NOMBRE, la columna ROL, el encabezado ni las filas anterior y siguiente.
- **Relleno:** `(255, 255, 255)` — rectángulo opaco sólido blanco. Sin blur ni pixelado.
- **Verificación (a) — relectura visual de la imagen saneada:** la celda ya no muestra el correo; el resto de la tabla permanece legible y todas las filas demo `@servitec.pe` quedan intactas y visibles. Sin escribir el valor saneado en este manifiesto ni en ningún texto del manual.
- **Verificación (b) — diferencia de píxeles:** `ImageChops.difference` entre fuente y destino saneado devuelve una caja envolvente de `(512, 601)` a `(706, 613)` (extremo exclusivo), **contenida íntegramente** en el rectángulo declarado `[508, 596, 709, 617]`; fuera del rectángulo la diferencia es cero. No se tocó ninguna otra celda ni ningún otro píxel de las 10 capturas.

## 3. Nota de datos

- Datos demo visibles a propósito: las cuentas del dominio corporativo del proyecto (`@servitec.pe`) y la credencial demo del login se mantienen visibles en las imágenes y **no se difuminan** (criterio de `AGENTS.md` y del plan de acción). Su contraseña no se transcribe en ningún texto de este entregable (DEC-062).
- Única excepción: la copia de usuarios (P-05) va saneada solo en la celda indicada en §2, por contener un dato personal real ajeno al demo (clasificado en D-35 §5 y en su manifiesto §5; saneamiento remitido a D-63). Este manifiesto no reproduce ese valor.
- Los registros de prueba de la agenda (P-04) se mantienen visibles tal cual; su limpieza se remite a D-63.
- No se modificó D-35 ni `assets/servitec/`.

## 4. Actualización 2026-12-15: repositorios finales, rutas y límites de las capturas

Pines congelados de la auditoría de solo lectura (`docs/repos-finales.md` §1, auditoría 2026-12-15): `Fron-Servitec` `main @ 163cf4e9d0d055ffaa932dc70186d17554291760` (`../repos-finales/Fron-Servitec`), `Servitec-admin-front` `main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544` (`../repos-finales/Servitec-admin-front`) y `Servitec-api` `main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152` (`../repos-finales/Servitec-api`). El monorepo legado `SERVITEC-Monorepo` queda solo como procedencia histórica (`docs/repos-finales.md` §1; `AGENTS.md`).

Las 10 copias de `_evidencias/` (P-01…P-10) son las mismas del depósito 2026-12-10, no editadas, no recapturadas contra los HEADs finales y correspondientes a una versión previa de la interfaz. Sin imágenes nuevas ni editadas. D-35 conserva su P-05 original sin sanear (byte-idéntica); D-37 mantiene la copia saneada descrita en §2 y el saneamiento definitivo sigue remitido a D-63.

Correspondencia con las rutas verificadas en el código final (`D-35 §2.1`; el código no consta en la imagen porque ninguna captura muestra la barra de direcciones):

| P | Pantalla capturada | Ruta verificada en el código final | Archivo:línea |
| --- | --- | --- | --- |
| P-01 | Panel de Administración (login) | `/login` | `Servitec-admin-front/src/App.jsx:34-38`; `src/pages/login/Login.jsx:45-46,88-89` |
| P-02 | Dashboard del administrador | `/` (admin/asesor) | `Servitec-admin-front/src/App.jsx:46-50`; `src/layouts/AdminLayout.jsx:97-102`; `src/pages/dashboard/Dashboard.jsx:149-350` |
| P-03 | Catálogo e inventario | `/catalogo` (solo admin) | `Servitec-admin-front/src/App.jsx:51-55` |
| P-04 | Agenda de citas | `/citas` (admin/asesor) | `Servitec-admin-front/src/App.jsx:56-60` |
| P-05 | Usuarios y roles | `/usuarios` (solo admin) | `Servitec-admin-front/src/App.jsx:66-70` |
| P-06 | Portal catálogo/combos | `/productos` y `/productos/:categoria` | `Fron-Servitec/src/main.jsx:32-33`; `src/pages/productos/Productos.jsx:26-45,76-80` |
| P-07 | Portal registro de citas | `/citas` | `Fron-Servitec/src/main.jsx:34`; `src/pages/citas/FormularioCitas.jsx:5-7,15`; `src/pages/citas/components/MisCitas.jsx:58` |
| P-08 | Portal Nuestros Locales | `/locales` | `Fron-Servitec/src/main.jsx:28`; `src/componentes/header/Header.jsx:10`; `src/pages/locales/Locales.jsx:21-60` |
| P-09 | Portal Delivery | `/delivery` | `Fron-Servitec/src/main.jsx:27`; `src/componentes/header/Header.jsx:11`; `src/pages/delivery/Delivery.jsx:17-62,126` |
| P-10 | Portal Modelo de Negocio | `/negocio` | `Fron-Servitec/src/main.jsx:29`; `src/componentes/header/Header.jsx:12`; `src/pages/negocio/Negocio.jsx:63-82` |

Vistas/rutas del código final sin captura en D-35/D-37:

- **Portal público** (`Fron-Servitec/src/main.jsx:24-40`): `/login` (:35), `/register` (:36), Home `/` (:26), `/servicios` (:31), `/mapsite` (:37), `/productos/detalle/:id` (:38), `/pago` (:30) y `/users` (:39, ruta declarada; no se afirma funcionamiento ni rol de acceso); además, notificaciones de cabecera (`src/componentes/header/Header.jsx:96-100`) y chat flotante (`src/App.jsx:2,10`; `src/componentes/bot/chatBot.jsx`).
- **Panel de administración**: `/citas/nueva` (`Servitec-admin-front/src/App.jsx:61-65`; `src/pages/citas/NuevaCita.jsx:203`) y chatbot del Dashboard (`src/pages/dashboard/Dashboard.jsx:7,612`; `src/components/Chatbot.jsx:77`).
- **Rol asesor**: sin vista exclusiva; comparte `/` y `/citas` con `RoleRoute` para admin/asesor (`src/App.jsx:46-60`), menú filtrado por rol (`src/layouts/AdminLayout.jsx:97-102,114-116`) y Dashboard adaptado por rol (`src/pages/dashboard/Dashboard.jsx:150,161-169,356-406`).

Diferencias verificadas por lectura del código final frente a las capturas previas (remisión a D-35 §2.1 y al manifiesto de D-35 §§6–7; D-53 §2.1 y §7):

- **P-01:** la captura muestra la credencial demo precargada; en `Login.jsx:8-9` correo y contraseña inician vacíos, con placeholders (`:58-59,73-75`) y aviso demo en el pie (`:89-91`, contenido no transcrito).
- **P-02:** la captura muestra «Bienvenido, Administrador Servitec» y KPIs de 59 productos y 3 agotados; el código final usa el título «Dashboard» y los KPIs «Productos en catálogo», «Agotados», «Total de citas» y «Efectividad» (`Dashboard.jsx:342-350,353-407`).
- **P-06:** la captura rotula «PC COMBOS»; el código final denomina la categoría «PC Armadas y Combos» (`servicios/productos.js:66`), pagina de 12 en 12 (`Productos.jsx:17,357-396`) y navega al detalle `/productos/detalle/:id` (`ProductoCard.jsx:20-51`; `main.jsx:38`).
- **P-08:** la captura incluye fotografía y botón «Abrir en Maps»; `Locales.jsx:6-19,21-60` muestra dos locales con iframe de mapa, nombre y dirección, sin fotografía ni botón.
- **P-10:** la captura muestra dos videos; `Negocio.jsx:63-82` define tres guías con video.
- **P-05:** la captura previa muestra «Buscar Clientes»; la pantalla final de Usuarios no tiene buscador (`Usuarios.jsx`); la búsqueda de cliente por correo (mínimo 3 caracteres) está en `/citas/nueva` (`NuevaCita.jsx:214-228`).
- **Chat/asistente:** ausente en todas las capturas; presente en el código final como chat flotante del portal (`Fron-Servitec/src/App.jsx:2,10`) y chatbot del Dashboard (`Servitec-admin-front/src/pages/dashboard/Dashboard.jsx:7,612`). D-53 §2.1/§7 constata 0 capturas del bot al 2026-12-15.

## 5. Verificación de hashes, validación, regeneración y no ejecución

- **Recálculo de hashes y bytes (ejecución 2026-12-15).** Con `python -c` + `hashlib.sha256` y `os.path.getsize` sobre los 10 PNG de `_evidencias/D-37-*.png`, resultado literal observado: **10 de 10 coinciden con §1**: 9 copias byte-idénticas a D-35 con mismo tamaño y SHA-256, y P-05 con SHA-256 `88d5121aaf1b4ed0c7244e70f7de2f18b750a34737976ed725d7ccba2b5335f2` (82890 bytes), igual que §1. Sin divergencias; no se editó ninguna imagen.
- **SHA-256 del documento principal actualizado.** `entregables/D-37-manual-de-usuario/D-37-manual-usuario.md` (tras la edición final de esta corrida): `cb34b8c61340a3710cb01c9c712ff7427461ae6532d11cc5eb32261d57bbe92c`. Este manifiesto no se auto-hashea.
- **Validación.** `data-entregables.json` válido con `json.load`: `json ok 44 hecho '' ['D-35', 'D-36'] entregables/D-37-manual-de-usuario/` (D-37 con `estado: hecho`, `falta: ""`, `dependeDe: ["D-35","D-36"]` y destino intacto); sintaxis de `entregables/generar-entregables.py` válida con `ast.parse`: `syntax ok`.
- **Regeneración (salidas reales).** `python build.py` → `Generado: index.html`; `python entregables/generar-entregables.py` → `OK: 44 fichas + README.md (44 completados, 0 iniciados, 0 pendientes)`. La ficha `D-37-manual-de-usuario.md`, `entregables/README.md` e `index.html` se regeneraron, no se editaron a mano.
- **No ejecutado.** No se ejecutaron pruebas, build/lint de la aplicación, smoke ni la aplicación; no se afirma funcionamiento en vivo, despliegue ni API Render viva; no se hicieron capturas, mockups ni video nuevos. No se modificó `../repos-finales/`; no se abrió ni transcribió `.env`, `JWT_SECRET`, `DEEPSEEK_API_KEY`, token, BCrypt ni contraseña demo; no se copió código de los repositorios finales.
- **Denegaciones de shell observadas.** En comandos iniciales de inspección (`tail -n 120 docs/decisiones.md`, `grep -n "^## DEC-" docs/decisiones.md | tail -n 8`, `python --version`) el shell devolvió literalmente `{"error":{"type":"permission.rejected","message":"Permission denied: shell"}}`; la contingencia con `python -c`, lectura de archivos y comandos simples por separado permitió completar el recálculo, la validación y la regeneración. Consta en DEC-211.
