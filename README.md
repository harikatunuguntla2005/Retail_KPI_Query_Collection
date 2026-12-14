
# Retail KPI Query Collection

## 1. Project Description

This project analyzes synthetic retail sales data using SQLite, SQL and Python.

The objective is to generate useful business reports such as regional revenue, category revenue, product sales and average sale value.

## 2. Technologies Used

- Python 3
- SQLite
- SQL
- Python sqlite3 module
- VS Code

## 3. Database Structure

The database contains three tables:

1. Categories
2. Products
3. Sales

Each table has a primary key.

Foreign keys connect products to categories and sales to products.

## 4. Dataset Details

- 3 categories
- 6 products
- 15 synthetic sales
- Integer rupee prices
- ISO-formatted sale dates
- One unsold product
- One missing region

## 5. Project Files

- schema.sql: Creates tables and inserts sample data.
- queries.sql: Contains analytical SQL queries.
- run_queries.py: Executes SQL queries using Python.
- README.md: Project documentation.
- report.md: Final report and findings.
- retail.db: Generated SQLite database.
- outputs/: Contains query result output.

## 6. Prerequisites

- Python 3 installed.
- SQLite support through Python sqlite3.
- VS Code or another Python editor.

No additional Python packages are required.

## 7. How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the following command:

python run_queries.py

4. The program creates the SQLite database.
5. It creates tables and inserts synthetic data.
6. It tests foreign key validation.
7. It executes all SQL reports.
8. It generates report.md and outputs/query_results.md.

The project runs locally and does not require an internet connection.

## 8. Reports Generated

1. South region sales details.
2. Top sales by value.
3. Regional KPI summary.
4. Category revenue.
5. Product sales including unsold products.
6. Categories with revenue above Rs. 500.
7. Manual verification of selected sales.

## 9. Key Findings

- Total revenue: Rs. 5240.
- Total units sold: 115.
- Total sales records: 15.
- Average sale value: Rs. 349.33.
- Electronics generated the highest category revenue of Rs. 4000.
- West generated the highest regional revenue of Rs. 1400.
- One product had zero sales.

## 10. Validation and Testing

- Invalid foreign key insertion was rejected.
- Nonnegative price validation is implemented.
- Quantity validation is implemented.
- Missing region is represented as Unknown.
- Revenue reconciliation was successful.
- Three sales were manually verified.

## 11. Limitations

The dataset is synthetic and does not represent actual retail business transactions.

Missing regions are grouped as Unknown.

An unsold product indicates no recorded sales in this sample, not necessarily zero customer demand.

Average sale value uses the number of sale records as its denominator.
