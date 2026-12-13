"""Загрузка сохранённой модели. PySide6 здесь не используется."""
from pathlib import Path
import joblib


class ModelLoadError(RuntimeError):
    pass


def load_model(path: Path):
    path = Path(path)
    if not path.is_file():
        raise ModelLoadError(
            f"Не найден файл модели: {path}\n"
            "Запустите train_model.py один раз или восстановите файл из models/."
        )
    try:
        payload = joblib.load(path)
    except Exception as exc:
        raise ModelLoadError(
            f"Не удалось загрузить модель: {exc}. "
            "Проверьте версии библиотек из requirements.txt."
        ) from exc
    if not isinstance(payload, dict) or "model" not in payload:
        raise ModelLoadError("Файл модели имеет неверный формат.")
    return payload["model"], payload.get("metadata", {})
