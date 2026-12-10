# D-11 — Diagnóstico y análisis SEPTE

> Fuente: servitec - docs/SERVITEC_Informe_Final_Grupo10.docx, Capítulo 1 (§§1.1–1.3.5).
> La fuente no contiene notas al pie (0 en todo el documento) ni cifras por variable SEPTE; el contenido se reproduce tal cual por la decisión de cierre del equipo.

## CAPÍTULO 1 — DIAGNÓSTICO DEL PROBLEMA

### 1.1.- Diagnóstico situacional

El análisis de las capacidades y recursos internos del área de operaciones de Servitec revela que, si bien la organización cuenta con un equipo de técnicos capacitados y un stock diversificado de componentes informáticos de alta demanda, sus procesos de cara al cliente se encuentran limitados por una gestión tradicional basada en canales de comunicación fragmentados, como la mensajería instantánea y las hojas de cálculo aisladas. Esta infraestructura operativa actúa como un cuello de botella que frena el crecimiento de la organización, pues la ausencia de un repositorio centralizado impide reconstruir la secuencia de atención, dificulta el control de disponibilidad del inventario y provoca una experiencia de usuario inconsistente.

La siguiente tabla resume la comparación entre la situación actual y la situación deseada, la cual fundamenta la oportunidad de mejora del proyecto:

**Tabla 1. Contraste entre situación actual y situación deseada**

| Dimensión | Situación actual (línea base) | Situación deseada (con Servitec) |
| --- | --- | --- |
| Registro de citas | Mensajería y hojas de cálculo dispersas | Módulo de citas centralizado en base de datos |
| Catálogo e inventario | Actualización manual, propensa a errores | Catálogo estructurado por categoría y subcategoría |
| Control de usuarios | Sin gestión centralizada de roles | Autenticación con roles cliente / asesor / administrador |
| Trazabilidad | No se reconstruye el historial de atención | Registro cronológico de solicitudes y estados |
| Información técnica | Recomendaciones informales no documentadas | Fichas técnicas que sustentan la asesoría |

El gran potencial de la organización radica en su conocimiento técnico acumulado y en el deseo operativo de migrar hacia un ecosistema digital que unifique el inventario con las solicitudes de los usuarios en tiempo real, sobre una base de datos que garantice la consistencia de la información. La línea base preliminar citada en el primer avance (45 minutos de tiempo de respuesta inicial y 15% de cancelación de citas por errores de asignación) se mantiene como hipótesis de trabajo sujeta a verificación: su confirmación requiere registrar operativamente fecha, hora de ingreso, hora de respuesta, tipo de consulta y motivo de cancelación, según lo detallado en el Anexo A.

### 1.2.- Adversidades potenciales reportadas

a. Se ha detectado que la gestión de citas técnicas y la actualización del catálogo de componentes se realizan mediante procesos manuales inconexos, careciendo de un sistema de validación o sincronización centralizada en tiempo real.

b. Esto ocasiona que se agenden asesorías técnicas en horarios donde los especialistas ya se encuentran saturados o que se ofrezcan componentes sin existencias reales en almacén, lo que genera pérdida directa de clientes potenciales, duplicidad de esfuerzos administrativos y un deterioro en la imagen de fiabilidad de la marca.

Las adversidades descritas configuran la base que justifica la urgencia de la solución técnica. La Tabla 2 las vincula con su efecto operativo y con el módulo del proyecto que las atiende.

**Tabla 2. Adversidades, consecuencias y respuesta del proyecto**

| Adversidad detectada | Consecuencia operativa | Módulo del proyecto que la atiende |
| --- | --- | --- |
| Citas gestionadas manualmente | Horarios duplicados y tiempos de respuesta variables | Motor de citas con control de solapamiento |
| Catálogo desactualizado | Oferta de productos sin stock real | Gestión de catálogo e inventario vinculado |
| Sin trazabilidad de atención | Imposibilidad de auditar el servicio | Historial de estados de la cita |
| Información técnica informal | Decisiones de compra erróneas del cliente | Asesoría técnica estructurada y fichas |

### 1.3.- Análisis SEPTE

El entorno externo en el que opera Servitec ratifica la necesidad de implementar esta solución. A continuación se analizan las cinco dimensiones del entorno, cada una con su implicancia directa para el proyecto y su fuente de consulta.

#### 1.3.1.- Aspecto social

