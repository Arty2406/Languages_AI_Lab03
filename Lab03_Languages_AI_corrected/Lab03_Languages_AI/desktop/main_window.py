"""Главное окно PySide6: взаимодействие с ML через QThread и Signal/Slot."""
from PySide6.QtCore import Slot
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QComboBox, QProgressBar, QGroupBox, QFormLayout,
)
from desktop.worker import PredictWorker


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Лабораторная №3 — прогноз выживаемости Titanic")
        self.setMinimumSize(620, 480)
        self.worker = None
        self._build_ui()

    def _build_ui(self):
        central = QWidget()
        root = QVBoxLayout(central)
        root.setSpacing(12)

        title = QLabel("Прогноз выживаемости пассажира Titanic")
        title.setStyleSheet("font-size: 21px; font-weight: 700;")
        description = QLabel(
            "Используется логистическая регрессия, обученная в лабораторной работе №2. "
            "Предсказание выполняется в фоновом потоке."
        )
        description.setWordWrap(True)
        root.addWidget(title)
        root.addWidget(description)

        form_box = QGroupBox("Характеристики пассажира")
        form = QFormLayout(form_box)
        self.age_input = QLineEdit()
        self.age_input.setPlaceholderText("Например, 28")
        self.fare_input = QLineEdit()
        self.fare_input.setPlaceholderText("Например, 35.5")
        self.sex_combo = QComboBox()
        self.sex_combo.addItem("Женский", "female")
        self.sex_combo.addItem("Мужской", "male")
        self.embarked_combo = QComboBox()
        self.embarked_combo.addItem("Southampton (S)", "S")
        self.embarked_combo.addItem("Cherbourg (C)", "C")
        self.embarked_combo.addItem("Queenstown (Q)", "Q")
        self.pclass_combo = QComboBox()
        self.pclass_combo.addItem("1 — первый класс", 1)
        self.pclass_combo.addItem("2 — второй класс", 2)
        self.pclass_combo.addItem("3 — третий класс", 3)
        form.addRow("Возраст:", self.age_input)
        form.addRow("Стоимость билета:", self.fare_input)
        form.addRow("Пол:", self.sex_combo)
        form.addRow("Порт отправления:", self.embarked_combo)
        form.addRow("Класс билета:", self.pclass_combo)
        root.addWidget(form_box)

        buttons = QHBoxLayout()
        self.predict_button = QPushButton("Предсказать")
        self.predict_button.setDefault(True)
        self.clear_button = QPushButton("Очистить")
        buttons.addWidget(self.predict_button)
        buttons.addWidget(self.clear_button)
        root.addLayout(buttons)

        result_box = QGroupBox("Результат")
        result_layout = QVBoxLayout(result_box)
        self.result_label = QLabel("Результат появится здесь")
        self.result_label.setWordWrap(True)
        self.probability_bar = QProgressBar()
        self.probability_bar.setRange(0, 100)
        self.probability_bar.setFormat("Вероятность выживания: %p%")
        result_layout.addWidget(self.result_label)
        result_layout.addWidget(self.probability_bar)
        root.addWidget(result_box)
        root.addStretch(1)

        self.status_label = QLabel("Готово к работе")
        self.statusBar().addWidget(self.status_label)
        self.setCentralWidget(central)

        self.predict_button.clicked.connect(self.on_predict_clicked)
        self.clear_button.clicked.connect(self.on_clear_clicked)

    def _raw_input(self):
        return ",".join([
            self.age_input.text().strip(),
            self.fare_input.text().strip(),
            self.sex_combo.currentData(),
            self.embarked_combo.currentData(),
            str(self.pclass_combo.currentData()),
        ])

    @Slot()
    def on_predict_clicked(self):
        if self.worker is not None and self.worker.isRunning():
            return
        self.predict_button.setEnabled(False)
        self.result_label.setText("Вычисление...")
        self.probability_bar.setValue(0)
        self.status_label.setText("Выполняется предсказание...")
        self.worker = PredictWorker(self._raw_input(), self)
        self.worker.finished_ok.connect(self.on_success)
        self.worker.failed.connect(self.on_error)
        self.worker.probability_ready.connect(self.on_probability)
        self.worker.finished.connect(self._on_thread_finished)
        self.worker.start()

    @Slot(str)
    def on_success(self, message):
        self.result_label.setText(message)
        self.status_label.setText("Предсказание завершено")

    @Slot(str)
    def on_error(self, message):
        self.result_label.setText("Ошибка: " + message)
        self.status_label.setText("Проверьте введённые данные")

    @Slot(float)
    def on_probability(self, probability):
        self.probability_bar.setValue(round(probability * 100))

    @Slot()
    def _on_thread_finished(self):
        self.predict_button.setEnabled(True)

    @Slot()
    def on_clear_clicked(self):
        self.age_input.clear()
        self.fare_input.clear()
        self.sex_combo.setCurrentIndex(0)
        self.embarked_combo.setCurrentIndex(0)
        self.pclass_combo.setCurrentIndex(0)
        self.result_label.setText("Результат появится здесь")
        self.probability_bar.setValue(0)
        self.status_label.setText("Поля очищены")
