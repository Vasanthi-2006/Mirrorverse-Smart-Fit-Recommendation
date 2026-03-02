from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(100), unique=True, nullable=False)
    name = db.Column(db.String(100))
    body_type = db.Column(db.String(50))  # hourglass, pear, apple, rectangle, triangle, etc.
    measurements = db.Column(db.JSON)  # bust, waist, hips, shoulder, etc.
    preferences = db.Column(db.JSON)  # color, style, budget, etc.
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<User {self.user_id}>'

class Product(db.Model):
    __tablename__ = 'products'
    
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.String(100), unique=True, nullable=False)
    name = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(50))  # dress, top, pant, accessory, etc.
    price = db.Column(db.Float)
    style = db.Column(db.String(100))  # casual, formal, sporty, etc.
    colors = db.Column(db.JSON)
    sizes = db.Column(db.JSON)  # Available sizes
    fit_notes = db.Column(db.Text)  # Tips about fit
    body_types_recommended = db.Column(db.JSON)  # Body types this suits
    url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Product {self.product_id}>'

class Accessory(db.Model):
    __tablename__ = 'accessories'
    
    id = db.Column(db.Integer, primary_key=True)
    accessory_id = db.Column(db.String(100), unique=True, nullable=False)
    name = db.Column(db.String(200), nullable=False)
    type = db.Column(db.String(100))  # bag, shoes, jewelry, scarf, etc.
    price = db.Column(db.Float)
    colors = db.Column(db.JSON)
    styles = db.Column(db.JSON)  # Compatible styles
    skin_tones = db.Column(db.JSON)  # Recommended skin tones
    body_types = db.Column(db.JSON)  # Suitable for body types
    url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Accessory {self.accessory_id}>'

class Hairstyle(db.Model):
    __tablename__ = 'hairstyles'
    
    id = db.Column(db.Integer, primary_key=True)
    hairstyle_id = db.Column(db.String(100), unique=True, nullable=False)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    face_shapes = db.Column(db.JSON)  # Suitable face shapes
    hair_textures = db.Column(db.JSON)  # Compatible textures
    skin_tones = db.Column(db.JSON)  # Recommended tones
    body_types = db.Column(db.JSON)  # Suitable body types
    image_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Hairstyle {self.hairstyle_id}>'

class Recommendation(db.Model):
    __tablename__ = 'recommendations'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(100), nullable=False)
    item_id = db.Column(db.String(100))
    item_type = db.Column(db.String(50))  # dress, accessory, hairstyle
    score = db.Column(db.Float)  # Recommendation score
    reason = db.Column(db.Text)  # Why this is recommended
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Recommendation {self.user_id} -> {self.item_id}>'
