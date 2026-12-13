"""Воспроизводимое сохранение модели из задания 14 лабораторной №2.

Повторяет используемые в ноутбуке признаки, заполнение пропусков,
разделение train/test и GridSearchCV для LogisticRegression.
"""
import json
from pathlib import Path
import joblib
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from config import DATA_DIR, MODELS_DIR, MODEL_PATH, FEATURES, NUMERIC_FEATURES, CATEGORICAL_FEATURES, TARGET


def main():
    csv_path = DATA_DIR / "Titanic-Dataset.csv"
    if not csv_path.exists():
        raise FileNotFoundError(f"Не найден датасет лабораторной №2: {csv_path}")
    titanic = pd.read_csv(csv_path)
    y = titanic[TARGET]
    X = titanic[FEATURES].copy()

    # Та же обработка, что в ноутбуке лабораторной №2 (задание 14).
    X["Age"] = X["Age"].fillna(X["Age"].median())
    X["Embarked"] = X["Embarked"].fillna(X["Embarked"].mode()[0])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    preprocessor = ColumnTransformer(transformers=[
        ("num", StandardScaler(), NUMERIC_FEATURES),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
    ])
    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", LogisticRegression(max_iter=1000, random_state=42)),
    ])
    grid = GridSearchCV(
        estimator=pipeline,
        param_grid={
            "model__C": [0.01, 0.1, 1, 10, 100],
            "model__penalty": ["l2"],
            "model__solver": ["lbfgs"],
        },
        cv=5, scoring="accuracy", n_jobs=-1,
    )
    grid.fit(X_train, y_train)
    model = grid.best_estimator_
    predictions = model.predict(X_test)
    metrics = {
        "source": "Languages_AI_lab02_code_Taktarov_Artemiy_PIN_AI_2516",
        "notebook_task": "Задание 14 — логистическая регрессия для Titanic",
        "dataset": "Titanic-Dataset.csv",
        "rows": int(len(titanic)),
        "features": FEATURES,
        "target": TARGET,
        "best_params": grid.best_params_,
        "cv_accuracy": float(grid.best_score_),
        "test_accuracy": float(accuracy_score(y_test, predictions)),
        "test_f1": float(f1_score(y_test, predictions)),
        "sklearn_version": sklearn.__version__,
        "joblib_version": joblib.__version__,
    }
    MODELS_DIR.mkdir(exist_ok=True)
    joblib.dump({"model": model, "metadata": metrics}, MODEL_PATH)
    (MODELS_DIR / "training_metrics.json").write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("Модель лабораторной №2 сохранена:", MODEL_PATH)
    print(json.dumps(metrics, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
