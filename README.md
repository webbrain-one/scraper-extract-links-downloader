

# Web Scraping Pipeline

Pipeline de scripts Python para extraer y descargar archivos desde sitios web con protecciones anti-bot.

## Descripcion

Este proyecto consta de 4 scripts que trabajan en secuencia:

| Script | Funcion |
|--------|---------|
| `01_scraper.py` | Scrapea un sitio web usando un navegador real para evitar bloqueos anti-bot. Extrae el HTML que contiene listas de URLs de descarga directa y lo guarda en archivos `.html` |
| `02_extract_links_batch.py` | Lee los archivos HTML de una carpeta, elimina el codigo HTML y genera archivos `.txt` con las URLs en forma de lista |
| `03_add_domain_to_links.py` | Agrega el dominio base a las URLs relativas en los archivos `.txt`. Util para sitios que usan rutas locales |
| `04_downloader_batch.py` | Lee los archivos `.txt` y descarga cada enlace. Incluye manejo de tokens de verificacion para evitar bloqueos |

## Requisitos

- Python 3.8+
- Playwright
- Requests

## Instalacion

1. Clonar el repositorio:
```bash
git clone <url-del-repo>
cd py
```

2. Instalar dependencias:
```bash
pip install playwright requests
```

3. Instalar navegadores de Playwright:
```bash
playwright install chromium
```

## Configuracion

### 01_scraper.py

Editar las siguientes variables al inicio del archivo:

```python
BASE_URL = "https://www.website.com/files?page="  # URL base con paginacion
OUTPUT_DIR = r"C:\ruta"                            # Carpeta de salida para HTML
START_PAGE = 0                                     # Pagina inicial
END_PAGE = 6633                                    # Pagina final
```

### 02_extract_links_batch.py

```python
input_dir = r"C:\contenido\html"   # Carpeta con archivos HTML
output_dir = r"C:\contenido\links" # Carpeta de salida para TXT
```

### 03_add_domain_to_links.py

```python
DOMAIN = "https://www.website.com" # Dominio a agregar
input_dir = r"C:\contenido\links"  # Carpeta con archivos TXT
```

### 04_downloader_batch.py

```python
LINKS_DIR = r"C:\contenido\links"     # Carpeta con archivos TXT
DOWNLOAD_DIR = r"C:\contenido\descarga" # Carpeta de descargas
```

Para sitios con verificacion, modificar la cookie en la sesion (ejemplo de `04_downloader_batch.py`):
```python
session.cookies.set('justiceGovAgeVerified', 'true', domain='www.justice.gov', path='/')
```

## Uso

Ejecutar los scripts en orden:

```bash
# Paso 1: Scrapear el sitio web
python 01_scraper.py

# Paso 2: Extraer URLs de los archivos HTML
python 02_extract_links_batch.py

# Paso 3: Agregar dominio a URLs relativas (si es necesario)
python 03_add_domain_to_links.py

# Paso 4: Descargar los archivos
python 04_downloader_batch.py
```

## Caracteristicas

- **Anti-deteccion**: Usa navegador real con user-agent y delays aleatorios
- **Reanudable**: El descargador guarda progreso en `done.txt` para continuar si se interrumpe
- **Manejo de errores**: Reintentos automaticos y pausas ante errores consecutivos
- **Deduplicacion**: Elimina URLs duplicadas automaticamente

## Notas

- El script `01_scraper.py` abre el navegador en modo visible por defecto. Cambiar `headless=False` a `headless=True` para ocultarlo
- Los delays entre requests son de 2-4 segundos para evitar sobrecarga del servidor
- El descargador espera 1 segundo entre cada descarga
