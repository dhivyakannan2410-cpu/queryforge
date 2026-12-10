import sys
import os

# Add the parent directory to the system path so it can find the 'src' folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.db import get_engine
from sqlalchemy import text

engine = get_engine()

sql_script = """
CREATE TABLE IF NOT EXISTS customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    country VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    price DECIMAL(10,2)
);

CREATE TABLE IF NOT EXISTS orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    product_id INT,
    order_date DATE,
    quantity INT,
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);

INSERT INTO customers (name, country) VALUES 
('Alice', 'USA'), ('Bob', 'Canada'), ('Charlie', 'India'), ('David', 'USA');

INSERT INTO products (name, price) VALUES 
('Laptop', 1200.00), ('Mouse', 25.00), ('Keyboard', 75.00), ('Monitor', 300.00);

INSERT INTO orders (customer_id, product_id, order_date, quantity) VALUES 
(1, 1, '2026-01-15', 1), 
(2, 3, '2026-02-10', 2), 
(1, 2, '2026-02-15', 1), 
(3, 1, '2026-03-01', 1), 
(4, 4, '2026-03-05', 2);
"""

with engine.connect() as conn:
    for statement in sql_script.split(';'):
        if statement.strip():
            conn.execute(text(statement))
    conn.commit()
    
print("✅ Database seeded with sample data!")
