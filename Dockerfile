# Une seule image pour les deux services : l'API (FastAPI) et l'interface (Streamlit).
# Seule la commande de démarrage change (voir docker-compose.yml).
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONPATH=/app/src
WORKDIR /app

COPY requirements-app.txt .
RUN pip install --no-cache-dir -r requirements-app.txt

COPY src ./src
COPY ["1. Model training/models/model.pkl", "/app/1. Model training/models/model.pkl"]
COPY ["2. API", "/app/2. API"]
COPY ["3. UI app/app.py", "3. UI app/hashed_pw.pkl", "3. UI app/favicon.png", "/app/3. UI app/"]
COPY tests ./tests
COPY pytest.ini .

# Ne pas tourner en root dans le conteneur
RUN useradd --create-home app && chown -R app /app
USER app

EXPOSE 8000 8501
CMD ["uvicorn", "api:app", "--app-dir", "2. API", "--host", "0.0.0.0", "--port", "8000"]
