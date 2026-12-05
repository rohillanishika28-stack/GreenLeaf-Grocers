import sqlite3

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

# Add suppliers
suppliers = [
    ("Fresh Farm Suppliers", "9876543210",
     "freshfarm@gmail.com", "Ambala"),
    ("Daily Needs Traders", "9876543211",
     "dailyneeds@gmail.com", "Chandigarh"),
    ("Green Valley Foods", "9876543212",
     "greenvalley@gmail.com", "Punjab")
]

cursor.executemany("""
INSERT INTO Suppliers
(supplier_name, contact_number, email, address)
VALUES (?, ?, ?, ?)
""", suppliers)

# Add grocery products
products = [
    ("Rice", "Grains", 60, 100, 20, "2027-12-31", 1),
    ("Wheat Flour", "Grains", 45, 80, 15, "2027-10-30", 1),
    ("Sugar", "Essentials", 45, 90, 20, "2028-01-31", 2),
    ("Milk", "Dairy", 30, 50, 10, "2026-12-05", 2),
    ("Bread", "Bakery", 40, 40, 10, "2026-12-03", 3),
    ("Cooking Oil", "Essentials", 150, 60, 15, "2027-08-31", 3),
    ("Tea", "Beverages", 120, 70, 10, "2027-11-30", 2),
    ("Salt", "Essentials", 20, 100, 20, "2028-05-31", 1),
    ("Biscuits", "Snacks", 25, 75, 15, "2027-06-30", 3),
    ("Pasta", "Snacks", 50, 65, 15, "2027-09-30", 2)
]

cursor.executemany("""
INSERT INTO Products
(product_name, category, price, stock_quantity,
 reorder_level, expiry_date, supplier_id)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", products)

conn.commit()

print("Suppliers added successfully!")
print("10 grocery products added successfully!")

conn.close()