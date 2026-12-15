# -*- coding: utf-8 -*-
"""Genera las fichas .md de entregables/ desde ../data-entregables.json.

Una carpeta por entregable (``D-xx-<slug>/``) con un ``.md`` homónimo que
dice qué debe contener, su estado, de qué depende y a qué desbloquea,
más un ``README.md`` índice. Las dependencias inversas («desbloquea a»)
se calculan invirtiendo ``dependeDe``.

Uso (desde cualquier carpeta):
    python entregables/generar-entregables.py

La fuente de verdad sigue siendo ``data-entregables.json`` (regla
«JSON primero» del README): si cambia un estado, se edita el JSON y se
regenera. Los responsables y las NOTAS salen de ``plan-de-accion.md``.
"""
import json
import shutil
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent          # ServitecPI/entregables/
RAIZ = AQUI.parent                              # ServitecPI/
DATA = json.load(open(RAIZ / "data-entregables.json", encoding="utf-8"))
POR_ID = {d["id"]: d for d in DATA}

# Bloques: mismos nombres que build.py / README.
BLOQUES = {
    0: "Gestión del proyecto",
    1: "Informe formal",
    2: "Artefactos Scrum",
    3: "Entregables técnicos",
    4: "Watson Assistant (asistente IA)",
    5: "Exposición",
    6: "Entrega final",
}

# Estado del JSON -> lectura para el equipo.
ESTADO = {
    "hecho":   ("Completado (terminado)", "hecho"),
    "parcial": ("Iniciado (parcial)", "parcial"),
    "falta":   ("Pendiente (no iniciado)", "falta"),
}

# Carriles de plan-de-accion.md (2026-12-09). Los `hecho` no tienen carril:
# solo requieren verificación.
RESPONSABLE = {
    "D-01": "Oscar Eduardo Carrillo Bautista",
    "D-02": "Oscar Eduardo Carrillo Bautista",
    "D-03": "Oscar Eduardo Carrillo Bautista",
    "D-04": "Oscar Eduardo Carrillo Bautista",
    "D-10": "Oscar Eduardo Carrillo Bautista",
    "D-13": "Oscar Eduardo Carrillo Bautista",
    "D-70": "Oscar Eduardo Carrillo Bautista",
    "D-72": "Oscar Eduardo Carrillo Bautista",
    "D-60": "Oscar Eduardo Carrillo Bautista (titular)",
    "D-61": "Oscar Eduardo Carrillo Bautista (titular)",
    "D-71": "Oscar Eduardo Carrillo Bautista (titular)",
    "D-20": "Sebastian Francisco Egusquiza Jimenez",
    "D-21": "Sebastian Francisco Egusquiza Jimenez",
    "D-22": "Sebastian Francisco Egusquiza Jimenez",
    "D-23": "Sebastian Francisco Egusquiza Jimenez",
    "D-24": "Sebastian Francisco Egusquiza Jimenez",
    "D-25": "Sebastian Francisco Egusquiza Jimenez",
    "D-26": "Sebastian Francisco Egusquiza Jimenez",
    "D-27": "Sebastian Francisco Egusquiza Jimenez",
    "D-28": "Sebastian Francisco Egusquiza Jimenez",
    "D-39": "Sebastian Francisco Egusquiza Jimenez (titular, con Juan Alonso Esteban Pajuelo Chipana)",
    "D-64": "Sebastian Francisco Egusquiza Jimenez",
    "D-31": "Juan Alonso Esteban Pajuelo Chipana",
    "D-32": "Juan Alonso Esteban Pajuelo Chipana",
    "D-33": "Juan Alonso Esteban Pajuelo Chipana",
    "D-34": "Juan Alonso Esteban Pajuelo Chipana",
    "D-41": "Juan Alonso Esteban Pajuelo Chipana",
    "D-42": "Juan Alonso Esteban Pajuelo Chipana",
    "D-37": "Sebastian Alejandro Alegria Quispe",
    "D-40": "Sebastian Alejandro Alegria Quispe (titular)",
    "D-62": "Sebastian Alejandro Alegria Quispe",
    "D-63": "Sebastian Alejandro Alegria Quispe",
    "D-50": "Yaxon Paul Calle Castillo",
    "D-51": "Yaxon Paul Calle Castillo (titular, con apoyo de Juan Alonso Esteban Pajuelo Chipana)",
    "D-52": "Yaxon Paul Calle Castillo",
    "D-53": "Yaxon Paul Calle Castillo",
    "D-54": "Yaxon Paul Calle Castillo",
}

