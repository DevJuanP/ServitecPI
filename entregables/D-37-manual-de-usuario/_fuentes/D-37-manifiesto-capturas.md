# D-37 — Manifiesto de capturas (copia y saneamiento)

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
