-- ============================================================
--  Script SQL para crear la base de datos de la Librería
--  Ejecutar como usuario root o con privilegios suficientes
-- ============================================================

-- 1. Crear la base de datos con soporte para caracteres especiales
CREATE DATABASE IF NOT EXISTS libreria_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

-- 2. Crear un usuario específico para la aplicación (opcional pero recomendado)
-- CREATE USER IF NOT EXISTS 'libreria_user'@'localhost' IDENTIFIED BY 'LibreriaPass123!';
-- GRANT ALL PRIVILEGES ON libreria_db.* TO 'libreria_user'@'localhost';
-- FLUSH PRIVILEGES;

-- 3. Seleccionar la base de datos
USE libreria_db;

-- Verificar que se creó correctamente
SHOW DATABASES LIKE 'libreria_db';
