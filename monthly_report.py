import sqlite3

conn = sqlite3.connect("greenleaf.db")
cursor = conn.cursor()

print("\n===== GREENLEAF GROCERS =====")
print("       MONTHLY SALES REPORT")
print("=============================")

cursor.execute("""
SELECT
    strftime('%Y-%m', sale_date) AS month,
    COUNT(sale_id),
    SUM(final_amount)
FROM Sales
GROUP BY month
ORDER BY month
""")

reports = cursor.fetchall()

if reports:
    for report in reports:
        print("\nMonth:", report[0])
        print("Total Sales:", report[1])
        print("Total Revenue: Rs.", round(report[2], 2))
        print("-----------------------------")
else:
    print("\nNo sales records available!")

conn.close()