import unittest
from unittest.mock import MagicMock, patch
import os

from expense_tracker_app.themes import ThemeManager, THEMES


class TestThemeManager(unittest.TestCase):

    def test_theme_availability(self):
        """Test all 6 themes are available in ThemeManager."""
        themes = ThemeManager.get_available_themes()
        self.assertIn("Midnight Neon", themes)
        self.assertIn("Emerald Ledger", themes)
        self.assertIn("Sunset Coral", themes)
        self.assertIn("Ocean Slate", themes)
        self.assertIn("Sage Minimal", themes)
        self.assertIn("Royal Violet", themes)
        self.assertEqual(len(themes), 6)

    def test_set_and_get_theme(self):
        """Test changing theme updates current theme and returns valid stylesheet."""
        self.assertTrue(ThemeManager.set_theme("Ocean Slate"))
        self.assertEqual(ThemeManager.get_current_theme_name(), "Ocean Slate")

        stylesheet = ThemeManager.get_stylesheet("Ocean Slate")
        self.assertIn("#0f172a", stylesheet) # Ocean Slate bg
        self.assertIn("#14b8a6", stylesheet) # Ocean Slate primary

    def test_theme_persistence(self):
        """Test theme preference persistence to config file."""
        ThemeManager.save_theme_preference("Royal Violet")
        loaded = ThemeManager.load_theme_preference()
        self.assertEqual(loaded, "Royal Violet")


if __name__ == "__main__":
    unittest.main()
