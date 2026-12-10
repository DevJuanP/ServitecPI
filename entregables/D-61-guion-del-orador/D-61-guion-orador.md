# D-61 — Guión del orador

Guion para ensayar en D-64: texto a decir en frases orales completas para las 15 láminas de D-60, en 600 s repartidos entre los 5 integrantes según sus carriles de trabajo. Es una propuesta de reparto para ensayar, no un acuerdo constatado ni un ensayo realizado: ningún tiempo real se afirma aquí; la medición con cronómetro corresponde a D-64. El ritmo de planificación es 130 palabras por minuto, con cautelas intactas: no se afirma bot ni demo en vivo, no existe video del recorrido y ninguna meta consta medida. Cada bloque cita su fuente en nota al pie; el detalle de conteos y barridos vive en `_fuentes/D-61-manifiesto-fuentes-inventario.md`.

**Equipo literal (D-70, línea 11):** Juan Alonso Esteban Pajuelo Chipana · Oscar Eduardo Carrillo Bautista · Yaxon Paul Calle Castillo · Sebastian Francisco Egusquiza Jimenez · Sebastian Alejandro Alegria Quispe

### S1 — SERVITEC — Plataforma web de comercio y asesoría técnica

- **Responsable:** Oscar Eduardo Carrillo Bautista · **Tiempo:** 20 s · **Inicio acum.:** 0:00 · **Presupuesto:** ~43 palabras

**Texto a decir:** Buenas tardes. Somos el equipo de cinco integrantes del curso. Presentamos SERVITEC, una plataforma web de comercio y asesoría técnica. Sustentaremos el problema, la propuesta y el estado real, con sus cautelas.

**Transición:** «Partimos del problema de gestión que origina el proyecto.»

**Cautela:** saludo y presentación del equipo de 5; sin afirmar roles de exposición ya acordados.

> Fuente: D-70 portada (líneas 3-17, equipo línea 11); D-60 manifiesto §3, lámina 1.

### S2 — Problema: atención fragmentada, sin repositorio central

- **Responsable:** Oscar Eduardo Carrillo Bautista · **Tiempo:** 50 s · **Inicio acum.:** 0:20 · **Presupuesto:** ~108 palabras

**Texto a decir:** La atención técnica se apoyaba en mensajería instantánea y en hojas de cálculo aisladas. No había un repositorio central de citas, de catálogo ni de historial del cliente. Por eso no se podía reconstruir la secuencia de atención de cada caso. Tampoco se controlaba bien la disponibilidad real del inventario disponible. La experiencia del cliente resultaba inconsistente entre canales distintos. La línea base de 45 minutos de respuesta y 15 % de cancelación de citas es una hipótesis de trabajo. Esa línea base está sujeta a verificación, no es una medición cerrada.

**Transición:** «Frente a esa fragmentación, la propuesta centraliza tres funciones.»

**Cautela:** la línea base es hipótesis sujeta a verificación, no medición.

> Fuente: D-70 Introducción (líneas 65-75) y §1.1 (líneas 85-99); D-60 manifiesto §3, lámina 2.

### S3 — Propuesta: tres piezas integradas; alcance hasta prototipo en pruebas

- **Responsable:** Oscar Eduardo Carrillo Bautista · **Tiempo:** 40 s · **Inicio acum.:** 1:10 · **Presupuesto:** ~87 palabras

**Texto a decir:** Frente a esa fragmentación, proponemos tres piezas integradas en una sola plataforma web. La primera pieza registra y asigna las citas técnicas del cliente. La segunda muestra el catálogo por categorías y subcategorías, con fichas técnicas. La tercera administra los usuarios según sus roles de acceso correspondientes. El stack combina React con Vite, Spring Boot y PostgreSQL en tres capas. El alcance llega hasta un prototipo en pruebas, nada más que eso. No decimos sistema terminado ni en producción, porque el alcance no lo incluye.

**Transición:** «Esa propuesta se comprometió con objetivos medibles.»

**Cautela:** «hasta prototipo en pruebas»: no decir sistema terminado ni en producción.

> Fuente: D-70 §2.2 (líneas 156, 160) e Introducción (líneas 71-73); D-60 manifiesto §3, lámina 3.

### S4 — Objetivos SMART: metas a la semana 7, aún no medidas

- **Responsable:** Juan Alonso Esteban Pajuelo Chipana · **Tiempo:** 40 s · **Inicio acum.:** 1:50 · **Presupuesto:** ~87 palabras
- **[Pausa — cambio de orador]**

