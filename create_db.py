from app import create_app
from app.models import db

# create app instance using your factory
app = create_app()

# create database inside app context
with app.app_context():
    db.create_all()
    print("✅ Database created successfully.")