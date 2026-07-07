from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

TRAINING_DB_PATH = PROJECT_ROOT / "1. Model training" / "bdd" / "db.db"
MODEL_PATH = PROJECT_ROOT / "1. Model training" / "models" / "model.pkl"
PREDICTION_DB_PATH = PROJECT_ROOT / "2. API" / "bdd_sqlite_predictions" / "predictions.db"