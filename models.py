from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(256), nullable=False)
    
    # Exercise 1: Role-based access
    role = db.Column(db.String(20), default='viewer', nullable=False)
    
    # Exercise 2: Profile management
    full_name = db.Column(db.String(150), nullable=False)
    # Changed to nullable=True to better support the logic in your app.py upload check
    image_filename = db.Column(db.String(150), nullable=True, default='default.png')

class Student(db.Model):
    __tablename__ = 'students'
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)