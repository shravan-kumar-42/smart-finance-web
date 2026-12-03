import unittest
from unittest.mock import MagicMock, patch
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QDate
import sys

# Ensure QApplication exists for GUI components
app = QApplication.instance() or QApplication(sys.argv)

from expense_tracker_app.main import MainWindow
from expense_tracker_app.data_manager import DataManager


class TestReportDateFiltering(unittest.TestCase):

    def setUp(self):
        self.data_manager = DataManager(filename="test_expenses.json")
        self.data_manager.expenses = {
            "Food": [
                {"id": 1, "amount": 100.0, "category": "Food", "description": "Lunch", "date": "2026-08-01"},
                {"id": 2, "amount": 200.0, "category": "Food", "description": "Dinner", "date": "2026-08-05"}
            ],
            "Travel": [
                {"id": 3, "amount": 500.0, "category": "Travel", "description": "Flight", "date": "2026-07-15"}
            ]
        }

    @patch("expense_tracker_app.main.DataManager")
    def test_default_date_range_is_current_month(self, mock_dm):
        """Test default date range on startup is 1st of current month to Today."""
        window = MainWindow(data_manager=self.data_manager)
        today = QDate.currentDate()
        start_of_month = QDate(today.year(), today.month(), 1)

        self.assertEqual(window.start_date.date(), start_of_month)
        self.assertEqual(window.end_date.date(), today)

    def test_get_filtered_expenses_by_date_range(self):
        """Test get_filtered_expenses filters correctly by date range."""
        window = MainWindow(data_manager=self.data_manager)
        
        # Set date range to August 2026
        window.start_date.setDate(QDate(2026, 8, 1))
        window.end_date.setDate(QDate(2026, 8, 31))

        filtered = window.get_filtered_expenses()
        self.assertEqual(len(filtered), 2)
        dates = [e["date"] for e in filtered]
        self.assertIn("2026-08-01", dates)
        self.assertIn("2026-08-05", dates)
        self.assertNotIn("2026-07-15", dates)

    def test_reset_to_this_month(self):
        """Test reset_report_date_range_to_this_month resets range to current month."""
        window = MainWindow(data_manager=self.data_manager)
        window.start_date.setDate(QDate(2025, 1, 1))
        window.end_date.setDate(QDate(2025, 1, 31))

        window.reset_report_date_range_to_this_month()
        today = QDate.currentDate()
        start_of_month = QDate(today.year(), today.month(), 1)

        self.assertEqual(window.start_date.date(), start_of_month)
        self.assertEqual(window.end_date.date(), today)

    def test_empty_range_shows_no_transactions(self):
        """Test date range with no transactions returns empty list."""
        window = MainWindow(data_manager=self.data_manager)
        window.start_date.setDate(QDate(2020, 1, 1))
        window.end_date.setDate(QDate(2020, 1, 31))

        filtered = window.get_filtered_expenses()
        self.assertEqual(len(filtered), 0)


if __name__ == "__main__":
    unittest.main()
