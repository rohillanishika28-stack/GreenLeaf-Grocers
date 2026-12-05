import sqlite3

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

print("\n===== GREENLEAF GROCERS =====")
print("         SALES HISTORY")
print("=============================")

cursor.execute("""
SELECT sale_id, sale_date, total_amount,
       discount, final_amount
FROM Sales
ORDER BY sale_id DESC
""")

sales = cursor.fetchall()

if sales:
    for sale in sales:
        print("\nSale ID:", sale[0])
        print("Sale Date:", sale[1])
        print("Total Amount: Rs.", sale[2])
        print("Discount: Rs.", sale[3])
        print("Final Amount: Rs.", sale[4])
        print("-----------------------------")

    print("\nTotal Recorded Sales:", len(sales))

else:
    print("\nNo sales records found!")

conn.close()