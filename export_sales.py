import sqlite3
import csv

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

cursor.execute("""
SELECT sale_id, sale_date, total_amount,
       discount, final_amount
FROM Sales
""")

sales = cursor.fetchall()

with open("sales_report.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Sale ID",
        "Sale Date",
        "Total Amount",
        "Discount",
        "Final Amount"
    ])

    writer.writerows(sales)

print("Sales report exported successfully!")
print("File created: sales_report.csv")

conn.close()