# Decisiones/correcciones de plan-de-accion.md que el JSON aún no refleja.
NOTAS = {
    "D-01": "Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md, fila 20): §5 corregido para referenciar los tres repos en rama main, React 19 + Vite 7/8, Spring Boot 4.1.0 con java.version=17 en pom.xml y Dockerfile con Java 21, PostgreSQL sin versión verificable en los repos y Flyway V1–V5 con chat_messages creada por Hibernate; el monorepo legado SERVITEC-Monorepo queda solo como procedencia histórica; §§1–4 y 6 y fecha original se conservan sin cambios.",
    "D-10": "Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec main@163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main@da7b5c28b94abc8a0e9afc4c48490ad95babf544 y Servitec-api main@8366a31d1f2f7a724b063dafbe0a296d41fbe152; docs/repos-finales.md, fila 26): arquitectura en tres repos (Fron-Servitec React 19+Vite 7, Servitec-admin-front React 19+Vite 8, Servitec-api Spring Boot 4.1.0 con java.version=17 y Dockerfile Java 21), 32 operaciones en 6 controladores con chat de 8 operaciones, respuesta de cinco campos, rate limit 20/min y 300/día→429, feedback, escalamiento y analytics solo ADMIN; V1–V5 + R__01–R__04 y chat_messages creada por Hibernate (10 tablas/57 campos; perfil test validate); D-40 3.ª pasada 0/7 bloqueada por autenticación PostgreSQL (DEC-184) y suite de 17 métodos/4 clases no ejecutada; D-20 reauditado (44 hechas/1 parcial; HU-44 con observación E-03 vigente, HU-45 parcial) y D-27 con 111/106/109/0; D-41 CI no instalado; D-42 12 riesgos RS-01…RS-12; capturas P-01…P-10 y extracción DOCX conservadas como procedencia histórica; D-53 0 capturas del bot/0 video y tools/chat-eval 7 casos no ejecutado; monorepo legado solo como procedencia histórica; sin pruebas verdes, despliegue, API viva ni secretos transcritos.",
    "D-11": "Cerrado por decisión del equipo (2026-12-09): el SEPTE queda tal como está.",
    "D-13": "Se puede adelantar el borrador (bibliografía APA 7) sin esperar a D-40; el cierre formal sí depende de D-40. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md): conclusiones C1–C3 y recomendaciones R1–R3 corregidas al estado real (32 operaciones; chat con rate limit 20/min y 300/día→429 solo en /api/chat/mensaje; chat_messages creada por Hibernate y V5 solo ALTER TABLE; suite de 17 métodos/4 clases no ejecutada; D-40 0/7 bloqueado; CI ausente en los tres repos); monorepo legado solo como procedencia histórica.",
    "D-21": "Los «4 sprints × 2 semanas» son la planificación documentada: la evidencia en Trello se produce condensada en los días previos a la entrega, sprint a sprint.",
    "D-22": "El tablero Trello ya fue creado (2026-12-09): https://trello.com/b/3WLNFOm8/servitec-proyecto-integrador-02423 — listas Product Backlog → DoR – Listo para Sprint → Sprint en curso → En revisión (Review) → Terminado (DoD). El JSON («No existe tablero») quedó desactualizado en ese punto; falta poblarlo sprint a sprint.",
    "D-23": "Las tarjetas de los 4 sprints se precargan juntas en la Fase 2; moverlas sprint a sprint después es trabajo mecánico (la cadena D-22→D-25 no se puede paralelizar).",
    "D-26": "Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md, fila 21): DR5 y §9 remiten a D-34 con 32 operaciones y contrato real de chat; §9 y §12 actualizadas a D-39 hecho (matriz HU↔caso y criterios de salida definidos; suite real de 17 métodos en 4 clases no ejecutada), D-40 hecho (3.ª pasada 2026-12-15 bloqueada 0/7 por autenticación PostgreSQL; perfil test validate frente a chat_messages fuera de Flyway), D-42 actualizado (12 riesgos RS-01…RS-12 con residuales abiertos, sin conformidad), D-38 actualizado a tres repos y D-20/D-27 reauditados; excepciones HU-44 (hecha en código con observación; E-03 vigente) y HU-45 (parcial) intactas; sin operaciones Trello ni pruebas ejecutadas; monorepo legado solo como procedencia histórica.",
    "D-27": "Los borradores por sprint se preparan en la Fase 2; el cierre formal es al terminar el cuarto sprint (D-25). Actualizado 2026-12-15 por lectura de los repositorios finales y coherencia con D-20/D-39/D-40 (mismos conteos 111/106/109/0; sin operaciones Trello ni pruebas ejecutadas; detalle en D-27-informes-de-avance.xlsx y _fuentes/).",
    "D-28": "Ídem D-27: las actas/capturas por sprint se preparan en la Fase 2 y se cierran formalmente tras D-25.",
    "D-34": "Sebastian A. apoya a Juan: los 6 controladores REST (32 operaciones) existen en el repositorio final Servitec-api; la nota anterior sobre los 5 controladores y el monorepo queda como procedencia histórica.",
    "D-35": "Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md, fila 22): las 10 capturas P-01…P-10 (assets/servitec 02–11, copias byte-idénticas en _evidencias/) se conservan sin editar ni recapturar y se declaran del depósito histórico 2026-12-10, correspondientes a una versión previa no verificada contra los HEADs finales; el documento y el manifiesto añaden la correspondencia de rutas en el código final (admin /login, /, /catalogo, /citas, /usuarios; portal /productos, /citas, /locales, /delivery, /negocio), declaran las vistas sin captura (chat público y chatbot admin, /citas/nueva, login/registro de cliente y demás), mantienen la cobertura parcial de estados y las salvedades de P-05/D-63 y datos demo sin difuminar; sin capturas nuevas ni imágenes modificadas; hashes del manifiesto conservados y verificados/recalculados según ejecución.",
    "D-36": "Actualizado 2026-12-15: la aplicación se identifica en tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api), rama main, un commit cada uno; el monorepo DevJuanP/SERVITEC-Monorepo y la rama feat/paul-cambios citados en la nota anterior quedan como procedencia histórica.",
    "D-37": "Depende de D-35 y D-36 (ambos hechos); el borrador por rol se mantiene y el saneamiento de demo sigue remitido a D-63. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md, fila 23): el manual describe la interfaz real de los dos fronts (rutas admin /login, /, /catalogo, /citas, /citas/nueva, /usuarios; portal /, /productos, /productos/:categoria, /productos/detalle/:id, /servicios, /locales, /delivery, /negocio, /pago, /citas, /login, /register, /mapsite, /users), roles admin/asesor/cliente, estados Pendiente/Aprobada/Realizada/Cancelada y el chat/asistente (burbuja del portal con historial y feedback; chatbot del panel en el Dashboard con historial local; 8 operaciones de chat, respuesta de cinco campos, rate limit 20/min y 300/día→429, escalamiento, analytics solo ADMIN), con E-03 vigente y HU-44/HU-45 reauditadas; conserva las 10 capturas P-01…P-10 del depósito 2026-12-10 declaradas versión previa no recapturada contra los HEADs finales (sin imágenes nuevas ni editadas; copia saneada de usuarios intacta y saneamiento remitido a D-63) y los datos demo @servitec.pe sin difuminar; el monorepo legado (33a17d8fdd0e31fd5b47170ec436b8665210bcb3) y el pin histórico quedan solo como procedencia histórica.",
    "D-39": "Sebastian F. es el titular y Juan aporta los casos técnicos (matriz de trazabilidad HU↔caso). Actualizado 2026-12-15 contra los tres repositorios finales (Servitec-api: 32 operaciones; suite real de 17 métodos en 4 clases, no ejecutada en la auditoría; sin resultados afirmados; monorepo legado solo como procedencia histórica).",
    "D-40": "Sebastian A. ejecuta los casos P01–P07 con evidencia; Juan corrige los defectos que aparezcan. Actualizado 2026-12-15 contra el repositorio final Servitec-api (main@8366a31d1f2f7a724b063dafbe0a296d41fbe152; suite real de 17 métodos en 4 clases; sin pruebas afirmadas en verde sin salida): el intento de corrida se registra con su resultado literal; monorepo legado (feat/paul-cambios 824491c8…) solo como procedencia histórica de las pasadas 2026-12-10.",
    "D-42": "No está bloqueado (depende solo de D-30, ya hecho): tarea flexible para absorber esperas. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md): controles y matriz de seguridad actualizados al chat (rate limit 429, analytics ADMIN, feedback, escalamiento, DeepSeek) y a 12 riesgos RS-01…RS-12; monorepo legado solo como procedencia histórica.",
    "D-50": "Decisión IA (2026-12-09): no se usará IBM Watson (servicio de pago). Yaxon configura un proveedor de IA por créditos; D-50 debe documentar esa equivalencia (el nombre «Watson» se conserva solo por la rúbrica). Actualización 2026-12-15: D-50 alineado con los tres repositorios finales (Servitec-api main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152): chat con 8 operaciones (25-32), contrato de cinco campos (respuesta, recomendaciones, proveedor, mensajeId, usuarioId), rate limit 20/min y 300/día (429), feedback, escalamiento, analytics solo ADMIN, persistencia chat_messages por Hibernate más V5__chat_feedback.sql y E-03 vigente; sin Watson ni Gemini como estado actual.",
    "D-51": "Yaxon es el titular, con apoyo de Juan: endpoint de recomendación conectado al chat, trabajando con datos del catálogo. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md): mapa real front/admin (chatBot.jsx con mensaje, historial y feedback; Chatbot.jsx solo mensaje y localStorage), 8 operaciones de chat (25-32), respuesta de cinco campos con mensajeId, rate limit 20/min y 300/día (429 solo en /mensaje), E-03 vigente y persistencia chat_messages por Hibernate con V5 solo ALTER TABLE IF EXISTS; monorepo legado solo como procedencia histórica.",
    "D-52": "Por la decisión IA, este entregable pasa a ser el «JSON de configuración del asistente exportado» (intenciones/prompt del proveedor elegido), no un skill exportado de Watson. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md): DeepSeek + respaldo local (DEEPSEEK_API_KEY/MODEL/URL), 8 operaciones de chat (25-32), respuesta de cinco campos, feedback, escalamiento, rate limit 20/min y 300/día (429), historial y persistencia chat_messages por Hibernate con V5__chat_feedback.sql, E-03 vigente y HU-44/HU-45 reauditadas; sin Watson ni Gemini como estado actual.",
    "D-53": "Forma parte de la segunda cadena a vigilar: D-50 → D-51 → D-53 → D-60. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md): índice honesto sin capturas ni video nuevos, con guion/recreación de un solo hilo (turnos 0–6, no observado) y procedimiento actualizado a los tres pins; chat final de 8 operaciones (25–32), respuesta de cinco campos, rate limit 20/min y 300/día→429 solo en POST /api/chat/mensaje, feedback, escalamiento, analytics solo ADMIN, chat_messages creada por Hibernate y V5 solo ALTER TABLE IF EXISTS (perfil test validate; D-40 0/7 bloqueado por autenticación PostgreSQL, DEC-184), DeepSeek + respaldo local sin Watson ni Gemini; tools/chat-eval de 7 casos con URL Render no verificada y no ejecutado; suite de 17 métodos/4 clases no ejecutada; E-03 vigente y HU-44 hecha en código con observación / HU-45 parcial (D-20 reauditado); monorepo legado solo como procedencia histórica.",
    "D-54": "Por la decisión IA, el guion se mantiene en Markdown con manifiesto en _fuentes/ (no es suite ejecutable). Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md): diez diálogos de diseño G-01..G-10 conservados con resultado esperado y conducta actual verificada por lectura, más seis casos nuevos G-11..G-16 (escalamiento op. 26 y por texto, feedback op. 27 con validaciones, rate limit 20/min y 300/día→429 solo en /api/chat/mensaje, analytics op. 28 solo ADMIN, historial persistente ops. 29–32 con chat_messages creada por Hibernate y V5 solo ALTER TABLE IF EXISTS, proveedor local vs DeepSeek sin Watson ni Gemini); E-03 vigente (HU-44 hecha en código con observación; HU-45 parcial, D-20 reauditado); suite de 17 métodos/4 clases no ejecutada y D-40 0/7 bloqueado por autenticación PostgreSQL (DEC-184); monorepo legado solo como procedencia histórica; sin diálogos ejecutados ni capturas.",
    "D-61": "Los tramos se reparten entre los **5** integrantes (corrige el «cuatro integrantes» del JSON; prevalece la lista del equipo de 5).",
    "D-62": "Depende de D-36 y D-63 (ambos hechos); D-62 es guion de respaldo sin video y D-64 lo usa. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md §1, fila 25): guion de 13 planos + título/cierre (10:00/versión corta 8:00) con rutas y etiquetas del código final (portal /, /productos, /productos/:categoria, /productos/detalle/:id, /citas, /locales, /delivery, /negocio; panel /login, /, /catalogo, /citas, /citas/nueva, /usuarios), roles admin/asesor/cliente, estados Pendiente/Aprobada/Realizada/Cancelada, chat público flotante con historial y feedback/chatbot del panel en Dashboard, 8 operaciones de chat (25-32) con respuesta de cinco campos, rate limit 20/min y 300/día→429, chat_messages creada por Hibernate con V5 solo ALTER TABLE IF EXISTS (perfil test validate; D-40 3.ª pasada 0/7 por autenticación PostgreSQL DEC-184); conserva las capturas P-01…P-10 del depósito histórico 2026-12-10 declaradas versión previa sin copiar ni recapturar; SQL D-63 no ejecutado; E-03 vigente (HU-44 hecha en código con observación; HU-45 parcial; D-20 reauditado); sin video, capturas ni grabación afirmados; monorepo legado solo como procedencia histórica.",
    "D-63": "Criterio corregido tras revisar las capturas reales: los datos demo (@servitec.pe, credencial demo del login) se mantienen visibles a propósito para exponer el sistema. Solo se retiran el Gmail personal real que aparece en 04-usuarios-roles.png y los registros basura de la agenda. Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec, Servitec-admin-front y Servitec-api; docs/repos-finales.md, fila 24): el relato y el manifiesto describen la fuente actual Servitec-api (main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152), Flyway V1–V5 + R__01–R__04 con seeds confirmados sin cambios y chat_messages creada por Hibernate (10 tablas/57 campos; V5 solo ALTER TABLE IF EXISTS); el SQL autoral conserva su cuerpo y solo actualiza la cabecera (monorepo legado solo como procedencia histórica); la captura P-05 se declara histórica sin recapturar y el saneamiento en BD sigue remitido al carril backend, sin afirmar ejecución, demo en vivo ni capturas nuevas; datos demo sin difuminar y sin transcribir contraseña ni correo personal.",
    "D-70": "Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec main@163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main@da7b5c28b94abc8a0e9afc4c48490ad95babf544, Servitec-api main@8366a31d1f2f7a724b063dafbe0a296d41fbe152; docs/repos-finales.md, fila 27): fuente MD reconstruida desde D-10 actualizado y regeneración real de DOCX (python-docx 1.2.0) y PDF (reportlab 5.1.0) con manifiesto §9 y hashes recalculados; estado actual en tres repos, 32 operaciones/6 controladores y 8 de chat, respuesta de cinco campos, rate limit 20/min y 300/día→429, V1–V5 + R__01–R__04, chat_messages creada por Hibernate (10 tablas/57 campos; perfil test validate), suite 17 métodos/4 clases no ejecutada, D-40 3.ª pasada 0/7 por autenticación PostgreSQL (DEC-184), D-42 12 riesgos RS-01…RS-12, D-41 CI no instalado en tres repos, D-20 reauditado (44 hechas/1 parcial; HU-44 con observación E-03 vigente, HU-45 parcial) y D-27 con 111/106/109/0, D-53 0 capturas bot/0 video, D-62 guion sin video, D-63 SQL no ejecutado, D-35/D-37 capturas históricas 2026-12-10 y D-30 figuras SVG vigentes; monorepo legado solo como procedencia histórica; sin pruebas verdes, despliegue, API viva ni secretos transcritos.",
    "D-71": "Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec main@163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main@da7b5c28b94abc8a0e9afc4c48490ad95babf544 y Servitec-api main@8366a31d1f2f7a724b063dafbe0a296d41fbe152; docs/repos-finales.md, fila 29): zip regenerado con el D-70 actualizado (MD 81 633 B, DOCX 3 220 729 B y PDF 3 294 433 B; 7 figuras y 10 tablas), snapshots de los tres repos en sus HEADs congelados (Fron-Servitec 84 tracked→82 archivos + PIN.txt; Servitec-admin-front 58→56 + PIN.txt; Servitec-api 109→109 + PIN.txt), 4 .env* de fronts excluidos, secretos redactados en la copia solo por archivo/patrón/conteo sin valores y seeds R__01–R__04 verbatim por diseño demo (@servitec.pe sin difuminar); D-60 PPTX y D-61 guion vigentes incluidos con salvedad de que quedan fuera de la cola y se regenerarán al rehacer la presentación; manifiesto §8 con inventario/hashes y §§1–7 históricas; monorepo legado solo como procedencia histórica; sin pruebas, capturas, video, despliegue ni secretos afirmados.",
    "D-72": "Actualizado 2026-12-15 contra los tres repositorios finales (Fron-Servitec main@163cf4e9d0d055ffaa932dc70186d17554291760, Servitec-admin-front main@da7b5c28b94abc8a0e9afc4c48490ad95babf544, Servitec-api main@8366a31d1f2f7a724b063dafbe0a296d41fbe152; docs/repos-finales.md, fila 28) y coherente con D-70 actualizado (7 figuras: Figura 1 SVG vigente D-30 enlazado, Figura 2 PNG histórico del monorepo, Figuras 3–7 capturas históricas D-37 2026-12-10; 10 tablas): numeración correlativa Anexo 1–18 intacta, tablas aparte A–D con líneas actuales de D-70 (364-377/379-392/394-437/439-451) y Figuras 1–7 sin renumerar, D-33 con 9 SQL V1–V5, D-40 con 9 txt (3.ª pasada 0/7), D-54 con 16 casos G-01..G-16; zip D-71 aún con el depósito histórico 2026-12-10 (su regeneración es la fila 29); monorepo legado solo como procedencia histórica; sin pruebas verdes, despliegue, API viva ni secretos transcritos.",
}

