"""
home_section.py - the welcome page of PixelLab.
"""

import customtkinter as ctk

from sections.base_section import BaseSection, CARD, ACCENT, TEXT, TEXT_MUTED


class HomeSection(BaseSection):
    title = "Home"
    subtitle = "Welcome to PixelLab — Multimedia Studio"

    def build_ui(self):
        # A rounded card that holds the welcome text
        card = ctk.CTkFrame(self, fg_color=CARD, corner_radius=16)
        card.pack(fill="x", padx=30, pady=30)

        ctk.CTkLabel(
            card,
            text="Welcome to PixelLab",
            font=ctk.CTkFont(size=30, weight="bold"),
            text_color=TEXT,
        ).pack(anchor="w", padx=30, pady=(30, 5))

        ctk.CTkLabel(
            card,
            text="A multimedia studio built by our team for the "
                 "Multimedia Systems & Programming course.",
            font=ctk.CTkFont(size=15),
            text_color=TEXT_MUTED,
            wraplength=700,
            justify="left",
        ).pack(anchor="w", padx=30, pady=(0, 20))

        # Short "how to use" instructions
        ctk.CTkLabel(
            card,
            text="Getting started",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=ACCENT,
        ).pack(anchor="w", padx=30, pady=(0, 5))

        steps = (
            "1.  Choose a section from the sidebar on the left.",
            "2.  Use the tools inside that section.",
            "3.  Watch the status bar at the bottom for messages.",
        )
        for step in steps:
            ctk.CTkLabel(
                card,
                text=step,
                font=ctk.CTkFont(size=14),
                text_color=TEXT,
            ).pack(anchor="w", padx=30, pady=2)

        # A little space at the bottom of the card
        ctk.CTkLabel(card, text="").pack(pady=8)
