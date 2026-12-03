import unittest
from unittest.mock import MagicMock, patch
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QDate
import sys

app = QApplication.instance() or QApplication(sys.argv)

from expense_tracker_app.main import MainWindow
from expense_tracker_app.data_manager import DataManager


class TestGlobalDateFiltering(unittest.TestCase):

    def setUp(self):
        self.data_manager = DataManager(filename="test_expenses_global.json")
        self.data_manager.expenses = {
            "Food": [
                {"id": 1, "amount": 150.0, "category": "Food", "description": "Lunch", "date": "2026-08-01"},
                {"id": 2, "amount": 250.0, "category": "Food", "description": "Dinner", "date": "2026-08-05"}
            ],
            "Travel": [
                {"id": 3, "amount": 1000.0, "category": "Travel", "description": "Hotel", "date": "2026-07-10"}
            ]
        }

    @patch("expense_tracker_app.main.DataManager")
    def test_global_date_bar_initialization(self, mock_dm):
        """Test global date bar widget is created with default current month date range."""
        window = MainWindow(data_manager=self.data_manager)
        self.assertTrue(hasattr(window, "global_start_date"))
        self.assertTrue(hasattr(window, "global_end_date"))

        today = QDate.currentDate()
        start_of_month = QDate(today.year(), today.month(), 1)
        self.assertEqual(window.global_start_date.date(), start_of_month)
        self.assertEqual(window.global_end_date.date(), today)

    def test_apply_date_presets(self):
        """Test preset buttons update global start and end dates up to today's date."""
        window = MainWindow(data_manager=self.data_manager)
        today = QDate.currentDate()

        # Apply 'this_year'
        window.apply_date_preset("this_year")
        self.assertEqual(window.global_start_date.date(), QDate(today.year(), 1, 1))

        # Apply 'all_time' (capped up to today)
        window.apply_date_preset("all_time")
        self.assertEqual(window.global_start_date.date(), QDate(2000, 1, 1))
        self.assertEqual(window.global_end_date.date(), today)

    def test_global_filtered_expenses(self):
        """Test get_filtered_expenses uses global date range."""
        window = MainWindow(data_manager=self.data_manager)
        window.global_start_date.setDate(QDate(2026, 8, 1))
        window.global_end_date.setDate(QDate(2026, 8, 31))

        filtered = window.get_filtered_expenses()
        self.assertEqual(len(filtered), 2)
        dates = [e["date"] for e in filtered]
        self.assertIn("2026-08-01", dates)
        self.assertNotIn("2026-07-10", dates)


if __name__ == "__main__":
    unittest.main()
