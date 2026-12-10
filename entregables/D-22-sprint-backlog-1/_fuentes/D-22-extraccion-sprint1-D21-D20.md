# D-22 — Extracción Sprint 1 desde D-21/D-20

Método y fecha: extracción el 2026-12-10 (relectura UTC 2026-12-10T12:34:33+00:00) desde `entregables/D-21-release-plan/_fuentes/D-21-extraccion-product-backlog-D20.md` (extracción directa del XLSX de D-20 líneas 15-34) y spot-check local del ejecutor con openpyxl sobre `entregables/D-21-release-plan/D-21-release-plan.xlsx` (hojas Release_Plan, Asignacion_HU, Cronograma_Semana, Metodologia): HU-01, HU-02 y HU-08 contrastadas como «Sprint 1» con criterio literal coincidente. El shell permitió la lectura directa.

## Sprint 1 (D-21)

- Objetivo: «base utilizable: registro/login con roles, alta de asesor y catálogo público/administrable con inventario visible».
- Semanas relativas 1-2 (sin fechas calendario, DEC-013).
- Alcance: 11 HU, 28 puntos.

## Tabla Sprint 1 (literal desde D-20 vía D-21)

| ID | Módulo | Rol | Historia (Quiero…) | Prioridad | Puntos | Criterio de aceptación | Estado en código |
|---|---|---|---|---|---:|---|---|
| HU-01 | Autenticación, sesión y usuarios | Cliente | iniciar sesión para consultar mis citas | Alta | 3 | Acceso válido; credenciales incorrectas denegadas | Hecha |
| HU-02 | Catálogo e inventario | Cliente | filtrar hardware para encontrar componentes | Alta | 3 | Listado coincide con categoría y subcategoría | Hecha |
| HU-08 | Autenticación, sesión y usuarios | Cliente | registrarme con nombre, correo y contraseña para acceder a los servicios | Alta | 3 | Cuenta creada con rol cliente; correo duplicado es rechazado | Hecha |
| HU-09 | Autenticación, sesión y usuarios | Usuario | cerrar sesión para proteger mi cuenta en un equipo compartido | Media | 1 | Al cerrar, se limpia la sesión local y se vuelve al login | Hecha |
| HU-10 | Autenticación, sesión y usuarios | Usuario | consultar los datos de mi perfil y mi rol para confirmar mi sesión | Media | 2 | Se muestra nombre y rol del usuario autenticado | Hecha |
| HU-11 | Autenticación, sesión y usuarios | Sistema | redirigir al login cuando la sesión expira para proteger los datos | Alta | 2 | Un 401 limpia el token y redirige a `/login` con aviso | Hecha |
| HU-12 | Autenticación, sesión y usuarios | Sistema | impedir el acceso según el rol para que cada quien vea solo lo suyo | Alta | 3 | Cliente no entra al panel admin; asesor no entra a Catálogo ni Usuarios | Hecha |
| HU-15 | Autenticación, sesión y usuarios | Administrador | dar de alta a un asesor para que pueda atender citas | Alta | 3 | Asesor creado con rol asesor; puede iniciar sesión y ver su agenda | Hecha |
| HU-16 | Catálogo e inventario | Cliente | ver el listado de productos con nombre, precio e imagen para comparar opciones | Alta | 3 | El listado muestra los productos publicados de la tienda | Hecha |
| HU-19 | Catálogo e inventario | Administrador | ver el inventario completo incluidos los agotados para controlarlo | Alta | 2 | La pantalla admin muestra también productos con stock 0, distinguiendo su estado | Hecha |
| HU-20 | Catálogo e inventario | Administrador | crear un producto con categoría, precio y stock para publicar una oferta nueva | Alta | 3 | El producto creado aparece en el catálogo público | Hecha |

Total: 11 HU, 28 puntos.
