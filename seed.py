from app import create_app
from app.models import db, Product, Category

app = create_app()

with app.app_context():
    print("Seeding database...")

    # Optional: clear existing data (useful while developing)
    db.drop_all()
    db.create_all()

    # --- Create categories ---
    shirts = Category(name="Shirts")
    hoodies = Category(name="Hoodies")
    caps = Category(name="Caps")

    db.session.add_all([shirts, hoodies, caps])
    db.session.commit()

    # --- Create products ---
    products = [
        Product(
            name="Basic Shirt",
            price=1500,
            image="shirt.jpg",
            category=shirts,
            description="High-quality cotton streetwear shirt"
        ),
        Product(
            name="Street Hoodie",
            price=4000,
            image="hoodie.jpg",
            category=hoodies,
            description="High-quality cotton streetwear hoodie"
        ),
        Product(
            name="Classic Cap",
            price=1000,
            image="cap.jpg",
            category=caps,
            description="High-quality cotton streetwear cap"
        ),
        Product(
            name="Premium Hoodie",
            price=5500,
            image="hoodie.jpg",
            category=hoodies,
            description="Premium cotton streetwear hoodie"
        ),
        Product(
            name="Minimal Shirt",
            price=1800,
            image="shirt.jpg",
            category=shirts,
            description="Minimalist cotton streetwear shirt"
        )
    ]

    db.session.add_all(products)
    db.session.commit()

    print("✅ Database seeded successfully!")