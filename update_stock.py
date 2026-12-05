import sqlite3

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

print("\n===== UPDATE PRODUCT STOCK =====")

cursor.execute("SELECT product_id, product_name, stock_quantity FROM Products")
products = cursor.fetchall()

print("\nAvailable Products:")

for product in products:
    print("ID:", product[0],
          "| Name:", product[1],
          "| Stock:", product[2])

product_id = int(input("\nEnter Product ID: "))

cursor.execute(
    "SELECT product_name, stock_quantity FROM Products WHERE product_id = ?",
    (product_id,)
)

product = cursor.fetchone()

if product:
    print("Product:", product[0])
    print("Current Stock:", product[1])

    new_stock = int(input("Enter New Stock Quantity: "))

    if new_stock >= 0:
        cursor.execute(
            "UPDATE Products SET stock_quantity = ? WHERE product_id = ?",
            (new_stock, product_id)
        )

        conn.commit()
        print("\nStock updated successfully!")
    else:
        print("\nStock cannot be negative!")
else:
    print("\nProduct ID not found!")

conn.close()