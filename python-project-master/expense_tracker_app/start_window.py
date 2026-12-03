import sys
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QIcon
from PyQt5.QtWidgets import (
    QApplication,
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
)


class StartWindow(QDialog):
    """
    Start Screen displayed when the application launches.
    Allows user to choose between:
    1. Try Demo Mode (reuses local expenses.json/budgets.json)
    2. Login / Sign Up (opens Supabase authentication)
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.selected_mode = None  # 'demo' or 'login'
        self.setWindowTitle("Expense Tracker Pro — Welcome")
        self.setFixedSize(480, 360)
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowContextHelpButtonHint)
        self.setup_ui()

    def setup_ui(self):
        self.setStyleSheet(
            """
            QDialog {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #1a1e29, stop:1 #11141c);
                color: #ffffff;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QFrame#card {
                background-color: rgba(30, 38, 54, 0.8);
                border: 1px solid rgba(0, 242, 254, 0.3);
                border-radius: 16px;
                padding: 24px;
            }
            QLabel#title {
                color: #00f2fe;
                font-size: 24px;
                font-weight: bold;
            }
            QLabel#subtitle {
                color: #a0aec0;
                font-size: 13px;
            }
            QPushButton#btn_demo {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #2d3748, stop:1 #4a5568);
                color: #ffffff;
                border: 1px solid #718096;
                border-radius: 10px;
                font-size: 14px;
                font-weight: 600;
                padding: 12px 20px;
            }
            QPushButton#btn_demo:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4a5568, stop:1 #718096);
                border-color: #cbd5e0;
            }
            QPushButton#btn_login {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #00c6ff, stop:1 #0072ff);
                color: #ffffff;
                border: none;
                border-radius: 10px;
                font-size: 14px;
                font-weight: 600;
                padding: 12px 20px;
            }
            QPushButton#btn_login:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #00d4ff, stop:1 #0088ff);
            }
        """
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)

        card = QFrame(self)
        card.setObjectName("card")
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(16)
        card_layout.setContentsMargins(20, 20, 20, 20)

        # Title & Branding
        title_label = QLabel("💰 Expense Tracker Pro", card)
        title_label.setObjectName("title")
        title_label.setAlignment(Qt.AlignCenter)

        subtitle_label = QLabel(
            "Select how you want to access your financial manager:", card
        )
        subtitle_label.setObjectName("subtitle")
        subtitle_label.setAlignment(Qt.AlignCenter)
        subtitle_label.setWordWrap(True)

        card_layout.addWidget(title_label)
        card_layout.addWidget(subtitle_label)
        card_layout.addSpacing(10)

        # Buttons
        self.btn_demo = QPushButton("📂 Open Personal Ledger", card)
        self.btn_demo.setObjectName("btn_demo")
        self.btn_demo.setCursor(Qt.PointingHandCursor)
        self.btn_demo.clicked.connect(self.on_demo_clicked)

        self.btn_login = QPushButton("🔐 Login / Sign Up", card)
        self.btn_login.setObjectName("btn_login")
        self.btn_login.setCursor(Qt.PointingHandCursor)
        self.btn_login.clicked.connect(self.on_login_clicked)

        card_layout.addWidget(self.btn_demo)
        card_layout.addWidget(self.btn_login)

        # Footer note
        footer_label = QLabel(
            "Local Storage Ledger • Login syncs live data with Supabase", card
        )
        footer_label.setStyleSheet("color: #718096; font-size: 11px;")
        footer_label.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(footer_label)

        layout.addWidget(card)

    def on_demo_clicked(self):
        self.selected_mode = "demo"
        self.accept()

    def on_login_clicked(self):
        self.selected_mode = "login"
        self.accept()