RUTA_CRITICA = ["D-11", "D-12", "D-20", "D-39", "D-40", "D-13",
                "D-10", "D-70", "D-60", "D-61", "D-64"]


def carpeta(d):
    """Nombre de carpeta del entregable: basename de `destino` en el JSON."""
    return d["destino"].strip("/").rsplit("/", 1)[-1]


def enlace(i):
    """Enlace markdown desde una ficha hermana (../<carpeta>/<carpeta>.md)."""
    c = carpeta(POR_ID[i])
    return f"[{i} — {POR_ID[i]['nombre']}](../{c}/{c}.md)"


def enlace_indice(i):
    c = carpeta(POR_ID[i])
    return f"[{i}]({c}/{c}.md)"


def etiqueta_estado(estado):
    texto, clave = ESTADO[estado]
    return f"**{texto}** · JSON: `{clave}`"


# Dependencias inversas: a quién desbloquea cada entregable.
DESBLOQUEA = {i: [] for i in POR_ID}
for d in DATA:                      # orden del JSON = orden de ids
    for dep in d.get("dependeDe", []):
        DESBLOQUEA[dep].append(d["id"])


def nivel(i, memo={}):
    if i in memo:
        return memo[i]
    deps = POR_ID[i].get("dependeDe", [])
    memo[i] = 0 if not deps else 1 + max(nivel(x, memo) for x in deps)
    return memo[i]


