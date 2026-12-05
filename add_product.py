import sqlite3

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

print("\n===== ADD NEW PRODUCT =====")

print("\nAvailable Suppliers:")
cursor.execute("SELECT * FROM Suppliers")
suppliers = cursor.fetchall()

for supplier in suppliers:
    print(supplier[0], "-", supplier[1])

name = input("\nEnter product name: ")
category = input("Enter category: ")
price = float(input("Enter price: "))
stock = int(input("Enter stock quantity: "))
reorder = int(input("Enter reorder level: "))
expiry = input("Enter expiry date (YYYY-MM-DD): ")
supplier_id = int(input("Enter supplier ID: "))

cursor.execute("""
INSERT INTO Products
(product_name, category, price, stock_quantity,
reorder_level, expiry_date, supplier_id)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", (name, category, price, stock, reorder, expiry, supplier_id))

conn.commit()

print("\nProduct added successfully!")

conn.close()