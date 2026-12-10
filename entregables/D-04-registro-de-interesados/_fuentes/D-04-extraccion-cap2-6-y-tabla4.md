# D-04 — Extracción literal §2.6 y Tabla 4 (fuentes del registro de interesados)

## 1. Cabecera

- **Fuente principal:** `servitec - docs/SERVITEC_Informe_Final_Grupo10.docx` (informe final del Grupo 10, SERVITEC).
- **SHA-256:** `22d9a31f5ea50fb82bc0bc6bb7b2847a52354df3c1ec1f46a46b81e5ba54da68`
- **Tamaño:** 6,382,814 bytes
- **Conteos:** 276 párrafos / 23 tablas (reconfirmados en esta corrida: `python -c` con `python-docx` 1.2.0 devolvió `276 23`).
- Los SHA/tamaño/conteos coinciden con los citados por D-30 §A vía D-03 `_fuentes/` (SHA 22d9a31f…, 6,382,814 bytes, 276 párrafos/23 tablas).
- **Fecha:** 2026-12-10.
- **Método REAL ejecutado:** **barrido directo** del DOCX Grupo 10 en esta corrida, con comandos simples `python -c` (uno por uno): lecturas de P[159]–P[168] y P[080]–P[085], impresión de la tabla T10 (índice 10) completa y de la tabla T03 (índice 3) completa, y cálculo de SHA-256/tamaño (`hashlib`). El resultado coincide literalmente con la transcripción ya depositada en D-12 (`_fuentes/D-12-extraccion-objetivos-justificacion.md`, Bloques B y C), usada como cruce —no como sustituto: el barrido directo sí se ejecutó. Normalización aplicada: solo espacios (saltos convertidos en espacio, espacios múltiples colapsados, `strip`). Sin alterar palabras, orden ni valores.
- **Nota sobre marcadores de fin de tabla:** la última celda de T10 y de T03 cierra en el original con un salto de página (en la lectura directa apareció como `#PB#`); no es contenido y no se transcribe, como ya declararon D-12 Bloques B/C.
- **Fuentes complementarias consultadas:** `data-entregables.json` (D-02, líneas 16-28), DOCX de D-02 (`entregables/D-02-acta-de-constitucion/D-02-acta-de-constitucion.docx`, barrido directo de «patrocinador»), `entregables/D-01-ficha-de-propuesta/D-01-ficha-propuesta.md` §4 (y §§2/5), `plan-de-accion.md` líneas 12-14, 32 y 75.

## 2. §2.6 literal (P[159] definición, P[161] directos, P[165] indirectos, Tabla 11 T10 7×3)

### 2.6.- Beneficiarios Directos e Indirectos — P[159]

Los beneficiarios del proyecto son las personas que obtendrán algún tipo de beneficio con su implementación, clasificados en directos e indirectos.

#### 2.6.1.- Beneficiarios directos — P[161]

- Clientes que buscan componentes: personas y pequeñas empresas que podrán consultar información de hardware y solicitar asesorías desde la web.
- Asesores o técnicos de Servitec: podrán administrar sus citas y disponer de información centralizada de las solicitudes.
- Administradores y personal operativo: podrán mantener el catálogo y supervisar la atención a partir de procesos definidos.

#### 2.6.2.- Beneficiarios indirectos — P[165]

- Proveedores de hardware: obtendrán mayor previsibilidad de la demanda e intercambio comercial derivado del catálogo.
- Equipo desarrollador del proyecto: adquirirá documentación técnica y experiencia en construcción y mantenimiento de plataformas.
- Entorno local y pequeñas empresas: accederán a orientación tecnológica y extenderán potencialmente la vida útil de sus equipos.

Tabla 11. Beneficiarios y beneficio esperado — T10 (7 filas × 3 columnas, transcripción tal cual)

| Tipo | Beneficiario | Beneficio esperado |
|---|---|---|
| Directo | Clientes que buscan componentes | Información de hardware y asesoría desde la web |
| Directo | Asesores o técnicos | Agenda ordenada e información centralizada |
| Directo | Administradores y personal operativo | Mantenimiento del catálogo y supervisión de la atención |
| Indirecto | Proveedores de hardware | Mayor previsibilidad de la demanda |
| Indirecto | Equipo desarrollador | Documentación técnica y experiencia |
| Indirecto | Entorno local y PYMES | Orientación tecnológica y mayor vida útil de equipos |

## 3. Tabla 4 literal (§1.4, frase intro + T03 5×3)

### 1.4.- Justificación del Proyecto — P[080]

De acuerdo al diagnóstico situacional y al análisis SEPTE realizados, la necesidad de ejecutar el presente proyecto se justifica en los siguientes términos:

(viñetas de justificación técnica/operativa y estratégica/de entorno: constan en D-12 Bloque B; aquí se transcribe la frase introductoria de la Tabla 4 y la tabla, que son las piezas usadas por D-04)

La Tabla 4 resume los aportes o impactos que la solución genera sobre los distintos actores identificados, en cumplimiento del criterio de justificación exigido por el curso.

Tabla 4. Aporte e impacto del proyecto por actor — T03 (5 filas × 3 columnas, transcripción tal cual)

