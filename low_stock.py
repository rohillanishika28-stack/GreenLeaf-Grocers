import sqlite3

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

print("\n===== LOW STOCK ALERT =====")

cursor.execute("""
SELECT product_id, product_name, stock_quantity, reorder_level
FROM Products
WHERE stock_quantity <= reorder_level
""")

products = cursor.fetchall()

if products:
    print("\nProducts that need restocking:\n")

    for product in products:
        print("Product ID:", product[0])
        print("Product Name:", product[1])
        print("Available Stock:", product[2])
        print("Reorder Level:", product[3])
        print("----------------------------")
else:
    print("\nGreat! No products are running low on stock.")

print("\nTotal Low Stock Products:", len(products))

conn.close()