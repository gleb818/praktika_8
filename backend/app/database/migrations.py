from app.database.database import engine, SessionLocal
from app.database.models import Base, Category, Product

def create_tables():
    """Создание всех таблиц в базе данных"""
    Base.metadata.create_all(bind=engine)
    print("Таблицы успешно созданы")

def seed_data():
    """Заполнение базы данных начальными данными"""
    db = SessionLocal()
    
    try:
        # Проверяем, есть ли уже данные
        if db.query(Category).count() > 0:
            print("База данных уже содержит данные")
            return
        
        # Создаем категории
        categories = [
            Category(name="Электроника", description="Электронные устройства и гаджеты"),
            Category(name="Одежда", description="Мужская и женская одежда"),
            Category(name="Книги", description="Художественная и техническая литература"),
        ]
        db.add_all(categories)
        db.commit()
        
        # Создаем товары
        products = [
            Product(name="Смартфон Samsung Galaxy", description="Современный смартфон с отличной камерой", 
                   price=45000.00, image_url="photo_cards/samsung_phone.png", category_id=1),
            Product(name="Ноутбук Lenovo", description="Мощный ноутбук для работы и игр", 
                   price=75000.00, image_url="photo_cards/laptop.png", category_id=1),
            Product(name="Наушники Sony", description="Беспроводные наушники с шумоподавлением", 
                   price=15000.00, image_url="photo_cards/sony.jpg", category_id=1),
            Product(name="Футболка", description="Хлопковая футболка высокого качества", 
                   price=1500.00, image_url="photo_cards/footbolka.jpg", category_id=2),
            Product(name="Джинсы", description="Классические джинсы", 
                   price=3500.00, image_url="photo_cards/jeans.jpg", category_id=2),
            Product(name="Python для начинающих", description="Учебник по программированию на Python", 
                   price=1200.00, image_url="photo_cards/python_book.jpg", category_id=3),
        ]
        db.add_all(products)
        db.commit()
        
        print("Данные успешно добавлены в базу")
        
    except Exception as e:
        print(f"Ошибка при заполнении базы данных: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_tables()
    seed_data()
