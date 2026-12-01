# Windows + XAMPP implementation

## Inspect first
Run in PowerShell:
```powershell
Get-CimInstance Win32_OperatingSystem | Select Caption,Version,BuildNumber
Get-CimInstance Win32_Processor | Select Name
Get-CimInstance Win32_ComputerSystem | Select @{N="RAM_GB";E={[math]::Round($_.TotalPhysicalMemory/1GB,2)}}
python --version
C:\xampp\php\php.exe -v
composer --version
node -v
Get-PSDrive C
```
Do not reinstall XAMPP. Record missing commands.

## Extract
Extract this folder to `C:\MAIS`, not inside `C:\xampp\htdocs`.

## Django
```powershell
cd C:\MAIS\django_ai
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```
Edit `.env`: generate a long random `DJANGO_SECRET_KEY` and `MAIS_INTERNAL_API_TOKEN`. Then:
```powershell
python manage.py makemigrations assistant
python manage.py migrate
python manage.py check
python manage.py test
python manage.py runserver 127.0.0.1:8001
```
Check in another window:
```powershell
Invoke-RestMethod http://127.0.0.1:8001/api/health/
Invoke-RestMethod http://127.0.0.1:8001/api/system/status/
```

## llama.cpp
Install/build llama.cpp separately and obtain a small reputable GGUF model after checking its licence and RAM needs. Model weights are not in this ZIP.
Example:
```powershell
llama-server.exe -m C:\MAIS\models\small-model.gguf --host 127.0.0.1 --port 8080 -c 2048
```
Set `LLAMA_CPP_BASE_URL=http://127.0.0.1:8080/v1` and `LLAMA_CPP_MODEL=local-model` in Django `.env`, then restart Django. Expect slow CPU inference on the target PC.

## Laravel 12
From `C:\MAIS`, after confirming PHP/Composer compatibility:
```powershell
composer create-project laravel/laravel:^12.0 laravel_portal
```
Copy files from this ZIP's `laravel_portal/integration/` into the matching paths in the generated Laravel project. Follow `laravel_portal/README.md`. Configure MySQL in Laravel `.env` after creating a dedicated database in phpMyAdmin.

## First milestone
- Django `manage.py check` and tests pass.
- Migrations complete.
- Health and system-status endpoints work.
- Without llama.cpp, chat reports model unavailable (no fake answer).
- With llama.cpp, chat returns generated text.
- Laravel login-protected dashboard loads and server-side chat reaches Django.
- Django and llama.cpp remain bound to 127.0.0.1.

## Server deployment
A cloud server cannot control your Windows PC unless a separately installed authenticated local agent establishes a secure connection. Never publish a local agent, raw file access, Django development server or llama.cpp endpoint. Use HTTPS, firewall rules, strong authentication, least privilege and a reviewed deployment plan.
