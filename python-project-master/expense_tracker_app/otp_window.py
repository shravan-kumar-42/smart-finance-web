from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtWidgets import (
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
)
from expense_tracker_app.supabase_client import get_supabase_client


class OTPWindow(QDialog):
    """
    6-Digit Email OTP Verification Screen.
    Includes a 60-second Resend OTP cooldown timer.
    """

    def __init__(self, email: str, parent=None):
        super().__init__(parent)
        self.email = email
        self.verified_session = None
        self.cooldown_seconds = 60
        self.setWindowTitle("Expense Tracker Pro — Email Verification")
        self.setFixedSize(400, 360)
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowContextHelpButtonHint)
        self.setup_ui()
        self.start_cooldown_timer()

    def setup_ui(self):
        self.setStyleSheet(
            """
            QDialog {
                background: #11141c;
                color: #ffffff;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QFrame#card {
                background-color: #1a1e29;
                border: 1px solid #2d3748;
                border-radius: 12px;
                padding: 20px;
            }
            QLabel#heading {
                color: #00f2fe;
                font-size: 20px;
                font-weight: bold;
            }
            QLabel#subtitle {
                color: #a0aec0;
                font-size: 12px;
            }
            QLineEdit#otp_input {
                background-color: #0f1219;
                border: 2px solid #00f2fe;
                border-radius: 8px;
                color: #00f2fe;
                font-size: 22px;
                font-weight: bold;
                letter-spacing: 8px;
                padding: 10px;
                text-align: center;
            }
            QPushButton#btn_verify {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #00c6ff, stop:1 #0072ff);
                color: #ffffff;
                border: none;
                border-radius: 6px;
                font-size: 14px;
                font-weight: 600;
                padding: 10px;
            }
            QPushButton#btn_resend {
                background: transparent;
                color: #718096;
                border: 1px solid #2d3748;
                border-radius: 6px;
                font-size: 12px;
                padding: 6px 12px;
            }
            QPushButton#btn_resend[enabled="true"] {
                color: #00f2fe;
                border-color: #00f2fe;
            }
            QLabel#error_msg {
                color: #ff4d4f;
                font-size: 12px;
            }
        """
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        card = QFrame(self)
        card.setObjectName("card")
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(14)

        heading = QLabel("Verify Email OTP 📩", card)
        heading.setObjectName("heading")
        heading.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(heading)

        subtitle = QLabel(
            f"We sent a 6-digit verification code to:\n<b>{self.email}</b>", card
        )
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setWordWrap(True)
        card_layout.addWidget(subtitle)

        # 6-Digit OTP LineEdit
        self.otp_input = QLineEdit(card)
        self.otp_input.setObjectName("otp_input")
        self.otp_input.setMaxLength(6)
        self.otp_input.setPlaceholderText("123456")
        self.otp_input.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(self.otp_input)

        self.error_label = QLabel("", card)
        self.error_label.setObjectName("error_msg")
        self.error_label.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(self.error_label)

        # Verify Button
        self.btn_verify = QPushButton("Verify & Proceed", card)
        self.btn_verify.setObjectName("btn_verify")
        self.btn_verify.clicked.connect(self.handle_verify)
        card_layout.addWidget(self.btn_verify)

        # Resend OTP Section
        resend_layout = QHBoxLayout()
        self.btn_resend = QPushButton("Resend OTP", card)
        self.btn_resend.setObjectName("btn_resend")
        self.btn_resend.setEnabled(False)
        self.btn_resend.clicked.connect(self.handle_resend)

        self.timer_label = QLabel("Resend in 60s", card)
        self.timer_label.setStyleSheet("color: #718096; font-size: 11px;")

        resend_layout.addWidget(self.btn_resend)
        resend_layout.addWidget(self.timer_label)
        card_layout.addLayout(resend_layout)

        layout.addWidget(card)

    def start_cooldown_timer(self):
        self.cooldown_seconds = 60
        self.btn_resend.setEnabled(False)
        self.btn_resend.setProperty("enabled", "false")
        self.btn_resend.style().unpolish(self.btn_resend)
        self.btn_resend.style().polish(self.btn_resend)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_cooldown)
        self.timer.start(1000)

    def update_cooldown(self):
        self.cooldown_seconds -= 1
        if self.cooldown_seconds > 0:
            self.timer_label.setText(f"Resend in {self.cooldown_seconds}s")
        else:
            self.timer.stop()
            self.timer_label.setText("Ready to resend")
            self.btn_resend.setEnabled(True)
            self.btn_resend.setProperty("enabled", "true")
            self.btn_resend.style().unpolish(self.btn_resend)
            self.btn_resend.style().polish(self.btn_resend)

    def handle_verify(self):
        self.error_label.setText("")
        code = self.otp_input.text().strip()

        if len(code) != 6 or not code.isdigit():
            self.error_label.setText("Please enter a valid 6-digit numeric code.")
            return

        try:
            client = get_supabase_client()
            res = client.auth.verify_otp(
                {"email": self.email, "token": code, "type": "signup"}
            )
            
            if not res.session:
                # Try email type if signup type didn't return session
                res = client.auth.verify_otp(
                    {"email": self.email, "token": code, "type": "email"}
                )

            if res.user:
                self.verified_session = {
                    "user": res.user,
                    "session": res.session,
                }
                self.accept()
            else:
                self.error_label.setText("Verification failed. Please check the code.")

        except Exception as e:
            err_msg = str(e)
            if "expired" in err_msg.lower():
                self.error_label.setText("OTP has expired. Click Resend OTP.")
            elif "invalid" in err_msg.lower():
                self.error_label.setText("Invalid OTP code. Please check and try again.")
            else:
                self.error_label.setText(f"Verification error: {err_msg}")

    def handle_resend(self):
        try:
            client = get_supabase_client()
            client.auth.resend({"type": "signup", "email": self.email})
            self.error_label.setText("A new 6-digit OTP code has been sent!")
            self.start_cooldown_timer()
        except Exception as e:
            self.error_label.setText(f"Failed to resend: {str(e)}")
