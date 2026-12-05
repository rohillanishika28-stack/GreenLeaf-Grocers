import sqlite3

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

print("\n===== GREENLEAF GROCERS =====")
print("      TOP SELLING PRODUCTS")
print("=============================")

cursor.execute("""
SELECT
    Products.product_name,
    SUM(Sale_Items.quantity) AS total_sold,
    SUM(Sale_Items.subtotal) AS total_revenue
FROM Sale_Items
JOIN Products
ON Products.product_id = Sale_Items.product_id
GROUP BY Products.product_id, Products.product_name
ORDER BY total_sold DESC
LIMIT 10
""")

products = cursor.fetchall()

if products:
    for product in products:
        print("\nProduct:", product[0])
        print("Quantity Sold:", product[1])
        print("Revenue: Rs.", product[2])
        print("-----------------------------")
else:
    print("No sales recorded yet!")

conn.close()