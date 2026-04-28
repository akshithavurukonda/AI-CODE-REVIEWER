release: cd backend && python manage.py migrate
web: cd backend && gunicorn code_reviewer_project.wsgi --log-file -
