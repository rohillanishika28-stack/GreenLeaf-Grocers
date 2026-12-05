import sqlite3

# Connect to database
conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

# Display all products
cursor.execute("SELECT * FROM Products")

products = cursor.fetchall()

print("\n========== GREENLEAF GROCERS ==========")
print("             PRODUCT LIST")
print("=======================================")

for product in products:
    print("---------------------------------------")
    print("Product ID:", product[0])
    print("Product Name:", product[1])
    print("Category:", product[2])
    print("Price: Rs.", product[3])
    print("Available Stock:", product[4])
    print("Reorder Level:", product[5])
    print("Expiry Date:", product[6])

print("---------------------------------------")
print("Total Products:", len(products))

conn.close()