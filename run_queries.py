
import sqlite3
import re
from pathlib import Path

# ------------------------------------
# STEP 1: PROJECT PATHS
# ------------------------------------

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

DB_PATH = BASE_DIR / "retail.db"

# ------------------------------------
# STEP 2: CONNECT TO SQLITE DATABASE
# ------------------------------------

connection = sqlite3.connect(DB_PATH)
connection.execute("PRAGMA foreign_keys = ON")

print("SQLite database connected successfully!")

# ------------------------------------
# STEP 3: CREATE TABLES AND INSERT DATA
# ------------------------------------

schema_file = BASE_DIR / "schema.sql"

schema_sql = schema_file.read_text(encoding="utf-8")

connection.executescript(schema_sql)

print("Tables created and sample data inserted!")

# ------------------------------------
# STEP 4: TEST INVALID FOREIGN KEY
# ------------------------------------

foreign_key_enabled = connection.execute(
    "PRAGMA foreign_keys"
).fetchone()[0]

if foreign_key_enabled != 1:
    raise RuntimeError("Foreign key enforcement is disabled")

connection.execute("SAVEPOINT foreign_key_test")

foreign_key_test_passed = False

try:
    connection.execute("""
        INSERT INTO sales
        (sale_id, product_id, region, quantity,
         sale_date, unit_price)
        VALUES (999, 999, 'North', 1, '2026-11-16', 50)
    """)

except sqlite3.IntegrityError:
    foreign_key_test_passed = True
    print("Invalid foreign key correctly rejected!")

finally:
    connection.execute("ROLLBACK TO foreign_key_test")
    connection.execute("RELEASE foreign_key_test")

if not foreign_key_test_passed:
    raise AssertionError("Foreign key test failed")

# ------------------------------------
# STEP 5: READ SQL REPORT QUERIES
# ------------------------------------

query_file = BASE_DIR / "queries.sql"

sql_text = query_file.read_text(encoding="utf-8")

parts = re.split(
    r"(?m)^-- REPORT:\s*(.+)$",
    sql_text
)

reports = []

for index in range(1, len(parts), 2):
    report_name = parts[index].strip()
    query = parts[index + 1].strip()

    if query:
        reports.append((report_name, query))

# ------------------------------------
# STEP 6: EXECUTE ALL REPORTS
# ------------------------------------

report_output = []

for report_name, query in reports:

    cursor = connection.execute(query)

    columns = [description[0] for description in cursor.description]
    rows = cursor.fetchall()

    print("\n" + report_name)
    print("-" * 50)

    print(" | ".join(columns))

    for row in rows:
        print(" | ".join(str(value) for value in row))

    report_output.append(f"## {report_name}\n")

    report_output.append(
        "| " + " | ".join(columns) + " |"
    )

    report_output.append(
        "| " + " | ".join(["---"] * len(columns)) + " |"
    )

    for row in rows:
        values = [
            "Unknown" if value is None else str(value)
            for value in row
        ]

        report_output.append(
            "| " + " | ".join(values) + " |"
        )

    report_output.append("")

# ------------------------------------
# STEP 7: CALCULATE OVERALL KPIs
# ------------------------------------

overall = connection.execute("""
    SELECT
        COUNT(*) AS total_sales,
        SUM(quantity) AS total_units,
        SUM(quantity * unit_price) AS total_revenue,
        ROUND(
            1.0 * SUM(quantity * unit_price) / COUNT(*), 2
        ) AS average_sale_value
    FROM sales
""").fetchone()

sales_count, total_units, total_revenue, average_sale = overall

# Regional revenue
regional_total = connection.execute("""
    SELECT SUM(region_revenue)
    FROM (
        SELECT SUM(quantity * unit_price) AS region_revenue
        FROM sales
        GROUP BY COALESCE(region, 'Unknown')
    )
""").fetchone()[0]

# Category revenue
category_total = connection.execute("""
    SELECT SUM(category_revenue)
    FROM (
        SELECT SUM(s.quantity * s.unit_price) AS category_revenue
        FROM categories c
        JOIN products p
            ON c.category_id = p.category_id
        JOIN sales s
            ON p.product_id = s.product_id
        GROUP BY c.category_id
    )
""").fetchone()[0]

# ------------------------------------
# STEP 8: RECONCILIATION CHECK
# ------------------------------------