def deps_cerradas(d):
    """True si no depende de nadie o todas sus dependencias están `hecho`."""
    return all(POR_ID[x]["estado"] == "hecho" for x in d.get("dependeDe", []))


def ficha(d):
    i = d["id"]
    deps = d.get("dependeDe", [])
    desbloquea = DESBLOQUEA[i]
    texto_estado, clave = ESTADO[d["estado"]]
    cerrado = "Sí" if deps_cerradas(d) else "No — faltan: " + ", ".join(
        x for x in deps if POR_ID[x]["estado"] != "hecho")

    if deps:
        lista_deps = "\n".join(
            f"- {enlace(x)} — {etiqueta_estado(POR_ID[x]['estado'])}" for x in deps)
    else:
        lista_deps = "- Ninguna. Es una **raíz**: se puede empezar de inmediato."
    if desbloquea:
        lista_desb = "\n".join(
            f"- {enlace(x)} — {etiqueta_estado(POR_ID[x]['estado'])}" for x in desbloquea)
    else:
        lista_desb = "- Ningún entregable depende directamente de este (eslabón final de su cadena)."

    falta = d.get("falta", "").strip()
    if falta:
        item_falta = f"- [{'x' if d['estado'] == 'hecho' else ' '}] {falta}"
    else:
        item_falta = "- [x] Sin trabajo pendiente declarado en el JSON; solo verificación."

    nota = NOTAS.get(i)
    bloque_nota = f"\n## Nota del plan de acción\n\n{nota}\n" if nota else ""
    critica = "> **Ruta crítica** del proyecto (D-11 → D-12 → D-20 → D-39 → D-40 → D-13 → D-10 → D-70 → D-60 → D-61 → D-64).\n\n" if i in RUTA_CRITICA else ""

    return f"""# {i} — {d['nombre']}

{critica}| Campo | Valor |
| --- | --- |
| **Estado** | {texto_estado} · JSON: `{clave}` |
| Bloque | {d['bloque']} · {BLOQUES[d['bloque']]} |
| Momento | {d['momento']} |
| Nivel en la cadena | {nivel(i)} |
| Responsable (plan de acción) | {RESPONSABLE.get(i, '— (cerrado; solo verificación)')} |
| Depende de | {', '.join(deps) if deps else '— (raíz)'} |
| Desbloquea a | {', '.join(desbloquea) if desbloquea else '—'} |
| ¿Dependencias cerradas? | {cerrado} |
| Carpeta del documento | `{d['destino']}` |
{bloque_nota}
## Qué debe contener

{d['contenido']}

## Dónde está hoy

{d['donde'] if d.get('donde') else '—'}

## Qué falta para cerrarlo

{falta if falta else 'Nada. No requiere trabajo adicional; solo verificar que el archivo esté en esta misma carpeta.'}

## Archivos de trabajo

El documento real y los datos/evidencia que necesita van en **esta misma carpeta**
(`entregables/{carpeta(d)}/`), con un nombre que repita el identificador
(ej. `{i}-product-backlog.xlsx` si fuera el D-20). Si reúne insumos y evidencias de distinto
tipo, se crean aquí las subcarpetas `_fuentes/` (insumos) y `_evidencias/` (capturas/resultados).
Esta ficha `.md` es solo seguimiento: se regenera desde el JSON, no se edita a mano.

## De qué depende

{lista_deps}

## Qué desbloquea al cerrarse

{lista_desb}

## Checklist de cierre

{item_falta}
- [{'x' if d['estado'] == 'hecho' else ' '}] Dependencias directas en estado `hecho` (o borrador adelantado, si el plan lo permite).
- [ ] Archivo final depositado en `{d['destino']}`.
- [ ] Revisión cruzada por alguien que no lo redactó.
- [ ] Estado actualizado en `../data-entregables.json` y fichas regeneradas (`python entregables/generar-entregables.py`).

---
← Volver al [índice de entregables](../README.md) · Fuente de verdad: `../data-entregables.json`
"""


