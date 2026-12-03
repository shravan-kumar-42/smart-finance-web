import json
import os
import logging

logger = logging.getLogger(__name__)

CONFIG_FILE = "theme_config.json"

THEMES = {
    "Midnight Neon": {
        "bg_dark": "#1a1a2e",
        "bg_card": "#16213e",
        "primary": "#00e5ff",
        "secondary": "#a855f7",
        "text": "#ffffff",
        "text_muted": "#a0aec0",
        "border": "#404040",
        "chart_bg": "#16213e",
        "chart_colors": ["#00e5ff", "#a855f7", "#ff007f", "#00ff87", "#ffb800"]
    },
    "Emerald Ledger": {
        "bg_dark": "#f8fafc",
        "bg_card": "#ffffff",
        "primary": "#10b981",
        "secondary": "#6366f1",
        "text": "#1e293b",
        "text_muted": "#64748b",
        "border": "#cbd5e1",
        "chart_bg": "#ffffff",
        "chart_colors": ["#10b981", "#6366f1", "#06b6d4", "#f59e0b", "#8b5cf6"]
    },
    "Sunset Coral": {
        "bg_dark": "#1a1a2e",
        "bg_card": "#222242",
        "primary": "#ff6b6b",
        "secondary": "#ffd93d",
        "text": "#f8f9fa",
        "text_muted": "#abd1c6",
        "border": "#3d3d6b",
        "chart_bg": "#222242",
        "chart_colors": ["#ff6b6b", "#ffd93d", "#4ecdc4", "#1a535c", "#ff9f1c"]
    },
    "Ocean Slate": {
        "bg_dark": "#0f172a",
        "bg_card": "#1e293b",
        "primary": "#14b8a6",
        "secondary": "#38bdf8",
        "text": "#f1f5f9",
        "text_muted": "#94a3b8",
        "border": "#334155",
        "chart_bg": "#1e293b",
        "chart_colors": ["#14b8a6", "#38bdf8", "#818cf8", "#f472b6", "#fbbf24"]
    },
    "Sage Minimal": {
        "bg_dark": "#fdfcf9",
        "bg_card": "#f4f1ea",
        "primary": "#84a98c",
        "secondary": "#52796f",
        "text": "#2f3e2e",
        "text_muted": "#52796f",
        "border": "#d8d3c5",
        "chart_bg": "#f4f1ea",
        "chart_colors": ["#84a98c", "#52796f", "#354f52", "#cad2c5", "#e07a5f"]
    },
    "Royal Violet": {
        "bg_dark": "#1b1035",
        "bg_card": "#2a1b4e",
        "primary": "#8b5cf6",
        "secondary": "#ec4899",
        "text": "#f3e8ff",
        "text_muted": "#c084fc",
        "border": "#4c1d95",
        "chart_bg": "#2a1b4e",
        "chart_colors": ["#8b5cf6", "#ec4899", "#06b6d4", "#f59e0b", "#10b981"]
    }
}


class ThemeManager:
    """Centralized theme engine for PyQt5 app stylesheets, chart palettes, and persistence."""

    _current_theme = "Midnight Neon"

    @classmethod
    def get_available_themes(cls):
        return list(THEMES.keys())

    @classmethod
    def get_current_theme_name(cls):
        return cls._current_theme

    @classmethod
    def get_theme_data(cls, theme_name=None):
        name = theme_name or cls._current_theme
        return THEMES.get(name, THEMES["Midnight Neon"])

    @classmethod
    def set_theme(cls, theme_name):
        if theme_name in THEMES:
            cls._current_theme = theme_name
            cls.save_theme_preference(theme_name)
            return True
        return False

    @classmethod
    def load_theme_preference(cls):
        try:
            if os.path.exists(CONFIG_FILE):
                with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    saved_theme = data.get("theme")
                    if saved_theme in THEMES:
                        cls._current_theme = saved_theme
        except Exception as e:
            logger.warning("Could not load theme config: %s", e)
        return cls._current_theme

    @classmethod
    def save_theme_preference(cls, theme_name):
        try:
            with open(CONFIG_FILE, "w", encoding="utf-8") as f:
                json.dump({"theme": theme_name}, f, indent=4)
        except Exception as e:
            logger.warning("Could not save theme config: %s", e)

    @classmethod
    def get_stylesheet(cls, theme_name=None):
        t = cls.get_theme_data(theme_name)

        return f"""
            QMainWindow, QDialog {{
                background-color: {t['bg_dark']};
                color: {t['text']};
                font-family: 'Segoe UI', Arial, sans-serif;
            }}
            QWidget#central_container, QWidget#global_date_bar {{
                background-color: {t['bg_card']};
                border-bottom: 2px solid {t['primary']};
            }}
            QLabel {{
                color: {t['text']};
            }}
            QLabel#title {{
                color: {t['primary']};
                font-size: 18px;
                font-weight: bold;
            }}
            QDateEdit, QComboBox, QLineEdit {{
                background-color: {t['bg_card']};
                color: {t['text']};
                border: 1px solid {t['border']};
                border-radius: 4px;
                padding: 4px 8px;
            }}
            QDateEdit:hover, QComboBox:hover, QLineEdit:hover {{
                border-color: {t['primary']};
            }}
            QPushButton {{
                background-color: {t['bg_card']};
                color: {t['text']};
                border: 1px solid {t['border']};
                padding: 5px 12px;
                border-radius: 4px;
                font-weight: 600;
            }}
            QPushButton:hover {{
                background-color: {t['primary']};
                color: #ffffff;
                border-color: {t['primary']};
            }}
            QTableWidget {{
                background-color: {t['bg_card']};
                color: {t['text']};
                gridline-color: {t['border']};
                border: 1px solid {t['border']};
                border-radius: 6px;
            }}
            QHeaderView::section {{
                background-color: {t['bg_dark']};
                color: {t['primary']};
                padding: 6px;
                font-weight: bold;
                border: 1px solid {t['border']};
            }}
            QTableWidget::item:selected {{
                background-color: {t['primary']};
                color: #ffffff;
            }}
            QTabWidget::pane {{
                border: 1px solid {t['border']};
                background: {t['bg_dark']};
            }}
            QTabBar::tab {{
                background: {t['bg_card']};
                color: {t['text_muted']};
                padding: 8px 16px;
                border: 1px solid {t['border']};
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
                font-weight: 600;
            }}
            QTabBar::tab:selected {{
                background: {t['primary']};
                color: #ffffff;
                border-color: {t['primary']};
            }}
        """
