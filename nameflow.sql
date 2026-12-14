
-- 1. Create Database
CREATE DATABASE IF NOT EXISTS nameflow_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_general_ci;

-- 2. Select Database
USE nameflow_db;

-- 3. Create People Table
CREATE TABLE IF NOT EXISTS people (
    id INT NOT NULL AUTO_INCREMENT,
    full_name VARCHAR(150) NOT NULL,
    date_added TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (id)
) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_general_ci;

-- 4. Insert Sample Data
INSERT INTO people (full_name) VALUES
('Soham Dhadve'),
('Rahul Sharma'),
('Amit Patil');

-- 5. Display All Records
SELECT * FROM people;

-- ==========================================
-- Database Setup Completed
-- ==========================================
