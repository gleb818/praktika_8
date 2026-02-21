# Каталог товаров - Практическая работа №8

Веб-приложение для каталога товаров с использованием FastAPI (backend) и HTML/CSS/JS (frontend).

## Скриншоты для отчета

### 1. Главная страница сайта
![Главная страница](dev_img/site.jpg)

### 2. Swagger документация API
![Swagger API](dev_img/swagger.jpg)

### 3. Запуск сервера Uvicorn
![Uvicorn запуск](dev_img/uvicorn_run.jpg)

### 4. Структура базы данных
![База данных](dev_img/db_image.jpg)

### 5. Подключение к базе данных (database.py)
![Подключение БД](dev_img/db_connection.jpg)

### 6. Главный файл приложения (main.py)
![Main.py](dev_img/main_py.jpg)

### 7. Pydantic схемы (schemas.py)
![Schemas](dev_img/schemas.jpg)

## Структура проекта

```
├── backend/
│   ├── app/
│   │   ├── database/
│   │   │   ├── database.py      # Настройка подключения к БД
│   │   │   ├── models.py        # Модели SQLAlchemy
│   │   │   └── migrations.py    # Создание таблиц и начальные данные
│   │   ├── routes/
│   │   │   └── products.py      # Маршруты API
│   │   ├── main.py              # Главный файл приложения
│   │   ├── schemas.py           # Pydantic схемы
│   │   └── settings.py          # Настройки приложения
│   ├── requirements.txt         # Зависимости Python
│   └── run.py                   # Запуск сервера
├── frontend/
│   ├── index.html               # Главная страница
│   ├── style.css                # Стили
│   └── script.js                # JavaScript логика
├── photo_cards/                 # Изображения товаров
│   ├── samsung_phone.png
│   ├── laptop.png
│   ├── sony.jpg
│   ├── footbolka.jpg
│   ├── jeans.jpg
│   └── python_book.jpg
└── README.md
```

## Установка и запуск

### Backend

1. Установите зависимости:
```bash
cd backend
pip install -r requirements.txt
```

2. Запустите сервер:
```bash
python run.py
```

Сервер запустится на http://127.0.0.1:8000

### Frontend

Откройте файл `frontend/index.html` в браузере или используйте локальный сервер:
```bash
cd frontend
python -m http.server 8080
```

Затем откройте http://localhost:8080

## API Endpoints

- `GET /products/all` - Получить все товары
- `GET /products/get/{id}` - Получить товар по ID
- `GET /docs` - Swagger документация (http://127.0.0.1:8000/docs)

## База данных

Используется SQLite3 с двумя связанными таблицами:
- `categories` - Категории товаров
- `products` - Товары (связь с categories через category_id)

База данных создается автоматически при первом запуске сервера.

## Изображения товаров

Изображения хранятся в папке `photo_cards/` и раздаются через FastAPI как статические файлы.
Сервер автоматически монтирует эту папку по адресу `http://127.0.0.1:8000/photo_cards/`

Для добавления новых товаров:
1. Поместите изображение в папку `photo_cards/`
2. Обновите путь в базе данных (например: `photo_cards/new_product.jpg`)

## Просмотр базы данных

Используйте:
- SQLite Viewer (онлайн)
- Расширение "SQLite" для VS Code
- DB Browser for SQLite

Файл БД: `backend/products.db`

---

## Технологии

**Backend:**
- FastAPI - современный веб-фреймворк для Python
- SQLAlchemy - ORM для работы с базой данных
- SQLite3 - легковесная встраиваемая база данных
- Pydantic - валидация данных и схемы
- Uvicorn - ASGI сервер

**Frontend:**
- HTML5 - структура страницы
- CSS3 - стили с градиентами и анимациями
- JavaScript (ES6+) - асинхронные запросы к API
- Fetch API - для HTTP запросов

## Особенности реализации

✅ RESTful API с двумя маршрутами  
✅ Связанные таблицы в БД (categories ↔ products)  
✅ Автоматические миграции при запуске  
✅ CORS настроен для работы фронтенда  
✅ Статические файлы (изображения) через FastAPI  
✅ Адаптивный дизайн с анимациями  
✅ Модальные окна для деталей товара  
✅ Swagger документация из коробки
