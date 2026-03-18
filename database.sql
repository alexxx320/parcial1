-- ============================================
-- Script de inicialización - Acortador de URLs
-- Ejecutar en MySQL antes de correr la app
-- ============================================

CREATE DATABASE IF NOT EXISTS acortador_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE acortador_db;

CREATE TABLE IF NOT EXISTS enlaces (
    id            VARCHAR(8)   PRIMARY KEY,
    url_original  TEXT         NOT NULL,
    url_corta     VARCHAR(100) NOT NULL,
    fecha_creacion TIMESTAMP   DEFAULT CURRENT_TIMESTAMP
);
