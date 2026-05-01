# Usuarios MVC con Flask y MySQL

Aplicación web Full Stack en Python y Flask con arquitectura MVC por capas. Incluye registro público, login de administrador y dashboard protegido con CRUD completo de usuarios.

## Estructura

```text
app/
  routes/
models/
repositories/
services/
static/
  css/
  js/
templates/
database.sql
config.py
run.py
```

## Requisitos

- Python 3.10 o superior
- MySQL Server o MariaDB
- pip

## Crear el entorno virtual

En Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

En macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Instalar librerías

```bash
pip install -r requirements.txt
```

## Configurar MySQL

1. Crea la base de datos y tablas ejecutando el script:

```bash
mysql -u root -p < database.sql
```

2. Crea tu archivo `.env` a partir del ejemplo:

```bash
cp .env.example .env
```

En Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

3. Edita `.env` con tus credenciales locales:

```env
SECRET_KEY=una-clave-larga-y-segura
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=tu_password
MYSQL_DATABASE=mvc_usuarios
```

## Ejecutar la aplicación

```bash
python run.py
```

Luego abre:

```text
http://127.0.0.1:5000/register
```

## Credenciales iniciales de administrador

El script `database.sql` crea un administrador activo:

```text
Email: admin@example.com
Password: Admin123!
```

## Rutas principales

- `/register`: registro público de usuarios.
- `/login`: login de administradores.
- `/admin/dashboard`: panel protegido con listado de usuarios.
- `/admin/users/new`: creación manual de usuarios desde el panel.
- `/admin/users/<id>/edit`: edición de usuarios.
- `/admin/users/<id>/delete`: eliminación por POST con confirmación visual.

## Seguridad incluida

- Hash de contraseñas con Werkzeug.
- Variables sensibles en `.env`.
- Dashboard protegido por sesión de administrador.
- Consultas SQL parametrizadas en repositories.
