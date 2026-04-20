# ⚡ Inshorts Clone — Django + Supabase

A full-featured clone of the Inshorts news app built with **Django 4.2** and **Supabase (PostgreSQL)** as the database. News summarized in 60 words or less.

---

## 🚀 Features

| Feature | Details |
|---|---|
| 📰 News Feed | Cards with 60-word summaries, images, category badges |
| 🏷️ Categories | 11 categories: India, World, Business, Tech, Sports, Entertainment, Science, Politics, Health, Auto, Fashion |
| ❤️ Like System | AJAX-powered likes with real-time counts |
| 🔖 Bookmarks | Save articles, manage from bookmarks page |
| 🔍 Search | Full-text search across title, summary, source |
| 👤 Auth | Register/Login/Logout with user profiles |
| 📱 Responsive | Mobile-first dark theme design |
| 🛠️ Admin Panel | Full content management with image preview, word count |
| 🔌 REST API | DRF-powered API at `/api/` |
| 🌱 Seed Data | 20 sample articles with `seed_data` command |

---

## 🛠️ Setup

### 1. Clone & Install

```bash
git clone <repo>
cd inshorts_clone

python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### 2. Configure Supabase

1. Go to [supabase.com](https://supabase.com) → Create a new project
2. Navigate to **Settings → Database** to get your connection details
3. Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

Edit `.env`:
```
SECRET_KEY=your-secret-key-here
DEBUG=True

DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=<your-supabase-db-password>
DB_HOST=db.<your-project-ref>.supabase.co
DB_PORT=5432
DB_SSLMODE=require

SUPABASE_URL=https://<your-project-ref>.supabase.co
SUPABASE_KEY=<your-anon-key>
```

### 3. Run Migrations & Seed

```bash
python manage.py migrate
python manage.py seed_data
```

This creates:
- ✅ 11 categories
- ✅ 20 sample articles with images
- ✅ Admin user: `admin` / `admin123`

### 4. Run the Server

```bash
python manage.py runserver
```

Open: **http://localhost:8000**

Admin: **http://localhost:8000/admin** (admin / admin123)

---

## 📁 Project Structure

```
inshorts_clone/
├── inshorts/              # Django project config
│   ├── settings.py        # Settings with Supabase DB config
│   ├── urls.py            # Root URL patterns
│   └── wsgi.py
├── news/                  # Main app
│   ├── models.py          # Article, Category, Bookmark, Like, UserPreference
│   ├── views.py           # All views (home, detail, bookmarks, auth)
│   ├── admin.py           # Rich admin configuration
│   ├── api.py             # DRF serializers and viewsets
│   ├── urls.py            # App URL patterns
│   ├── api_urls.py        # REST API URLs
│   └── management/
│       └── commands/
│           └── seed_data.py   # Sample data seeder
├── templates/
│   ├── base.html          # Base template with navbar
│   ├── news/
│   │   ├── home.html      # News feed + sidebar
│   │   ├── article_detail.html
│   │   ├── bookmarks.html
│   │   └── profile.html
│   └── registration/
│       ├── login.html
│       └── register.html
├── static/                # CSS, JS, images
├── media/                 # Uploaded article images
├── requirements.txt
├── manage.py
└── .env.example
```

---

## 🔌 REST API

Base URL: `http://localhost:8000/api/`

| Endpoint | Method | Description |
|---|---|---|
| `/api/articles/` | GET | List all articles (paginated) |
| `/api/articles/?category=sports` | GET | Filter by category slug |
| `/api/articles/?search=india` | GET | Search articles |
| `/api/articles/<id>/` | GET | Article detail |
| `/api/articles/featured/` | GET | Featured articles |
| `/api/articles/trending/` | GET | Most viewed articles |
| `/api/categories/` | GET | All categories |

---

## 🗄️ Data Models

```
Category        Article              Bookmark       Like
──────────      ─────────────────    ────────────   ──────────
id              id (UUID)            user           user
name            title                article        article
slug            short_description    created_at     created_at
icon            full_content
color           category (FK)
order           image / image_url
                source_name/url
                is_published
                is_featured
                views
                published_at
```

---

## 🎨 Tech Stack

- **Backend**: Django 4.2, Django REST Framework
- **Database**: Supabase (PostgreSQL via psycopg2)
- **Auth**: Django built-in auth
- **Frontend**: Vanilla HTML/CSS/JS (dark theme, no framework)
- **Fonts**: DM Sans + Space Mono
- **Icons**: Font Awesome 6
- **Static**: WhiteNoise

---

## 🔧 Management Commands

```bash
# Seed with sample data
python manage.py seed_data

# Clear and re-seed
python manage.py seed_data --clear

# Create new superuser
python manage.py createsuperuser

# Collect static files (for production)
python manage.py collectstatic
```

---

## 🚢 Production Deployment

1. Set `DEBUG=False` in `.env`
2. Set `ALLOWED_HOSTS=yourdomain.com`
3. Run `python manage.py collectstatic`
4. Use Gunicorn: `gunicorn inshorts.wsgi:application`
5. Set a strong `SECRET_KEY`
