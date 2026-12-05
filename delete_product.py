import sqlite3

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

print("\n===== DELETE PRODUCT =====")

cursor.execute(
    "SELECT product_id, product_name, stock_quantity FROM Products"
)

products = cursor.fetchall()

print("\nAvailable Products:")

for product in products:
    print("ID:", product[0],
          "| Name:", product[1],
          "| Stock:", product[2])

product_id = int(input("\nEnter Product ID to delete: "))

cursor.execute(
    "SELECT product_name FROM Products WHERE product_id = ?",
    (product_id,)
)

product = cursor.fetchone()

if product:
    print("\nProduct selected:", product[0])
    confirm = input("Are you sure you want to delete it? (yes/no): ")

    if confirm.lower() == "yes":
        cursor.execute(
            "DELETE FROM Products WHERE product_id = ?",
            (product_id,)
        )
        conn.commit()
        print("\nProduct deleted successfully!")
    else:
        print("\nDeletion cancelled!")
else:
    print("\nProduct ID not found!")

conn.close()