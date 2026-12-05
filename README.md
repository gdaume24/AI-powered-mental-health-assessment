# AI-powered mental health assessment

Educational applied-ML prototype for estimating whether workplace questionnaire responses indicate possible mental-health treatment/support needs.

The dataset used for training is based on survey answers from IT workers. This project is a machine-learning engineering demo, not a medical product and not a diagnostic tool.

## What the project demonstrates

- Exploratory data analysis.
- Data cleaning and feature preparation.
- Scikit-learn model training.
- FastAPI prediction service.
- Streamlit questionnaire UI.
- SQLite prediction history for local/demo use.
- API tests and healthcheck endpoint.

## Stack

- Python 3.11+
- Pandas / NumPy
- Scikit-learn
- FastAPI / Uvicorn
- Streamlit
- SQLite
- Pytest

## Repository structure

```text
0. Exploratory data analysis/     exploratory analysis and cleaning strategy
1. Model training/                model-training notebooks and persisted model
2. API/                           FastAPI prediction service and local SQLite DB
3. UI app/                        Streamlit questionnaire UI
src/mental_health_assessment/     reusable Python package helpers
tests/api/                        FastAPI tests
```

## Run with Docker (recommended)

```bash
docker compose up --build
```

Then open http://localhost:8501. The same image runs both services: the FastAPI API (private, port 8000) and the Streamlit UI (public demo mode, no login). On every push to `master`, GitHub Actions runs the tests inside the image, publishes it to GHCR and redeploys the live demo.

## Installation

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
```

## Run the FastAPI service

From the repository root:

```bash
cd "2. API"
uvicorn api:app --host 127.0.0.1 --port 8000 --reload
```

Then open:

```text
API root:     http://127.0.0.1:8000/
Healthcheck:  http://127.0.0.1:8000/health
Swagger docs: http://127.0.0.1:8000/docs
```

## Run the Streamlit UI

Start the API first, then in another terminal from the repository root:

```bash
source .venv/bin/activate
cd "3. UI app"
API_BASE_URL=http://127.0.0.1:8000 streamlit run app.py
```

## Run tests

From the repository root:

```bash
source .venv/bin/activate
python -m pytest -q
```

The tests cover:

- API root endpoint;
- healthcheck endpoint;
- prediction endpoint;
- rejection of unsafe malformed payloads.

## Portfolio angle

> I built an end-to-end applied machine-learning prototype: from dataset analysis and model training to a FastAPI inference service, Streamlit questionnaire UI, SQLite prediction persistence, tests and documentation.

This project should be presented as an educational AI/healthcare prototype and an ML engineering workflow, not as a clinical diagnostic application.

## Responsible-use note

The model was trained on a limited survey dataset and cannot replace medical advice. A public demo should include a visible disclaimer, avoid collecting personal health information, and either disable persistence or store only anonymized demo data.

## Security and ethics improvements already made

- Replaced unsafe `eval()` parsing in the FastAPI endpoint with `ast.literal_eval()`.
- Replaced raw SQL string interpolation for inserts with parameterized SQL.
- Added a `/health` endpoint for operational checks.
- Added clearer medical/ethical disclaimers.
- Converted key requirements files to portable UTF-8 text.
- Added `.env.example` and stronger `.gitignore` rules for local secrets/artifacts.

## Known limitations

- Historical notebooks and training deliverables remain intentionally preserved.
- Some legacy files come from a certification context and are not polished as production code.
- The model was trained for educational purposes on a limited dataset.
- The Streamlit authentication is demo-grade and should be replaced before any real deployment.
- The iris-recognition part is an experiment, not a hardened biometric product.
- SQLite local file persistence is fragile for public hosting.

## Deployment roadmap

Recommended public-demo architecture:

```text
Browser
  -> Streamlit UI service
      -> FastAPI prediction service
          -> model.pkl
          -> SQLite demo DB or managed Postgres/Supabase/Neon
```

Good next steps:

- Add Dockerfile for the FastAPI service.
- Add Dockerfile for the Streamlit UI.
- Add docker-compose for API + UI.
- Add GitHub Actions running API tests.
- Replace local SQLite with managed Postgres for a more robust hosted demo, or disable persistence in public demo mode.
