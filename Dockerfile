# SNSU Faculty Loading — production image (Render).
# LibreOffice is included so the forms can be downloaded as PDF.
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

RUN apt-get update \
 && apt-get install -y --no-install-recommends libreoffice-calc fonts-liberation fonts-dejavu-core \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
# PRODUCTION=true so collectstatic builds the hashed/compressed files the live site expects.
RUN PRODUCTION=true python manage.py collectstatic --noinput

# Render's free plan has no pre-deploy step, so migrations run on start (they are a no-op when up to date).
CMD python manage.py migrate --noinput && \
    gunicorn library_root.wsgi:application --bind 0.0.0.0:${PORT:-10000} --workers 1 --threads 4 --timeout 300
