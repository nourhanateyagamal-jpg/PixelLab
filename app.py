
import customtkinter as ctk

from sections.base_section import (
    BG,
    SIDEBAR,
    CARD,
    ACCENT,
    ACCENT_HOVER,
    TEXT,
    TEXT_MUTED,
)

from sections.home_section import HomeSection
from sections.session04_images import ImagesSection
from sections.session05_histogram import HistogramSection
from sections.session06_color_models import ColorModelsSection
from sections.session07_image_quantization import QuantizationSection
from sections.session09_wavelet_transform import WaveletSection


class PixelLabApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Window Settings
        self.title("PixelLab | Multimedia Studio")
        self.geometry("1200x760")
        self.minsize(950, 620)
        self.configure(fg_color=BG)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Main Window Layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self,
            width=230,
            fg_color=SIDEBAR,
            corner_radius=0,
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew",
        )

        self.sidebar.grid_propagate(False)
        self.sidebar.grid_columnconfigure(0, weight=1)

        # Application Title
        ctk.CTkLabel(
            self.sidebar,
            text="PixelLab",
            font=ctk.CTkFont(size=27, weight="bold"),
            text_color=TEXT,
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=22,
            pady=(28, 2),
        )

        ctk.CTkLabel(
            self.sidebar,
            text="MULTIMEDIA STUDIO",
            font=ctk.CTkFont(size=10, weight="bold"),
            text_color=TEXT_MUTED,
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=23,
            pady=(0, 28),
        )

        ctk.CTkLabel(
            self.sidebar,
            text="WORKSPACE",
            font=ctk.CTkFont(size=10, weight="bold"),
            text_color=TEXT_MUTED,
        ).grid(
            row=2,
            column=0,
            sticky="w",
            padx=22,
            pady=(0, 8),
        )

        # Main Content Area
        self.content = ctk.CTkFrame(
            self,
            fg_color=BG,
            corner_radius=0,
        )

        self.content.grid(
            row=0,
            column=1,
            sticky="nsew",
        )

        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

        # Application Sections
        self.sections = {
            "Home": HomeSection(self.content),

            "Session 04: Digital Images": ImagesSection(
                self.content
            ),

            "Session 05: Image Histogram": HistogramSection(
                self.content
            ),

            "Session 06: Color Models": ColorModelsSection(
                self.content
            ),

            "Session 07: Image Quantization": QuantizationSection(
                self.content
            ),

            "Session 09: Wavelet Transform": WaveletSection(
                self.content
            ),
        }

        # Sidebar Navigation
        self.nav_buttons = {}

        nav_items = [
            ("Home", "⌂"),
            ("Session 04: Digital Images", "▧"),
            ("Session 05: Image Histogram", "▥"),
            ("Session 06: Color Models", "▦"),
            ("Session 07: Image Quantization", "▤"),
            ("Session 09: Wavelet Transform", "〰"),
        ]

        for index, (section_name, icon) in enumerate(
            nav_items,
            start=3,
        ):

            button = ctk.CTkButton(
                self.sidebar,
                text=f"{icon}   {section_name}",
                command=lambda name=section_name: self.show_section(name),
                anchor="w",
                height=42,
                corner_radius=10,
                fg_color="transparent",
                hover_color=CARD,
                text_color=TEXT_MUTED,
                font=ctk.CTkFont(size=13),
            )

            button.grid(
                row=index,
                column=0,
                sticky="ew",
                padx=12,
                pady=4,
            )

            self.nav_buttons[section_name] = button

        # Sidebar Footer
        ctk.CTkLabel(
            self.sidebar,
            text="Course Project\nPython • OpenCV",
            text_color=TEXT_MUTED,
            font=ctk.CTkFont(size=11),
            justify="left",
        ).grid(
            row=20,
            column=0,
            sticky="sw",
            padx=22,
            pady=22,
        )

        # Start Application
        self.show_section("Home")

    # Switch Between Sections
    def show_section(self, section_name):

        for section in self.sections.values():
            section.grid_forget()

        self.sections[section_name].grid(
            row=0,
            column=0,
            sticky="nsew",
        )

        for name, button in self.nav_buttons.items():

            if name == section_name:
                button.configure(
                    fg_color=ACCENT,
                    hover_color=ACCENT_HOVER,
                    text_color="#FFFFFF",
                )
            else:
                button.configure(
                    fg_color="transparent",
                    hover_color=CARD,
                    text_color=TEXT_MUTED,
                )


# Run Application
if __name__ == "__main__":

    app = PixelLabApp()
    app.mainloop()
