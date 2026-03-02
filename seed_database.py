"""
Seed database with sample products and recommendations
Run this script to populate initial data
"""

import json
import sys
sys.path.insert(0, 'backend')

from app import app, db
from database.models import Product, Accessory, Hairstyle

def seed_products():
    """Add sample products to database"""
    products = [
        {
            'product_id': 'dress_001',
            'name': 'Classic Wrap Dress',
            'category': 'dress',
            'price': 3500,
            'style': 'casual',
            'colors': ['black', 'navy', 'red'],
            'sizes': ['XS', 'S', 'M', 'L', 'XL'],
            'fit_notes': 'Versatile wrap style, fits most body types',
            'body_types_recommended': ['hourglass', 'pear', 'apple'],
            'url': 'https://example.com/wrap-dress'
        },
        {
            'product_id': 'dress_002',
            'name': 'A-Line Midi Dress',
            'category': 'dress',
            'price': 4200,
            'style': 'formal',
            'colors': ['black', 'white', 'burgundy'],
            'sizes': ['XS', 'S', 'M', 'L', 'XL', 'XXL'],
            'fit_notes': 'Flattering A-line silhouette',
            'body_types_recommended': ['pear', 'inverted_triangle'],
            'url': 'https://example.com/a-line-dress'
        },
        {
            'product_id': 'dress_003',
            'name': 'Empire Waist Dress',
            'category': 'dress',
            'price': 3000,
            'style': 'casual',
            'colors': ['coral', 'mint', 'peach'],
            'sizes': ['XS', 'S', 'M', 'L', 'XL'],
            'fit_notes': 'Comfortable and flattering',
            'body_types_recommended': ['apple', 'rectangle'],
            'url': 'https://example.com/empire-dress'
        }
    ]

    with app.app_context():
        for product_data in products:
            existing = Product.query.filter_by(product_id=product_data['product_id']).first()
            if not existing:
                product = Product(
                    **product_data,
                    colors=json.dumps(product_data['colors']),
                    sizes=json.dumps(product_data['sizes']),
                    body_types_recommended=json.dumps(product_data['body_types_recommended'])
                )
                db.session.add(product)
                print(f"Added product: {product_data['name']}")
        
        db.session.commit()
        print(f"✓ Products seeded successfully")

def seed_accessories():
    """Add sample accessories to database"""
    accessories = [
        {
            'accessory_id': 'acc_001',
            'name': 'Gold Chain Necklace',
            'type': 'jewelry',
            'price': 2500,
            'colors': ['gold', 'rose_gold'],
            'styles': ['casual', 'formal'],
            'skin_tones': ['fair', 'medium', 'deep'],
            'body_types': ['hourglass', 'pear', 'rectangle'],
            'url': 'https://example.com/gold-necklace'
        },
        {
            'accessory_id': 'acc_002',
            'name': 'Black Heeled Pumps',
            'type': 'shoes',
            'price': 4500,
            'colors': ['black', 'nude'],
            'styles': ['casual', 'formal'],
            'skin_tones': ['fair', 'medium', 'deep'],
            'body_types': ['hourglass', 'apple', 'rectangle'],
            'url': 'https://example.com/pumps'
        },
        {
            'accessory_id': 'acc_003',
            'name': 'Brown Leather Tote',
            'type': 'bag',
            'price': 5000,
            'colors': ['brown', 'camel'],
            'styles': ['casual'],
            'skin_tones': ['fair', 'medium', 'deep'],
            'body_types': ['all'],
            'url': 'https://example.com/tote-bag'
        }
    ]

    with app.app_context():
        for acc_data in accessories:
            existing = Accessory.query.filter_by(accessory_id=acc_data['accessory_id']).first()
            if not existing:
                accessory = Accessory(
                    **acc_data,
                    colors=json.dumps(acc_data['colors']),
                    styles=json.dumps(acc_data['styles']),
                    skin_tones=json.dumps(acc_data['skin_tones']),
                    body_types=json.dumps(acc_data['body_types'])
                )
                db.session.add(accessory)
                print(f"Added accessory: {acc_data['name']}")
        
        db.session.commit()
        print(f"✓ Accessories seeded successfully")

def seed_hairstyles():
    """Add sample hairstyles to database"""
    hairstyles = [
        {
            'hairstyle_id': 'hair_001',
            'name': 'Wavy Shoulder-Length',
            'description': 'Soft waves with shoulder-length cut',
            'face_shapes': ['oval', 'round', 'square'],
            'hair_textures': ['straight', 'wavy'],
            'skin_tones': ['fair', 'medium', 'deep'],
            'body_types': ['hourglass', 'pear', 'rectangle'],
            'image_url': 'https://example.com/wavy-hair'
        },
        {
            'hairstyle_id': 'hair_002',
            'name': 'Sleek Bob',
            'description': 'Modern, sleek bob cut',
            'face_shapes': ['oval', 'square', 'heart'],
            'hair_textures': ['straight', 'wavy'],
            'skin_tones': ['fair', 'medium', 'deep'],
            'body_types': ['apple', 'triangle', 'inverted_triangle'],
            'image_url': 'https://example.com/bob-hair'
        },
        {
            'hairstyle_id': 'hair_003',
            'name': 'Curly Layers',
            'description': 'Voluminous curly layers',
            'face_shapes': ['diamond', 'rectangle', 'round'],
            'hair_textures': ['curly', 'coily'],
            'skin_tones': ['fair', 'medium', 'deep'],
            'body_types': ['all'],
            'image_url': 'https://example.com/curly-hair'
        }
    ]

    with app.app_context():
        for hair_data in hairstyles:
            existing = Hairstyle.query.filter_by(hairstyle_id=hair_data['hairstyle_id']).first()
            if not existing:
                hairstyle = Hairstyle(
                    **hair_data,
                    face_shapes=json.dumps(hair_data['face_shapes']),
                    hair_textures=json.dumps(hair_data['hair_textures']),
                    skin_tones=json.dumps(hair_data['skin_tones']),
                    body_types=json.dumps(hair_data['body_types'])
                )
                db.session.add(hairstyle)
                print(f"Added hairstyle: {hair_data['name']}")
        
        db.session.commit()
        print(f"✓ Hairstyles seeded successfully")

if __name__ == '__main__':
    print("🌱 Seeding database...\n")
    seed_products()
    print()
    seed_accessories()
    print()
    seed_hairstyles()
    print("\n✅ Database seeding completed!")
