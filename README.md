## install

uv venv
.venv\Scripts\activate

uv pip install django

uv pip freeze > requirements.txt
uv pip install -r requirements.txt

django-admin startproject raktseva
cd raktseva
python manage.py runserver

Ctrl + Shift + P -> Python: Select Interpreter -> .venv (your project folder)

## migration

python manage.py makemigrations
python manage.py migrate

## tailwind

uv pip install django-tailwind
uv pip install 'django-tailwind[reload]'

python -m ensurepip --upgrade
python -m pip install --upgrade pip

python manage.py tailwind init (for run)
python manage.py tailwind install

terminal 2: python manage.py tailwind start

{% load static tailwind_tags %} <- layout.html  
{% tailwind_css %} <- after title

setting -> apps -> tailwind , theme, "django_browser_reload",
TAILWIND_APP_NAME = 'theme'
INTERNAL_IPS = ['127.0.0.1']
setting(main) -> NPM_BIN_PATH = r"C:\Program Files\nodejs\npm.cmd"

middleware = "django_browser_reload.middleware.BrowserReloadMiddleware",

## css file

make css file in static folder
{% load static %} -> (layout.html top)

<Link rel="stylesheet" href="{% static 'style.css' %}" />  add after title
setting -> add last 
import os
STATIC_URL = "static/"
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]

## Apps

python manage.py startapp donor
setting(main) -> apps = 'blood'

update url and views
add link in urls.py(main)

## file

step 1: raktseva -> new file -> views.py
step 2: templates(folder) -> index.html
step 3: views.py(main) -> add views
step 4: urls.py(main) -> add urls
step 5: setting.py(main) -> TEMPLATES = "DIRS": ['templates'],

## superuser admin
python manage.py createsuperuser

## donor list
make models.py -> Register in admin.py -> migrate -> show admin site

Show Admin Data in Donor Page -> views.py(blood) and url(blood)

