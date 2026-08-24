# Landing — Sebastián Soto (Ciberseguridad)

Landing page tipo one-page construida con **Django + Bootstrap 5 (tema dark)** con los datos del CV de Sebastián Soto (Analista de Ciberseguridad). Preparada para desplegar en un **VPS con Gunicorn + Nginx**.

---

## Stack

- Python 3.12+ (probado en 3.14)
- Django 6.1
- Gunicorn (servidor WSGI de producción)
- WhiteNoise (sirve los estáticos sin depender de Nginx)
- Frontend propio: HTML + CSS (estética terminal) + JS vanilla
- Fuentes: Orbitron + JetBrains Mono (Google Fonts, vía CDN)

> Diseño: landing con estética de terminal / blue team (verde neón sobre negro,
> secciones como ventanas de shell, efecto matrix de fondo). Sin framework CSS.

---

## Estructura del proyecto

```
landing-sebastian/
├── manage.py
├── requirements.txt
├── .gitignore
├── config/                 # proyecto Django
│   ├── settings.py         # config lista para local y VPS (vars de entorno)
│   ├── urls.py             # URLs raíz
│   ├── wsgi.py             # entrypoint para Gunicorn
│   └── asgi.py
├── landing/                # app (patrón MTV)
│   ├── views.py            # datos del CV centralizados aquí
│   ├── urls.py
│   ├── models.py
│   └── tests.py
├── templates/              # plantillas en la raíz
│   ├── base.html           # layout con herencia
│   ├── partials/           # navbar.html, footer.html
│   └── landing/index.html
├── static/
│   ├── css/style.css       # tema terminal
│   └── js/terminal.js      # matrix, typing, reveal, menú móvil
└── evidencia/              # capturas para la entrega
```

> **Para editar el contenido del CV:** todo está en `landing/views.py` (diccionario `CV`). No hay que tocar las plantillas.

---

## Ejecución en local (Windows + Git Bash)

```bash
# 1. Clonar
git clone https://github.com/hanssoto-cyber/landing-sebastian.git
cd landing-sebastian

# 2. Entorno virtual
python -m venv venv
source venv/Scripts/activate      # Git Bash en Windows

# 3. Dependencias
pip install -r requirements.txt

# 4. Migraciones (crea db.sqlite3)
python manage.py migrate

# 5. Levantar
python manage.py runserver
```

Abrir: http://127.0.0.1:8000/

Correr pruebas:

```bash
python manage.py test
```

---

## Despliegue en VPS (Ubuntu + Gunicorn + Nginx)

### 1. Preparar el servidor

```bash
sudo apt update && sudo apt install -y python3-venv python3-pip nginx git
```

### 2. Clonar e instalar

```bash
cd /var/www
sudo git clone https://github.com/hanssoto-cyber/landing-sebastian.git
sudo chown -R $USER:$USER landing-sebastian
cd landing-sebastian
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Variables de entorno (producción)

Crear `/var/www/landing-sebastian/.env` **NO** — este proyecto lee de variables de entorno del sistema/servicio. Se definen en el archivo del servicio systemd (paso 5). Genera una SECRET_KEY:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Variables que usa `settings.py`:

| Variable | Ejemplo | Qué hace |
|---|---|---|
| `DJANGO_SECRET_KEY` | (la generada arriba) | Clave secreta. Obligatoria en prod. |
| `DJANGO_DEBUG` | `False` | Desactiva modo debug. |
| `DJANGO_ALLOWED_HOSTS` | `midominio.cl,www.midominio.cl,1.2.3.4` | Hosts permitidos (separados por coma). |
| `DJANGO_CSRF_TRUSTED` | `https://midominio.cl` | Orígenes confiables para HTTPS. |

### 4. Migrar y recolectar estáticos

```bash
export DJANGO_DEBUG=False
export DJANGO_ALLOWED_HOSTS=tu.ip.o.dominio
python manage.py migrate
python manage.py collectstatic --noinput
```

### 5. Servicio systemd para Gunicorn

`/etc/systemd/system/landing-sebastian.service`:

```ini
[Unit]
Description=Gunicorn landing Sebastian
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/landing-sebastian
Environment="DJANGO_DEBUG=False"
Environment="DJANGO_SECRET_KEY=PEGA_AQUI_LA_CLAVE"
Environment="DJANGO_ALLOWED_HOSTS=midominio.cl,1.2.3.4"
Environment="DJANGO_CSRF_TRUSTED=https://midominio.cl"
ExecStart=/var/www/landing-sebastian/venv/bin/gunicorn \
    --workers 3 \
    --bind unix:/run/landing-sebastian.sock \
    config.wsgi:application

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now landing-sebastian
sudo systemctl status landing-sebastian
```

### 6. Nginx como reverse proxy

`/etc/nginx/sites-available/landing-sebastian`:

```nginx
server {
    listen 80;
    server_name midominio.cl 1.2.3.4;

    location / {
        include proxy_params;
        proxy_pass http://unix:/run/landing-sebastian.sock;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/landing-sebastian /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
```

WhiteNoise sirve los estáticos, así que no necesitas un bloque `location /static/` en Nginx.

### 7. HTTPS con Let's Encrypt (opcional, recomendado)

```bash
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d midominio.cl -d www.midominio.cl
```

### Actualizar el sitio tras cambios

```bash
cd /var/www/landing-sebastian
git pull
source venv/bin/activate
pip install -r requirements.txt   # si cambió
python manage.py migrate          # si hay migraciones
python manage.py collectstatic --noinput
sudo systemctl restart landing-sebastian
```

---

## Rutas del proyecto

| Ruta | Descripción |
|---|---|
| `/` | Landing con el CV completo |
| `/admin/` | Admin de Django (crear superusuario con `createsuperuser`) |

---

## Evidencia

Capturas de la landing funcionando en `evidencia/`.
