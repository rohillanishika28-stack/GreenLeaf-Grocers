import sqlite3
from datetime import datetime

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

print("\n===== GREENLEAF GROCERS =====")
print("          RECORD SALE")
print("=============================")

cursor.execute("""
SELECT product_id, product_name, price, stock_quantity
FROM Products
""")

products = cursor.fetchall()

print("\nAvailable Products:")
for product in products:
    print("ID:", product[0],
          "| Name:", product[1],
          "| Price: Rs.", product[2],
          "| Stock:", product[3])

product_id = int(input("\nEnter Product ID: "))
cursor.execute("""
SELECT product_name, price, stock_quantity
FROM Products
WHERE product_id = ?
""", (product_id,))

product = cursor.fetchone()

if product:
    name, price, stock = product

    quantity = int(input("Enter quantity sold: "))

    if quantity > 0 and quantity <= stock:

        total = price * quantity
        discount = float(input("Enter discount amount (0 if none): "))

        if discount < 0 or discount > total:
            print("Invalid discount amount!")
        else:
            final_amount = total - discount

            cursor.execute("""
            INSERT INTO Sales
            (sale_date, total_amount, discount, final_amount)
            VALUES (?, ?, ?, ?)
            """, (datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                  total, discount, final_amount))

            sale_id = cursor.lastrowid

            cursor.execute("""
            INSERT INTO Sale_Items
            (sale_id, product_id, quantity, unit_price, subtotal)
            VALUES (?, ?, ?, ?, ?)
            """, (sale_id, product_id, quantity, price, total))

            cursor.execute("""
            UPDATE Products
            SET stock_quantity = stock_quantity - ?
            WHERE product_id = ?
            """, (quantity, product_id))

            conn.commit()

            print("\n===== BILL SUMMARY =====")
            print("Product:", name)
            print("Quantity:", quantity)
            print("Total Amount: Rs.", total)
            print("Discount: Rs.", discount)
            print("Final Amount: Rs.", final_amount)
            print("\nSale recorded successfully!")
            print("Stock updated successfully!")

    else:
        print("Invalid quantity or insufficient stock!")

else:
    print("Product ID not found!")

conn.close()