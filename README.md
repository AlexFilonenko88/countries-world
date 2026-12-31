# Countries World

A Django site with a small country and city catalog. The home page groups
countries by continent; country and city pages display details from the
database.

## Requirements

- Python 3.12 or newer
- Dependencies from `requirements.txt`

## Local development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
set -a
. ./.env
set +a
python manage.py migrate
python manage.py loaddata countries
python manage.py runserver
```

The local settings default to Django debug mode and SQLite. `.env` is not
loaded automatically by Django; the commands above export its values into the
current shell. Keep real credentials out of `.env.example` and version control.

Run checks and tests with:

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test countries
```

## Production configuration

Set these variables in the deployment platform's secret/environment settings:

- `DJANGO_DEBUG=false`
- `DJANGO_SECRET_KEY` — generate a unique key with
  `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`
- `DJANGO_ALLOWED_HOSTS` — comma-separated hostnames, without schemes
- `DJANGO_CSRF_TRUSTED_ORIGINS` — comma-separated origins including `https://`
- `DJANGO_DB_ENGINE=postgresql`
- `DJANGO_DB_NAME`, `DJANGO_DB_USER`, `DJANGO_DB_PASSWORD`, `DJANGO_DB_HOST`
- `DJANGO_DB_PORT` (defaults to `5432`); `DJANGO_DB_SSLMODE` defaults to
  `require` outside debug mode

Production mode refuses to start without a secret key, allowed hosts, and
PostgreSQL credentials. It enables secure session/CSRF cookies, HTTPS redirect,
and a one-year HSTS policy by default. If TLS terminates at a trusted reverse
proxy, set `DJANGO_TRUST_PROXY_SSL_HEADER=true` only when that proxy overwrites
`X-Forwarded-Proto`. Configure the allowed hosts and trusted origins for the
actual deployment domain.

Before serving traffic, install the declared requirements, then run:

```bash
python manage.py check --deploy
python manage.py migrate
python manage.py loaddata countries
python manage.py collectstatic --noinput
```

Use the WSGI application `config.wsgi:application` with the process manager
recommended by the chosen hosting platform. The project does not include
provider-specific deployment configuration.
