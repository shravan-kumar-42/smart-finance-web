import logging
import sys
from datetime import datetime

from PyQt5.QtCore import QDate, Qt
from PyQt5.QtGui import QFont, QColor, QTextCharFormat
from PyQt5.QtWidgets import (
    QAction,
    QApplication,
    QComboBox,
    QDateEdit,
    QDialog,
    QFileDialog,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QVBoxLayout,
    QWidget,
    QTextBrowser,
)

from expense_tracker_app.data_manager import DataManager
from expense_tracker_app.import_service import DataImportService
from expense_tracker_app.reports import ReportService
from expense_tracker_app.themes import ThemeManager
from expense_tracker_app.widgets import (
    CategoryBreakdownWidget,
    DashboardWidget,
    ExpenseTracker,
)

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler("expense_tracker.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)

# Quiet down noisy libraries
logging.getLogger("matplotlib").setLevel(logging.WARNING)
logging.getLogger("PIL").setLevel(logging.WARNING)

logger = logging.getLogger(__name__)
logger.debug("Application started with logging configured")


class MainWindow(QMainWindow):
    def __init__(self, data_manager=None):
        super().__init__()
        self.data_manager = data_manager if data_manager is not None else DataManager()
        self.should_restart_start_window = False
        self.setWindowTitle("Expense Tracker Pro")

        # Set a proper default window size
        self.setGeometry(100, 100, 1200, 800)
        self.setMinimumSize(1000, 600)

        # Only initialize UI if not in test mode
        if (
            not hasattr(self.data_manager, "__class__")
            or self.data_manager.__class__.__name__ != "Mock"
        ):
            # AUTO-MIGRATE CATEGORIES ON STARTUP
            self.migrate_categories_on_startup()

            # Load & Apply Centralized Theme
            saved_theme = ThemeManager.load_theme_preference()
            self.setStyleSheet(ThemeManager.get_stylesheet(saved_theme))

            # Central Container Widget
            central_container = QWidget()
            central_layout = QVBoxLayout(central_container)
            central_layout.setContentsMargins(0, 0, 0, 0)
            central_layout.setSpacing(0)

            # Global Date Filter Bar at top
            self.global_date_bar = self.setup_global_date_bar()
            central_layout.addWidget(self.global_date_bar)

            # Tabs widget
            self.tabs = QTabWidget()
            central_layout.addWidget(self.tabs)
            self.setCentralWidget(central_container)

            font = QFont("Segoe UI", 10)
            self.tabs.setFont(font)

            # Expenses Tab
            self.expenses_tab = QWidget()
            expenses_layout = QVBoxLayout(self.expenses_tab)

            self.expense_tracker = ExpenseTracker(self.data_manager)
            expenses_layout.addWidget(self.expense_tracker)
            self.tabs.addTab(self.expenses_tab, "💼 Expenses")

            # Dashboard Tab
            self.dashboard_tab = QWidget()
            dash_layout = QVBoxLayout(self.dashboard_tab)
            self.dashboard = DashboardWidget(self.data_manager)
            dash_layout.addWidget(self.dashboard)
            self.tabs.addTab(self.dashboard_tab, "📊 Dashboard")

            # Category Breakdown Tab
            self.category_tab = QWidget()
            cat_layout = QVBoxLayout(self.category_tab)
            self.category_breakdown = CategoryBreakdownWidget(self.data_manager)
            cat_layout.addWidget(self.category_breakdown)
            self.tabs.addTab(self.category_tab, "📂 Category Breakdown")

            # Reports Tab
            self.setup_reports_tab()

            # Menu bar
            self.create_menus()

            # Refresh active components on tab switch
            self.tabs.currentChanged.connect(self.refresh_dashboard_on_switch)

    def create_menus(self):
        menubar = self.menuBar()
        menubar.setStyleSheet(
            """
            QMenuBar {
            background-color: #2d2d2d;
            color: #e0e0e0;
            border-bottom: 1px solid #404040;
            font-family: "Segoe UI";
        }
        QMenuBar::item {
            background: transparent;
            padding: 6px 12px;
        }
        QMenuBar::item:selected {
            background-color: #007acc;
            border-radius: 2px;
        }
        QMenu {
            background-color: #2d2d2d;
            color: #e0e0e0;
            border: 1px solid #404040;
        }
        QMenu::item {
            padding: 6px 24px 6px 16px;
        }
        QMenu::item:selected {
            background-color: #007acc;
        }
    """
        )

        # ---- File Menu ----
        file_menu = menubar.addMenu("File")

        # Import submenu
        import_menu = file_menu.addMenu("Import")
        import_csv_action = import_menu.addAction("Import CSV")
        import_csv_action.triggered.connect(self.import_from_csv)
        import_excel_action = import_menu.addAction("Import Excel")
        import_excel_action.triggered.connect(self.import_from_excel)

        # Export submenu
        export_menu = file_menu.addMenu("Export")
        export_excel_csv_action = export_menu.addAction("Export to Excel/CSV")
        export_excel_csv_action.triggered.connect(self.export_to_excel_or_csv)
        export_pdf_action = export_menu.addAction("Export to PDF")
        export_pdf_action.triggered.connect(self.export_to_pdf)

        exit_action = file_menu.addAction("Exit")
        exit_action.triggered.connect(self.exit_application)

        # ---- Tools Menu ----
        tools_menu = menubar.addMenu("Tools")  # Add a Tools menu

        # Categories action
        categories_action = QAction("📁 Categories", self)
        categories_action.triggered.connect(
            self.open_category_dialog
        )  # Connect to your category dialog
        tools_menu.addAction(categories_action)

        # Add category cleanup tool
        cleanup_action = QAction("🔄 Cleanup Categories", self)
        cleanup_action.triggered.connect(self.cleanup_categories)
        tools_menu.addAction(cleanup_action)

        # ---- Budget Menu
        budget_menu = menubar.addMenu("💰 Budget")

        budget_action = QAction("Set Budgets", self)
        budget_action.setShortcut("Ctrl+B")
        budget_action.triggered.connect(self.open_budget_dialog)
        budget_menu.addAction(budget_action)

        # View menu
        view_menu = menubar.addMenu("View")
        view_menu.addAction(
            "Show Expenses", lambda: self.tabs.setCurrentWidget(self.expenses_tab)
        )
        view_menu.addAction(
            "Show Dashboard", lambda: self.tabs.setCurrentWidget(self.dashboard_tab)
        )
        view_menu.addAction(
            "Show Reports", lambda: self.tabs.setCurrentWidget(self.reports_tab)
        )

        # Help
        help_menu = menubar.addMenu("Help")
        about_action = help_menu.addAction("About")
        about_action.triggered.connect(self.show_about_dialog)

        # ---- Account Menu ----
        account_menu = menubar.addMenu("🔐 Account")
        sign_out_action = account_menu.addAction("Sign Out")
        sign_out_action.triggered.connect(self.sign_out)

    def sign_out(self):
        """Sign out current user, clear session tokens, and request return to Start Screen."""
        reply = QMessageBox.question(
            self,
            "Sign Out",
            "Are you sure you want to sign out and return to the Start Screen?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            try:
                from expense_tracker_app.supabase_client import (
                    clear_session_tokens,
                    get_supabase_client,
                )
                client = get_supabase_client()
                client.auth.sign_out()
            except Exception as e:
                logger.warning("Supabase sign out notice: %s", e)

            from expense_tracker_app.supabase_client import clear_session_tokens
            clear_session_tokens()

            self.should_restart_start_window = True
            self.close()

    def setup_reports_tab(self):
        self.reports_tab = QWidget()
        reports_layout = QVBoxLayout(self.reports_tab)

        title = QLabel("📈 Reports & Exports")
        title.setStyleSheet(
            """
            QLabel {
                color: #00ffff;
                font-family: "Segoe UI";
                font-size: 18px;
                font-weight: bold;
                padding: 10px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #0f3460, stop:0.5 #533483, stop:1 #e94560);
                border-radius: 8px;
                border: 2px solid #00ffff;
                margin: 5px;
            }
        """
        )
        title.setAlignment(Qt.AlignCenter)
        reports_layout.addWidget(title)

        filter_layout = QHBoxLayout()

        # Default date range: Current month (1st of month to Today)
        today = QDate.currentDate()
        start_date = QDate(today.year(), today.month(), 1)
        end_date = today

        filter_layout.addWidget(QLabel("From:"))
        self.start_date = QDateEdit()
        self.start_date.setCalendarPopup(True)
        self.start_date.setDate(start_date)
        self.start_date.setStyleSheet(
            """
            QDateEdit {
                background: #2d2d2d;
                color: #e0e0e0;
                border: 1px solid #404040;
                border-radius: 4px;
                padding: 6px;
                font-family: "Segoe UI";
                min-width: 100px;
            }
        """
        )
        calendar = self.start_date.calendarWidget()
        if calendar:
            self.setup_calendar_style(calendar)

        filter_layout.addWidget(self.start_date)

        filter_layout.addWidget(QLabel("To:"))
        self.end_date = QDateEdit()
        self.end_date.setCalendarPopup(True)
        self.end_date.setDate(end_date)
        self.end_date.setStyleSheet(self.start_date.styleSheet())
        calendar = self.end_date.calendarWidget()
        if calendar:
            self.setup_calendar_style(calendar)

        filter_layout.addWidget(self.end_date)

        filter_layout.addWidget(QLabel("Category:"))
        self.category_filter = QComboBox()
        self.category_filter.addItem("All")
        self.category_filter.addItems(
            self.expense_tracker.data_manager.get_all_categories()
        )
        self.category_filter.setStyleSheet(
            """
            QComboBox {
                background: #2d2d2d;
                color: white;
                border: 1px solid #404040;
                border-radius: 4px;
                padding: 6px;
                font-family: "Segoe UI";
                min-width: 120px;
            }
        """
        )
        filter_layout.addWidget(self.category_filter)

        btn_this_month = QPushButton("This Month")
        btn_this_month.setStyleSheet(
            """
            QPushButton {
                background-color: #10b981;
                color: white;
                border: none;
                padding: 8px 14px;
                border-radius: 4px;
                font-weight: 500;
                font-family: "Segoe UI";
            }
            QPushButton:hover {
                background-color: #059669;
            }
        """
        )
        btn_this_month.clicked.connect(self.reset_report_date_range_to_this_month)
        filter_layout.addWidget(btn_this_month)

        # Connect live dateChanged & filter signals
        self.start_date.dateChanged.connect(self.on_report_date_changed)
        self.end_date.dateChanged.connect(self.on_report_date_changed)
        self.category_filter.currentIndexChanged.connect(self.update_report_view)

        reports_layout.addLayout(filter_layout)

        self.summary_label = QLabel("Summary: No data")
        self.summary_label.setStyleSheet(
            """
            QLabel {
                color: #00ffff;
                font-family: "Segoe UI";
                font-size: 13px;
                font-weight: bold;
                padding: 10px;
                background: #1a1a2e;
                border: 1px solid #00ffff;
                border-radius: 6px;
                margin: 5px;
            }
        """
        )
        reports_layout.addWidget(self.summary_label)

        self.report_table = QTableWidget()
        self.report_table.setColumnCount(4)
        self.report_table.setHorizontalHeaderLabels(
            ["Category", "Amount", "Date", "Description"]
        )

        # Set resize mode ONCE - don't call this in update_report_view
        header = self.report_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)  # Category
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)  # Amount
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)  # Date
        header.setSectionResizeMode(3, QHeaderView.Stretch)  # Description stretches

        # Dark neon table styling
        self.report_table.setStyleSheet(
            """
            QTableWidget {
                background-color: #252526;
                color: #e0e0e0;
                gridline-color: #404040;
                border: 1px solid #404040;
                border-radius: 4px;
                font-family: "Segoe UI";
                font-size: 12px;
            }

            QTableWidget::item {
                background-color: #252526;
                color: #e0e0e0;
                padding: 8px 12px;
                border-bottom: 1px solid #404040;
            }

            QTableWidget::item:selected {
                background-color: #007acc;
                color: #ffffff;
            }

            QHeaderView::section {
                background-color: #333333;
                color: #ffffff;
                padding: 10px;
                border: none;
                border-right: 1px solid #404040;
                border-bottom: 2px solid #007acc;
                font-weight: 600;
                font-family: "Segoe UI";
                font-size: 12px;
            }
        """
        )

        self.report_table.setShowGrid(True)
        self.report_table.setAlternatingRowColors(False)

        reports_layout.addWidget(self.report_table)

        btn_layout = QHBoxLayout()

        btn_excel_csv = QPushButton("Export to Excel/CSV")
        btn_pdf = QPushButton("Export to PDF")

        button_style = """
            QPushButton {
                background-color: #007acc;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 4px;
                font-weight: 500;
                font-family: "Segoe UI";
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #005a9e;
            }
            QPushButton:pressed {
                background-color: #004578;
            }
        """

        btn_excel_csv.setStyleSheet(button_style)
        btn_pdf.setStyleSheet(button_style)

        btn_excel_csv.clicked.connect(self.export_to_excel_or_csv)
        btn_pdf.clicked.connect(self.export_to_pdf)
        btn_layout.addWidget(btn_excel_csv)
        btn_layout.addWidget(btn_pdf)
        reports_layout.addLayout(btn_layout)

        reports_layout.addStretch()
        self.tabs.addTab(self.reports_tab, "📈 Reports")

    def setup_calendar_style(self, calendar):
        """Apply consistent calendar styling across the app"""
        calendar.setStyleSheet(
            """
            QCalendarWidget {
                background-color: #2b2b2b;
                color: #e0e0e0;
                border: 1px solid #404040;
                border-radius: 8px;
                font-family: "Segoe UI";
            }
            QCalendarWidget QAbstractItemView:enabled:selected {
                background-color: #007acc;
                color: #ffffff;
                font-weight: bold;
                border: 2px solid #00ffff;
                border-radius: 4px;
            }
        """
        )

        # Highlight today (yellow bold, no background)
        today = QDate.currentDate()
        format = QTextCharFormat()
        format.setForeground(QColor("#ffff00"))  # Yellow text
        format.setFontWeight(QFont.Bold)  # Bold
        calendar.setDateTextFormat(today, format)

    def migrate_categories_on_startup(self):
        """Automatically migrate categories\
              to proper case on application startup"""
        try:
            # First, migrate all categories to proper capitalization
            migrated_count = self.data_manager.migrate_categories_to_proper_case()

            # Then, auto-merge any remaining duplicates
            merged_count = self.data_manager.auto_merge_duplicate_categories()

            if migrated_count > 0 or merged_count > 0:
                logger.info(
                    f"🔄 Migrated {migrated_count} categories and \
merged {merged_count} duplicates"
                )

                # Show a one-time notification to user
                QMessageBox.information(
                    self,
                    "Categories Updated",
                    "Your categories have been automatically organized:\n\n"
                    f"• {migrated_count} categories capitalized\n"
                    f"• {merged_count} duplicate groups merged\n\n"
                    "All expenses are now properly categorized \
with consistent naming.",
                )
        except Exception as e:
            logger.error(f"Error during category migration: {e}")

    def cleanup_categories(self):
        """Manual category cleanup tool"""
        try:
            # Run the auto-merge function
            merged_count = self.data_manager.auto_merge_duplicate_categories()

            if merged_count > 0:
                QMessageBox.information(
                    self,
                    "Categories Cleaned Up",
                    f"Successfully merged {merged_count}\
                    groups of duplicate categories.\n\n"
                    "All your expenses are now organized \
with consistent category names.",
                )
            else:
                QMessageBox.information(
                    self,
                    "No Changes Needed",
                    "Your categories are already \
properly organized with no duplicates found.",
                )

            # Refresh the UI
            self.refresh_all_components()

        except Exception as e:
            logger.error(f"Error during category cleanup: {e}")
            QMessageBox.warning(
                self, "Cleanup Failed", f"Could not cleanup categories: {str(e)}"
            )

    def on_report_date_changed(self):
        """Validate date range and auto-update report view on date change."""
        if self.start_date.date() > self.end_date.date():
            QMessageBox.warning(
                self,
                "Invalid Date Range",
                "'From Date' cannot be after 'To Date'. Please adjust the selected dates.",
            )
            return
        self.update_report_view()

    def reset_report_date_range_to_this_month(self):
        """Reset report date filter range to the current month (1st of month to Today)."""
        today = QDate.currentDate()
        start_of_month = QDate(today.year(), today.month(), 1)

        self.start_date.blockSignals(True)
        self.end_date.blockSignals(True)

        self.start_date.setDate(start_of_month)
        self.end_date.setDate(today)

        self.start_date.blockSignals(False)
        self.end_date.blockSignals(False)

        self.update_report_view()

    def update_report_view(self):
        """Update the report table with currently filtered expenses."""
        filtered = self.get_filtered_expenses()
        self.report_table.setRowCount(0)

        total_amount = 0
        categories = set()

        for row_idx, exp in enumerate(filtered):
            self.report_table.insertRow(row_idx)

            values = [
                exp.get("category", ""),
                str(exp.get("amount", "")),
                exp.get("date", ""),
                exp.get("description", ""),
            ]

            # accumulate
            try:
                amt_val = float(exp.get("amount", 0))
                total_amount += amt_val
            except Exception:
                pass
            categories.add(exp.get("category", ""))

            for col_idx, val in enumerate(values):
                item = QTableWidgetItem(str(val))
                self.report_table.setItem(row_idx, col_idx, item)

        if filtered:
            cats = ", ".join(sorted(categories))
            self.summary_label.setText(
                f"Summary: {len(filtered)} expenses | Categories: {cats} | Total: ₹{total_amount:.2f}"
            )
        else:
            self.summary_label.setText("Summary: No transactions found in this date range")

    def setup_global_date_bar(self):
        """Create a global date range selector toolbar at the top of the main window."""
        bar_widget = QWidget()
        bar_widget.setStyleSheet(
            """
            QWidget {
                background-color: #252526;
                border-bottom: 2px solid #007acc;
                font-family: "Segoe UI";
            }
            QLabel {
                color: #00ffff;
                font-weight: bold;
                font-size: 12px;
            }
            QDateEdit {
                background: #2d2d2d;
                color: #e0e0e0;
                border: 1px solid #404040;
                border-radius: 4px;
                padding: 4px 8px;
                min-width: 100px;
            }
            QPushButton {
                background-color: #3a3a3c;
                color: #e0e0e0;
                border: 1px solid #505050;
                padding: 4px 10px;
                border-radius: 4px;
                font-weight: 500;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #007acc;
                color: white;
            }
        """
        )
        layout = QHBoxLayout(bar_widget)
        layout.setContentsMargins(12, 6, 12, 6)
        layout.setSpacing(8)

        layout.addWidget(QLabel("📅 Global Date Filter:"))

        layout.addWidget(QLabel("From:"))
        self.global_start_date = QDateEdit()
        self.global_start_date.setCalendarPopup(True)
        today = QDate.currentDate()
        self.global_start_date.setMaximumDate(today)
        self.global_start_date.setDate(QDate(today.year(), today.month(), 1))
        cal = self.global_start_date.calendarWidget()
        if cal:
            self.setup_calendar_style(cal)
        layout.addWidget(self.global_start_date)

        layout.addWidget(QLabel("To:"))
        self.global_end_date = QDateEdit()
        self.global_end_date.setCalendarPopup(True)
        self.global_end_date.setMaximumDate(today)
        self.global_end_date.setDate(today)
        cal = self.global_end_date.calendarWidget()
        if cal:
            self.setup_calendar_style(cal)
        layout.addWidget(self.global_end_date)

        layout.addWidget(QLabel("📁 Category:"))
        self.global_category_filter = QComboBox()
        self.global_category_filter.setStyleSheet(
            """
            QComboBox {
                background: #2d2d2d;
                color: #e0e0e0;
                border: 1px solid #404040;
                border-radius: 4px;
                padding: 4px 8px;
                min-width: 140px;
            }
            """
        )
        self.populate_global_category_dropdown()
        layout.addWidget(self.global_category_filter)

        # Presets
        btn_this_month = QPushButton("This Month")
        btn_this_month.clicked.connect(lambda: self.apply_date_preset("this_month"))
        layout.addWidget(btn_this_month)

        btn_last_month = QPushButton("Last Month")
        btn_last_month.clicked.connect(lambda: self.apply_date_preset("last_month"))
        layout.addWidget(btn_last_month)

        btn_this_year = QPushButton("This Year")
        btn_this_year.clicked.connect(lambda: self.apply_date_preset("this_year"))
        layout.addWidget(btn_this_year)

        btn_all_time = QPushButton("All Time (Up to Today)")
        btn_all_time.clicked.connect(lambda: self.apply_date_preset("all_time"))
        layout.addWidget(btn_all_time)

        # Theme Selector Dropdown
        layout.addWidget(QLabel("🎨 Theme:"))
        self.theme_dropdown = QComboBox()
        self.theme_dropdown.addItems(ThemeManager.get_available_themes())
        self.theme_dropdown.setCurrentText(ThemeManager.get_current_theme_name())
        self.theme_dropdown.currentTextChanged.connect(self.on_theme_changed)
        layout.addWidget(self.theme_dropdown)

        layout.addStretch()

        self.global_start_date.dateChanged.connect(self.on_global_date_changed)
        self.global_end_date.dateChanged.connect(self.on_global_date_changed)
        self.global_category_filter.currentIndexChanged.connect(self.on_global_date_changed)

        return bar_widget

    def on_theme_changed(self, theme_name):
        """Apply theme dynamically across main window, widgets, and charts."""
        ThemeManager.set_theme(theme_name)
        self.setStyleSheet(ThemeManager.get_stylesheet(theme_name))
        current_idx = self.tabs.currentIndex()
        self.refresh_dashboard_on_switch(current_idx)

    def populate_global_category_dropdown(self):
        """Populate global category selector with All Categories + dynamic categories."""
        if hasattr(self, "global_category_filter"):
            self.global_category_filter.blockSignals(True)
            self.global_category_filter.clear()
            self.global_category_filter.addItem("All Categories")
            categories = (
                sorted(self.data_manager.get_categories())
                if hasattr(self.data_manager, "get_categories")
                else []
            )
            for cat in categories:
                self.global_category_filter.addItem(cat)
            self.global_category_filter.blockSignals(False)

    def apply_date_preset(self, preset):
        """Apply date range preset to global date filter fields (capped up to today's date)."""
        today = QDate.currentDate()
        self.global_start_date.blockSignals(True)
        self.global_end_date.blockSignals(True)

        if preset == "this_month":
            self.global_start_date.setDate(QDate(today.year(), today.month(), 1))
            self.global_end_date.setDate(today)
        elif preset == "last_month":
            first_of_this_month = QDate(today.year(), today.month(), 1)
            last_month_date = first_of_this_month.addMonths(-1)
            self.global_start_date.setDate(QDate(last_month_date.year(), last_month_date.month(), 1))
            self.global_end_date.setDate(first_of_this_month.addDays(-1))
        elif preset == "this_year":
            self.global_start_date.setDate(QDate(today.year(), 1, 1))
            self.global_end_date.setDate(today)
        elif preset == "all_time":
            self.global_start_date.setDate(QDate(2000, 1, 1))
            self.global_end_date.setDate(today)

        self.global_start_date.blockSignals(False)
        self.global_end_date.blockSignals(False)
        self.on_global_date_changed()

    def on_global_date_changed(self):
        """Validate global dates and update all active views."""
        if hasattr(self, "global_start_date") and hasattr(self, "global_end_date"):
            if self.global_start_date.date() > self.global_end_date.date():
                QMessageBox.warning(
                    self,
                    "Invalid Date Range",
                    "'From Date' cannot be after 'To Date'. Please adjust the selected dates.",
                )
                return

            # Keep report section date pickers in sync
            if hasattr(self, "start_date") and hasattr(self, "end_date"):
                self.start_date.blockSignals(True)
                self.end_date.blockSignals(True)
                self.start_date.setDate(self.global_start_date.date())
                self.end_date.setDate(self.global_end_date.date())
                self.start_date.blockSignals(False)
                self.end_date.blockSignals(False)

        # Refresh currently active tab
        current_idx = self.tabs.currentIndex()
        self.refresh_dashboard_on_switch(current_idx)

    def refresh_dashboard_on_switch(self, index):
        """Refresh active tab view when global dates change or tab switches."""
        current_widget = self.tabs.widget(index)
        
        if current_widget == self.dashboard_tab and hasattr(self, "dashboard"):
            logger.debug("Updating dashboard with global date range")
            if hasattr(self, "global_start_date") and hasattr(self, "global_end_date"):
                start_str = self.global_start_date.date().toString("yyyy-MM-dd")
                end_str = self.global_end_date.date().toString("yyyy-MM-dd")
                self.dashboard.update_dashboard(start_date=start_str, end_date=end_str)
            else:
                self.dashboard.update_dashboard()

        elif current_widget == self.category_tab and hasattr(self, "category_breakdown"):
            filtered = self.get_filtered_expenses()
            self.category_breakdown.update_view(filtered)

        elif current_widget == self.reports_tab and hasattr(self, "report_table"):
            self.update_report_view()

    def get_filtered_expenses(self):
        """Return filtered expenses based on category and global date range."""
        try:
            self.data_manager.load_expense()
        except TypeError:
            pass

        expenses = []
        if hasattr(self, "global_category_filter"):
            category_filter = self.global_category_filter.currentText().strip().lower()
            if category_filter == "all categories":
                category_filter = "all"
        elif hasattr(self, "category_filter"):
            category_filter = self.category_filter.currentText().strip().lower()
            if category_filter == "all categories":
                category_filter = "all"
        else:
            category_filter = "all"

        if hasattr(self, "global_start_date") and hasattr(self, "global_end_date"):
            start = self.global_start_date.date().toPyDate()
            end = self.global_end_date.date().toPyDate()
        elif hasattr(self, "start_date") and hasattr(self, "end_date"):
            start = self.start_date.date().toPyDate()
            end = self.end_date.date().toPyDate()
        else:
            today = QDate.currentDate().toPyDate()
            start = today
            end = today

        for cat, items in self.data_manager.expenses.items():
            for e in items:
                entry_category = (
                    e.get("category")
                    if isinstance(e, dict) and e.get("category")
                    else cat
                )
                if entry_category is None:
                    entry_category = "Uncategorized"

                exp_date = None
                try:
                    exp_date = datetime.strptime(e.get("date", ""), "%Y-%m-%d").date()
                except Exception:
                    exp_date = None

                match_category = (category_filter == "all") or (
                    str(entry_category).strip().lower() == category_filter
                )

                match_date = not exp_date or (start <= exp_date <= end)

                if match_category and match_date:
                    expenses.append(
                        {
                            "category": entry_category,
                            "amount": e.get("amount", 0),
                            "date": e.get("date", ""),
                            "description": e.get("description", ""),
                        }
                    )

        return expenses

    def get_all_expense_dates(self):
        """Get all unique dates from expenses for dynamic date range"""
        all_dates = []
        for category, expenses in self.data_manager.expenses.items():
            for expense in expenses:
                date_str = expense.get("date", "")
                if date_str:
                    try:
                        # Validate the date format
                        datetime.strptime(date_str, "%Y-%m-%d")
                        all_dates.append(date_str)
                    except ValueError:
                        continue  # Skip invalid dates
        return all_dates

    def update_report_date_ranges(self):
        """Update the report date ranges when new data is loaded"""
        all_dates = self.get_all_expense_dates()
        if all_dates:
            sorted_dates = sorted(all_dates)
            start_date = QDate.fromString(sorted_dates[0], "yyyy-MM-dd")
            end_date = QDate.fromString(sorted_dates[-1], "yyyy-MM-dd")

            # Update the date widgets
            self.start_date.setDate(start_date)
            self.end_date.setDate(end_date)

    def update_dashboard(self):
        """Update dashboard with latest data."""
        if hasattr(self, "dashboard"):
            self.dashboard.update_dashboard()
            # Add budget alerts update
            if hasattr(self.dashboard, "update_budget_alerts"):
                self.dashboard.update_budget_alerts()

    def export_to_excel_or_csv(self, filepath=None, filetype=None):
        """Export to Excel or CSV.\
              If filepath provided, extension determines format."""
        logger.info("Starting Excel/CSV export (MainWindow) -> %s", filepath)
        data = self.get_filtered_expenses()
        if not data:
            logger.info("No expenses to export (Excel/CSV)")
            if filepath:
                if filepath.lower().endswith(".csv"):
                    ReportService.export_to_csv({}, filepath)
                else:
                    ReportService.export_to_excel({}, filepath)
                return True
            QMessageBox.information(self, "Export", "No expenses to export.")
            return False

        try:
            if filepath:
                if filepath.lower().endswith(".csv"):
                    ReportService.export_to_csv(data, filepath)
                else:
                    ReportService.export_to_excel(data, filepath)
                logger.info("Exported file to %s", filepath)
                return True
            else:
                file_path, selected_filter = QFileDialog.getSaveFileName(
                    self,
                    "Save File",
                    "expenses.xlsx",
                    "Excel Files (*.xlsx);;CSV Files (*.csv)",
                )
                if file_path:
                    if selected_filter.startswith(
                        "Excel"
                    ) or file_path.lower().endswith(".xlsx"):
                        if not file_path.lower().endswith(".xlsx"):
                            file_path += ".xlsx"
                        ReportService.export_to_excel(data, file_path)
                    else:
                        if not file_path.lower().endswith(".csv"):
                            file_path += ".csv"
                        ReportService.export_to_csv(data, file_path)
                    QMessageBox.information(self, "Export", f"Exported to {file_path}")
                    return True
        except Exception as e:
            logger.exception("Excel/CSV export failed (MainWindow): %s", e)
            QMessageBox.warning(self, "Export Error", str(e))
        return False

    def export_to_pdf(self, filepath=None):
        """Export to PDF. If filepath provided, \
            export directly (used by tests)."""
        logger.info("Starting PDF export (MainWindow) -> %s", filepath)
        data = self.get_filtered_expenses()
        if not data:
            logger.info("No expenses to export (PDF)")
            if filepath:
                ReportService.export_to_pdf({}, filepath)
                return True
            QMessageBox.information(self, "Export", "No expenses to export.")
            return False

        try:
            if filepath:
                ReportService.export_to_pdf(data, filepath)
                logger.info("Exported PDF to %s", filepath)
                return True
            else:
                file_path, _ = QFileDialog.getSaveFileName(
                    self, "Save PDF File", "expenses.pd", "PDF Files (*.pdf)"
                )
                if file_path:
                    ReportService.export_to_pdf(data, file_path)
                    QMessageBox.information(self, "Export", f"Exported to {file_path}")
                    return True
        except Exception as e:
            logger.exception("PDF export failed (MainWindow): %s", e)
            QMessageBox.warning(self, "Export Error", str(e))
        return False

    def import_from_csv(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self, "Import from CSV", "", "CSV Files (*.csv);;All Files (*)"
        )
        if file_name:
            try:
                DataImportService.import_from_csv(file_name, self.data_manager)
                self.data_manager.load_expense()

                # AUTO-REFRESH ALL COMPONENTS
                self.refresh_all_components()

                QMessageBox.information(
                    self,
                    "Import Successful",
                    "Expenses imported successfully!\
                        \n\nAll views have been refreshed.",
                )
            except Exception as e:
                QMessageBox.warning(self, "Import Failed", f"Error: {e}")

    def import_from_excel(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self, "Import from Excel", "", "Excel Files (*.xlsx *.xls);;All Files (*)"
        )
        if file_name:
            try:
                DataImportService.import_from_excel(file_name, self.data_manager)
                self.data_manager.load_expense()

                # AUTO-REFRESH ALL COMPONENTS
                self.refresh_all_components()

                QMessageBox.information(
                    self,
                    "Import Successful",
                    "Expenses imported successfully!\n\n\
                        All views have been refreshed.",
                )
            except Exception as e:
                QMessageBox.warning(self, "Import Failed", f"Error: {e}")

    def refresh_all_components(self):
        """Refresh all components after data changes"""
        # Refresh expense tracker
        self.expense_tracker.show_expense()

        # Refresh dashboard
        self.dashboard.update_dashboard()

        # Refresh reports tab
        self.update_report_view()

        # Refresh category dropdowns
        self.expense_tracker.refresh_category_dropdowns()

        # Update date ranges for charts and reports
        self.update_report_date_ranges()

        logger.debug("All components refreshed after data import")

    def open_budget_dialog(self):
        """Open budget management dialog from main menu."""
        try:
            from expense_tracker_app.widgets import BudgetDialog

            dialog = BudgetDialog(self.data_manager, self)
            dialog.exec_()
        except Exception as e:
            logger.error(f"Error opening budget dialog: {e}")
            QMessageBox.warning(self, "Error", "Could not open budget dialog.")

    def open_category_dialog(self):
        """Open category management dialog."""
        try:
            # If you have a category dialog in widgets.py, import and use it
            from expense_tracker_app.dialogs import CategoryDialog

            # This will open the category dialog from your expense tracker
            dialog = CategoryDialog(self.data_manager, self)
            dialog.exec_()
        except Exception as e:
            logger.error(f"Error opening category dialog: {e}")
            QMessageBox.warning(self, "Error", "Could not open category dialog.")

    def exit_application(self):
        """Exit the application with save confirmation - \
    matches dashboard exit behavior"""

        reply = QMessageBox.question(
            self,
            "Confirm Exit",
            "Are you sure you want to save and exit?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )

        if reply == QMessageBox.Yes:
            # Save data
            self.data_manager.save_data()

            # Show confirmation message
            QMessageBox.information(
                self,
                "Save Successful",
                "Thank you for using Expense Tracker.\
                \nYour data has been saved successfully.",
            )

            # Close the application
            QApplication.quit()
        # If No is selected, do nothing (stay in the application)

    def closeEvent(self, event):
        """Handle window close (X button) - same behavior as exit menu"""

        reply = QMessageBox.question(
            self,
            "Confirm Exit",
            "Are you sure you want to save and exit?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )

        if reply == QMessageBox.Yes:
            self.data_manager.save_data()
            # Don't show the success message here to avoid multiple dialogs
            event.accept()
        else:
            event.ignore()

    def show_about_dialog(self):
        """Show professional About dialog"""
        about_text = """
        <div style="
            color: #e8e6e3;
            font-family: 'Segoe UI', Arial, sans-serif;
            background: transparent;
            padding: 30px;
            line-height: 1.6;
        ">
            <div style="text-align: center; margin-bottom: 15px;">
                <div style="font-size: 48px; margin-bottom: 1px;"></div>
                <h1 style="color: #00ffff; font-size: 32px; font-weight: bold; margin: 0;">
                    Expense Tracker Pro
                </h1>
                <div style="color: #ffb86c; font-size: 16px; font-weight: 500; margin-top: 2px;">
                    Version 1.0 
                    <span style="
                        display: inline-block;
                        color: #ffb86c;
                        padding: 4px 12px;
                        border-radius: 20px;
                        font-size: 16px;
                        font-weight: 500;
                        margin-left: 10px;
                        text-transform: capitalize;
                    ">Professional</span>
                </div>
            </div>

            <!-- Features Card - Centered -->
            <div style="
                background: rgba(45, 45, 65, 0.9);
                border-radius: 12px;
                padding: 25px;
                margin: 20px 0;
                border: 1px solid rgba(0, 255, 255, 0.3);
                box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
            ">
                 <h2 style="color: #00ffff; font-size: 20px; font-weight: 600; margin: 0 0 20px 0; text-align: center;">
                🎯 Core Features
            </h2>
            <div style="display: flex; flex-direction: column; align-items: center; gap: 12px;">
                <div style="text-align: center; padding: 12px; background: transparent; border-radius: 8px; width: 90%;">
                    <span style="font-size: 18px; margin-right: 8px;">✅</span>
                    <span style="font-weight: 500;">Complete expense tracking & management</span>
                </div>
                <div style="text-align: center; padding: 12px; background: transparent; border-radius: 8px; width: 90%;">
                    <span style="font-size: 18px; margin-right: 8px;">📊</span>
                    <span style="font-weight: 500;">Interactive charts & spending analytics</span>
                </div>
                <div style="text-align: center; padding: 12px; background: transparent; border-radius: 8px; width: 90%;">
                    <span style="font-size: 18px; margin-right: 8px;">💰</span>
                    <span style="font-weight: 500;">Smart budget management with alerts</span>
                </div>
                <div style="text-align: center; padding: 12px; background: transparent; border-radius: 8px; width: 90%;">
                    <span style="font-size: 18px; margin-right: 8px;">📁</span>
                    <span style="font-weight: 500;">Category management with auto-merge</span>
                </div>
                <div style="text-align: center; padding: 12px; background: transparent; border-radius: 8px; width: 90%;">
                    <span style="font-size: 18px; margin-right: 8px;">📈</span>
                    <span style="font-weight: 500;">Professional reports & exports</span>
                </div>
                <div style="text-align: center; padding: 12px; background: transparent; border-radius: 8px; width: 90%;">
                    <span style="font-size: 18px; margin-right: 8px;">🔄</span>
                    <span style="font-weight: 500;">Import/Export (CSV, Excel, PDF)</span>
                </div>
                <div style="text-align: center; padding: 12px; background: transparent; border-radius: 8px; width: 90%;">
                    <span style="font-size: 18px; margin-right: 8px;">🎨</span>
                    <span style="font-weight: 500;">Dark theme with professional UI</span>
                </div>
            </div>
        </div>

            <!-- Technology Stack - Centered -->
            <div style="
                background: rgba(45, 45, 65, 0.9);
                border-radius: 12px;
                padding: 25px;
                margin: 20px 0;
                border: 1px solid rgba(0, 255, 255, 0.3);
                box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
            ">
                <h2 style="color: #00ffff; font-size: 20px; font-weight: 600; margin: 0 0 20px 0; text-align: center;">
                    🛠️ Technology Stack
                </h2>
                <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px;">
                    <div style="text-align: center; padding: 15px; background: rgba(0, 122, 204, 0.15); border-radius: 10px; border: 1px solid rgba(0, 255, 255, 0.3);">
                        <div style="color: #00ffff; font-weight: 600; font-size: 13px;">Python 3</div>
                        <div style="color: #b0b0b0; font-size: 11px;">Core Language</div>
                    </div>
                    <div style="text-align: center; padding: 15px; background: rgba(0, 122, 204, 0.15); border-radius: 10px; border: 1px solid rgba(0, 255, 255, 0.3);">
                        <div style="color: #00ffff; font-weight: 600; font-size: 13px;">PyQt5</div>
                        <div style="color: #b0b0b0; font-size: 11px;">GUI Framework</div>
                    </div>
                    <div style="text-align: center; padding: 15px; background: rgba(0, 122, 204, 0.15); border-radius: 10px; border: 1px solid rgba(0, 255, 255, 0.3);">
                        <div style="color: #00ffff; font-weight: 600; font-size: 13px;">Matplotlib</div>
                        <div style="color: #b0b0b0; font-size: 11px;">Data Visualization</div>
                    </div>
                    <div style="text-align: center; padding: 15px; background: rgba(0, 122, 204, 0.15); border-radius: 10px; border: 1px solid rgba(0, 255, 255, 0.3);">
                        <div style="color: #00ffff; font-weight: 600; font-size: 13px;">OpenPyXL</div>
                        <div style="color: #b0b0b0; font-size: 11px;">Excel Integration</div>
                    </div>
                    <div style="text-align: center; padding: 15px; background: rgba(0, 122, 204, 0.15); border-radius: 10px; border: 1px solid rgba(0, 255, 255, 0.3);">
                        <div style="color: #00ffff; font-weight: 600; font-size: 13px;">FPDF</div>
                        <div style="color: #b0b0b0; font-size: 11px;">PDF Reports</div>
                    </div>
                    <div style="text-align: center; padding: 15px; background: rgba(0, 122, 204, 0.15); border-radius: 10px; border: 1px solid rgba(0, 255, 255, 0.3);">
                        <div style="color: #00ffff; font-weight: 600; font-size: 13px;">Pandas</div>
                        <div style="color: #b0b0b0; font-size: 11px;">Data Analysis</div>
                    </div>
                </div>
            </div>

            <!-- Quote - Full sentence highlighted -->
            <div style="
                text-align: center;
                color: #b0b0b0;
                font-style: italic;
                font-size: 14px;
                margin: 30px 0;
                padding: 20px;
                border: 1px solid rgba(255, 184, 108, 0.3);
                background: rgba(255, 184, 108, 0.08);
                border-radius: 10px;
            ">
                <span style="color: #ffb86c; font-weight: 500;">
                    "Professional expense management solution<br>
                    designed for individuals and small businesses"
                </span>
            </div>

            <!-- Footer -->
            <div style="
                text-align: center;
                margin-top: 30px;
                padding-top: 20px;
                border-top: 1px solid rgba(255, 255, 255, 0.1);
            ">
                <div style="color: #808080; font-size: 12px; line-height: 1.5;">
                    © 2025 Expense Tracker Pro · <span style="color: #ffb86c; font-weight: 600;">Professional Edition</span><br>
                    All rights reserved · Crafted with ❤️ for productivity
                </div>
            </div>
        </div>
        """

        # Create dialog
        dialog = QDialog(self)
        dialog.setWindowTitle("About Expense Tracker Pro")
        dialog.setFixedSize(600, 750)

        # Keep the original dialog background
        dialog.setStyleSheet(
            """
            QDialog {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #1a1a2e, stop:0.5 #16213e, stop:1 #0f3460);
                border: 2px solid #00ffff;
                border-radius: 16px;
            }
        """
        )

        layout = QVBoxLayout(dialog)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # QTextBrowser with transparent background to show dialog gradient
        about_browser = QTextBrowser()
        about_browser.setHtml(about_text)
        about_browser.setOpenExternalLinks(True)
        about_browser.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        about_browser.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        about_browser.setStyleSheet(
            """
            QTextBrowser {
                background: transparent;
                border: none;
                padding: 0px;
            }
            QScrollBar:vertical {
                background: rgba(255, 255, 255, 0.1);
                width: 10px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: rgba(0, 255, 255, 0.5);
                border-radius: 5px;
                min-height: 20px;
            }
        """
        )
        layout.addWidget(about_browser)

        # Button container
        button_container = QWidget()
        button_container.setStyleSheet(
            """
            QWidget {
                background: rgba(0, 0, 0, 0.4);
                border-top: 1px solid rgba(255, 255, 255, 0.1);
            }
        """
        )
        button_layout = QHBoxLayout(button_container)
        button_layout.setContentsMargins(20, 15, 20, 15)

        # OK button
        ok_button = QPushButton("Got It")
        ok_button.setCursor(Qt.PointingHandCursor)
        ok_button.setStyleSheet(
            """
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #007acc, stop:1 #00a8ff);
                color: white;
                border: none;
                padding: 12px 40px;
                border-radius: 8px;
                font-weight: bold;
                font-size: 14px;
                min-width: 120px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #00a8ff, stop:1 #00ffff);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #005a9e, stop:1 #007acc);
            }
        """
        )
        ok_button.clicked.connect(dialog.accept)

        button_layout.addStretch()
        button_layout.addWidget(ok_button)
        button_layout.addStretch()

        layout.addWidget(button_container)

        dialog.exec_()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Professional Dark Theme
    app.setStyleSheet(
        """
        QMainWindow {
            background-color: #1e1e1e;
            color: #e0e0e0;
        }

        QTabWidget::pane {
            border: 1px solid #404040;
            background-color: #2d2d2d;
            border-radius: 4px;
            margin: 4px;
        }

        QTabBar::tab {
            background-color: #3c3c3c;
            color: #e0e0e0;
            padding: 10px 16px;
            margin: 2px;
            border-radius: 4px;
            font-family: "Segoe UI";
            font-weight: 500;
            font-size: 12px;
            border: none;
            min-width: 80px;
        }

        QTabBar::tab:selected {
            background-color: #007acc;
            color: #ffffff;
            font-weight: 600;
        }

        QTabBar::tab:hover:!selected {
            background-color: #4a4a4a;
        }

        QMessageBox {
            background-color: #2d2d2d;
            color: #e0e0e0;
            border: 1px solid #404040;
            border-radius: 6px;
        }

        QMessageBox QLabel {
            color: #e0e0e0;
            font-family: "Segoe UI";
            font-size: 13px;
        }

        QMessageBox QPushButton {
            background-color: #007acc;
            color: #ffffff;
            border: none;
            padding: 8px 16px;
            border-radius: 4px;
            font-weight: 500;
            font-family: "Segoe UI";
            font-size: 12px;
            min-width: 80px;
        }

        QMessageBox QPushButton:hover {
            background-color: #005a9e;
        }

        QMessageBox QPushButton:pressed {
            background-color: #004578;
        }
        QDialog {
            background-color: #2d2d2d;
            color: #e0e0e0;
        }
        QInputDialog {
            background-color: #2d2d2d;
            color: #e0e0e0;
        }
        QMessageBox {
            background-color: #2d2d2d;
            color: #e0e0e0;
        }
        QListWidget {
            background-color: #252526;
            color: #e0e0e0;
            border: 1px solid #404040;
        }
        QLineEdit {
            background-color: #252526;
            color: #e0e0e0;
            border: 1px solid #404040;
        }
        QComboBox {
            background-color: #252526;
            color: #e0e0e0;
            border: 1px solid #404040;
        }
        QLabel {
            color: #e0e0e0;
        }
            /* ===== GLOBAL SCROLLBAR STYLING ===== */
        QScrollBar:vertical {
            background: #2d2d2d;
            width: 15px;
            margin: 0px;
            border-radius: 0px;
        }

        QScrollBar::handle:vertical {
            background: #007acc;
            border-radius: 7px;
            min-height: 25px;
            margin: 2px;
        }

        QScrollBar::handle:vertical:hover {
            background: #005a9e;
        }

        QScrollBar::handle:vertical:pressed {
            background: #004578;
        }

        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            border: none;
            background: none;
            height: 0px;
        }

        QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
            background: none;
        }

        QScrollBar:horizontal {
            background: #2d2d2d;
            height: 15px;
            margin: 0px;
            border-radius: 0px;
        }

        QScrollBar::handle:horizontal {
            background: #007acc;
            border-radius: 7px;
            min-width: 25px;
            margin: 2px;
        }

        QScrollBar::handle:horizontal:hover {
            background: #005a9e;
        }

        QScrollBar::handle:horizontal:pressed {
            background: #004578;
        }

        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
            border: none;
            background: none;
            width: 0px;
        }

        /* Scroll Areas */
        QScrollArea {
            border: 1px solid #404040;
            border-radius: 6px;
            background-color: #252526;
        }

        /* Table Scrollbars */
        QTableWidget QScrollBar:vertical, QListWidget QScrollBar:vertical {
            background: #2d2d2d;
            width: 15px;
        }

        QTableWidget QScrollBar::handle:vertical, \
    QListWidget QScrollBar::handle:vertical {
            background: #007acc;
            border-radius: 7px;
            min-height: 25px;
            margin: 2px;
        }

        QTextEdit QScrollBar:vertical {
            background: #2d2d2d;
            width: 15px;
        }

        QTextEdit QScrollBar::handle:vertical {
            background: #007acc;
            border-radius: 7px;
            min-height: 25px;
            margin: 2px;
        }
        """
    )

    while True:
        from expense_tracker_app.supabase_client import (
            load_cached_session,
            save_session_tokens,
        )
        from expense_tracker_app.supabase_data_manager import SupabaseDataManager
        from expense_tracker_app.start_window import StartWindow
        from expense_tracker_app.auth_window import AuthWindow
        from expense_tracker_app.otp_window import OTPWindow

        cached = load_cached_session()
        data_manager = None

        if cached and cached.get("user"):
            user = cached["user"]
            user_id = user.get("id") if isinstance(user, dict) else getattr(user, "id", None)
            email = user.get("email", "") if isinstance(user, dict) else getattr(user, "email", "")
            if user_id:
                data_manager = SupabaseDataManager(user_id, email)

        if data_manager is None:
            # Show Start Window
            start_dialog = StartWindow()
            if start_dialog.exec_() != QDialog.Accepted:
                break  # User closed start screen

            mode = start_dialog.selected_mode

            if mode == "demo":
                # Demo Mode: uses local expenses.json / budgets.json completely untouched
                data_manager = DataManager()
            elif mode == "login":
                # Supabase Authentication Flow
                auth_dialog = AuthWindow()
                if auth_dialog.exec_() != QDialog.Accepted or not auth_dialog.auth_data:
                    continue  # Back to start loop if cancelled

                auth_info = auth_dialog.auth_data
                email = auth_info.get("email")

                # Launch OTP Verification Window
                otp_dialog = OTPWindow(email)
                if otp_dialog.exec_() != QDialog.Accepted or not otp_dialog.verified_session:
                    continue  # Back to start loop if OTP failed/cancelled

                verified_user = otp_dialog.verified_session.get("user")
                session = otp_dialog.verified_session.get("session")

                user_id = getattr(verified_user, "id", None) or (
                    verified_user.get("id") if isinstance(verified_user, dict) else None
                )

                if session and hasattr(session, "access_token"):
                    save_session_tokens(
                        session.access_token,
                        session.refresh_token,
                        {"id": user_id, "email": email},
                    )

                data_manager = SupabaseDataManager(user_id, email)

        if data_manager is not None:
            window = MainWindow(data_manager=data_manager)
            window.show()
            app.exec_()

            if not getattr(window, "should_restart_start_window", False):
                break

    sys.exit(0)

