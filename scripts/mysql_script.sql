-- ============================================
-- SCRIPT MySQL - Acortador de Enlaces
-- Base de datos: acortador_db
-- ============================================

CREATE DATABASE IF NOT EXISTS acortador_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE acortador_db;

-- Tabla principal de enlaces
CREATE TABLE IF NOT EXISTS enlaces (
    id             VARCHAR(8)   PRIMARY KEY,
    url_original   TEXT         NOT NULL,
    url_corta      VARCHAR(100) NOT NULL,
    fecha_creacion TIMESTAMP    DEFAULT CURRENT_TIMESTAMP
);

-- Registros de ejemplo
INSERT INTO enlaces (id, url_original, url_corta) VALUES
('abc12345', 'https://www.google.com', 'http://127.0.0.1:5000/abc12345'),
('xyz98765', 'https://www.github.com', 'http://127.0.0.1:5000/xyz98765'),
('lnk00001', 'https://www.youtube.com', 'http://127.0.0.1:5000/lnk00001'),
('lnk00002', 'https://www.wikipedia.org', 'http://127.0.0.1:5000/lnk00002'),
('lnk00003', 'https://www.stackoverflow.com', 'http://127.0.0.1:5000/lnk00003');

-- Verificar registros
SELECT * FROM enlaces;
