import sqlite3

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

print("\n===== GREENLEAF GROCERS =====")
print("       SUPPLIER DETAILS")
print("=============================")

cursor.execute("""
SELECT supplier_id, supplier_name,
       contact_number, email, address
FROM Suppliers
""")

suppliers = cursor.fetchall()

if suppliers:
    for supplier in suppliers:
        print("\nSupplier ID:", supplier[0])
        print("Supplier Name:", supplier[1])
        print("Contact Number:", supplier[2])
        print("Email:", supplier[3])
        print("Address:", supplier[4])
        print("-----------------------------")

    print("Total Suppliers:", len(suppliers))
else:
    print("No suppliers found!")

conn.close()