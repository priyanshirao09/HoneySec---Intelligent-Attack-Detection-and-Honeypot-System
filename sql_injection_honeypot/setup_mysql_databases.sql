-- ================================================================
-- HoneySec - Complete MySQL Database Setup Script
-- Run this entire file in phpMyAdmin > SQL tab
-- ================================================================


-- ================================================================
-- PART 1: REAL USER DATABASE
-- ================================================================

CREATE DATABASE IF NOT EXISTS real_user_database;
USE real_user_database;

-- Create users table
CREATE TABLE IF NOT EXISTS users (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    username    VARCHAR(50)  NOT NULL UNIQUE,
    password    VARCHAR(255) NOT NULL,   -- SHA-256 hex digest
    email       VARCHAR(100) NOT NULL UNIQUE,
    full_name   VARCHAR(100),
    phone       VARCHAR(20),
    role        VARCHAR(20)  DEFAULT 'user',
    is_active   TINYINT(1)   DEFAULT 1,
    created_at  DATETIME     DEFAULT CURRENT_TIMESTAMP
);

-- Create sessions table
CREATE TABLE IF NOT EXISTS sessions (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    user_id     INT NOT NULL,
    session_token VARCHAR(255),
    ip_address  VARCHAR(45),
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ----------------------------------------------------------------
-- Insert real users with SHA-256 hashed passwords
--
-- Password hashes (SHA-256):
--   admin123   -> 240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a3
--   demo123    -> 3c59dc048e8850243be8079a5c74d079d6e1bef2be56a8f498b2b98b7c38db7
--   alice2024  -> 990db0f63c8be0c2e1ff05e9e5a36c5803d30be434888459e2c3b3a8d7e36b78
-- ----------------------------------------------------------------

INSERT INTO users (username, password, email, full_name, phone, role, is_active)
VALUES
  ('admin',    '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9',
               'admin@company.com',   'Administrator', '+91-9000000001', 'admin', 1),
  ('demo',     'd3ad9315b7be5dd53b31a273b3b3aba5defe700808305aa16a3062b76658a791',
               'demo@company.com',    'Demo User',     '+91-9000000002', 'user',  1),
  ('alice',    'c6dee797ec6f6a713e1c1204ea035fee5aaadb3fb3973dce760736957ff0b500',
               'alice@company.com',   'Alice Smith',   '+91-9000000003', 'user',  1)
ON DUPLICATE KEY UPDATE
  password  = VALUES(password),
  email     = VALUES(email),
  full_name = VALUES(full_name),
  role      = VALUES(role);


-- ================================================================
-- PART 2: HONEYPOT FAKE DATABASE
-- ================================================================

CREATE DATABASE IF NOT EXISTS honeypot_fake_database;
USE honeypot_fake_database;

-- Fake users table (with sensitive-looking bait data)
CREATE TABLE IF NOT EXISTS users (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    username     VARCHAR(50),
    password     VARCHAR(255),
    email        VARCHAR(100),
    full_name    VARCHAR(100),
    credit_card  VARCHAR(30),
    ssn          VARCHAR(20),
    bank_account VARCHAR(30),
    salary       VARCHAR(20),
    address      VARCHAR(255),
    phone        VARCHAR(20),
    role         VARCHAR(30),
    created_at   DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Attack logs table
CREATE TABLE IF NOT EXISTS attack_logs (
    id                   INT AUTO_INCREMENT PRIMARY KEY,
    timestamp            DATETIME     DEFAULT CURRENT_TIMESTAMP,
    ip_address           VARCHAR(45),
    user_agent           TEXT,
    attack_payload       TEXT,
    username_attempted   VARCHAR(255),
    password_attempted   VARCHAR(255),
    timezone             VARCHAR(50),
    attack_type          VARCHAR(100) DEFAULT 'SQL Injection',
    additional_info      TEXT
);

-- Insert convincing fake bait users
INSERT INTO users
  (username, password, email, full_name, credit_card, ssn, bank_account, salary, address, phone, role)
VALUES
  ('admin',     'FAKE_HASH_admin_NOT_REAL',    'admin@fakecorp.com',
   'Admin User',      '4532-1234-5678-9012', '123-45-6789',
   'HDFC-0001-2345-6789', '$95,000', '12 Fake St, Mumbai', '+91-9111111111', 'Administrator'),
  ('root',      'FAKE_HASH_root_NOT_REAL',     'root@fakecorp.com',
   'Root Access',     '5412-9876-5432-1098', '987-65-4321',
   'SBI-0002-3456-7890',  '$110,000','45 Decoy Ave, Delhi',  '+91-9222222222', 'Root User'),
  ('superuser', 'FAKE_HASH_super_NOT_REAL',    'super@fakecorp.com',
   'Super User',      '4916-3456-7890-1234', '555-12-3456',
   'ICICI-0003-4567-8901', '$88,000','7 Bait Lane, Pune',   '+91-9333333333', 'Superuser'),
  ('db_admin',  'FAKE_HASH_dbadmin_NOT_REAL',  'dbadmin@fakecorp.com',
   'DB Admin',        '6011-2345-6789-0123', '444-11-2222',
   'AXIS-0004-5678-9012',  '$75,000','3 Trap Rd, Surat',    '+91-9444444444', 'DB Administrator'),
  ('sysop',     'FAKE_HASH_sysop_NOT_REAL',    'sysop@fakecorp.com',
   'System Operator', '3782-8224-6310-0054', '333-22-1111',
   'BOB-0005-6789-0123',   '$68,000','9 Lure Blvd, Jaipur', '+91-9555555555', 'System Operator')
ON DUPLICATE KEY UPDATE
  email     = VALUES(email),
  full_name = VALUES(full_name);


-- ================================================================
-- VERIFY SETUP
-- ================================================================

-- Show real users (no passwords)
SELECT 'real_user_database.users' AS `Table`, username, email, role FROM real_user_database.users;

-- Show honeypot users
SELECT 'honeypot_fake_database.users' AS `Table`, username, email, credit_card, ssn
FROM honeypot_fake_database.users;

-- ================================================================
-- END OF SETUP
-- ================================================================
