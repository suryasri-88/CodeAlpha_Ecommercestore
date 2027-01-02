# Simple E-commerce Store
 
A basic online store built with Django, as part of my Full Stack Development internship tasks.
 
## Features
- Product listing and product details pages
- Shopping cart
- User registration, login and logout
- Order processing with stock updates
- Admin panel to manage products and orders
 
## Tech stack
HTML, CSS, Django 5.2 (Python), SQLite
 
## How to run (Windows)
Open a terminal in the folder that contains `manage.py`:
 
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver
 
Add products at http://127.0.0.1:8000/admin and open the store at http://127.0.0.1:8000
 