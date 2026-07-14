"""FastAPI app for the mental-health treatment prediction."""

from __future__ import annotations

import os

import pandas as pd
import uvicorn
from fastapi import FastAPI, HTTPException, Query

from mental_health_assessment.paths import MODEL_PATH, PREDICTION_DB_PATH
from mental_health_assessment.api.prediction_service import (
    load_model,
    parse_input_data,
    prediction_to_french_label,
    save_prediction,
    translate_payload,
)
from mental_health_assessment.api.questionnaire_examples import PREDICTION_EXAMPLE

PREDICTIONS_DB_PATH = PREDICTION_DB_PATH
REQUIRED_FIELDS = set(PREDICTION_EXAMPLE)

app = FastAPI(
    title="Mental Health Treatment Prediction API",
    version="1.0.0",
    description=(
        "AI-powered healthcare API for medical data analysis and decision support. "
        "Designed to demonstrate the potential of machine learning in modern healthcare workflows. "
        "Available routes: GET / returns basic API information, GET /health checks whether the service is running and which model/database are configured, "
        "and POST /predict returns whether the questionnaire indicates a need for mental-health treatment."
    ),
)
model = load_model(MODEL_PATH)


@app.get(
    "/",
    summary="API information",
    description="Return a short message confirming that the Mental Health Treatment Prediction API is available.",
)
def home() -> dict[str, str]:
    """Return basic API information for users opening the API root URL."""
    return {"details": "Mental Health Treatment Prediction API"}


@app.get(
    "/health",
    summary="Service health check",
    description=(
        "Return the service status and the configured model/database paths. "
        "This endpoint is useful for deployment monitoring, smoke tests, and checking that the API process is alive."
    ),
)
def health() -> dict[str, str]:
    """Return runtime status information used by monitoring and deployment checks."""
    return {"status": "ok", "model": MODEL_PATH.name, "database": str(PREDICTIONS_DB_PATH)}


@app.post(
    "/predict",
    summary="Predict mental-health treatment need",
    description=(
        "Receive a serialized questionnaire payload, translate French answers into the labels expected by the trained model, "
        "return the prediction, and save the prediction result in the local SQLite database."
    ),
)
def predict(
    input_data: str = Query(
        ...,
        description="Questionnaire answers serialized as a Python dictionary string. The current Streamlit UI sends this legacy format.",
        example=str(PREDICTION_EXAMPLE),
    ),
) -> dict[str, str]:
    """Return a treatment-need prediction from questionnaire answers."""
    try:
        payload_fr = parse_input_data(input_data, REQUIRED_FIELDS)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except TypeError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except KeyError as exc:
        raise HTTPException(status_code=422, detail={"missing_fields": exc.args[0]}) from exc

    payload_en = translate_payload(payload_fr)
    prediction = str(model.predict(pd.DataFrame(payload_en, index=[0]))[0])
    save_prediction(PREDICTIONS_DB_PATH, payload_fr, prediction_to_french_label(prediction))
    return {"prediction": prediction}


if __name__ == "__main__":
    uvicorn.run(app, host=os.getenv("API_HOST", "127.0.0.1"), port=int(os.getenv("API_PORT", "8000")))
