from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QComboBox, QLabel, QDateEdit
from PySide6.QtCore import QDate
from .api import CBRFApi
from .chart import CurrencyChart


class CurrencyTrackerWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)

        # Панель управления
        controls = QHBoxLayout()
        self.currency_combo = QComboBox()
        self.currency_combo.addItems(["USD", "EUR", "CNY", "GBP"])

        self.start_date = QDateEdit(QDate.currentDate().addDays(-30))
        self.start_date.setCalendarPopup(True)
        self.start_date.setDisplayFormat("dd.MM.yyyy")

        self.end_date = QDateEdit(QDate.currentDate())
        self.end_date.setCalendarPopup(True)
        self.end_date.setDisplayFormat("dd.MM.yyyy")

        load_btn = QPushButton("📈 Построить график")
        load_btn.setStyleSheet(
            "padding: 8px; font-weight: bold; background-color: #27ae60; color: white; border-radius: 5px;")

        controls.addWidget(QLabel("Валюта:"))
        controls.addWidget(self.currency_combo)
        controls.addWidget(QLabel("С:"))
        controls.addWidget(self.start_date)
        controls.addWidget(QLabel("По:"))
        controls.addWidget(self.end_date)
        controls.addWidget(load_btn)
        controls.addStretch()

        layout.addLayout(controls)

        self.chart = CurrencyChart(self)
        layout.addWidget(self.chart)

        load_btn.clicked.connect(self.load_data)
        self.load_data()

    def load_data(self):
        code = self.currency_combo.currentText()
        start = self.start_date.date().toPython()
        end = self.end_date.date().toPython()
        data = CBRFApi.get_history(code, start, end)
        dates, values = zip(*data)
        self.chart.plot(dates, values, f"Динамика курса {code}/RUB")