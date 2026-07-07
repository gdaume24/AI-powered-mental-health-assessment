"""FastAPI service for the mental-health treatment prediction.
"""

from __future__ import annotations

import ast
import logging
import os
import pickle
import sqlite3
from pathlib import Path
from typing import Any

import pandas as pd
import uvicorn
from fastapi import FastAPI, HTTPException, Query

from payload_examples import PREDICTION_EXAMPLE
from translation import translate

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

API_DIR = Path(__file__).resolve().parent
MODEL_PATH = API_DIR / "pipeline_logisticregression0.83f1.pkl"
PREDICTIONS_DB_PATH = API_DIR.parent / "bdd_sqlite_predictions" / "predictions.db"

app = FastAPI(
    title="Mental Health Treatment Prediction API",
    version="1.0.0",
    description=(
        "AI-powered healthcare API for medical data analysis and decision support. "
        "Designed to demonstrate the potential of machine learning in modern healthcare workflows."
    ),
)

REQUIRED_FIELDS = set(PREDICTION_EXAMPLE)


def load_model(model_path: Path = MODEL_PATH) -> Any:
    """Load the trained scikit-learn pipeline from disk."""
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found: {model_path}")
    with model_path.open("rb") as model_file:
        return pickle.load(model_file)


model = load_model()


def parse_input_data(input_data: str) -> dict[str, Any]:
    """Parse Streamlit's legacy query-string payload safely.

    The original training app sent a Python dict converted with ``str()``.
    ``ast.literal_eval`` preserves that compatibility without the security risk
    of ``eval``.
    """
    try:
        parsed = ast.literal_eval(input_data)
    except (SyntaxError, ValueError) as exc:
        raise HTTPException(status_code=400, detail="input_data must be a dictionary string") from exc

    if not isinstance(parsed, dict):
        raise HTTPException(status_code=400, detail="input_data must contain a dictionary")

    missing_fields = sorted(REQUIRED_FIELDS - set(parsed))
    if missing_fields:
        raise HTTPException(status_code=422, detail={"missing_fields": missing_fields})

    return parsed


def translate_payload(payload: dict[str, Any]) -> dict[str, Any]:
    """Translate French UI labels to the English labels expected by the model."""
    return {key: translate(value) for key, value in payload.items()}


def prediction_to_french_label(prediction: str) -> str:
    if prediction == "Yes":
        return "Besoin d'un traitement"
    if prediction == "No":
        return "Pas besoin d'un traitement"
    return str(prediction)


def save_prediction(payload: dict[str, Any], response_label: str) -> None:
    """Persist a prediction with parameterized SQL to avoid injection bugs."""
    PREDICTIONS_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    row = {**payload, "reponse": response_label}
    columns = list(row.keys())
    placeholders = ", ".join("?" for _ in columns)
    quoted_columns = ", ".join(f'"{column}"' for column in columns)
    values = [row[column] for column in columns]

    query = f"INSERT INTO questionnaire ({quoted_columns}) VALUES ({placeholders})"
    with sqlite3.connect(PREDICTIONS_DB_PATH) as connection:
        connection.execute(query, values)


@app.get("/")
def home() -> dict[str, str]:
    return {"details": "Mental Health Treatment Prediction API"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "model": MODEL_PATH.name, "database": str(PREDICTIONS_DB_PATH)}


@app.post("/predict")
def predict(
    input_data: str = Query(
        ...,
        description="Dictionary payload serialized as a string",
        example=str(PREDICTION_EXAMPLE),
    ),
) -> dict[str, str]:
    payload_fr = parse_input_data(input_data)
    payload_en = translate_payload(payload_fr)
    prediction = str(model.predict(pd.DataFrame(payload_en, index=[0]))[0])
    save_prediction(payload_fr, prediction_to_french_label(prediction))
    return {"prediction": prediction}


if __name__ == "__main__":
    uvicorn.run(app, host=os.getenv("API_HOST", "127.0.0.1"), port=int(os.getenv("API_PORT", "8000")))
