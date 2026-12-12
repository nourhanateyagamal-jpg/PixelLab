import customtkinter as ctk

# Shared colors
BG = "#1a1a1f"
SIDEBAR = "#23232b"
CARD = "#2b2b35"
CARD_LIGHT = "#353541"

ACCENT = "#6c63ff"
ACCENT_HOVER = "#5a52e0"

TEXT = "#f0f0f5"
TEXT_MUTED = "#9a9aab"
SUCCESS = "#4CAF50"
ERROR = "#F44336"


class BaseSection(ctk.CTkFrame):
    """Parent class of all sections."""

    title = "Untitled Section"
    subtitle = ""

    def __init__(self, parent, app=None):
        super().__init__(parent, fg_color="transparent")
        self.app = app
        self.build_ui()

    def build_ui(self):
        """Each section overrides this method."""
        pass