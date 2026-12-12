# Student Information System (Django + PostgreSQL)

Built from Module 7 (Introduction to Django) and Module 8 (CRUD Web Application).

## Run it
```
python -m venv venv
venv\Scripts\activate            # Windows   (macOS/Linux: source venv/bin/activate)
python -m pip install -r requirements.txt
copy .env.example .env           # then put your PostgreSQL password in .env
python manage.py check
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Test it
```
python manage.py test
```

Live site: https://django-two-liart.vercel.app/accounts/login/
