import sqlite3
from datetime import date, timedelta

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

today = date.today()
next_30_days = today + timedelta(days=30)

print("\n===== GREENLEAF GROCERS =====")
print("       EXPIRY DATE ALERT")
print("=============================")

cursor.execute("""
SELECT product_id, product_name, expiry_date
FROM Products
WHERE expiry_date <= ?
ORDER BY expiry_date
""", (next_30_days.isoformat(),))

products = cursor.fetchall()

if products:
    for product in products:
        expiry = date.fromisoformat(product[2])

        print("\nProduct ID:", product[0])
        print("Product Name:", product[1])
        print("Expiry Date:", product[2])

        if expiry < today:
            print("Status: EXPIRED")
        else:
            print("Status: EXPIRING SOON")

        print("-----------------------------")
else:
    print("\nNo expired or near-expiry products!")

print("\nTotal Products:", len(products))

conn.close()