# Proyecto Cumpleaños

Aplicación web hecha con Django para calcular la edad a partir del nombre y la fecha de nacimiento. También indica si la persona cumple años hoy y, en ese caso, muestra una cuenta regresiva.

## Requisitos

- Python 3.12 o posterior.
- Git, si se descarga el proyecto clonando el repositorio.

El proyecto utiliza Django 6.1.4, `python-dotenv` para leer la configuración y SQLite como base de datos local.

## Descargar el proyecto

Puedes descargarlo como ZIP desde la plataforma donde está alojado y descomprimirlo, o clonarlo con Git. Si lo clonas, sustituye `URL_DEL_REPOSITORIO` por la URL real proporcionada por el equipo.

**Windows (PowerShell):**

```powershell
git clone URL_DEL_REPOSITORIO
Set-Location proyecto_cumpleanios
```

**Windows (Símbolo del sistema / CMD):**

```bat
git clone URL_DEL_REPOSITORIO
cd proyecto_cumpleanios
```

**Linux:**

```bash
git clone URL_DEL_REPOSITORIO
cd proyecto_cumpleanios
```

**macOS:**

```bash
git clone URL_DEL_REPOSITORIO
cd proyecto_cumpleanios
```

Los siguientes comandos deben ejecutarse desde la carpeta que contiene `manage.py`.

## Instalación

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install Django==6.1.4 python-dotenv
```

### Windows (Símbolo del sistema / CMD)

```bat
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install Django==6.1.4 python-dotenv
```

### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install Django==6.1.4 python-dotenv
```

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install Django==6.1.4 python-dotenv
```

## Configuración

El proyecto carga sus opciones desde un archivo `.env` en la raíz. Crea una copia del archivo de ejemplo:

**Windows (PowerShell):**

```powershell
Copy-Item .env.ejemplo .env
```

**Windows (Símbolo del sistema / CMD):**

```bat
copy .env.ejemplo .env
```

**Linux:**

```bash
cp .env.ejemplo .env
```

**macOS:**

```bash
cp .env.ejemplo .env
```

Abre `.env` y ajusta estas variables según el entorno:

| Variable | Descripción |
| --- | --- |
| `SECRET_KEY` | Clave secreta de Django. Usa una clave privada propia; no publiques ni reutilices la clave de ejemplo en producción. |
| `DEBUG` | Usa `True` para desarrollo local. En producción debe ser `False`. |
| `ALLOWED_HOSTS` | Lista de nombres de host permitidos separados por comas. Para desarrollo local, incluye `127.0.0.1,localhost`. |

El archivo `.env` está excluido del control de versiones. No compartas sus valores secretos.

## Inicializar y ejecutar

Con el entorno virtual activado y `.env` configurado, ejecuta las migraciones y levanta el servidor de desarrollo.

**Windows (PowerShell o CMD):**

```powershell
python manage.py migrate
python manage.py runserver
```

**Linux:**

```bash
python manage.py migrate
python manage.py runserver
```

**macOS:**

```bash
python manage.py migrate
python manage.py runserver
```

Abre [http://127.0.0.1:8000/](http://127.0.0.1:8000/) en el navegador. Ingresa un nombre y una fecha de nacimiento para consultar el resultado. SQLite se crea localmente en `db.sqlite3` al ejecutar las migraciones.

Para crear un usuario administrador y acceder al panel de Django en `/admin/`, ejecuta el comando correspondiente a tu terminal:

**Windows (PowerShell o CMD), Linux y macOS:**

```sh
python manage.py createsuperuser
```

## Pruebas

Ejecuta las pruebas del proyecto desde la terminal, con el entorno virtual activado:

**Windows (PowerShell o CMD), Linux y macOS:**

```sh
python manage.py test
```
