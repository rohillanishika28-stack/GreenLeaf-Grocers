import sqlite3

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

search_name = input("Enter product name to search: ")

cursor.execute(
    "SELECT * FROM Products WHERE product_name LIKE ?",
    ('%' + search_name + '%',)
)

products = cursor.fetchall()

if products:
    print("\n--- SEARCH RESULTS ---")
    for product in products:
        print("Product ID:", product[0])
        print("Name:", product[1])
        print("Category:", product[2])
        print("Price: Rs.", product[3])
        print("Available Stock:", product[4])
        print("----------------------")
else:
    print("Product not found!")

conn.close()