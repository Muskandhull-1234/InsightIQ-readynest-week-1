CREATE DATABASE IF NOT EXISTS insightiq_db;
USE insightiq_db;

CREATE TABLE IF NOT EXISTS customers_dim (
    customer_id VARCHAR(20) PRIMARY KEY,
    city VARCHAR(50),
    segment VARCHAR(30)
);

CREATE TABLE IF NOT EXISTS sales_orders (
    order_id VARCHAR(20) PRIMARY KEY,
    order_date DATE NOT NULL,
    customer_id VARCHAR(20) NOT NULL,
    region VARCHAR(20) NOT NULL,
    category VARCHAR(50) NOT NULL,
    quantity INT NOT NULL CHECK (quantity > 0),
    sales DECIMAL(10, 2) NOT NULL CHECK (sales >= 0),
    FOREIGN KEY (customer_id) REFERENCES customers_dim(customer_id)
);

INSERT IGNORE INTO customers_dim (customer_id, city, segment) VALUES
('CUST1', 'Delhi', 'Retail'),
('CUST2', 'Bengaluru', 'Retail'),
('CUST3', 'Kolkata', 'SMB'),
('CUST4', 'Jaipur', 'Retail');

INSERT IGNORE INTO sales_orders (order_id, order_date, customer_id, region, category, quantity, sales) VALUES
('ORD1', '2026-01-05', 'CUST1', 'North', 'Electronics', 2, 12000.00),
('ORD2', '2026-01-08', 'CUST2', 'South', 'Clothing', 3, 4500.00),
('ORD3', '2026-01-12', 'CUST3', 'East', 'Home', 1, 3200.00),
('ORD4', '2026-01-15', 'CUST1', 'West', 'Electronics', 1, 8500.00),
('ORD5', '2026-01-18', 'CUST4', 'North', 'Clothing', 4, 6000.00);