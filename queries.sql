
-- REPORT: 1. South Region Sales
-- Explicit date filter: 1 Nov to 15 Nov 2026

SELECT
    sale_id AS Sale_ID,
    region AS Region,
    sale_date AS Sale_Date,
    quantity AS Quantity,
    unit_price AS Unit_Price,
    quantity * unit_price AS Sale_Value
FROM sales
WHERE region = 'South'
AND sale_date BETWEEN '2026-11-01' AND '2026-11-15'
ORDER BY sale_date, sale_id;


-- REPORT: 2. Top Sales by Value

SELECT
    sale_id AS Sale_ID,
    product_id AS Product_ID,
    quantity AS Quantity,
    unit_price AS Unit_Price,
    quantity * unit_price AS Sale_Value
FROM sales
ORDER BY Sale_Value DESC, sale_id ASC
LIMIT 10;


-- REPORT: 3. Regional KPI Summary

SELECT
    COALESCE(region, 'Unknown') AS Region,
    COUNT(*) AS Sales_Count,
    SUM(quantity) AS Total_Units,
    SUM(quantity * unit_price) AS Total_Revenue,
    ROUND(
        1.0 * SUM(quantity * unit_price) / COUNT(*), 2
    ) AS Average_Sale_Value
FROM sales
GROUP BY COALESCE(region, 'Unknown')
ORDER BY Total_Revenue DESC, Region ASC;


-- REPORT: 4. Category Revenue Including Zero Sales

SELECT
    c.category_name AS Category,
    COUNT(DISTINCT s.sale_id) AS Sales_Count,
    COALESCE(SUM(s.quantity), 0) AS Total_Units,
    COALESCE(
        SUM(s.quantity * s.unit_price), 0
    ) AS Total_Revenue
FROM categories c
LEFT JOIN products p
    ON c.category_id = p.category_id
LEFT JOIN sales s
    ON p.product_id = s.product_id
GROUP BY c.category_id, c.category_name
ORDER BY Total_Revenue DESC, c.category_name ASC;


-- REPORT: 5. Product Sales Including Unsold Products

SELECT
    p.product_name AS Product,
    c.category_name AS Category,
    p.unit_price AS Product_Price,
    COUNT(s.sale_id) AS Sales_Count,
    COALESCE(SUM(s.quantity), 0) AS Units_Sold,
    COALESCE(
        SUM(s.quantity * s.unit_price), 0
    ) AS Total_Revenue,
    CASE
        WHEN COUNT(s.sale_id) = 0 THEN 'Not Sold'
        ELSE 'Sold'
    END AS Sales_Status
FROM products p
JOIN categories c
    ON p.category_id = c.category_id
LEFT JOIN sales s
    ON p.product_id = s.product_id
GROUP BY p.product_id, p.product_name,
         c.category_name, p.unit_price
ORDER BY Total_Revenue DESC, p.product_id ASC;


-- REPORT: 6. Categories with Revenue Above Rs. 500
-- HAVING filters grouped results.

SELECT
    c.category_name AS Category,
    SUM(s.quantity * s.unit_price) AS Total_Revenue
FROM categories c
JOIN products p
    ON c.category_id = p.category_id
JOIN sales s
    ON p.product_id = s.product_id
GROUP BY c.category_id, c.category_name
HAVING SUM(s.quantity * s.unit_price) > 500
ORDER BY Total_Revenue DESC;


-- REPORT: 7. Manual Check of Three Sales

SELECT
    sale_id AS Sale_ID,
    quantity AS Quantity,
    unit_price AS Unit_Price,
    quantity * unit_price AS Sale_Value
FROM sales
WHERE sale_id IN (1, 5, 10)
ORDER BY sale_id;
