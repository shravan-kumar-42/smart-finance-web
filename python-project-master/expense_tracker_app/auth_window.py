import re
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)
from expense_tracker_app.supabase_client import get_supabase_client


class AuthWindow(QDialog):
    """
    Supabase Authentication Window offering Sign In and Sign Up tabs.
    Matches the application's Dark Neon aesthetic.
    """

    auth_success_signal = pyqtSignal(dict)  # Signal emitted with auth details on success

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Expense Tracker Pro — Authentication")
        self.setFixedSize(440, 520)
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowContextHelpButtonHint)
        self.auth_data = None
        self.setup_ui()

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
            }
            QLabel {
                color: #cbd5e0;
                font-size: 13px;
            }
            QLabel#heading {
                color: #00f2fe;
                font-size: 20px;
                font-weight: bold;
            }
            QLineEdit {
                background-color: #0f1219;
                border: 1px solid #2d3748;
                border-radius: 6px;
                color: #ffffff;
                padding: 9px 12px;
                font-size: 13px;
            }
            QLineEdit:focus {
                border: 1px solid #00f2fe;
            }
            QPushButton#btn_primary {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #00c6ff, stop:1 #0072ff);
                color: #ffffff;
                border: none;
                border-radius: 6px;
                font-size: 14px;
                font-weight: 600;
                padding: 10px;
            }
            QPushButton#btn_primary:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #00d4ff, stop:1 #0088ff);
            }
            QPushButton#tab_btn {
                background: transparent;
                color: #a0aec0;
                border: none;
                border-bottom: 2px solid transparent;
                font-size: 14px;
                font-weight: bold;
                padding: 8px 16px;
            }
            QPushButton#tab_btn[active="true"] {
                color: #00f2fe;
                border-bottom: 2px solid #00f2fe;
            }
            QLabel#error_msg {
                color: #ff4d4f;
                font-size: 12px;
            }
        """
        )

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Tab Selection Bar (Login vs Sign Up)
        tab_bar = QHBoxLayout()
        self.btn_tab_login = QPushButton("Sign In", self)
        self.btn_tab_login.setObjectName("tab_btn")
        self.btn_tab_login.setProperty("active", "true")
        self.btn_tab_login.clicked.connect(lambda: self.switch_tab(0))

        self.btn_tab_signup = QPushButton("Create Account", self)
        self.btn_tab_signup.setObjectName("tab_btn")
        self.btn_tab_signup.setProperty("active", "false")
        self.btn_tab_signup.clicked.connect(lambda: self.switch_tab(1))

        tab_bar.addWidget(self.btn_tab_login)
        tab_bar.addWidget(self.btn_tab_signup)
        main_layout.addLayout(tab_bar)

        # Stacked Widget for Tab Content
        self.stack = QStackedWidget(self)
        self.stack.addWidget(self.create_login_widget())
        self.stack.addWidget(self.create_signup_widget())

        main_layout.addWidget(self.stack)

    def switch_tab(self, index):
        self.stack.setCurrentIndex(index)
        self.btn_tab_login.setProperty("active", "true" if index == 0 else "false")
        self.btn_tab_signup.setProperty("active", "true" if index == 1 else "false")
        self.btn_tab_login.style().unpolish(self.btn_tab_login)
        self.btn_tab_login.style().polish(self.btn_tab_login)
        self.btn_tab_signup.style().unpolish(self.btn_tab_signup)
        self.btn_tab_signup.style().polish(self.btn_tab_signup)

    def create_login_widget(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(12)

        heading = QLabel("Welcome Back 👋")
        heading.setObjectName("heading")
        layout.addWidget(heading)

        layout.addWidget(QLabel("Email Address"))
        self.login_email = QLineEdit()
        self.login_email.setPlaceholderText("yourname@example.com")
        layout.addWidget(self.login_email)

        layout.addWidget(QLabel("Password"))
        self.login_password = QLineEdit()
        self.login_password.setEchoMode(QLineEdit.Password)
        self.login_password.setPlaceholderText("Enter your password")
        layout.addWidget(self.login_password)

        self.login_error = QLabel("")
        self.login_error.setObjectName("error_msg")
        layout.addWidget(self.login_error)

        layout.addStretch()

        btn_submit = QPushButton("Sign In")
        btn_submit.setObjectName("btn_primary")
        btn_submit.clicked.connect(self.handle_login)
        layout.addWidget(btn_submit)

        return widget

    def create_signup_widget(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(8)

        heading = QLabel("Create New Account 🚀")
        heading.setObjectName("heading")
        layout.addWidget(heading)

        layout.addWidget(QLabel("Full Name"))
        self.signup_name = QLineEdit()
        self.signup_name.setPlaceholderText("John Doe")
        layout.addWidget(self.signup_name)

        layout.addWidget(QLabel("Email Address"))
        self.signup_email = QLineEdit()
        self.signup_email.setPlaceholderText("name@example.com")
        layout.addWidget(self.signup_email)

        layout.addWidget(QLabel("Phone Number (Optional)"))
        self.signup_phone = QLineEdit()
        self.signup_phone.setPlaceholderText("+1234567890")
        layout.addWidget(self.signup_phone)

        layout.addWidget(QLabel("Password (min 6 chars)"))
        self.signup_password = QLineEdit()
        self.signup_password.setEchoMode(QLineEdit.Password)
        self.signup_password.setPlaceholderText("••••••••")
        layout.addWidget(self.signup_password)

        layout.addWidget(QLabel("Confirm Password"))
        self.signup_confirm_password = QLineEdit()
        self.signup_confirm_password.setEchoMode(QLineEdit.Password)
        self.signup_confirm_password.setPlaceholderText("••••••••")
        layout.addWidget(self.signup_confirm_password)

        self.signup_error = QLabel("")
        self.signup_error.setObjectName("error_msg")
        layout.addWidget(self.signup_error)

        btn_submit = QPushButton("Create Account & Send OTP")
        btn_submit.setObjectName("btn_primary")
        btn_submit.clicked.connect(self.handle_signup)
        layout.addWidget(btn_submit)

        return widget

    def handle_login(self):
        self.login_error.setText("")
        email = self.login_email.text().strip()
        password = self.login_password.text()

        if not email or not password:
            self.login_error.setText("Please enter both email and password.")
            return

        try:
            client = get_supabase_client()

            # Attempt password sign in
            res = client.auth.sign_in_with_password({"email": email, "password": password})
            
            if res.user:
                # Trigger Email OTP verification as requested
                try:
                    client.auth.resend({"type": "signup", "email": email})
                except Exception:
                    pass  # If resend fails, standard login flow still has user session

                self.auth_data = {
                    "mode": "login",
                    "email": email,
                    "user": res.user,
                    "session": res.session,
                }
                self.accept()

        except Exception as e:
            err_msg = str(e)
            if "Invalid login credentials" in err_msg:
                self.login_error.setText("Invalid email or password.")
            else:
                self.login_error.setText(f"Login failed: {err_msg}")

    def handle_signup(self):
        self.signup_error.setText("")
        name = self.signup_name.text().strip()
        email = self.signup_email.text().strip()
        phone = self.signup_phone.text().strip()
        password = self.signup_password.text()
        confirm_password = self.signup_confirm_password.text()

        if not name or not email or not password:
            self.signup_error.setText("Name, email, and password are required.")
            return

        if password != confirm_password:
            self.signup_error.setText("Passwords do not match.")
            return

        if len(password) < 6:
            self.signup_error.setText("Password must be at least 6 characters long.")
            return

        try:
            client = get_supabase_client()
            res = client.auth.sign_up(
                {
                    "email": email,
                    "password": password,
                    "options": {
                        "data": {
                            "full_name": name,
                            "phone": phone,
                        }
                    },
                }
            )

            if res.user:
                self.auth_data = {
                    "mode": "signup",
                    "email": email,
                    "user": res.user,
                    "session": res.session,
                }
                self.accept()
            else:
                self.signup_error.setText("Sign up failed. Please try again.")

        except Exception as e:
            err_msg = str(e)
            if "already registered" in err_msg.lower() or "already exists" in err_msg.lower():
                self.signup_error.setText("User already registered with this email.")
            else:
                self.signup_error.setText(f"Sign up error: {err_msg}")
