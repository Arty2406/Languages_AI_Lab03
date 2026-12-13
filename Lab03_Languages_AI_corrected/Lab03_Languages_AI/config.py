"""Настройки приложения и пути к артефактам."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
MODEL_PATH = MODELS_DIR / "titanic_logistic_regression.joblib"

FEATURES = ["Age", "Fare", "Sex", "Embarked", "Pclass"]
NUMERIC_FEATURES = ["Age", "Fare"]
CATEGORICAL_FEATURES = ["Sex", "Embarked", "Pclass"]
TARGET = "Survived"
