# AI-powered mental health assessment

Project for estimating the need for mental health medication, on answering a questionnaire.
The questions are relatives to working conditions, the survey which has been used for training answerings AI algorithms has been done on IT workers 

The project demonstrates a complete applied-ML workflow:
  - exploratory analysis
  - data cleaning
  - model training
  - API exposure
  - UI
  - Data persistence

## Stack:
  - Python
  - Pandas / NumPy
  - Scikit-learn
  - FastAPI
  - Streamlit
  - SQLite



## Repository structure

```text
code/
  EDA/                         exploratory data analysis
  IA/                          model-training notebooks and requirements
  api/                         FastAPI prediction service and API tests
  app/                         Streamlit questionnaire UI
  bdd_sqlite_predictions/      local demo database for prediction tracking                 
```

## Quick start — Mental-health API

From the repository root:

```bash
cd E1/code/api
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
uvicorn api:app --reload
```

Then open:

- API root: http://127.0.0.1:8000/
- Healthcheck: http://127.0.0.1:8000/health
- Swagger docs: http://127.0.0.1:8000/docs

## Run API tests

```bash
cd E1/code/api
python -m pytest -q
```

The tests cover:

- API root endpoint;
- healthcheck endpoint;
- prediction endpoint;
- rejection of unsafe malformed payloads.

## Quick start — Streamlit UI

Start the API first, then in another terminal:

```bash
cd E1/code/app
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
streamlit run app.py
```

## Main portfolio angle

I would present this as an AI application prototype rather than as a production medical product:

> “I built an end-to-end AI training project: from dataset analysis and model training to a FastAPI service, Streamlit interface, prediction persistence, tests, and documentation. The project also includes a separate computer-vision experiment around iris recognition with TensorFlow/Keras.”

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

## Next DevOps polish opportunities

Good next steps for an Ikki League / DevOps-oriented portfolio pass:

- Add Dockerfile for the FastAPI service.
- Add docker-compose for API + Streamlit.
- Add a GitHub Actions workflow running API tests.
- Add a Kubernetes manifest demo for API deployment.
- Add Terraform documentation showing how it could be deployed on AWS.