| Actor | Aporte del proyecto | Impacto esperado |
|---|---|---|
| Clientes finales | Información técnica confiable y agendamiento en línea | Decisiones de compra más eficientes y menor tiempo de espera |
| Servitec (organización) | Centralización de citas, catálogo e inventario | Reducción de errores operativos y mejor trazabilidad |
| Asesores técnicos | Agenda ordenada y datos del cliente disponibles | Mejor organización de la atención y del tiempo de trabajo |
| Entorno local / PYMES | Acceso a orientación tecnológica especializada | Extensión de la vida útil de los equipos y menor gasto |

## 4. Equipo literal (D-01 §4: 4 del caso Grupo 10 + plan-de-accion: 5 actuales)

D-01 §4 «Equipo y roles» (`entregables/D-01-ficha-de-propuesta/D-01-ficha-propuesta.md`, líneas 34-39):

| Integrante | Rol |
|---|---|
| Larriega Díaz, José Luis | Coordinación / Scrum Master |
| Pajuelo Chipana, Juan Alonso Esteban | Análisis y base de datos |
| Carrillo Bautista, Oscar Eduardo | Gestión e informe |
| Thomburne, Pedro | Backend, QA y documentación |

plan-de-accion.md, líneas 12-14 (lista de 5 actuales, prevalece):

> **Equipo (5 integrantes, según lista adjunta):** Juan Alonso Esteban Pajuelo Chipana · Oscar Eduardo Carrillo Bautista · Yaxon Paul Calle Castillo · Sebastian Francisco Egusquiza Jimenez · Sebastian Alejandro Alegria Quispe.
> Ojo: versiones anteriores de este plan y el campo `falta` de D-61 hablan de «cuatro integrantes»; prevalece la lista.

plan-de-accion.md, línea 32 (carriles): Oscar Eduardo Carrillo Bautista — Gestión e Informe; Sebastian Francisco Egusquiza Jimenez — Scrum / Backlog; Juan Alonso Esteban Pajuelo Chipana — Backend / Datos / CI; Sebastian Alejandro Alegria Quispe — Frontend / Demo; Yaxon Paul Calle Castillo — Asistente IA. Línea 75: Oscar «Cierra D-01 → D-02 y D-04 (matriz poder/interés)».

**Nota de discrepancia (declarada, sin resolver por mapeo 1:1):** D-01 §4 lista 4 integrantes del caso Grupo 10 con roles de coordinación/Scrum, análisis-BD, gestión/informe y backend-QA-doc; el plan lista 5 actuales prevalentes. El registro D-04 usa al equipo **una sola vez** como grupo IN-06 (Indirecto, §2.6) y no asigna filas por persona.

## 5. Patrocinador (D-02: cita literal del JSON + fila literal del DOCX D-02 extraída)

Del `donde` de D-02 en `data-entregables.json` (líneas 16-28):

> Acta de constitución depositada en D-02-acta-de-constitucion.docx (4 páginas, A4), con objetivo, patrocinador declarado como rol supuesto del caso, equipo, alcance, hitos, restricciones, riesgos, criterios de aceptación y tabla de aprobación.

Del DOCX de D-02, barrido directo en esta corrida (`python -c` con `python-docx`, búsqueda de «patrocinador»):

- §2 «Patrocinador y autoridad» (P[6]), P[8]: «Nota: por tratarse de un proyecto académico, el patrocinador se declara como rol supuesto del caso. No se atribuye a una empresa real verificada ni se presupone una firma corporativa.»
- P[44]: «El patrocinador se declara como rol supuesto del caso.»
- Tabla 1, fila 1: «Patrocinador del caso | Gerencia General de Servitec (rol supuesto del caso) | Autoriza el proyecto, valida el alcance y aprueba el cierre»
- Tabla 6, fila 1: «Patrocinador del caso (rol supuesto)», con aprobación en blanco.

**Declaración:** el nombre literal **sí consta** en el DOCX de D-02 («Gerencia General de Servitec (rol supuesto del caso)»). No es una persona: es el rol supuesto del caso. IN-05 se registra como «Patrocinador (rol supuesto del caso, según D-02)» (fila cerrada de la spec); la literalidad completa queda aquí. No consta en §2.6.

## 6. Conteo de cierre

- **§2.6:** 1 definición (P[159]/párrafo siguiente del epígrafe) + 3 beneficiarios directos (P[161]) + 3 indirectos (P[165]) + Tabla 11 T10 de 7×3 (encabezado + 6 filas).
- **Tabla 4 §1.4:** T03 de 5×3 (encabezado + 4 filas: Clientes finales, Servitec (organización), Asesores técnicos, Entorno local / PYMES).
- **Universo D-04:** 8 interesados IN-01..IN-08 = 6 de §2.6/Tabla 11 + Servitec (organización) de la Tabla 4 (IN-04) + patrocinador rol supuesto según D-02 (IN-05). Ningún otro actor consta en las fuentes; excluidos expresamente: reguladores, competidores, docente/evaluador (no constan).
- **Cruce con depósitos previos:** §2.6 y Tabla 4 coinciden literalmente con D-12 Bloque B (Tabla 4) y Bloque C (§2.6), y con D-03 `_fuentes/` Bloque A y `D-03-informe-viabilidad.md` §2.1 para la Tabla 4.
