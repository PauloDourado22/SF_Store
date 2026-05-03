from flask import Blueprint, render_template
from app.models import Product, Category
from app.routes.cart import get_cart_count

bp = Blueprint("store", __name__)

@bp.route("/")
def home():
    products = Product.query.all()
    return render_template("index.html", products=products, cart_count=get_cart_count())

@bp.route("/category/<int:category_id>")
def category(category_id):
    products = Product.query.filter_by(category_id=category_id).all()
    categories = Category.query.all()

    return render_template(
        "index.html",
        products=products,
        categories=categories
    )

@bp.route("/product/<int:product_id>")
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template("product_detail.html", product=product, show_sidebar=True)