def indice():
    tot = Counter(d["estado"] for d in DATA)
    raices = [d["id"] for d in DATA if not d.get("dependeDe")]
    raices_abiertas = [i for i in raices if POR_ID[i]["estado"] != "hecho"]
    criticos = sorted(((i, len(v)) for i, v in DESBLOQUEA.items() if v),
                      key=lambda x: (-x[1], x[0]))[:6]

    filas = []
    for d in DATA:
        deps = ", ".join(enlace_indice(x) for x in d.get("dependeDe", [])) or "— (raíz)"
        desb = ", ".join(enlace_indice(x) for x in DESBLOQUEA[d["id"]]) or "—"
        filas.append(
            f"| {enlace_indice(d['id'])} | {d['nombre']} | {ESTADO[d['estado']][0]} | "
            f"{d['bloque']} · {BLOQUES[d['bloque']]} | {d['momento']} | {deps} | {desb} |")

    return f"""# Entregables — ServitecPI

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
| Completado (`hecho`) | {tot['hecho']} |
| Iniciado (`parcial`) | {tot['parcial']} |
| Pendiente (`falta`) | {tot['falta']} |
| **Total** | **{len(DATA)}** |

- **Raíces** (sin dependencias, atacables de inmediato): {', '.join(f'[{i}]({carpeta(POR_ID[i])}/{carpeta(POR_ID[i])}.md)' for i in raices)}
- **Raíces aún no cerradas** — conviene cerrarlas primero porque desbloquean el resto: {', '.join(raices_abiertas) if raices_abiertas else 'ninguna'}
- **Ruta crítica** (11 eslabones, fija el plazo mínimo): {' → '.join(RUTA_CRITICA)}
- **Los que más desbloquean**: {'; '.join(f'{i} ({n})' for i, n in criticos)}

## Los {len(DATA)} entregables

| ID | Entregable | Estado | Bloque | Momento | Depende de | Desbloquea a |
| --- | --- | --- | --- | --- | --- | --- |
{chr(10).join(filas)}

## Cómo actualizar

1. Se deposita el documento y/o sus datos en la carpeta del entregable (`entregables/<id>/`,
   nombre con el identificador; subcarpetas `_fuentes/`/`_evidencias/` si hacen falta).
2. Se edita el estado (y lo que falte) en `../data-entregables.json` — nunca a mano en estas fichas.
3. Se regenera: `python entregables/generar-entregables.py` (desde la raíz de `ServitecPI/`).
4. Se regenera también el inventario HTML: `python build.py`.

Un entregable solo pasa a `hecho` cuando su archivo final está en su carpeta
`entregables/<id>/` (ver «Carpeta del documento» en cada ficha).
"""


def main():
    validas = set()
    for d in DATA:
        c = carpeta(d)
        validas.add(c)
        destino = AQUI / c
        destino.mkdir(parents=True, exist_ok=True)
        (destino / f"{c}.md").write_text(ficha(d), encoding="utf-8")

    # Limpieza: carpetas de entregables que ya no están en el JSON.
    for sub in AQUI.iterdir():
        if sub.is_dir() and sub.name.startswith("D-") and sub.name not in validas:
            shutil.rmtree(sub)
            print(f"Eliminada carpeta obsoleta: {sub.name}")

    (AQUI / "README.md").write_text(indice(), encoding="utf-8")
    tot = Counter(d["estado"] for d in DATA)
    print(f"OK: {len(DATA)} fichas + README.md "
          f"({tot['hecho']} completados, {tot['parcial']} iniciados, {tot['falta']} pendientes)")


if __name__ == "__main__":
    main()
