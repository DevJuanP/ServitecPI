# D-01 — Ficha de propuesta

| Campo | Valor |
| --- | --- |
| Entregable | **D-01 · Ficha de propuesta** |
| Curso | Proyecto Integrador 02423 — EFSRT V |
| Institución | Cibertec — Facultad de Tecnologías de la Información |
| Grupo | N.° 10 |
| Proyecto | SERVITEC — Plataforma web de comercio y asesoría técnica |
| Fecha | 10 de diciembre de 2026 |
| Actualización | 15 de diciembre de 2026 — contraste con los tres repositorios finales (`docs/repos-finales.md`) |

## 1. Problema

Servitec vende hardware y brinda asesoría técnica, pero gestiona sus citas por mensajería y hojas de cálculo, actualiza el catálogo a mano y no conserva un historial centralizado de la atención. Eso produce horarios duplicados, oferta de productos sin stock real y una experiencia inconsistente para el cliente.

## 2. Solución propuesta

Una plataforma web con tres piezas integradas:

- **Portal público:** catálogo de hardware por categorías y subcategorías, fichas técnicas y agendamiento de asesorías.
- **Panel administrativo:** gestión de catálogo y stock, agenda de citas y usuarios con roles.
- **API y base de datos:** reglas de negocio, autenticación por roles y persistencia relacional.

El asistente de IA responde con datos reales del catálogo y recomienda productos según el presupuesto del cliente.

## 3. Alcance de este ciclo

**Incluye:** autenticación de clientes y asesores, catálogo por categorías, creación/consulta/cancelación de citas con control de solapamiento, panel administrativo, notificaciones y asistente de IA.

**No incluye:** pasarelas de pago, logística de entregas, facturación electrónica ni despliegue en producción con dominio y certificados definitivos.

## 4. Equipo y roles

| Integrante | Rol |
| --- | --- |
| Larriega Díaz, José Luis | Coordinación / Scrum Master |
| Pajuelo Chipana, Juan Alonso Esteban | Análisis y base de datos |
| Carrillo Bautista, Oscar Eduardo | Gestión e informe |
| Thomburne, Pedro | Backend, QA y documentación |

La seguridad, el control de versiones y las pruebas de integración son responsabilidad compartida.

## 5. Enfoque de trabajo

Desarrollo ágil con Scrum en cuatro sprints, tablero Trello y entregables por bloque. Stack: React 19 + Vite 7 en el portal público y Vite 8 en el panel de administración, Spring Boot 4.1.0 (Java 17 declarado en `pom.xml`; el `Dockerfile` compila y ejecuta con Java 21) con arquitectura Controller–Service–Repository, PostgreSQL (versión no consta en los repos finales) y migraciones Flyway (`V1`–`V5` + semillas `R__01`–`R__04`; `chat_messages` la crea Hibernate). El código vive en tres repositorios finales —`Fron-Servitec` (portal público), `Servitec-admin-front` (panel de administración) y `Servitec-api` (API REST, migraciones y despliegue), todos en rama `main`— bajo `https://github.com/Yax-CalleCas/`; el monorepo legado `SERVITEC-Monorepo` se conserva solo como procedencia histórica. Este repositorio guarda el inventario y los documentos del curso.

## 6. Resultado esperado

Un prototipo funcional en entorno de pruebas que permita registrar usuarios, consultar el catálogo y administrar citas, con al menos seis escenarios funcionales documentados, tiempo de respuesta promedio menor o igual a 3 segundos y una reducción de al menos 30% en el tiempo de registro de citas frente al proceso manual.

## 7. Remisiones

- Objetivos y justificación: **D-12**.
- Diagnóstico y análisis SEPTE: **D-11**.
- Acta de constitución: **D-02**.
- Registro de interesados: **D-04**.
- Arquitectura y aplicación: **D-30** y **D-36** (en D-36 constan URL, rama y HEAD auditado de los tres repositorios).
