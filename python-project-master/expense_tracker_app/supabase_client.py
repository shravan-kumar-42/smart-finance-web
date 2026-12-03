import json
import os
from typing import Optional
from dotenv import load_dotenv
from supabase import Client, create_client

# Load environment variables from .env file in project root
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

_supabase_client: Optional[Client] = None
SESSION_FILE = os.path.join(os.path.dirname(__file__), "..", ".session_cache.json")


def get_supabase_client() -> Client:
    """Returns the singleton Supabase client instance."""
    global _supabase_client
    if _supabase_client is None:
        if not SUPABASE_URL or not SUPABASE_KEY:
            raise ValueError(
                "Missing SUPABASE_URL or SUPABASE_KEY in environment variables (.env file)."
            )
        # Normalize URL if needed (remove trailing /rest/v1 if present)
        base_url = SUPABASE_URL.split("/rest/v1")[0].rstrip("/")
        _supabase_client = create_client(base_url, SUPABASE_KEY)
    return _supabase_client


def save_session_tokens(access_token: str, refresh_token: str, user_data: dict) -> None:
    """Saves session tokens locally to allow session auto-resume."""
    try:
        data = {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "user": user_data,
        }
        with open(SESSION_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        print(f"Warning: Failed to save session tokens: {e}")


def load_cached_session() -> Optional[dict]:
    """Loads cached session if present and valid."""
    if not os.path.exists(SESSION_FILE):
        return None
    try:
        with open(SESSION_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def clear_session_tokens() -> None:
    """Clears locally cached session tokens on sign out."""
    if os.path.exists(SESSION_FILE):
        try:
            os.remove(SESSION_FILE)
        except Exception as e:
            print(f"Warning: Failed to clear session file: {e}")
