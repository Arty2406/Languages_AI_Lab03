"""Сервис: валидация ввода и вызов ML-ядра. Не зависит от PySide6."""
from ml.predictor import Predictor


class PredictionService:
    def __init__(self):
        self.predictor = Predictor()

    @staticmethod
    def parse_input(raw: str) -> dict:
        if not isinstance(raw, str) or not raw.strip():
            raise ValueError("Заполните все поля перед запуском предсказания.")
        parts = [part.strip() for part in raw.split(",")]
        if len(parts) != 5:
            raise ValueError("Ожидаются 5 значений: возраст, тариф, пол, порт, класс.")
        try:
            age = float(parts[0].replace(",", "."))
            fare = float(parts[1].replace(",", "."))
            sex = parts[2].lower()
            embarked = parts[3].upper()
            pclass = int(parts[4])
        except ValueError as exc:
            raise ValueError("Возраст и тариф должны быть числами. Пример: 28, 35.5, female, S, 2.") from exc
        if not 0 <= age <= 100:
            raise ValueError("Возраст должен быть от 0 до 100 лет.")
        if not 0 <= fare <= 600:
            raise ValueError("Стоимость билета должна быть от 0 до 600.")
        if sex not in {"female", "male"}:
            raise ValueError("Пол: female или male.")
        if embarked not in {"S", "C", "Q"}:
            raise ValueError("Порт отправления: S, C или Q.")
        if pclass not in {1, 2, 3}:
            raise ValueError("Класс билета: 1, 2 или 3.")
        return {"age": age, "fare": fare, "sex": sex, "embarked": embarked, "pclass": pclass}

    def run_detailed(self, raw: str) -> dict:
        return self.predictor.predict(**self.parse_input(raw))

    def run(self, raw: str) -> str:
        result = self.run_detailed(raw)
        label = "выжил" if result["prediction"] == 1 else "не выжил"
        if result["proba"] is None:
            return f"Прогноз модели: пассажир {label}."
        return f"Прогноз модели: пассажир {label}. Вероятность выживания: {result['proba'] * 100:.1f}%."
