import sqlite3
import csv

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

file_name = "new_products.csv"

try:
    with open(file_name, "r", newline="") as file:
        reader = csv.DictReader(file)

        count = 0

        for row in reader:
            cursor.execute("""
            INSERT INTO Products
            (product_name, category, price, stock_quantity,
             reorder_level, expiry_date, supplier_id)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                row["product_name"],
                row["category"],
                float(row["price"]),
                int(row["stock_quantity"]),
                int(row["reorder_level"]),
                row["expiry_date"],
                int(row["supplier_id"])
            ))

            count += 1

        conn.commit()
        print(count, "products imported successfully!")

except FileNotFoundError:
    print("CSV file not found!")

except (ValueError, KeyError) as error:
    conn.rollback()
    print("Please check your CSV data:", error)

finally:
    conn.close()