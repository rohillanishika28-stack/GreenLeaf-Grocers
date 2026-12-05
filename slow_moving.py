import sqlite3

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

print("\n===== GREENLEAF GROCERS =====")
print("     SLOW-MOVING PRODUCTS")
print("=============================")

cursor.execute("""
SELECT
    Products.product_name,
    Products.stock_quantity,
    COALESCE(SUM(Sale_Items.quantity), 0) AS total_sold
FROM Products
LEFT JOIN Sale_Items
ON Products.product_id = Sale_Items.product_id
GROUP BY Products.product_id, Products.product_name,
         Products.stock_quantity
ORDER BY total_sold ASC
""")

products = cursor.fetchall()

for product in products:
    print("\nProduct Name:", product[0])
    print("Available Stock:", product[1])
    print("Total Quantity Sold:", product[2])

    if product[2] == 0:
        print("Status: Not Sold Yet")
    else:
        print("Status: Slow-Moving Report")

    print("-----------------------------")

conn.close()