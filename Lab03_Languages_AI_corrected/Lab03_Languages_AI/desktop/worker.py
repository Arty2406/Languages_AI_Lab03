"""Фоновый поток. Результаты возвращаются через пользовательские сигналы."""
from PySide6.QtCore import QThread, Signal
from services.prediction_service import PredictionService


class PredictWorker(QThread):
    finished_ok = Signal(str)
    failed = Signal(str)
    probability_ready = Signal(float)

    def __init__(self, raw_input: str, parent=None):
        super().__init__(parent)
        self.raw_input = raw_input

    def run(self):
        try:
            result = PredictionService().run_detailed(self.raw_input)
            prediction = result["prediction"]
            probability = result["proba"]
            label = "выжил" if prediction == 1 else "не выжил"
            if probability is not None:
                self.probability_ready.emit(probability)
                message = f"Прогноз: пассажир {label}. Вероятность выживания: {probability * 100:.1f}%."
            else:
                message = f"Прогноз: пассажир {label}."
            self.finished_ok.emit(message)
        except Exception as exc:
            self.failed.emit(str(exc))
