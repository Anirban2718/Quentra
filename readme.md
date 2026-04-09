# Quentra

Quentra is a Django-based blogging platform built by **Anirban**. It includes public blog pages, category-based browsing, search, user authentication, comments, and an admin-style dashboard for managing content.

## Features

- User registration and login
- Blog listing and single post pages
- Category-based post filtering
- Search functionality
- Comment system for authenticated users
- Dashboard for managing posts, categories, and users
- Media upload support

## Tech Stack

- Python
- Django
- SQLite
- django-crispy-forms
- crispy-bootstrap4
- Pillow

## Project Structure

- `blog_main/` - project settings, URLs, static files, and forms
- `blogs/` - blog models, views, URLs, and context processors
- `dashboards/` - dashboard views, forms, and management pages
- `assignments/` - additional app models and views
- `templates/` - frontend templates

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Apply migrations:

```bash
python manage.py migrate
```

5. Start the development server:

```bash
python manage.py runserver
```

6. Open `http://127.0.0.1:8000/` in your browser.

## Notes

- The project uses SQLite by default for local development.
- Static files are stored in `blog_main/static/`.
- Uploaded media files are stored in `media/`.

## Author

**Anirban**