assert total_revenue == regional_total
assert total_revenue == category_total

print("\nRECONCILIATION SUCCESSFUL!")
print("Overall revenue:", total_revenue)
print("Regional revenue:", regional_total)
print("Category revenue:", category_total)

# ------------------------------------
# STEP 9: GENERATE FINAL FINDINGS
# ------------------------------------

highest_category = connection.execute("""
    SELECT c.category_name,
           SUM(s.quantity * s.unit_price) AS revenue
    FROM categories c
    JOIN products p
        ON c.category_id = p.category_id
    JOIN sales s
        ON p.product_id = s.product_id
    GROUP BY c.category_id
    ORDER BY revenue DESC
    LIMIT 1
""").fetchone()

highest_region = connection.execute("""
    SELECT COALESCE(region, 'Unknown') AS region_name,
           SUM(quantity * unit_price) AS revenue
    FROM sales
    GROUP BY COALESCE(region, 'Unknown')
    ORDER BY revenue DESC
    LIMIT 1
""").fetchone()

unsold_products = connection.execute("""
    SELECT COUNT(*)
    FROM products p
    LEFT JOIN sales s
        ON p.product_id = s.product_id
    WHERE s.sale_id IS NULL
""").fetchone()[0]

missing_regions = connection.execute("""
    SELECT COUNT(*)
    FROM sales
    WHERE region IS NULL
""").fetchone()[0]

manual_checks = connection.execute("""
    SELECT sale_id, quantity, unit_price,
           quantity * unit_price
    FROM sales
    WHERE sale_id IN (1, 5, 10)
    ORDER BY sale_id
""").fetchall()

# ------------------------------------
# STEP 10: WRITE MARKDOWN REPORT
# ------------------------------------

final_report = [
    "# Retail KPI Query Collection",
    "",
    "## Project Overview",
    "This project analyzes synthetic retail sales data using SQLite and Python.",
    "",
    "## Database Details",
    "- Categories: 3",
    "- Products: 6",
    "- Sales: 15",
    "- Unsold products: " + str(unsold_products),
    "- Sales with missing region: " + str(missing_regions),
    "",
    "## Overall KPI Results",
    f"- Total sales records: {sales_count}",
    f"- Total units sold: {total_units}",
    f"- Total revenue: Rs. {total_revenue}",
    f"- Average sale value: Rs. {average_sale}",
    "",
    "## Reconciliation",
    f"- Overall revenue: Rs. {total_revenue}",
    f"- Regional revenue total: Rs. {regional_total}",
    f"- Category revenue total: Rs. {category_total}",
    "- Result: All totals match successfully.",
    "",
    "## Key Findings",
    f"- Highest revenue category: {highest_category[0]} "
    f"(Rs. {highest_category[1]}).",
    f"- Highest revenue region: {highest_region[0]} "
    f"(Rs. {highest_region[1]}).",
    f"- Number of unsold products: {unsold_products}.",
    f"- Missing region sales records: {missing_regions}.",
    "",
    "## Manual Verification",
    "Revenue = Quantity x Unit Price",
    ""
]

for sale in manual_checks:
    sale_id, quantity, price, revenue = sale
    final_report.append(
        f"- Sale {sale_id}: {quantity} x Rs. {price} = Rs. {revenue}"
    )

final_report.extend([
    "",
    "## Foreign Key Test",
    "- Invalid product ID 999 was tested.",
    "- The database rejected the invalid foreign key.",
    "",
    "## HAVING Example",
    "- HAVING was used to display only categories "
    "whose total revenue is greater than Rs. 500.",
    "",
    "## Query Results",
    ""
])

final_report.extend(report_output)

final_report.extend([
    "",
    "## Limitations",
    "- The data is synthetic and does not represent actual retail sales.",
    "- Missing regions are grouped under Unknown.",
    "- Unsold products have zero observed sales, "
    "which does not prove zero customer demand.",
    ""
])

report_text = "\n".join(final_report)

(BASE_DIR / "report.md").write_text(
    report_text,
    encoding="utf-8"
)

(OUTPUT_DIR / "query_results.md").write_text(
    "\n".join(report_output),
    encoding="utf-8"
)

# ------------------------------------
# STEP 11: FINISH
# ------------------------------------

print("\nAll SQL reports executed successfully!")
print("Final Markdown report generated.")
print("Check report.md and outputs folder.")

connection.close()
