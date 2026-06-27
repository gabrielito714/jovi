<<<<<<< HEAD
# Kovi - Proyecto Django

Sistema web monolítico Django para la marca Kovi, con formulario de captación de clientes, listado protegido y panel administrativo.

## Estructura principal

- `manage.py` - entrada de consola de Django.
- `kovi_project/` - configuración del proyecto Django.
- `kovi_app/` - aplicación principal con modelos, formularios, vistas y URLs.
- `templates/` - plantillas HTML para la home, página de éxito y el apartado de usuario.
- `.gitignore` - archivos y carpetas excluidos del repositorio.

## Requisitos

- Python 3.14
- Django 6.0.6
- SQLite (incluido en Python)

## Instalación local

1. Abre PowerShell en la carpeta del proyecto:
   ```powershell
   cd "c:/Users/PERSONAL/OneDrive/Desktop/jovi KOVI"
   ```
2. Activa el entorno virtual si es necesario:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
3. Instala dependencias si no están instaladas:
   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
   > Si no existe `requirements.txt`, instala Django manualmente:
   ```powershell
   .\.venv\Scripts\python.exe -m pip install django==6.0.6
   ```
4. Aplica las migraciones:
   ```powershell
   .\.venv\Scripts\python.exe manage.py migrate
   ```
5. Ejecuta el servidor de desarrollo:
   ```powershell
   .\.venv\Scripts\python.exe manage.py runserver 0.0.0.0:8000
   ```

## Uso

- Home: `http://127.0.0.1:8000/`
- Página de login de usuario: `http://127.0.0.1:8000/usuario/login/`
- Listado de registros protegido: `http://127.0.0.1:8000/usuario/registros/`
- Panel admin: `http://127.0.0.1:8000/admin/`

## Credenciales de administrador

- Usuario: `admin`
- Contraseña: `elvis2026`

## Notas

- El campo `telefono` está validado para aceptar solo números y sugiere un formato de Bolivia.
- El login de usuario usa el mismo sistema de autentificación de Django que el administrador.
- El sistema guarda los registros de clientes en `db.sqlite3`.

## Opciones adicionales

Si quieres, puedo agregar:
- `requirements.txt` para dependencias.
- un script de inicialización o `README` con comandos de Git detallados.
=======
# jovi
>>>>>>> origin/main
