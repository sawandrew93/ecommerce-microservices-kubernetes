import os
import psycopg2
import psycopg2.extras
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

CART_SERVICE_URL = "http://cart-service:7000"
CATALOG_SERVICE_URL = "http://product-catalog-service:6000"

def get_db_connection():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "postgres"),
        port=os.environ.get("DB_PORT", "5432"),
        dbname=os.environ.get("DB_NAME", "ecommerce"),
        user=os.environ.get("DB_USER", "admin"),
        password=os.environ.get("DB_PASSWORD", "admin123")
    )

@app.route("/checkout/<user_id>", methods=["POST"])
def checkout(user_id):
    # Step 1: Get cart items
    cart_resp = requests.get(f"{CART_SERVICE_URL}/cart/{user_id}")
    cart_items = cart_resp.json().get("cart", [])

    # Step 2: Get product catalog
    catalog_resp = requests.get(f"{CATALOG_SERVICE_URL}/catalog/products")
    catalog = {str(p["id"]): p for p in catalog_resp.json()}

    # Step 3: Calculate total
    total = 0
    order_items = []
    for item in cart_items:
        if item in catalog:
            product = catalog[item]
            total += product["price"]
            order_items.append(product)

    # Step 4: Save to Postgres
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO orders (user_id, items, total) VALUES (%s, %s, %s)",
        (user_id, psycopg2.extras.Json(order_items), total)
    )
    conn.commit()
    cur.close()
    conn.close()

    # Step 5: Return summary
    return jsonify({
        "user": user_id,
        "items": order_items,
        "total": total
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

