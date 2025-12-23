from flask import Flask, render_template, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "shoppingguru"

products = [
    {"id": 1, "name": "Men Casual Shirt", "price": 799},
    {"id": 2, "name": "Wireless Headphones", "price": 1499},
    {"id": 3, "name": "Smart Watch", "price": 2999},
    {"id": 4, "name": "Running Shoes", "price": 1999}
]

@app.route("/")
def home():
    return render_template("index.html", products=products)

@app.route("/add/<int:pid>")
def add_to_cart(pid):
    cart = session.get("cart", [])
    cart.append(pid)
    session["cart"] = cart
    return redirect(url_for("home"))

@app.route("/cart")
def cart():
    cart_items = []
    total = 0

    for pid in session.get("cart", []):
        for p in products:
            if p["id"] == pid:
                cart_items.append(p)
                total += p["price"]

    return render_template("cart.html", cart_items=cart_items, total=total)

@app.route("/checkout")
def checkout():
    return render_template("checkout.html")

@app.route("/order")
def order():
    session.pop("cart", None)
    return render_template("order.html")

if __name__ == "__main__":
    app.run(debug=True)
