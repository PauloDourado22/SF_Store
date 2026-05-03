from flask import Flask, session
from .models import db
from dotenv import load_dotenv
import os
from app.models import Category


load_dotenv()

def create_app():
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static"
    )

    # config
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///store.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # init db
    db.init_app(app)

    # stripe (if you use it here)
    import stripe
    stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

    @app.context_processor
    def inject_cart_count():
        from flask import session
        cart = session.get("cart", {})
        return dict(cart_count=sum(cart.values()))
    
    @app.context_processor
    def inject_categories():
        return dict(categories=Category.query.all())

    # register routes
    from .routes.store import bp as store_bp
    from .routes.auth import bp as auth_bp
    from .routes.cart import bp as cart_bp
    from .routes.payments import bp as payments_bp

    app.register_blueprint(store_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(payments_bp)

    return app