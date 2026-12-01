# Django AI service
Install Python 3.11, then:
```powershell
cd C:\MAIS\django_ai
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
Set a strong `DJANGO_SECRET_KEY` and `MAIS_INTERNAL_API_TOKEN` in `.env`.
```powershell
python manage.py makemigrations assistant
python manage.py migrate
python manage.py check
python manage.py test
python manage.py runserver 127.0.0.1:8001
```
Endpoints: `/api/health/`, `/api/system/status/`, and token-protected `/api/chat/`.
Configure `LLAMA_CPP_BASE_URL` and `LLAMA_CPP_MODEL` for a local llama.cpp server. Model weights are not included.
