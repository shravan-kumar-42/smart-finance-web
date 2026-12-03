import logging
from typing import Dict, List, Optional
from expense_tracker_app.data_manager import DataManager
from expense_tracker_app.budget_manager import BudgetManager
from expense_tracker_app.supabase_client import get_supabase_client

logger = logging.getLogger(__name__)


class SupabaseBudgetManager(BudgetManager):
    """
    BudgetManager adapter that synchronizes budget limits with Supabase 'budgets' table.
    Relying on Row Level Security (RLS) for user_id.
    """

    def __init__(self, data_manager):
        self.user_id = getattr(data_manager, "user_id", None)
        self.client = get_supabase_client()
        super().__init__(data_manager)

    def load_budgets(self):
        """Fetch budgets from Supabase filtered by user_id."""
        if not hasattr(self, "user_id") or not self.user_id:
            self.budgets = {}
            return
        try:
            res = (
                self.client.table("budgets")
                .select("*")
                .eq("user_id", self.user_id)
                .execute()
            )
            self.budgets = {}
            if res.data:
                for row in res.data:
                    cat = row.get("category")
                    limit = row.get("monthly_limit", row.get("limit", 0.0))
                    if cat:
                        self.budgets[cat] = float(limit)
            logger.info("Loaded %d budgets from Supabase", len(self.budgets))
        except Exception as e:
            logger.error("Failed to load budgets from Supabase: %s", e)
            self.budgets = {}

    def set_budget(self, category: str, amount: float) -> bool:
        """Set budget for a category and persist to Supabase."""
        try:
            amount = float(amount)
            self.budgets[category] = amount

            if hasattr(self, "user_id") and self.user_id:
                payload = {
                    "user_id": self.user_id,
                    "category": category,
                    "monthly_limit": amount,
                }
                res = (
                    self.client.table("budgets")
                    .select("id")
                    .eq("user_id", self.user_id)
                    .eq("category", category)
                    .execute()
                )
                if res.data and len(res.data) > 0:
                    budget_id = res.data[0]["id"]
                    self.client.table("budgets").update({"monthly_limit": amount}).eq(
                        "id", budget_id
                    ).execute()
                else:
                    self.client.table("budgets").insert(payload).execute()

            return True
        except Exception as e:
            logger.error("Error setting budget in Supabase: %s", e)
            return False

    def save_budgets(self):
        """Bulk save budgets to Supabase."""
        for cat, limit in self.budgets.items():
            self.set_budget(cat, limit)


class SupabaseDataManager(DataManager):
    """
    Live Mode DataManager adapter that reads and writes user data to Supabase.
    Inherits all business logic, chart aggregation, and UI data formatting from DataManager.
    """

    def __init__(self, user_id: str, user_email: str = ""):
        self.user_id = user_id
        self.user_email = user_email
        self.client = get_supabase_client()

        # Initialize base DataManager
        super().__init__(filename="supabase_live.json")

        # Ensure budget manager is assigned
        self.budget_manager = SupabaseBudgetManager(self)

    def load_expense(self, file_path=None):
        """Fetch live expenses from Supabase table."""
        if not hasattr(self, "user_id") or not self.user_id:
            self.expenses = {}
            return

        try:
            res = (
                self.client.table("expenses")
                .select("*")
                .eq("user_id", self.user_id)
                .order("created_at", desc=True)
                .execute()
            )
            self.expenses = {}

            if res.data:
                for row in res.data:
                    cat = row.get("category", "Uncategorized")
                    if cat not in self.expenses:
                        self.expenses[cat] = []

                    record = {
                        "id": row.get("id"),
                        "amount": float(row.get("amount", 0.0)),
                        "category": cat,
                        "description": row.get("description", ""),
                        "date": row.get("date", ""),
                        "created_at": row.get("created_at", ""),
                    }
                    self.expenses[cat].append(record)

            logger.info("Loaded live expenses from Supabase for user %s", self.user_id)

        except Exception as e:
            logger.error("Failed to load expenses from Supabase: %s", e)
            self.expenses = {}

    def save_data(self, file_path=None):
        """Save data hook for Live Mode (no-op since Supabase updates immediately per call)."""
        logger.debug("SupabaseDataManager live mode auto-persists to Supabase")

    def add_expense(
        self,
        amount: float,
        category: str,
        description: str,
        date: str = None,
        payment_method: str = "Cash",
    ):
        """Add new expense manually and persist to Supabase."""
        try:
            if not date:
                from datetime import datetime
                date = datetime.now().strftime("%Y-%m-%d")

            payload = {
                "user_id": self.user_id,
                "amount": float(amount),
                "category": category,
                "description": description,
                "date": date,
            }

            res = self.client.table("expenses").insert(payload).execute()
            
            # Reload from Supabase to ensure fresh state and assigned ID
            self.load_expense()

            # Ensure category is tracked in self.categories
            if category not in self.categories:
                self.categories.append(category)

            return res.data[0] if res.data else True

        except Exception as e:
            logger.error("Failed to add expense to Supabase: %s", e)
            return super().add_expense(amount, category, description, date)

    def delete_expense(self, category: str, expense_id):
        """Delete expense by ID from Supabase."""
        try:
            self.client.table("expenses").delete().eq("id", expense_id).eq(
                "user_id", self.user_id
            ).execute()
            self.load_expense()
            return True
        except Exception as e:
            logger.error("Failed to delete expense from Supabase: %s", e)
            return False

    def update_expense(self, category: str, expense_id, updated_data: dict):
        """Update existing expense in Supabase."""
        try:
            payload = {
                "amount": float(updated_data.get("amount", 0.0)),
                "category": updated_data.get("category", category),
                "description": updated_data.get("description", ""),
                "date": updated_data.get("date", ""),
            }

            self.client.table("expenses").update(payload).eq("id", expense_id).eq(
                "user_id", self.user_id
            ).execute()
            self.load_expense()
            return True
        except Exception as e:
            logger.error("Failed to update expense in Supabase: %s", e)
            return False
