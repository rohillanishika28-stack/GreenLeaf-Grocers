import sqlite3

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

print("\n===== GREENLEAF GROCERS =====")
print("    CATEGORY-WISE SALES REPORT")
print("==============================")

cursor.execute("""
SELECT
    Products.category,
    SUM(Sale_Items.quantity),
    SUM(Sale_Items.subtotal)
FROM Sale_Items
JOIN Products
ON Products.product_id = Sale_Items.product_id
GROUP BY Products.category
ORDER BY SUM(Sale_Items.subtotal) DESC
""")

reports = cursor.fetchall()

if reports:
    for report in reports:
        print("\nCategory:", report[0])
        print("Quantity Sold:", report[1])
        print("Revenue: Rs.", round(report[2], 2))
        print("------------------------------")
else:
    print("\nNo sales records available!")

conn.close()