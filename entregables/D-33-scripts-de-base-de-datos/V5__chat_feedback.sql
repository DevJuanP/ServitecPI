-- Feedback de las respuestas del asistente.
-- chat_messages la crea Hibernate (ddl-auto=update), no Flyway; por eso se usa
-- IF EXISTS / IF NOT EXISTS: en una base nueva esta migración no falla y luego
-- Hibernate crea la tabla con las columnas del entity.
ALTER TABLE IF EXISTS chat_messages
    ADD COLUMN IF NOT EXISTS feedback INTEGER,
    ADD COLUMN IF NOT EXISTS feedback_comentario VARCHAR(300),
    ADD COLUMN IF NOT EXISTS feedback_en TIMESTAMPTZ;
