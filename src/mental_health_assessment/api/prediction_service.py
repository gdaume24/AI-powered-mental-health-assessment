"""Prediction helpers used by the FastAPI application."""

from __future__ import annotations

import ast
import pickle
import sqlite3
from pathlib import Path
from typing import Any

from mental_health_assessment.api.translation import translate


def load_model(model_path: Path) -> Any:
    """Load the trained scikit-learn pipeline from disk."""
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found: {model_path}")

    with model_path.open("rb") as model_file:
        return pickle.load(model_file)


def parse_input_data(input_data: str, required_fields: set[str]) -> dict[str, Any]:
    """Parse Streamlit's legacy query-string payload safely."""
    try:
        parsed = ast.literal_eval(input_data)
    except (SyntaxError, ValueError) as exc:
        raise ValueError("input_data must be a dictionary string") from exc

    if not isinstance(parsed, dict):
        raise TypeError("input_data must contain a dictionary")

    missing_fields = sorted(required_fields - set(parsed))
    if missing_fields:
        raise KeyError(missing_fields)

    return parsed


def translate_payload(payload: dict[str, Any]) -> dict[str, Any]:
    """Translate French UI labels to the English labels expected by the model."""
    return {key: translate(value) for key, value in payload.items()}


def prediction_to_french_label(prediction: str) -> str:
    """Convert the model prediction to the French label stored in SQLite."""
    if prediction == "Yes":
        return "Besoin d'un traitement"
    if prediction == "No":
        return "Pas besoin d'un traitement"
    return str(prediction)


def save_prediction(database_path: Path, payload: dict[str, Any], response_label: str) -> None:
    """Persist a prediction with parameterized SQL to avoid injection bugs."""
    database_path.parent.mkdir(parents=True, exist_ok=True)
    row = {**payload, "reponse": response_label}
    columns = list(row.keys())
    placeholders = ", ".join("?" for _ in columns)
    quoted_columns = ", ".join(f'"{column}"' for column in columns)
    values = [row[column] for column in columns]

    query = f"INSERT INTO questionnaire ({quoted_columns}) VALUES ({placeholders})"
    with sqlite3.connect(database_path) as connection:
        connection.execute(query, values)
