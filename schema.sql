
-- RETAIL KPI QUERY COLLECTION
-- Database schema and synthetic sample data

PRAGMA foreign_keys = ON;

-- Remove old tables when rebuilding the database
DROP TABLE IF EXISTS sales;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS categories;

-- TABLE 1: Categories
CREATE TABLE categories (
    category_id INTEGER PRIMARY KEY,
    category_name TEXT NOT NULL UNIQUE
);

-- TABLE 2: Products
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category_id INTEGER NOT NULL,
    unit_price INTEGER NOT NULL CHECK(unit_price >= 0),

    FOREIGN KEY (category_id)
        REFERENCES categories(category_id)
);

-- TABLE 3: Sales
CREATE TABLE sales (
    sale_id INTEGER PRIMARY KEY,
    product_id INTEGER NOT NULL,
    region TEXT,
    quantity INTEGER NOT NULL CHECK(quantity > 0),
    sale_date TEXT NOT NULL,
    unit_price INTEGER NOT NULL CHECK(unit_price >= 0),

    FOREIGN KEY (product_id)
        REFERENCES products(product_id),

    CHECK (
        length(sale_date) = 10
        AND date(sale_date) = sale_date
    )
);

-- INSERT CATEGORIES
INSERT INTO categories VALUES
(1, 'Stationery'),
(2, 'Electronics'),
(3, 'Art Supplies');

-- INSERT PRODUCTS
INSERT INTO products VALUES
(1, 'Notebook', 1, 50),
(2, 'Blue Pen', 1, 10),
(3, 'Pencil', 3, 5),
(4, 'USB Drive', 2, 400),
(5, 'Calculator', 2, 600),
(6, 'Sketchbook', 3, 120);

-- INSERT 15 SYNTHETIC SALES
INSERT INTO sales VALUES
(1, 1, 'North', 5, '2026-11-01', 50),
(2, 2, 'South', 10, '2026-11-02', 10),
(3, 3, 'East', 20, '2026-11-03', 5),
(4, 4, 'West', 2, '2026-11-04', 400),
(5, 5, 'North', 1, '2026-11-05', 600),
(6, 1, 'South', 3, '2026-11-06', 50),
(7, 2, 'North', 15, '2026-11-07', 10),
(8, 3, 'East', 12, '2026-11-08', 5),
(9, 4, 'South', 1, '2026-11-09', 400),
(10, 5, NULL, 2, '2026-11-10', 600),
(11, 1, 'West', 4, '2026-11-11', 50),
(12, 2, 'East', 8, '2026-11-12', 10),
(13, 3, 'North', 30, '2026-11-13', 5),
(14, 4, 'West', 1, '2026-11-14', 400),
(15, 5, 'South', 1, '2026-11-15', 600);
