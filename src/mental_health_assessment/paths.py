from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

TRAINING_DB_PATH = PROJECT_ROOT / "1. Model training" / "bdd" / "db.db"
MODEL_PATH = PROJECT_ROOT / "1. Model training" / "models" / "model.pkl"