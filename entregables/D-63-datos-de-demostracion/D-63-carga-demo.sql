-- D-63 — Datos de demostración: carga demo autoral (NO es migración Flyway de Servitec-api)
-- Fuente actual (auditoría 2026-12-15): ../repos-finales/Servitec-api
--   (main @ 8366a31d1f2f7a724b063dafbe0a296d41fbe152), db/migrations/.
-- Procedencia histórica: export 2026-12-10 del monorepo legado (main @
--   33a17d8fdd0e31fd5b47170ec436b8665210bcb3, feat/paul-cambios @
--   824491c8c928f526c32a1a9c910139a267b8b7b9). Los seeds R__01-R__04 son
--   byte-idénticos en Servitec-api (D-33 manifiesto §2, §8).
-- Esquema: Flyway V1-V5 + R__01-R__04; V5__chat_feedback.sql solo altera
--   chat_messages (creada por Hibernate ddl-auto=update) y no modifica
--   usuarios, citas ni notificaciones.
-- Propósito: limpieza acotada de la agenda + carga idempotente del relato demo
--   (5 citas con fechas relativas al día de aplicación + 1 notificación).
-- ADVERTENCIA: este SQL NO se ha ejecutado contra ninguna BD (auditoría 2026-12-15).
--   Aplicarlo solo en el entorno demo de Servitec-api, con Flyway V1-V5 + R__01-R__04
--   según D-38. No toca la tabla de identidad (solo la lee por correo para resolver
--   ids) ni el catálogo.
-- Precedencia: este archivo es la fuente ejecutable de las filas;
--   D-63-relato-demo.md copia C-01..C-05/N-01 fila a fila desde aquí.

BEGIN;

-- ============================================================
-- Limpieza acotada (solo citas/notificaciones, coincidencia exacta)
-- Orden hijo -> padre: primero las notificaciones ligadas.
-- ============================================================

-- Bloque 1a: notificaciones ligadas a citas basura (literales exactos en
-- descripcion, contacto_nombre o contacto_apellido).
DELETE FROM notificaciones n
USING citas c
WHERE n.cita_id = c.id
  AND (c.descripcion IN ('holaaa', 'aaaaa', 'asdasd')
       OR c.contacto_nombre IN ('holaaa', 'aaaaa', 'asdasd')
       OR c.contacto_apellido IN ('holaaa', 'aaaaa', 'asdasd'));

-- Bloque 1b: citas basura por literal exacto (criterio 1 de limpieza).
DELETE FROM citas c
WHERE c.descripcion IN ('holaaa', 'aaaaa', 'asdasd')
   OR c.contacto_nombre IN ('holaaa', 'aaaaa', 'asdasd')
   OR c.contacto_apellido IN ('holaaa', 'aaaaa', 'asdasd');

-- Bloque 2a: notificaciones ligadas a las citas demo a refrescar
-- (cliente demo por correo + una de las cinco descripciones del relato).
DELETE FROM notificaciones n
USING citas c
JOIN usuarios cl ON cl.id = c.cliente_id
WHERE n.cita_id = c.id
  AND cl.correo = 'cliente@servitec.pe'
  AND c.descripcion IN ('Diagnóstico por lentitud del equipo',
                        'Asesoría virtual para compra de componentes',
                        'Mantenimiento y limpieza de PC',
                        'Revisión de conectividad de red',
                        'Instalación de sistema operativo');

-- Bloque 2b: citas demo a refrescar (criterio 2 de limpieza).
-- Las columnas de contacto snapshot de V4 se omiten en las cargas: quedan NULL.
DELETE FROM citas c
USING usuarios cl
WHERE cl.id = c.cliente_id
  AND cl.correo = 'cliente@servitec.pe'
  AND c.descripcion IN ('Diagnóstico por lentitud del equipo',
                        'Asesoría virtual para compra de componentes',
                        'Mantenimiento y limpieza de PC',
                        'Revisión de conectividad de red',
                        'Instalación de sistema operativo');

-- ============================================================
-- Cargas C-01..C-05 (patrón R__04: INSERT ... SELECT ... WHERE NOT EXISTS
-- por clave natural demo cliente+descripcion; sin ON CONFLICT porque no hay
-- árbitro simple para citas. Si otra cita válida ocupara la misma
-- (asesor_id, fecha_cita), la violación de uq_citas_agenda debe aflorar y
-- abortar la transacción: no se omite en silencio.)
-- ============================================================

-- C-01: cliente@servitec.pe -> asesor@servitec.pe, tipo 1 Presencial, Pendiente
INSERT INTO citas (cliente_id, asesor_id, tipo_cita_id, estado, fecha_creacion, fecha_cita, descripcion, observacion)
SELECT cl.id, a.id, 1, 'Pendiente', now(), ((CURRENT_DATE + INTERVAL '1 day')::timestamptz + INTERVAL '14 hours'), 'Diagnóstico por lentitud del equipo', NULL
FROM usuarios cl
JOIN usuarios a ON a.correo = 'asesor@servitec.pe'
WHERE cl.correo = 'cliente@servitec.pe'
  AND NOT EXISTS (
      SELECT 1 FROM citas c
      WHERE c.cliente_id = cl.id AND c.descripcion = 'Diagnóstico por lentitud del equipo'
  );

