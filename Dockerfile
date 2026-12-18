# syntax=docker/dockerfile:1
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app \
    EVENTS_FILE=/app/events.json \
    AUTO_PY_URL="http://45.80.151.33:90/hg2/auto.py" \
    PORT=8080

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates wget \
    && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir flask gunicorn requests

# Download auto.py from external URL
RUN set -eux; \
    wget -qO /app/auto.py "${AUTO_PY_URL}"; \
    test -s /app/auto.py

# Copy dashboard.py explicitly (avoids colliding with any app.py in the repo)
COPY dashboard.py /app/dashboard.py

# Fail the build immediately if dashboard.py is missing, empty, or cannot expose WSGI app
RUN set -eux; \
    test -s /app/dashboard.py; \
    python3 -c "import importlib, flask; mod = importlib.import_module('dashboard'); app = getattr(mod, 'app'); assert isinstance(app, flask.Flask), 'dashboard.app is not a Flask app'; print('Verified dashboard:app')"

EXPOSE 8080

CMD ["sh", "-c", "exec gunicorn --bind 0.0.0.0:${PORT} --workers 1 --threads 4 dashboard:app"]
