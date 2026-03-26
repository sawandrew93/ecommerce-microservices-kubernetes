from flask import Flask, request, jsonify
import redis

app = Flask(__name__)

# Connect to Redis (hostname will be the Kubernetes service name)
r = redis.Redis(host="redis", port=6379, decode_responses=True)

@app.route("/cart/add", methods=["POST"])
def add_to_cart():
    product_id = request.json.get("product_id")
    user_id = request.json.get("user_id", "guest")
    r.sadd(f"cart:{user_id}", product_id)
    return jsonify({"message": f"Added product {product_id} to cart for {user_id}."})

@app.route("/cart/<user_id>", methods=["GET"])
def get_cart(user_id):
    items = r.smembers(f"cart:{user_id}")
    return jsonify({"cart": list(items)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7000)