-- C-02: cliente@servitec.pe -> asesor@servitec.pe, tipo 2 Virtual, Aprobada
INSERT INTO citas (cliente_id, asesor_id, tipo_cita_id, estado, fecha_creacion, fecha_cita, descripcion, observacion)
SELECT cl.id, a.id, 2, 'Aprobada', now(), ((CURRENT_DATE + INTERVAL '2 days')::timestamptz + INTERVAL '15 hours'), 'Asesoría virtual para compra de componentes', NULL
FROM usuarios cl
JOIN usuarios a ON a.correo = 'asesor@servitec.pe'
WHERE cl.correo = 'cliente@servitec.pe'
  AND NOT EXISTS (
      SELECT 1 FROM citas c
      WHERE c.cliente_id = cl.id AND c.descripcion = 'Asesoría virtual para compra de componentes'
  );

-- C-03: cliente@servitec.pe -> asesor2@servitec.pe, tipo 1 Presencial, Realizada
INSERT INTO citas (cliente_id, asesor_id, tipo_cita_id, estado, fecha_creacion, fecha_cita, descripcion, observacion)
SELECT cl.id, a.id, 1, 'Realizada', now(), ((CURRENT_DATE - INTERVAL '7 days')::timestamptz + INTERVAL '16 hours'), 'Mantenimiento y limpieza de PC', 'Cambio de pasta térmica y limpieza interna'
FROM usuarios cl
JOIN usuarios a ON a.correo = 'asesor2@servitec.pe'
WHERE cl.correo = 'cliente@servitec.pe'
  AND NOT EXISTS (
      SELECT 1 FROM citas c
      WHERE c.cliente_id = cl.id AND c.descripcion = 'Mantenimiento y limpieza de PC'
  );

-- C-04: cliente@servitec.pe -> asesor2@servitec.pe, tipo 2 Virtual, Cancelada
INSERT INTO citas (cliente_id, asesor_id, tipo_cita_id, estado, fecha_creacion, fecha_cita, descripcion, observacion)
SELECT cl.id, a.id, 2, 'Cancelada', now(), ((CURRENT_DATE - INTERVAL '7 days')::timestamptz + INTERVAL '18 hours'), 'Revisión de conectividad de red', NULL
FROM usuarios cl
JOIN usuarios a ON a.correo = 'asesor2@servitec.pe'
WHERE cl.correo = 'cliente@servitec.pe'
  AND NOT EXISTS (
      SELECT 1 FROM citas c
      WHERE c.cliente_id = cl.id AND c.descripcion = 'Revisión de conectividad de red'
  );

-- C-05: cliente@servitec.pe -> asesor3@servitec.pe, tipo 1 Presencial, Pendiente
INSERT INTO citas (cliente_id, asesor_id, tipo_cita_id, estado, fecha_creacion, fecha_cita, descripcion, observacion)
SELECT cl.id, a.id, 1, 'Pendiente', now(), ((CURRENT_DATE + INTERVAL '3 days')::timestamptz + INTERVAL '14 hours'), 'Instalación de sistema operativo', NULL
FROM usuarios cl
JOIN usuarios a ON a.correo = 'asesor3@servitec.pe'
WHERE cl.correo = 'cliente@servitec.pe'
  AND NOT EXISTS (
      SELECT 1 FROM citas c
      WHERE c.cliente_id = cl.id AND c.descripcion = 'Instalación de sistema operativo'
  );

-- N-01: notificación de la cita cancelada C-04 (patrón R__04 adaptado a la
-- expresión relativa de C-04; guarda NOT EXISTS por cita_id).
INSERT INTO notificaciones (usuario_id, cita_id, tipo, mensaje, leida, fecha)
SELECT c.cliente_id, c.id, 'Cancelada', 'Tu cita fue cancelada', false, c.fecha_creacion
FROM citas c
JOIN usuarios u ON u.id = c.cliente_id
WHERE u.correo = 'cliente@servitec.pe'
  AND c.fecha_cita = ((CURRENT_DATE - INTERVAL '7 days')::timestamptz + INTERVAL '18 hours')
  AND c.descripcion = 'Revisión de conectividad de red'
  AND NOT EXISTS (
      SELECT 1 FROM notificaciones n WHERE n.cita_id = c.id
  );

COMMIT;

-- Verificación esperada tras aplicar (SELECT posterior del procedimiento):
--   5 citas del cliente demo, una por cada descripción de C-01..C-05;
--   1 notificación ligada a la cancelada C-04;
--   0 coincidencias exactas con los literales basura en descripcion,
--   contacto_nombre y contacto_apellido.
