from flask_sqlalchemy import SQLAlchemy
from datetime import date

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    dob = db.Column(db.Date, nullable=False)
    age = db.Column(db.Integer)
    course = db.Column(db.String(100))
    score = db.Column(db.String(10))
    address = db.Column(db.String(200))
    education = db.Column(db.String(100))
    profile_pic = db.Column(db.String(100))
    role = db.Column(db.String(10), default='user')
