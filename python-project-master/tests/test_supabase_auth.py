import os
import unittest
from unittest.mock import MagicMock, patch
from expense_tracker_app.supabase_client import (
    get_supabase_client,
    save_session_tokens,
    load_cached_session,
    clear_session_tokens,
    SESSION_FILE,
)
from expense_tracker_app.supabase_data_manager import SupabaseDataManager


class TestSupabaseAuthAndManager(unittest.TestCase):

    def setUp(self):
        clear_session_tokens()

    def tearDown(self):
        clear_session_tokens()

    def test_session_token_caching(self):
        """Test saving, loading, and clearing local session tokens."""
        user_data = {"id": "user-123", "email": "test@example.com"}
        save_session_tokens("access_abc", "refresh_xyz", user_data)

        self.assertTrue(os.path.exists(SESSION_FILE))

        cached = load_cached_session()
        self.assertIsNotNone(cached)
        self.assertEqual(cached["access_token"], "access_abc")
        self.assertEqual(cached["user"]["id"], "user-123")

        clear_session_tokens()
        self.assertFalse(os.path.exists(SESSION_FILE))
        self.assertIsNone(load_cached_session())

    @patch("expense_tracker_app.supabase_data_manager.get_supabase_client")
    def test_supabase_data_manager_expenses(self, mock_get_client):
        """Test SupabaseDataManager CRUD operations using mock Supabase client."""
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client

        # Chain mock for: client.table().select().eq().order().execute()
        mock_exec = MagicMock()
        mock_exec.execute.return_value.data = [
            {
                "id": 1,
                "user_id": "test-user",
                "amount": 150.0,
                "category": "Food",
                "description": "Lunch",
                "date": "2026-08-01",
                "created_at": "2026-08-01T12:00:00Z",
            }
        ]
        mock_client.table.return_value.select.return_value.eq.return_value.order.return_value = mock_exec

        dm = SupabaseDataManager(user_id="test-user", user_email="test@example.com")
        self.assertEqual(dm.user_id, "test-user")
        self.assertIn("Food", dm.expenses)
        self.assertEqual(len(dm.expenses["Food"]), 1)
        self.assertEqual(dm.expenses["Food"][0]["amount"], 150.0)

    @patch("expense_tracker_app.supabase_data_manager.get_supabase_client")
    def test_supabase_add_expense(self, mock_get_client):
        """Test adding expense to Supabase."""
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client

        mock_exec = MagicMock()
        mock_exec.execute.return_value.data = [
            {"id": 2, "amount": 50.0, "category": "Travel", "description": "Bus"}
        ]
        mock_client.table.return_value.insert.return_value = mock_exec
        mock_client.table.return_value.select.return_value.eq.return_value.order.return_value = mock_exec

        dm = SupabaseDataManager(user_id="test-user")
        res = dm.add_expense(50.0, "Travel", "Bus", "2026-08-02")
        self.assertIsNotNone(res)


if __name__ == "__main__":
    unittest.main()