**Texto a decir:** Los objetivos se formularon como metas verificables, con indicadores y plazos definidos. El objetivo general apunta a un prototipo durante la semana 7 del periodo. El primer objetivo busca reducir el tiempo de registro y asignación de citas. El segundo busca ejecutar casos de prueba de funciones prioritarias con criterios explícitos. El tercer objetivo busca tiempos de respuesta cortos y una usabilidad aceptable para usuarios. Decimos con claridad: son metas a la semana 7, aún no medidas en esta corrida.

**Transición:** «Para cumplirlos se montó una arquitectura por capas.»

**Cautela:** decir «metas a la semana 7, aún no medidas»; prohibido afirmar cumplimiento. El contenido proviene de D-12/D-70 §2.1 (carril informe) y lo expone Juan como compromisos verificables del prototipo.

> Fuente: D-70 §2.1 (líneas 132-150); D-60 manifiesto §3, lámina 4.

### S5 — Arquitectura en tres capas: portal, panel y API

- **Responsable:** Juan Alonso Esteban Pajuelo Chipana · **Tiempo:** 50 s · **Inicio acum.:** 2:30 · **Presupuesto:** ~108 palabras

**Texto a decir:** La arquitectura se organiza en tres capas separadas por responsabilidades claras. La capa de presentación vive en el portal público para los clientes. La segunda capa vive en el panel de administración para el personal. La tercera capa es la API, construida con Spring Boot en el servidor. Debajo, la persistencia usa PostgreSQL y migraciones ordenadas del esquema. El flujo va del usuario a la interfaz, luego a la API REST. Después continúa hacia los servicios y llega finalmente a la base de datos. Seguridad y conectividad deben corroborarse con pruebas, no se dan por confirmadas.

**Transición:** «Sobre esa arquitectura viven los datos y el contrato API.»

**Señalamiento:** señalar en la figura las tres capas (Figura 1). · **Cautela:** infografía del monorepo (D-30/D-70 Fig. 1); no afirmar despliegue.

> Fuente: D-70 §2.5 (línea 182) y §3.1 (líneas 194-216); D-60 manifiesto §3-§4, lámina 5.

### S6 — Datos y API: 9 entidades y 29 operaciones

- **Responsable:** Juan Alonso Esteban Pajuelo Chipana · **Tiempo:** 40 s · **Inicio acum.:** 3:20 · **Presupuesto:** ~87 palabras

**Texto a decir:** Los datos se sostuvieron con 9 entidades principales en el modelo relacional. Las migraciones versionan el esquema de forma ordenada y repetible durante el desarrollo. El contrato de la API documenta 29 operaciones disponibles para la integración. Ese contrato permite separar el trabajo entre portal, panel y servicios del servidor. La cobertura de estados quedó parcial en la evidencia revisada del prototipo. No evidenciamos estados de error ni de carga con capturas suficientes todavía.

**Transición:** «El trabajo se planificó en backlog y cuatro sprints.»

**Cautela:** solo 9 entidades y 29 operaciones (D-70); sin inventar otras cifras.

> Fuente: D-70 §2.5 (líneas 183-185); D-60 manifiesto §3, lámina 6.

### S7 — Planificación: 45 historias / 111 puntos en 4 sprints

- **Responsable:** Sebastian Francisco Egusquiza Jimenez · **Tiempo:** 45 s · **Inicio acum.:** 4:00 · **Presupuesto:** ~98 palabras
- **[Pausa — cambio de orador]**

**Texto a decir:** La planificación comprometió 45 historias de usuario en total. Esas historias sumaron 111 puntos de trabajo estimado para el equipo del curso. El trabajo se repartió en 4 sprints de dos semanas relativas cada uno. La semana 7 de la fuente es un hito relativo dentro del cuarto sprint. No es un calendario ejecutado semana por semana en el tiempo real transcurrido. El ritmo de 27,75 puntos por sprint es una referencia supuesta del cálculo. Esa referencia sale de dividir entre cuatro, no es una velocidad observada.

**Transición:** «El estado auditado, con sus cautelas, es el siguiente.»

**Cautela:** 27,75 pts/sprint = referencia supuesta (111/4), no velocidad observada; «semana 7» como hito relativo de la fuente, no calendario ejecutado.

> Fuente: D-70 §2.3 (líneas 162-168) y §2.4 (líneas 170-176); D-60 manifiesto §3, lámina 7.

### S8 — Estado real: código 106/111, Done estricto 0

- **Responsable:** Sebastian Francisco Egusquiza Jimenez · **Tiempo:** 50 s · **Inicio acum.:** 4:45 · **Presupuesto:** ~108 palabras

