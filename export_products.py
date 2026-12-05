import sqlite3
import csv

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

cursor.execute("""
SELECT product_id, product_name, category, price,
       stock_quantity, reorder_level, expiry_date
FROM Products
""")

products = cursor.fetchall()

with open("products_report.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Product ID",
        "Product Name",
        "Category",
        "Price",
        "Stock Quantity",
        "Reorder Level",
        "Expiry Date"
    ])

    writer.writerows(products)

print("Product data exported successfully!")
print("File created: products_report.csv")

conn.close()