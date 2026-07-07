import sqlite3

from fastapi.testclient import TestClient

from mental_health_assessment.api.questionnaire_examples import PREDICTION_TEST_EXAMPLE
from api import PREDICTIONS_DB_PATH, app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"details": "Mental Health Treatment Prediction API"}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_prediction():
    response = client.post("/predict", params={"input_data": str(PREDICTION_TEST_EXAMPLE)})

    with sqlite3.connect(PREDICTIONS_DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT MAX(id_questionnaire) FROM questionnaire")
        max_id = cursor.fetchone()[0]
        cursor.execute("DELETE FROM questionnaire WHERE id_questionnaire = ?", (max_id,))

    assert response.status_code == 200
    assert response.json() == {"prediction": "Yes"}


def test_prediction_rejects_invalid_payload():
    response = client.post("/predict", params={"input_data": "__import__('os').system('echo unsafe')"})
    assert response.status_code == 400
