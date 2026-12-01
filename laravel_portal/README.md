# Laravel 12 integration
Create the real Laravel project from `C:\MAIS`:
```powershell
composer create-project laravel/laravel:^12.0 laravel_portal
```
Copy files from this ZIP's `integration/` folder into matching paths in the generated Laravel app. Add `mais` config from `integration/config-services-snippet.php` to `config/services.php`. Set in Laravel `.env`:
```env
MAIS_DJANGO_URL=http://127.0.0.1:8001
MAIS_INTERNAL_API_TOKEN=the-same-token-as-django
```
The route is protected by Laravel `auth`. Configure MySQL in Laravel `.env` after creating a dedicated database in phpMyAdmin. This ZIP contains the integration layer, not Composer's generated framework vendor files.
