# Tech Amplifiers | Django Module 2
Templates, dynamic pages and static files. Python 3.12, Django 5.2 LTS. Sample in-memory data only.

Open the folder containing manage.py in PyCharm. In Windows Command Prompt:

```bat
python -m venv venv
venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py check
python manage.py runserver
```

Open http://127.0.0.1:8000/ . Other paths: /about/, /contact/, /employee/101/, /employee/ (JSON), /admin/. Stop with Ctrl+C. Run `python manage.py test` to execute the included tests. Development only; do not deploy with DEBUG=True or the sample secret key.
