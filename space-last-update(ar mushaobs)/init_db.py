from ext import app, db
from models import Movie, Review

with app.app_context():

    db.create_all()