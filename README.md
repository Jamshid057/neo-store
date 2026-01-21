# NEO Store - Django E-commerce Project

Django asosida yaratilgan e-commerce loyihasi. PostgreSQL ma'lumotlar bazasi, custom user model va catalog tizimi bilan.

## 🚀 Features

- **Custom User Model** - Email asosida autentifikatsiya
- **Product Catalog** - Category va Product modellari
- **Nested Categories** - Parent-child category struktura
- **User Authentication** - Register, Login, Logout
- **Product Display** - Responsive product cards
- **Admin Panel** - Django admin panel

## 📋 Requirements

- Python 3.14+
- PostgreSQL
- uv (Python package manager) - [Install uv](https://github.com/astral-sh/uv)
- Django 6.0.1
- Pillow (rasm uchun)
- psycopg2-binary (PostgreSQL uchun)

## 🛠️ Installation

### 1. Virtual environment yaratish va faollashtirish

```bash
uv venv
source .venv/bin/activate  # macOS/Linux
# yoki Windows uchun:
# .venv\Scripts\activate
```

### 2. Paketlarni o'rnatish

```bash
uv sync
```


### 3. PostgreSQL Database sozlash

Docker container'da PostgreSQL ishlatayotgan bo'lsangiz:

```bash
docker run -d \
  --name pg \
  -e POSTGRES_PASSWORD=1 \
  -p 5433:5432 \
  postgres:alpine
```

Yoki mavjud PostgreSQL'dan foydalaning.

### 4. Database sozlamalari

`root/settings.py` faylida database sozlamalarini o'zgartiring:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'postgres',        # Database nomi
        'USER': 'postgres',        # Database user
        'PASSWORD': '1',           # Database parol
        'HOST': 'localhost',       # Database host
        'PORT': '5433',            # Database port
    }
}
```

**Eslatma:** Docker container ishlatayotgan bo'lsangiz, `HOST` ni `pg` (container nomi) yoki `localhost` qiling.

### 5. Migrations qo'llash

```bash
uv run python manage.py makemigrations
uv run python manage.py migrate
```

Yoki virtual environment faollashtirilgan bo'lsa:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Superuser yaratish

```bash
uv run python manage.py createsuperuser
```

Yoki virtual environment faollashtirilgan bo'lsa:

```bash
python manage.py createsuperuser
```

Email va parolni kiriting.

## 🏃 Running the Project

```bash
uv run python manage.py runserver
```

Yoki virtual environment faollashtirilgan bo'lsa:

```bash
python manage.py runserver
```

Brauzerda oching: `http://localhost:8000`

## 📁 Project Structure

```
hack/
├── root/                  # Asosiy Django project
│   ├── settings.py        # Sozlamalar
│   ├── urls.py           # Asosiy URL routing
│   ├── wsgi.py
│   └── asgi.py
├── users/                 # User app
│   ├── models.py          # CustomUser model
│   ├── views.py          # Register, Login, Logout views
│   ├── urls.py           # User URLs
│   ├── managers.py       # CustomUserManager
│   └── templates/
│       └── users/
│           ├── register.html
│           └── login.html
├── catalog/               # Catalog app
│   ├── models.py          # Category va Product modellari
│   ├── views.py          # Home va Category views
│   ├── urls.py           # Catalog URLs
│   ├── admin.py          # Admin panel sozlamalari
│   ├── utils.py          # Product directory path
│   └── templates/
│       └── catalog/
│           ├── home.html
│           └── category_list.html
├── media/                 # Upload qilingan fayllar
│   └── catalog/           # Product rasmlari (category struktura bo'yicha)
├── static/                # Static fayllar
├── templates/             # Global templates
├── manage.py
├── pyproject.toml         # Dependencies (uv uchun)
└── uv.lock                # Lock file (uv uchun)
```

## 🔗 URLs

- **Home**: `/` - Barcha productlar
- **Category**: `/category/<parent_slug>/<slug>/` - Category productlari
- **Register**: `/users/register/` - Ro'yxatdan o'tish
- **Login**: `/users/login/` - Tizimga kirish
- **Logout**: `/users/logout` - Tizimdan chiqish
- **Admin**: `/admin/` - Django admin panel

## 👤 User Model

CustomUser model email asosida ishlaydi:

- `email` - Username sifatida
- `first_name` - Ism
- `last_name` - Familiya
- `password` - Hash qilingan parol

## 📦 Models

### Category
- `name` - Category nomi
- `parent` - Parent category (nested structure)
- `slug` - URL uchun slug

### Product
- `name` - Product nomi
- `category` - Category (ForeignKey)
- `price` - Narx
- `quantity` - Miqdor
- `description` - Tavsif
- `photo` - Rasm
- `slug` - URL uchun slug
- `is_active` - Faol yoki yo'q

## 🎨 Features

### Home Page
- Barcha active productlar
- Category sidebar (ochiladi/yopiladi)
- Navbar (Login/Register yoki Logout)

### Category Page
- Category productlari
- Barcha categorylar ro'yxati
- Nested category navigation

### Authentication
- Email asosida register
- Email va password bilan login
- Logout funksiyasi

## 🔧 Configuration

### Database
PostgreSQL ishlatiladi. Docker container'da ishlatayotgan bo'lsangiz, container nomi `pg` bo'lishi kerak.

### Media Files
Rasmlar `media/catalog/` papkasida saqlanadi. Category struktura bo'yicha tashkil etiladi:
- `media/catalog/{category_slug}/{child_category_slug}/{filename}`
- Masalan: `media/catalog/electronics/phones/iphone.png`

### Static Files
Static fayllar `static/` papkasida saqlanadi.

## 📝 Notes

- Development mode'da `DEBUG = True`
- `ALLOWED_HOSTS = ['*']` - barcha hostlar ruxsat etilgan
- Production'da bu sozlamalarni o'zgartirish kerak

## 📄 License

Bu loyiha shaxsiy loyiha.

## 👨‍💻 Author

https://t.me/NE0_57
