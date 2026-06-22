"""
Seed script to populate the database with sample data.
Run: py seed_data.py (from backend directory with .env configured)
"""
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import SessionLocal, engine
from app.database import Base
from app.models.user import User, UserRole
from app.models.category import Category
from app.models.product import Product
from app.core.security import get_password_hash

Base.metadata.create_all(bind=engine)


def seed():
    db = SessionLocal()
    try:
        # Seed Admin user
        admin = db.query(User).filter(User.email == "admin@ecommerce.com").first()
        if not admin:
            admin = User(
                name="Admin",
                email="admin@ecommerce.com",
                password=get_password_hash("admin123"),
                role=UserRole.admin,
            )
            db.add(admin)

        # Seed sample customer
        customer = db.query(User).filter(User.email == "user@ecommerce.com").first()
        if not customer:
            customer = User(
                name="John Doe",
                email="user@ecommerce.com",
                password=get_password_hash("user123"),
                role=UserRole.user,
            )
            db.add(customer)

        db.flush()

        # Seed categories
        categories_data = [
            {"name": "Electronics", "description": "Phones, laptops, gadgets and accessories"},
            {"name": "Clothing", "description": "Men's and women's fashion"},
            {"name": "Books", "description": "Fiction, non-fiction, textbooks"},
            {"name": "Home & Kitchen", "description": "Furniture, appliances, kitchenware"},
            {"name": "Sports", "description": "Fitness equipment, outdoor gear, sportswear"},
        ]

        categories = {}
        for cat_data in categories_data:
            cat = db.query(Category).filter(Category.name == cat_data["name"]).first()
            if not cat:
                cat = Category(**cat_data)
                db.add(cat)
                db.flush()
            categories[cat_data["name"]] = cat

        # Seed products
        products_data = [
            {
                "name": "iPhone 15 Pro",
                "description": "Apple iPhone 15 Pro with A17 Pro chip, 48MP camera system, and titanium design.",
                "price": 999.99,
                "stock": 50,
                "category_id": categories["Electronics"].id,
                "image_url": "https://images.unsplash.com/photo-1678685888221-cda773a3dcdb?w=400",
            },
            {
                "name": "MacBook Air M3",
                "description": "Supercharged by M3 chip. Up to 18 hours of battery life.",
                "price": 1299.99,
                "stock": 30,
                "category_id": categories["Electronics"].id,
                "image_url": "https://images.unsplash.com/photo-1611186871525-ac463e2a9f03?w=400",
            },
            {
                "name": "Sony WH-1000XM5",
                "description": "Industry-leading noise canceling wireless headphones.",
                "price": 349.99,
                "stock": 75,
                "category_id": categories["Electronics"].id,
                "image_url": "https://images.unsplash.com/photo-1583394838336-acd977736f90?w=400",
            },
            {
                "name": "Classic White Tee",
                "description": "Premium 100% organic cotton crew-neck t-shirt.",
                "price": 29.99,
                "stock": 200,
                "category_id": categories["Clothing"].id,
                "image_url": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400",
            },
            {
                "name": "Denim Jacket",
                "description": "Vintage-inspired denim jacket with a modern fit.",
                "price": 79.99,
                "stock": 100,
                "category_id": categories["Clothing"].id,
                "image_url": "https://images.unsplash.com/photo-1543076447-215ad9ba6923?w=400",
            },
            {
                "name": "Atomic Habits",
                "description": "Tiny Changes, Remarkable Results by James Clear.",
                "price": 16.99,
                "stock": 150,
                "category_id": categories["Books"].id,
                "image_url": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400",
            },
            {
                "name": "The Pragmatic Programmer",
                "description": "Your Journey To Mastery, 20th Anniversary Edition.",
                "price": 49.99,
                "stock": 60,
                "category_id": categories["Books"].id,
                "image_url": "https://images.unsplash.com/photo-1515879218367-8466d910aaa4?w=400",
            },
            {
                "name": "Yoga Mat Premium",
                "description": "Extra thick non-slip yoga mat with alignment lines.",
                "price": 39.99,
                "stock": 120,
                "category_id": categories["Sports"].id,
                "image_url": "https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=400",
            },
            {
                "name": "Coffee Maker Pro",
                "description": "12-cup programmable coffee maker with built-in grinder.",
                "price": 89.99,
                "stock": 45,
                "category_id": categories["Home & Kitchen"].id,
                "image_url": "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=400",
            },
            {
                "name": "Samsung 4K Monitor",
                "description": "32-inch 4K UHD monitor with HDR10+ and 144Hz refresh rate.",
                "price": 499.99,
                "stock": 25,
                "category_id": categories["Electronics"].id,
                "image_url": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=400",
            },
        ]

        for prod_data in products_data:
            existing = db.query(Product).filter(Product.name == prod_data["name"]).first()
            if not existing:
                product = Product(**prod_data)
                db.add(product)

        db.commit()
        print("Database seeded successfully!")
        print("Admin: admin@ecommerce.com / admin123")
        print("User:  user@ecommerce.com / user123")

    except Exception as e:
        db.rollback()
        print(f"Seeding failed: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()
