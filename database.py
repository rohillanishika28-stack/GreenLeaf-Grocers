import sqlite3

# Connect to database
conn = sqlite3.connect("greenleaf.db")

cursor = conn.cursor()

# Table 1: Users
cursor.execute("""
CREATE TABLE IF NOT EXISTS Users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL
)
""")

# Table 2: Suppliers
cursor.execute("""
CREATE TABLE IF NOT EXISTS Suppliers (
    supplier_id INTEGER PRIMARY KEY AUTOINCREMENT,
    supplier_name TEXT NOT NULL,
    contact_number TEXT,
    email TEXT,
    address TEXT
)
""")

# Table 3: Products
cursor.execute("""
CREATE TABLE IF NOT EXISTS Products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL,
    stock_quantity INTEGER NOT NULL,
    reorder_level INTEGER DEFAULT 10,
    expiry_date TEXT,
    supplier_id INTEGER,
    FOREIGN KEY (supplier_id)
    REFERENCES Suppliers(supplier_id)
)
""")

# Table 4: Sales
cursor.execute("""
CREATE TABLE IF NOT EXISTS Sales (
    sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sale_date TEXT NOT NULL,
    total_amount REAL NOT NULL,
    discount REAL DEFAULT 0,
    final_amount REAL NOT NULL,
    user_id INTEGER,
    FOREIGN KEY (user_id)
    REFERENCES Users(user_id)
)
""")

# Table 5: Sale Items
cursor.execute("""
CREATE TABLE IF NOT EXISTS Sale_Items (
    sale_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sale_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL,
    subtotal REAL NOT NULL,
    FOREIGN KEY (sale_id)
    REFERENCES Sales(sale_id),
    FOREIGN KEY (product_id)
    REFERENCES Products(product_id)
)
""")

# Save database
conn.commit()

print("GreenLeaf Grocers Database Created!")
print("All 5 tables created successfully!")

conn.close()