El auge sostenido del trabajo remoto y la educación virtual ha transformado las computadoras en herramientas críticas del hogar. Según el Instituto Nacional de Estadística e Informática (INEI), la proporción de hogares peruanos con acceso a internet mantiene una tendencia creciente y sostenida, lo que amplía el universo de usuarios que dependen de un equipo informático operativo para estudiar o trabajar. Sin embargo, el usuario promedio carece del conocimiento técnico básico para tomar decisiones informadas de mantenimiento o repotenciación, lo que evidencia una necesidad colectiva de orientación especializada y accesible.

Implicancia para el proyecto: priorizar una navegación comprensible, un catálogo legible, mensajes de error claros y una experiencia responsiva que atienda también a usuarios con baja alfabetización digital.

#### 1.3.2.- Aspecto económico

La falta de información clara en el mercado tecnológico genera que los consumidores adquieran hardware sobredimensionado o incompatible, incurriendo en gastos innecesarios. Servitec interviene protegiendo la economía del cliente mediante decisiones de compra óptimas y objetivas, sustentadas en asesoría técnica personalizada. El impacto económico del proyecto deberá estimarse a partir del costo de horas administrativas evitadas, la tasa de resolución de consultas y la reducción de errores de asignación; sin registro operativo, no corresponde afirmar ahorros monetarios ni incrementos de ingresos.

Implicancia para el proyecto: incorporar categorías, subcategorías y fichas técnicas que faciliten la comparación objetiva de componentes y sustenten la recomendación técnica.

#### 1.3.3.- Aspecto político y legal

La plataforma tratará datos personales de clientes y asesores. Su planificación contempla la Ley N.° 29733, Ley de Protección de Datos Personales, y su Reglamento aprobado por Decreto Supremo N.° 016-2024-JUS. Asimismo, el proyecto se alinea con las normativas locales de protección al consumidor y comercio electrónico, garantizando la transparencia de la información técnica brindada. Las medidas técnicas propuestas incluyen limitar privilegios por rol, restringir el acceso a credenciales, transmitir datos mediante HTTPS en producción y definir procedimientos de respaldo y restauración.

Implicancia para el proyecto: diseñar la gestión de identidad y permisos desde la arquitectura, y documentar las obligaciones de finalidad, información al titular y seguridad. La declaración de cumplimiento legal requiere evaluación posterior y no se presupone por usar un framework.

#### 1.3.4.- Aspecto tecnológico

La adopción masiva de plataformas en la nube y la necesidad de contar con estructuras de datos íntegras y consistentes para la gestión de citas e inventario exigen el despliegue de arquitecturas robustas y mantenibles. El patrón Modelo–Vista–Controlador sobre un motor de base de datos relacional resulta idóneo para garantizar la trazabilidad de la información y sostener interfaces interactivas de soporte técnico en línea. React con Vite facilita el desarrollo modular de interfaces, Spring Boot (Java) permite estructurar el dominio mediante controladores, servicios y repositorios bajo el patrón MVC, y PostgreSQL ofrece integridad referencial y transacciones.

Implicancia para el proyecto: separar interfaz, lógica y persistencia para permitir el trabajo paralelo del equipo y el ensayo individual de cada componente.

#### 1.3.5.- Aspecto ecológico

El modelo tradicional de diagnóstico exige desplazamientos físicos constantes que elevan la huella de carbono. La plataforma digital centralizada de Servitec disminuye el uso de transporte para consultas que no requieren diagnóstico presencial y promueve la reparación y reutilización responsable de componentes, reduciendo la generación de chatarra electrónica. Estos impactos son hipótesis que deberán medirse mediante registros de asesorías virtuales frente a presenciales y equipos recuperados, sin atribuir reducciones de emisiones que no se hayan calculado.

Implicancia para el proyecto: registrar la modalidad de la asesoría (virtual/presencial) para poder cuantificar posteriormente el impacto ambiental del canal digital.

**Tabla 3. Matriz SEPTE — síntesis**

| Dimensión | Hallazgo principal | Implicancia para Servitec |
| --- | --- | --- |
| Social | Mayor dependencia de equipos informáticos en el hogar | Interfaz comprensible y responsiva |
| Económica | Gasto innecesario por compras incompatibles | Fichas técnicas y comparación objetiva |
| Política | Ley N.° 29733 y D.S. N.° 016-2024-JUS | Gestión de identidad, roles y respaldo |
| Tecnológica | Nube, integridad y mantenibilidad | Arquitectura MVC de tres capas |
| Ecológica | Desplazamientos evitables y chatarra electrónica | Registro de asesorías virtuales y reutilización |