**Texto a decir:** El estado auditado muestra 106 puntos de código sin excepción sobre 111 comprometidos. Esa cifra de código no significa historias cerradas ni incremento entregado. El Done estricto es 0, porque falta verificación por historia en cada caso. Decimos ambas cifras juntas, siempre, para no confundir avance con cierre verificado. El tablero registra 49 tarjetas en revisión y ninguna terminada en el corte. Las ceremonias constan como registro documental condensado de la inspección prevista. No afirmamos sesiones celebradas ni asistencias del curso que no consten en ese registro auditado todavía.

**Transición:** «El recorrido por rol se apoya en capturas estáticas.»

**Cautela:** decir ambas cifras juntas con su cautela; ceremonias como registro documental (D-28), no sesiones afirmadas.

> Fuente: D-70 §3.2 (líneas 218-236); D-60 manifiesto §3, lámina 8.

### S9 — Portal público: catálogo documentado en captura estática

- **Responsable:** Sebastian Alejandro Alegria Quispe · **Tiempo:** 40 s · **Inicio acum.:** 5:35 · **Presupuesto:** ~87 palabras
- **[Pausa — cambio de orador]**

**Texto a decir:** El portal público se muestra con una captura estática del catálogo y los combos. La imagen es anterior a la carga de datos de demostración del curso. Por eso no evidencia ejecución en vivo ni funcionamiento actual comprobado. El manual de usuario describe el recorrido del rol cliente. Allí el catálogo por categorías es la puerta de entrada a los componentes. Las fichas técnicas ayudan a comparar opciones antes de pedir una cita. Eso es lo que la captura permite afirmar, sin ir más allá de su fecha.

**Transición:** «El panel administrativo completa el recorrido.»

**Señalamiento:** señalar el catálogo y los combos en la captura (Figura 2). · **Cautela:** captura estática, anterior a D-63; no evidencia ejecución en vivo.

> Fuente: D-70 §3.4 (líneas 245-258); D-60 manifiesto §3-§4, lámina 9.

### S10 — Panel de administración: catálogo e inventario (captura estática)

- **Responsable:** Sebastian Alejandro Alegria Quispe · **Tiempo:** 40 s · **Inicio acum.:** 6:15 · **Presupuesto:** ~87 palabras

**Texto a decir:** El panel de administración se muestra también con una captura estática, en este caso del catálogo y del inventario. La imagen tampoco prueba ejecución en vivo en este momento de la sustentación. El panel apoya al administrador en el control diario de productos disponibles. Desde allí se revisan categorías, existencias y datos necesarios para atender pedidos. No mostramos credenciales ni correos en voz alta durante esta explicación. Solo describimos lo visible en la captura, con su fecha y su límite declarados.

**Transición:** «El asistente se presenta como diseño, no como corrida en vivo.»

**Señalamiento:** señalar el catálogo y el inventario en la captura (Figura 5). · **Cautela:** misma cautela de captura estática; sin credenciales ni correos personales en voz alta.

> Fuente: D-70 §3.4 (líneas 245-270); D-60 manifiesto §3-§4, lámina 10.

### S11 — Asistente IA: diseño integrado, sin afirmarlo en vivo

- **Responsable:** Yaxon Paul Calle Castillo · **Tiempo:** 45 s · **Inicio acum.:** 6:55 · **Presupuesto:** ~98 palabras
- **[Pausa — cambio de orador]**

**Texto a decir:** El asistente IA se presenta como diseño, no como corrida en vivo. El diseño cierra seis intenciones y un flujo por turnos. La identidad y el rol llegan desde el token de acceso. Decimos los límites en voz alta. La historia HU-44 consta No Done y la historia HU-45 consta Parcial. E-03 sigue vigente y prohíbe dar por dentro lo fuera de presupuesto. La tabla `chat_messages` está ausente y bloquea la persistencia del historial I-05. En D-53 no hay capturas del bot ni video: la conversación es recreada, no observada. D-54 consta como diseño esperado, no ejecutado en vivo.

**Transición:** «La verificación quedó bloqueada en tres frentes.»

**Cautela:** HU-44 No Done, HU-45 Parcial, E-03 vigente, `chat_messages` ausente bloquea I-05; D-53 sin capturas ni video; D-54 no ejecutado en vivo. Sin imagen de chat: no existe captura del bot.

> **Contingencia (no contada en el presupuesto):** «Si en este momento la demostración en vivo no respondiera, no nos detendríamos a depurar frente al jurado: pasaríamos, en menos de treinta segundos, a las capturas de esta presentación y al guion de respaldo D-62, que recorren el mismo flujo por rol.»

