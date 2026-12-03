import unittest
from unittest.mock import MagicMock, patch
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QDate
import sys

app = QApplication.instance() or QApplication(sys.argv)

from expense_tracker_app.main import MainWindow
from expense_tracker_app.data_manager import DataManager
from expense_tracker_app.widgets import CategoryBreakdownWidget


class TestCategoryBreakdownWidget(unittest.TestCase):

    def setUp(self):
        self.data_manager = DataManager(filename="test_expenses_cat_breakdown.json")
        self.data_manager.expenses = {
            "Food & Dining": [
                {"id": 1, "amount": 1500.0, "category": "Food & Dining", "description": "Groceries", "date": "2026-08-01"},
                {"id": 2, "amount": 500.0, "category": "Food & Dining", "description": "Swiggy", "date": "2026-08-05"}
            ],
            "Transportation": [
                {"id": 3, "amount": 800.0, "category": "Transportation", "description": "Petrol", "date": "2026-08-03"}
            ]
        }

    def test_category_summary_table_population(self):
        """Test summary table sorts categories by total spending descending."""
        widget = CategoryBreakdownWidget(self.data_manager)
        filtered = [
            {"id": 1, "amount": 1500.0, "category": "Food & Dining", "description": "Groceries", "date": "2026-08-01"},
            {"id": 2, "amount": 500.0, "category": "Food & Dining", "description": "Swiggy", "date": "2026-08-05"},
            {"id": 3, "amount": 800.0, "category": "Transportation", "description": "Petrol", "date": "2026-08-03"}
        ]

        widget.update_view(filtered)

        self.assertEqual(widget.summary_table.rowCount(), 2)
        # Top category should be Food & Dining (Total ₹2000)
        self.assertEqual(widget.summary_table.item(0, 0).text(), "Food & Dining")
        self.assertEqual(widget.summary_table.item(0, 1).text(), "₹2000.00")
        self.assertEqual(widget.summary_table.item(0, 2).text(), "2")

        # Second category should be Transportation (Total ₹800)
        self.assertEqual(widget.summary_table.item(1, 0).text(), "Transportation")
        self.assertEqual(widget.summary_table.item(1, 1).text(), "₹800.00")

    def test_drilldown_table_update(self):
        """Test clicking category row populates drill-down transactions table."""
        widget = CategoryBreakdownWidget(self.data_manager)
        filtered = [
            {"id": 1, "amount": 1500.0, "category": "Food & Dining", "description": "Groceries", "date": "2026-08-01"},
            {"id": 2, "amount": 500.0, "category": "Food & Dining", "description": "Swiggy", "date": "2026-08-05"},
            {"id": 3, "amount": 800.0, "category": "Transportation", "description": "Petrol", "date": "2026-08-03"}
        ]

        widget.update_view(filtered)
        widget.update_drilldown_table("Transportation")

        self.assertEqual(widget.drilldown_table.rowCount(), 1)
        self.assertEqual(widget.drilldown_table.item(0, 2).text(), "Petrol")
        self.assertEqual(widget.drilldown_table.item(0, 3).text(), "₹800.00")


if __name__ == "__main__":
    unittest.main()
