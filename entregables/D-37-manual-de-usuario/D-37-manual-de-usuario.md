# D-37 — Manual de usuario

| Campo | Valor |
| --- | --- |
| **Estado** | Completado (terminado) · JSON: `hecho` |
| Bloque | 3 · Entregables técnicos |
| Momento | Final |
| Nivel en la cadena | 1 |
| Responsable (plan de acción) | Sebastian Alejandro Alegria Quispe |
| Depende de | D-35, D-36 |
| Desbloquea a | — |
| ¿Dependencias cerradas? | Sí |
| Carpeta del documento | `entregables/D-37-manual-de-usuario/` |

## Nota del plan de acción

Depende de D-35 y D-36 (ambos hechos); el borrador por rol se mantiene y el saneamiento de demo sigue remitido a D-63. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md, fila 23): el manual describe la interfaz real de los dos fronts (rutas admin /login, /, /catalogo, /citas, /citas/nueva, /usuarios; portal /, /productos, /productos/:categoria, /productos/detalle/:id, /servicios, /locales, /delivery, /negocio, /pago, /citas, /login, /register, /mapsite, /users), roles admin/asesor/cliente, estados Pendiente/Aprobada/Realizada/Cancelada y el chat/asistente (burbuja del portal con historial y feedback; chatbot del panel en el Dashboard con historial local; 8 operaciones de chat, respuesta de cinco campos, rate limit 20/min y 300/día→429, escalamiento, analytics solo ADMIN), con E-03 vigente y HU-44/HU-45 reauditadas; conserva las 10 capturas P-01…P-10 del depósito 2026-12-10 declaradas versión previa no recapturada contra los HEADs finales (sin imágenes nuevas ni editadas; copia saneada de usuarios intacta y saneamiento remitido a D-63) y los datos demo @servitec.pe sin difuminar; el monorepo legado (33a17d8fdd0e31fd5b47170ec436b8665210bcb3) y el pin histórico quedan solo como procedencia histórica.

## Qué debe contener

Recorrido por rol con capturas reales del sistema.

## Dónde está hoy

Manual de usuario actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec main @ 163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main @ da7b5c28b94abc8a0e9afc4c48490ad95babf544 y Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152; docs/repos-finales.md, fila 23 de la cola) y depositado en D-37-manual-usuario.md: recorrido por rol (cliente, asesor y administrador) con la interfaz real de los dos fronts (rutas de lectura de código: admin /login, /, /catalogo, /citas, /citas/nueva, /usuarios; portal /, /productos, /productos/:categoria, /productos/detalle/:id, /servicios, /locales, /delivery, /negocio, /pago, /citas, /login, /register, /mapsite, /users), roles admin/asesor/cliente, estados Pendiente/Aprobada/Realizada/Cancelada y chat/asistente (burbuja en el portal con historial y feedback útil/no útil; chatbot del panel en el Dashboard con historial en localStorage; 8 operaciones de chat, respuesta de cinco campos, rate limit 20/min y 300/día→429, escalamiento y analytics solo ADMIN sin consumidor en los fronts; E-03 vigente, HU-44 hecha en código con observación y HU-45 parcial; DeepSeek + respaldo local sin Watson ni Gemini, solo comentario obsoleto en Chatbot.jsx:150); las 10 capturas P-01…P-10 reutilizadas de D-35 en _evidencias/ con prefijo D-37 (9 copias byte-idénticas y 1 copia saneada de usuarios) se declaran del depósito histórico 2026-12-10, versión previa no recapturada contra los HEADs finales, sin imágenes nuevas ni editadas y con datos demo @servitec.pe sin difuminar; manifiesto actualizado en _fuentes/D-37-manifiesto-capturas.md con §§4–5 (auditoría, correspondencia de rutas, hashes, validación y no ejecución); 32 operaciones de D-34; sin pruebas ni ejecución en vivo; monorepo legado y pin 33a17d8fdd0e31fd5b47170ec436b8665210bcb3 solo como procedencia histórica.

## Qué falta para cerrarlo

Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/D-37-manual-de-usuario/`), con un nombre que repita el identificador
(ej. `D-37-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

- [D-35 — Prototipos de interfaz](../D-35-prototipos-de-interfaz/D-35-prototipos-de-interfaz.md) — **Completado (terminado)** · JSON: `hecho`
- [D-36 — Aplicación desarrollada](../D-36-aplicacion-desarrollada/D-36-aplicacion-desarrollada.md) — **Completado (terminado)** · JSON: `hecho`

## Qué desbloquea al cerrarse

- Ningún entregable depende directamente de este (eslabón final de su cadena).

## Checklist de cierre

- [x] Sin trabajo pendiente declarado en el JSON; solo verificación.
- [x] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `entregables/D-37-manual-de-usuario/`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
