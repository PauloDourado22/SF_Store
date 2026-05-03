from flask import Blueprint, session, redirect, url_for
from app.models import Product
import stripe
from app.routes.cart import get_cart_count

bp = Blueprint("payments", __name__)

@bp.route("/create-checkout-session", methods=["POST"])
def create_checkout_session():
    cart = session.get("cart", {})
    line_items = []

    for product_id, qty in cart.items():
        product = Product.query.get(int(product_id))

        if product:
            line_items.append({
                "price_data": {
                    "currency": "eur",
                    "product_data": {
                        "name": product.name,
                    },
                    "unit_amount": product.price,
                },
                "quantity": qty,
            })

    checkout_session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        line_items=line_items,
        mode="payment",
        success_url=url_for("payments.success", _external=True),
        cancel_url=url_for("cart.cart", _external=True),
    )

    return redirect(checkout_session.url)


@bp.route("/success")
def success():
    session.pop("cart", None)
    return "Payment successful!"


@bp.route("/cancel")
def cancel():
    return "Payment cancelled."