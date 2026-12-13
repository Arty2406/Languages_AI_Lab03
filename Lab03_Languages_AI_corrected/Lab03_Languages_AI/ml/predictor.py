"""ML-ядро: использует сохранённую модель из лабораторной №2."""
import pandas as pd
from config import FEATURES, MODEL_PATH
from ml.model_loader import load_model


class Predictor:
    def __init__(self):
        self.model, self.metadata = load_model(MODEL_PATH)
        self.expected_features = len(FEATURES)
        actual = getattr(self.model, "n_features_in_", None)
        if actual is not None and int(actual) != self.expected_features:
            raise ValueError(
                f"Модель ожидает {actual} признаков, приложение передаёт "
                f"{self.expected_features}."
            )

    def predict(self, age: float, fare: float, sex: str,
                embarked: str, pclass: int) -> dict:
        # Порядок и названия столбцов совпадают с ячейкой задания 14 лабораторной №2.
        row = pd.DataFrame([{
            "Age": float(age),
            "Fare": float(fare),
            "Sex": str(sex),
            "Embarked": str(embarked),
            "Pclass": int(pclass),
        }], columns=FEATURES)
        if row.shape[1] != self.expected_features:
            raise ValueError(f"Ожидалось {self.expected_features} признаков.")
        prediction = int(self.model.predict(row)[0])
        probabilities = self.model.predict_proba(row)[0] if hasattr(self.model, "predict_proba") else None
        probability = None
        if probabilities is not None:
            classes = list(self.model.classes_)
            if 1 in classes:
                probability = float(probabilities[classes.index(1)])
        return {"prediction": prediction, "proba": probability}
