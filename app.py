
import os
import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

DATABASE = os.path.join(os.path.dirname(__file__), "greenleaf.db")


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/products")
def products():
    search = request.args.get("search", "").strip()

    conn = get_db_connection()

    if search:
        product_list = conn.execute(
            "SELECT * FROM Products WHERE product_name LIKE ? ORDER BY product_id",
            ('%' + search + '%',)
        ).fetchall()
    else:
        product_list = conn.execute(
            "SELECT * FROM Products ORDER BY product_id"
        ).fetchall()

    conn.close()

    return render_template(
        "products.html",
        products=product_list,
        search=search
    )


@app.route("/add-product", methods=["GET", "POST"])
def add_product():
    if request.method == "POST":
        name = request.form["product_name"]
        category = request.form["category"]
        price = request.form["price"]
        stock = request.form["stock_quantity"]
        reorder = request.form["reorder_level"]
        expiry = request.form["expiry_date"]
        supplier = request.form["supplier_id"]

        conn = get_db_connection()

        conn.execute("""
            INSERT INTO Products
            (product_name, category, price, stock_quantity,
             reorder_level, expiry_date, supplier_id)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (name, category, price, stock, reorder, expiry, supplier))

        conn.commit()
        conn.close()

        return redirect("/products")

    return render_template("add_product.html")


@app.route("/update-stock", methods=["GET", "POST"])
def update_stock():
    message = ""

    if request.method == "POST":
        product_id = request.form["product_id"]
        quantity = request.form["stock_quantity"]

        conn = get_db_connection()

        product = conn.execute(
            "SELECT product_id FROM Products WHERE product_id = ?",
            (product_id,)
        ).fetchone()

        if product:
            conn.execute(
                "UPDATE Products SET stock_quantity = ? WHERE product_id = ?",
                (quantity, product_id)
            )
            conn.commit()
            message = "Stock updated successfully!"
        else:
            message = "Product ID not found."

        conn.close()

    return render_template("update_stock.html", message=message)
@app.route("/low-stock")
def low_stock():
    conn = get_db_connection()

    products = conn.execute("""
        SELECT * FROM Products
        WHERE stock_quantity <= reorder_level
        ORDER BY stock_quantity
    """).fetchall()

    conn.close()

    return render_template("low_stock.html", products=products)
from datetime import date, timedelta
@app.route("/expiry-alerts")
def expiry_alerts():
    today = date.today()
    next_month = today + timedelta(days=30)

    conn = get_db_connection()

    products = conn.execute("""
        SELECT * FROM Products
        WHERE expiry_date BETWEEN ? AND ?
        ORDER BY expiry_date
    """, (today.isoformat(), next_month.isoformat())).fetchall()

    conn.close()

    return render_template("expiry_alerts.html", products=products)
@app.route("/billing", methods=["GET", "POST"])
def billing():
    conn = get_db_connection()

    products = conn.execute(
        "SELECT * FROM Products ORDER BY product_name"
    ).fetchall()

    conn.close()

    return render_template("billing.html", products=products)
@app.route("/sales-history")
def sales_history():
    conn = get_db_connection()

    sales = conn.execute("""
        SELECT
            sale_id,
            sale_date,
            total_amount,
            discount,
            final_amount
        FROM Sales
        ORDER BY sale_id DESC
    """).fetchall()

    conn.close()

    return render_template(
        "sales_history.html",
        sales=sales
    )
@app.route("/sales-report")
def sales_report():
    conn = get_db_connection()

    reports = conn.execute("""
        SELECT
            DATE(sale_date) AS sale_day,
            COUNT(sale_id) AS total_bills,
            SUM(total_amount) AS total_revenue,
            SUM(discount) AS total_discount,
            SUM(final_amount) AS net_revenue
        FROM Sales
        GROUP BY DATE(sale_date)
        ORDER BY sale_day DESC
    """).fetchall()

    conn.close()

    return render_template(
        "sales_report.html",
        reports=reports
    )
@app.route("/top-products")
def top_products():
    conn = get_db_connection()

    products = conn.execute("""
        SELECT
            Products.product_name,
            SUM(Sale_Items.quantity) AS total_quantity_sold,
            SUM(Sale_Items.subtotal) AS total_sales
        FROM Sale_Items
        JOIN Products
        ON Sale_Items.product_id = Products.product_id
        GROUP BY Products.product_id, Products.product_name
        ORDER BY total_quantity_sold DESC
        LIMIT 10
    """).fetchall()

    conn.close()

    return render_template(
        "top_products.html",
        products=products
    )
@app.route("/category-report")
def category_report():
    conn = get_db_connection()

    categories = conn.execute("""
        SELECT
            Products.category,
            SUM(Sale_Items.quantity) AS total_quantity_sold,
            SUM(Sale_Items.subtotal) AS total_revenue
        FROM Sale_Items
        JOIN Products
        ON Sale_Items.product_id = Products.product_id
        GROUP BY Products.category
        ORDER BY total_revenue DESC
    """).fetchall()

    conn.close()

    return render_template(
        "category_report.html",
        categories=categories
    )
@app.route("/slow-moving")
def slow_moving():
    conn = get_db_connection()

    products = conn.execute("""
        SELECT
            Products.product_id,
            Products.product_name,
            Products.stock_quantity,
            COALESCE(SUM(Sale_Items.quantity), 0) AS total_sold
        FROM Products
        LEFT JOIN Sale_Items
            ON Products.product_id = Sale_Items.product_id
        GROUP BY Products.product_id, Products.product_name,
                 Products.stock_quantity
        HAVING total_sold <= 2
        ORDER BY total_sold ASC
    """).fetchall()

    conn.close()

    return render_template(
        "slow_moving.html",
        products=products
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
