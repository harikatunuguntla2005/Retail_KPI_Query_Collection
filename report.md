# Retail KPI Query Collection

## Project Overview
This project analyzes synthetic retail sales data using SQLite and Python.

## Database Details
- Categories: 3
- Products: 6
- Sales: 15
- Unsold products: 1
- Sales with missing region: 1

## Overall KPI Results
- Total sales records: 15
- Total units sold: 115
- Total revenue: Rs. 5240
- Average sale value: Rs. 349.33

## Reconciliation
- Overall revenue: Rs. 5240
- Regional revenue total: Rs. 5240
- Category revenue total: Rs. 5240
- Result: All totals match successfully.

## Key Findings
- Highest revenue category: Electronics (Rs. 4000).
- Highest revenue region: West (Rs. 1400).
- Number of unsold products: 1.
- Missing region sales records: 1.

## Manual Verification
Revenue = Quantity x Unit Price

- Sale 1: 5 x Rs. 50 = Rs. 250
- Sale 5: 1 x Rs. 600 = Rs. 600
- Sale 10: 2 x Rs. 600 = Rs. 1200

## Foreign Key Test
- Invalid product ID 999 was tested.
- The database rejected the invalid foreign key.

## HAVING Example
- HAVING was used to display only categories whose total revenue is greater than Rs. 500.

## Query Results

## 1. South Region Sales

| Sale_ID | Region | Sale_Date | Quantity | Unit_Price | Sale_Value |
| --- | --- | --- | --- | --- | --- |
| 2 | South | 2026-11-02 | 10 | 10 | 100 |
| 6 | South | 2026-11-06 | 3 | 50 | 150 |
| 9 | South | 2026-11-09 | 1 | 400 | 400 |
| 15 | South | 2026-11-15 | 1 | 600 | 600 |

## 2. Top Sales by Value

| Sale_ID | Product_ID | Quantity | Unit_Price | Sale_Value |
| --- | --- | --- | --- | --- |
| 10 | 5 | 2 | 600 | 1200 |
| 4 | 4 | 2 | 400 | 800 |
| 5 | 5 | 1 | 600 | 600 |
| 15 | 5 | 1 | 600 | 600 |
| 9 | 4 | 1 | 400 | 400 |
| 14 | 4 | 1 | 400 | 400 |
| 1 | 1 | 5 | 50 | 250 |
| 11 | 1 | 4 | 50 | 200 |
| 6 | 1 | 3 | 50 | 150 |
| 7 | 2 | 15 | 10 | 150 |

## 3. Regional KPI Summary

| Region | Sales_Count | Total_Units | Total_Revenue | Average_Sale_Value |
| --- | --- | --- | --- | --- |
| West | 3 | 7 | 1400 | 466.67 |
| South | 4 | 15 | 1250 | 312.5 |
| Unknown | 1 | 2 | 1200 | 1200.0 |
| North | 4 | 51 | 1150 | 287.5 |
| East | 3 | 40 | 240 | 80.0 |

## 4. Category Revenue Including Zero Sales

| Category | Sales_Count | Total_Units | Total_Revenue |
| --- | --- | --- | --- |
| Electronics | 6 | 8 | 4000 |
| Stationery | 6 | 45 | 930 |
| Art Supplies | 3 | 62 | 310 |

## 5. Product Sales Including Unsold Products

| Product | Category | Product_Price | Sales_Count | Units_Sold | Total_Revenue | Sales_Status |
| --- | --- | --- | --- | --- | --- | --- |
| Calculator | Electronics | 600 | 3 | 4 | 2400 | Sold |
| USB Drive | Electronics | 400 | 3 | 4 | 1600 | Sold |
| Notebook | Stationery | 50 | 3 | 12 | 600 | Sold |
| Blue Pen | Stationery | 10 | 3 | 33 | 330 | Sold |
| Pencil | Art Supplies | 5 | 3 | 62 | 310 | Sold |
| Sketchbook | Art Supplies | 120 | 0 | 0 | 0 | Not Sold |

## 6. Categories with Revenue Above Rs. 500

| Category | Total_Revenue |
| --- | --- |
| Electronics | 4000 |
| Stationery | 930 |

## 7. Manual Check of Three Sales

| Sale_ID | Quantity | Unit_Price | Sale_Value |
| --- | --- | --- | --- |
| 1 | 5 | 50 | 250 |
| 5 | 1 | 600 | 600 |
| 10 | 2 | 600 | 1200 |


## Limitations
- The data is synthetic and does not represent actual retail sales.
- Missing regions are grouped under Unknown.
- Unsold products have zero observed sales, which does not prove zero customer demand.
