from app import app
from models import db

with app.app_context():
    print(db.metadata.tables.keys())