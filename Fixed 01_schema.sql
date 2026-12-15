-- Bar Operations Dashboard — schema
-- Synthetic POS data only, modeled on a high-volume airport bar.
-- MySQL. Run this first, then load the CSVs in data/full/.
-- Corrected assumptions Dec 14, 2026: AM shift 05:45-13:00, PM shift 13:00-21:00.
--
-- IMPORTANT FIX Dec 14, 2026: transactions.transaction_id is NOT the
-- primary key. The dataset deliberately contains 112 duplicate
-- transaction_ids (a cleaning exercise), so a PK on transaction_id
-- would reject the load. Each table has a surrogate load_id instead,
-- and transaction_id is a plain INT. Same for transaction_items:
-- no FK from transaction_items to transactions, because transaction_id
-- is not unique until it is cleaned — the FK to menu_items stays.

CREATE DATABASE IF NOT EXISTS bar_operations;
USE bar_operations;

CREATE TABLE IF NOT EXISTS employees (
    employee_id VARCHAR(10) PRIMARY KEY,
    role VARCHAR(20) NOT NULL
);

CREATE TABLE IF NOT EXISTS shifts (
    shift_id INT PRIMARY KEY,
    employee_id VARCHAR(10) NOT NULL,
    shift_date DATE NOT NULL,
    shift_start TIME NOT NULL,
    shift_end TIME NOT NULL,
    role VARCHAR(20) NOT NULL,
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
);

CREATE TABLE IF NOT EXISTS menu_items (
    item_id INT PRIMARY KEY,
    item_name VARCHAR(100) NOT NULL,
    category VARCHAR(30) NOT NULL,
    subcategory VARCHAR(30) NOT NULL,
    list_price DECIMAL(6,2) NOT NULL,
    cost_estimate DECIMAL(6,2)
);

CREATE TABLE IF NOT EXISTS transactions (
    load_id INT AUTO_INCREMENT PRIMARY KEY,
    transaction_id INT NOT NULL,
    transaction_datetime DATETIME NOT NULL,
    shift_id INT NOT NULL,
    employee_id VARCHAR(10) NOT NULL,
    payment_type VARCHAR(10) NOT NULL,
    guest_count INT NOT NULL,
    subtotal DECIMAL(8,2) NOT NULL,
    tax DECIMAL(8,2) NOT NULL,
    tip_amount DECIMAL(8,2),
    total DECIMAL(8,2) NOT NULL,
    FOREIGN KEY (shift_id) REFERENCES shifts(shift_id),
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
);

CREATE TABLE IF NOT EXISTS transaction_items (
    load_id INT AUTO_INCREMENT PRIMARY KEY,
    transaction_id INT NOT NULL,
    item_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(6,2) NOT NULL,
    line_total DECIMAL(8,2) NOT NULL,
    FOREIGN KEY (item_id) REFERENCES menu_items(item_id)
);
