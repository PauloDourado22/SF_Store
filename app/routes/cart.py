from flask import Blueprint, session, redirect, url_for, render_template
from app.models import Product, db

bp = Blueprint("cart", __name__)


# ADD ITEM
@bp.route("/add-to-cart/<int:product_id>")
def add_to_cart(product_id):
    cart = session.get("cart", {})
    pid = str(product_id)

    cart[pid] = cart.get(pid, 0) + 1
    session["cart"] = cart

    return redirect(url_for("store.home"))


# REMOVE ONE UNIT
@bp.route("/remove-item/<int:product_id>")
def remove_item(product_id):
    cart = session.get("cart", {})
    pid = str(product_id)

    if pid in cart:
        cart[pid] -= 1
        if cart[pid] <= 0:
            del cart[pid]

    session["cart"] = cart
    return redirect(url_for("cart.cart"))


# DELETE ENTIRE ITEM
@bp.route("/delete-item/<int:product_id>")
def delete_item(product_id):
    cart = session.get("cart", {})
    pid = str(product_id)

    cart.pop(pid, None)
    session["cart"] = cart

    return redirect(url_for("cart.cart"))


# CART PAGE
@bp.route("/cart")
def cart():
    cart = session.get("cart", {})
    products = []
    total = 0

    for product_id, qty in cart.items():
        product = db.session.get(Product, int(product_id))
        if product:
            product.quantity = qty
            products.append(product)
            total += product.price * qty

    return render_template("cart.html", products=products, total=total)


# CART COUNT (used in navbar)
def get_cart_count():
    cart = session.get("cart", {})
    return sum(cart.values())