> Fuente: D-70 §2.5 (líneas 187-188) y §3.4 (líneas 250-252); D-60 manifiesto §3, lámina 11; contingencia adaptada desde D-62 §5.5 (líneas 76-81).

### S12 — Pruebas, seguridad y CI: bloqueos y residuales abiertos

- **Responsable:** Yaxon Paul Calle Castillo · **Tiempo:** 50 s · **Inicio acum.:** 7:40 · **Presupuesto:** ~108 palabras

**Texto a decir:** La verificación quedó bloqueada en tres frentes que decimos sin suavizar. Primero, la batería de pruebas sigue en 0/7, sin veredictos afirmables todavía. El humo de contexto falla porque falta la tabla del esquema de pruebas. Segundo, los controles de seguridad constan solo por lectura de código. Quedan residuales abiertos, como el secreto por defecto y la falta de auditoría completa. Tercero, la integración continua está propuesta, no instalada en el repositorio. No hay corrida constatable ni protección de rama en vigor en este corte. Tampoco afirmamos despliegue a producción ni pagos reales en el prototipo presentado.

**Transición:** «De ahí salen las conclusiones del curso.»

**Cautela:** batería 0/7 sin veredictos, controles solo por lectura con residuales, CI propuesto no instalado; sin despliegue a producción ni pagos reales. El contenido resume D-40/D-41/D-42 vía D-70 §3.3 y lo presenta Yaxon como frente de verificación que también bloquea al asistente.

> Fuente: D-70 §3.3 (líneas 238-243); D-60 manifiesto §3, lámina 12.

### S13 — Conclusiones C1–C3: avance integrado, sin cierre verificado

- **Responsable:** Oscar Eduardo Carrillo Bautista · **Tiempo:** 40 s · **Inicio acum.:** 8:30 · **Presupuesto:** ~87 palabras
- **[Pausa — cambio de orador]**

**Texto a decir:** La primera conclusión es avance integrado, pero sin cierre verificado en sentido estricto. Hay código integrado y documentado de extremo a extremo en el prototipo. Sin embargo, el cierre estricto sigue en cero por falta de verificación registrada. La segunda conclusión distingue planificación completa de ejecución verificada, que no consta. La tercera conclusión deja riesgos residuales abiertos, sin conformidad afirmada. Avance de código no es incremento entregado, y planificación no es ejecución verificada.

**Transición:** «Y las recomendaciones que de ellas derivan.»

**Cautela:** C1 avance integrado ≠ Done; C2 planificación documental ≠ ejecución verificada; C3 residuales abiertos ≠ conformidad. Las tres se dicen en voz alta en el texto.

> Fuente: D-70 Cierre C1–C3 (líneas 291-301); D-60 manifiesto §3, lámina 13.

### S14 — Recomendaciones R1–R3: cerrar esquema, secreto JWT y CI

- **Responsable:** Oscar Eduardo Carrillo Bautista · **Tiempo:** 30 s · **Inicio acum.:** 9:10 · **Presupuesto:** ~65 palabras

**Texto a decir:** Hay que cerrar primero el esquema y ejecutar la batería completa de pruebas. Hay que retirar el secreto JWT por defecto y emitirlo por entorno. Hay que instalar después la integración continua propuesta y correr su primera verificación. Todo está en futuro: son recomendaciones pendientes, nada consta hecho todavía.

**Transición:** «Cerramos con lo que el prototipo es y lo que falta.»

**Cautela:** R1 esquema + ejecutar batería, R2 secreto JWT por entorno, R3 instalar CI y correr G1: todo en futuro. Los responsables de ejecución R1–R3 son Juan —y Sebastian A./Sebastian F. en apoyo— según D-70, y Oscar presenta el cierre.

> Fuente: D-70 Cierre R1–R3 (líneas 303-311); D-60 manifiesto §3, lámina 14.

### S15 — Cierre: prototipo documentado, pendientes declarados — preguntas

- **Responsable:** Oscar Eduardo Carrillo Bautista · **Tiempo:** 20 s · **Inicio acum.:** 9:40 · **Presupuesto:** ~43 palabras

**Texto a decir:** Cerramos con lo que el prototipo es hoy: un sistema documentado e integrado. Quedan pendientes declarados y verificables para el siguiente paso del trabajo. No prometemos cierre ni conformidad que la evidencia todavía no sostiene. Muchas gracias por su atención; quedamos atentos a sus preguntas.

**Cautela:** cierre sin promesas: prototipo documentado con pendientes declarados; invitar preguntas. Sin transición de salida.

> Fuente: D-70 advertencia de estado (línea 46) y cierre (líneas 311, 427 en manifiesto D-60); D-60 manifiesto §3, lámina 15.
