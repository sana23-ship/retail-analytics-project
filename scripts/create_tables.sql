CREATE DATABASE retail_analytics;

--Drop tables if they exist(for testing)
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS inventory;

--Table 1: Customers
CREATE TABLE customers(
    customer_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20),
    city VARCHAR(50),
    state VARCHAR(50),
    country VARCHAR(50),
    signup_date DATE NOT NULL,
    customer_segment VARCHAR(20) -- 'Pemium', 'Regular', 'Budget'
);

--Table 2: Products
CREATE TABLE products(
    product_id SERIAL PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL, -- 'Electronics', 'Clothing', 'Home', 'Books'
    price DECIMAL(10, 2) NOT NULL,
    cost DECIMAL(10, 2) NOT NULL,
    supplier VARCHAR(100)
);

--Table 3: Orders
CREATE TABLE orders(
    order_id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL,
    order_date DATE NOT NULL,
    order_status VARCHAR(20) NOT NULL, -- 'Completed','Cancelled', 'Returned'
    total_amount DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) 
);

--Table 4: Order Items (Many-to-Many relationship between Orders and Products)
CREATE TABLE order_items(
    order_item_id SERIAL PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(10, 2) NOT NULL, -- Price at the time of order can differ from current price
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

--Table 5: Inventory
CREATE TABLE inventory(
    inventory_id SERIAL PRIMARY KEY,
    product_id INT NOT NULL UNIQUE, --Each product has one inventory record
    stock_quantity INT NOT NULL,
    last_restock_date DATE,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

--Create Indexes for faster queries
CREATE INDEX idx_orders_customer_id ON orders(customer_id);
CREATE INDEX idx_order_items_order_id ON order_items(order_id);
CREATE INDEX idx_order_items_product_id ON order_items(product_id);
CREATE INDEX idx_orders_order_date ON orders(order_date);