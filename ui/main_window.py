from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QStackedWidget, QLabel
from PySide6.QtCore import Qt
from modules.currency_tracker.view import CurrencyTrackerWidget


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🌐 SuperApp v1.0")
        self.resize(1100, 750)
        self.init_ui()

    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Боковая панель
        sidebar = QWidget()
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet("background-color: #2c3e50;")
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setAlignment(Qt.AlignTop)
        sidebar_layout.setContentsMargins(10, 20, 10, 20)

        title = QLabel("<h2 style='color:white; margin:0;'>📊 SuperApp</h2>")
        title.setAlignment(Qt.AlignCenter)
        sidebar_layout.addWidget(title)
        sidebar_layout.addSpacing(20)

        self.stacked = QStackedWidget()
        self.nav_buttons = []

        modules = [
            ("💱 Валютный трекер", CurrencyTrackerWidget()),
            ("📦 Модуль 2 (Заглушка)", self._stub("Аналитика портфеля")),
            ("📈 Модуль 3 (Заглушка)", self._stub("Крипто-конвертер")),
            ("🔔 Модуль 4 (Заглушка)", self._stub("Уведомления по курсу")),
            ("⚙️ Модуль 5 (Заглушка)", self._stub("Настройки и экспорт")),
        ]

        for name, widget in modules:
            btn = QPushButton(name)
            btn.setFixedHeight(45)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #34495e; color: white; border: none; 
                    padding: 10px; text-align: left; font-size: 14px; border-radius: 6px; margin: 3px 0;
                }
                QPushButton:hover { background-color: #1abc9c; }
                QPushButton:checked { background-color: #16a085; font-weight: bold; }
            """)
            btn.setCheckable(True)
            btn.clicked.connect(lambda _, w=widget, b=btn: self._switch(w, b))
            sidebar_layout.addWidget(btn)
            self.stacked.addWidget(widget)
            self.nav_buttons.append(btn)

        self.nav_buttons[0].setChecked(True)

        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.stacked)

    def _stub(self, title):
        lbl = QLabel(
            f"<h2 style='color:#7f8c8d;'>🚧 {title}</h2><p style='color:#95a5a6;'>Модуль в разработке. Будет добавлен в следующих итерациях.</p>",
            alignment=Qt.AlignCenter)
        return lbl

    def _switch(self, widget, btn):
        for b in self.nav_buttons:
            b.setChecked(False)
        btn.setChecked(True)
        self.stacked.setCurrentWidget(widget)