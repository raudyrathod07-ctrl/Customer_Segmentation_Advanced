
CREATE DATABASE IF NOT EXISTS customer_segmentation;

USE customer_segmentation;

CREATE TABLE IF NOT EXISTS customers (
    customer_id VARCHAR(40) PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(160),
    city VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id VARCHAR(40) NOT NULL,
    purchase_date DATE NOT NULL,
    amount DECIMAL(12,2) NOT NULL,

    FOREIGN KEY (customer_id)
    REFERENCES customers(customer_id)
    ON DELETE CASCADE
);

USE customer_segmentation;

INSERT INTO customers
(customer_id, name, email, city)
VALUES
('C001','Aarav Sharma','aarav@gmail.com','Nagpur'),
('C002','Diya Patel','diya@gmail.com','Pune'),
('C003','Rohan Verma','rohan@gmail.com','Mumbai'),
('C004','Anaya Singh','anaya@gmail.com','Nashik'),
('C005','Vivaan Joshi','vivaan@gmail.com','Nagpur'),
('C006','Isha Gupta','isha@gmail.com','Pune'),
('C007','Aditya Rao','aditya@gmail.com','Mumbai'),
('C008','Meera Shah','meera@gmail.com','Nagpur');


INSERT INTO transactions
(customer_id, purchase_date, amount)
VALUES
('C001','2026-11-01',1500),
('C001','2026-11-10',2500),
('C001','2026-11-20',1800),
('C002','2026-10-05',500),
('C002','2026-10-15',700),
('C003','2026-11-15',3000),
('C003','2026-11-25',2500),
('C004','2026-09-10',300),
('C004','2026-09-20',400),
('C005','2026-11-18',1200),
('C005','2026-11-28',1500),
('C006','2026-10-12',800),
('C006','2026-10-22',900),
('C007','2026-11-05',4000),
('C007','2026-11-25',3500),
('C008','2026-10-01',200);

SELECT * FROM customers;

SELECT * FROM transactions;