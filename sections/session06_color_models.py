
import os
from io import StringIO
from contextlib import redirect_stdout
from tkinter import filedialog, messagebox

import customtkinter as ctk
import cv2
import numpy as np
import matplotlib.pyplot as plt

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from sections.base_section import (
    CARD,
    CARD_LIGHT,
    ACCENT,
    ACCENT_HOVER,
    TEXT,
    TEXT_MUTED,
    BaseSection,
)


class ColorModelsSection(BaseSection):

    title = "Session 06: Color Models"
    subtitle = "CMY and CMYK Color Models with OpenCV"

    INSTRUCTOR_CODE = r'''
import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

# ============================================================================
# 1. READ IMAGE & PREPARE ENVIRONMENT
# ============================================================================

image_path = selected_image_path
bgr_image = cv2.imread(image_path)

if bgr_image is None:
    print(f"Warning: '{image_path}' not found!")
else:

    print("Input image shape:", bgr_image.shape)

    # ============================================================================
    # 2. CMY COLOR MODEL (SUBTRACTIVE MODEL — 3 CHANNELS)
    # ============================================================================

    bgr_normalized = bgr_image / 255.0

    B, G, R = cv2.split(bgr_normalized)

    C = 1.0 - R
    M = 1.0 - G
    Y = 1.0 - B

    cmy_image = cv2.merge([C, M, Y])

    cmy_uint8 = np.round(cmy_image * 255.0).astype(np.uint8)

    plt.figure(figsize=(10, 4))
    plt.subplot(1, 2, 1)
    plt.imshow(cv2.cvtColor(bgr_image, cv2.COLOR_BGR2RGB))
    plt.title("Original Image (RGB)")
    plt.axis("off")

    plt.subplot(1, 2, 2)
    plt.imshow(cmy_uint8)
    plt.title("CMY Image (Negative of RGB)")
    plt.axis("off")
    plt.tight_layout()
    plt.show()

    # ============================================================================
    # 3. CMYK COLOR MODEL (PRINTING MODEL — 4 CHANNELS)
    # ============================================================================

    rgb_image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2RGB)
    rgb_normalized = rgb_image / 255.0

    r, g, b = cv2.split(rgb_normalized)

    k = 1.0 - np.maximum(np.maximum(r, g), b)

    eps = 1e-10
    c = (1.0 - r - k) / (1.0 - k + eps)
    m = (1.0 - g - k) / (1.0 - k + eps)
    y = (1.0 - b - k) / (1.0 - k + eps)

    cmyk_image = cv2.merge([c, m, y, k])
    cmyk_uint8 = np.round(cmyk_image * 255.0).astype(np.uint8)

    # ============================================================================
    # 4. CMYK DISPLAY & PREVIEW TRAP
    # ============================================================================

    plt.figure(figsize=(10, 4))
    plt.subplot(1, 2, 1)
    plt.imshow(rgb_image)
    plt.title("Original Image (RGB)")
    plt.axis("off")

    plt.subplot(1, 2, 2)
    plt.imshow(cmyk_uint8)
    plt.title("CMYK Image (4-Channel)")
    plt.axis("off")
    plt.tight_layout()
    plt.show()

    fig, axes = plt.subplots(1, 4, figsize=(14, 3.5))
    channels = [
        ("Cyan (C)", c),
        ("Magenta (M)", m),
        ("Yellow (Y)", y),
        ("Black (K)", k)
    ]

    for ax, (title, ch) in zip(axes, channels):
        ax.imshow(ch, cmap="gray_r")
        ax.set_title(title, fontsize=12, fontweight="bold")
        ax.axis("off")

    plt.suptitle(
        "CMYK Individual Ink Separations (Darker = More Ink)",
        fontsize=14,
        y=1.02
    )
    plt.tight_layout()
    plt.show()

    reconstructed_rgb = (
        255.0
        * (1.0 - cmyk_image[..., :3])
        * (1.0 - cmyk_image[..., 3:])
    )

    reconstructed_rgb = np.round(reconstructed_rgb).astype(np.uint8)

    plt.figure(figsize=(6, 5))
    plt.imshow(reconstructed_rgb)
    plt.title("Reconstructed RGB from CMYK")
    plt.axis("off")
    plt.show()


    # ============================================================================
    # 5. STUDENT PRACTICE TASK: SINGLE-PIXEL CMYK CONVERTER
    # ============================================================================

    def rgb_to_cmyk(r, g, b):
        rn, gn, bn = r / 255.0, g / 255.0, b / 255.0

        k_val = 1.0 - max(rn, gn, bn)

        denominator = 1.0 - k_val + 1e-10

        c_val = (1.0 - rn - k_val) / denominator
        m_val = (1.0 - gn - k_val) / denominator
        y_val = (1.0 - bn - k_val) / denominator

        return c_val, m_val, y_val, k_val

    test_colors = [
        ("Pure White", (255, 255, 255)),
        ("Pure Black", (0, 0, 0)),
        ("Pure Red",   (255, 0, 0)),
        ("Pure Green", (0, 255, 0)),
        ("Pure Blue",  (0, 0, 255)),
        ("Yellow",     (255, 255, 0)),
    ]

    print("\\n" + "=" * 50)
    print("Single-Pixel RGB to CMYK Verification:")
    print("=" * 50)

    for name, (cr, cg, cb) in test_colors:
        c_out, m_out, y_out, k_out = rgb_to_cmyk(cr, cg, cb)
        print(
            f"{name:12} RGB({cr:3}, {cg:3}, {cb:3}) "
            f"-> CMYK({c_out:.2f}, {m_out:.2f}, "
            f"{y_out:.2f}, {k_out:.2f})"
        )

    print("=" * 50)
'''

    def __init__(self, parent, app=None):
        self.image_path = None
        self.figure_canvases = []
        super().__init__(parent, app)

    def build_ui(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(
            row=0, column=0,
            sticky="ew",
            padx=20, pady=(15, 10)
        )

        ctk.CTkLabel(
            header,
            text="Color Models: CMY & CMYK",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=TEXT,
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Explore subtractive color models and CMYK ink separations.",
            font=ctk.CTkFont(size=13),
            text_color=TEXT_MUTED,
        ).pack(anchor="w", pady=(5, 0))

        # Controls
        controls = ctk.CTkFrame(
            self,
            fg_color=CARD,
            corner_radius=12,
        )
        controls.grid(
            row=1, column=0,
            sticky="ew",
            padx=20, pady=10
        )
        controls.grid_columnconfigure(1, weight=1)

        self.select_button = ctk.CTkButton(
            controls,
            text="Choose Image",
            command=self.choose_image,
            fg_color=ACCENT,
            hover_color=ACCENT_HOVER,
            width=140,
        )
        self.select_button.grid(
            row=0, column=0,
            padx=15, pady=15
        )

        self.file_label = ctk.CTkLabel(
            controls,
            text="No image selected",
            text_color=TEXT_MUTED,
            anchor="w",
        )
        self.file_label.grid(
            row=0, column=1,
            padx=10, pady=15,
            sticky="ew"
        )

        self.run_button = ctk.CTkButton(
            controls,
            text="Run Session 06",
            command=self.run_session,
            fg_color=ACCENT,
            hover_color=ACCENT_HOVER,
            width=150,
        )
        self.run_button.grid(
            row=0, column=2,
            padx=15, pady=15
        )

        # Results
        self.results_frame = ctk.CTkScrollableFrame(
            self,
            fg_color=CARD,
            corner_radius=12,
        )
        self.results_frame.grid(
            row=2, column=0,
            sticky="nsew",
            padx=20, pady=(5, 20)
        )
        self.results_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self.results_frame,
            text="Choose an image and click Run Session 06 to see the results.",
            text_color=TEXT_MUTED,
        ).pack(pady=30)

    # Choose Image
    def choose_image(self):

        path = filedialog.askopenfilename(
            title="Select an Image",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg *.bmp *.tif"),
                ("All Files", "*.*"),
            ],
        )

        if path:
            self.image_path = path
            self.file_label.configure(
                text=os.path.basename(path),
                text_color=TEXT,
            )

    # Display Matplotlib figures inside GUI
    def gui_show(self):

        for number in plt.get_fignums():

            fig = plt.figure(number)

            canvas = FigureCanvasTkAgg(
                fig,
                master=self.results_frame,
            )

            canvas.draw()

            widget = canvas.get_tk_widget()
            widget.pack(
                fill="x",
                expand=True,
                padx=10,
                pady=10,
            )

            self.figure_canvases.append(canvas)

            plt.close(fig)

    # Run Session
    def run_session(self):

        if not self.image_path:
            messagebox.showwarning(
                "No Image",
                "Please choose an image first.",
            )
            return

        test_image = cv2.imread(self.image_path)

        if test_image is None:
            messagebox.showerror(
                "Image Error",
                "Could not read this image. Please choose another one.",
            )
            return

        # Clear previous results
        for widget in self.results_frame.winfo_children():
            widget.destroy()

        self.figure_canvases.clear()

        output = StringIO()

        execution_globals = {
            "__builtins__": __builtins__,
            "selected_image_path": self.image_path,
        }

        original_show = plt.show

        try:
            plt.show = self.gui_show

            with redirect_stdout(output):
                exec(
                    self.INSTRUCTOR_CODE,
                    execution_globals,
                )

            printed_text = output.getvalue()

            if printed_text.strip():

                output_title = ctk.CTkLabel(
                    self.results_frame,
                    text="Console Output",
                    font=ctk.CTkFont(size=18, weight="bold"),
                    text_color=TEXT,
                )
                output_title.pack(
                    anchor="w",
                    padx=15,
                    pady=(15, 5),
                )

                output_box = ctk.CTkTextbox(
                    self.results_frame,
                    height=250,
                    fg_color=CARD_LIGHT,
                    text_color=TEXT,
                    font=ctk.CTkFont(
                        family="Consolas",
                        size=13,
                    ),
                )

                output_box.pack(
                    fill="x",
                    padx=15,
                    pady=10,
                )

                output_box.insert("1.0", printed_text)
                output_box.configure(state="disabled")

            if not printed_text.strip() and not self.figure_canvases:
                ctk.CTkLabel(
                    self.results_frame,
                    text="No results were generated.",
                    text_color=TEXT_MUTED,
                ).pack(pady=20)

        except Exception as error:

            messagebox.showerror(
                "Execution Error",
                f"An error occurred:\n{error}",
            )

        finally:
            plt.show = original_show
