
import os
from io import StringIO
from contextlib import redirect_stdout
import tkinter as tk
from tkinter import filedialog, messagebox

import customtkinter as ctk
import cv2
import numpy as np
import pywt
import matplotlib.pyplot as plt

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from sections.base_section import (
    BG,
    CARD,
    CARD_LIGHT,
    ACCENT,
    ACCENT_HOVER,
    TEXT,
    TEXT_MUTED,
    BaseSection,
)


class WaveletSection(BaseSection):

    title = "Session 09: Wavelet Transform"
    subtitle = "DWT, IDWT and Multi-Level Wavelet Reconstruction"

    INSTRUCTOR_CODE = r'''
import os
import cv2
import numpy as np
import pywt
import matplotlib.pyplot as plt


def show_bands(cA, cH, cV, cD, title_prefix=""):
    """Display the 4 DWT sub-bands in a 2x2 grayscale grid."""
    bands = [
        (cA, f"{title_prefix}cA (Approximation)"),
        (cH, f"{title_prefix}cH (Horizontal)"),
        (cV, f"{title_prefix}cV (Vertical)"),
        (cD, f"{title_prefix}cD (Diagonal)"),
    ]

    plt.figure(figsize=(8, 6))

    for i, (band, label) in enumerate(bands, 1):
        plt.subplot(2, 2, i)
        plt.imshow(band, cmap="gray")
        plt.title(label)
        plt.xticks([])
        plt.yticks([])

    plt.tight_layout()
    plt.show()


# ============================================================
# 1. LOAD IMAGE (GRAYSCALE)
# ============================================================

image_path = selected_image_path
image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

if image is None:
    print(f"Warning: '{image_path}' could not be loaded!")
else:
    print(f"Loaded grayscale image shape: {image.shape}, dtype: {image.dtype}")

    plt.figure(figsize=(5, 4))
    plt.imshow(image, cmap="gray")
    plt.title("Original Grayscale Image")
    plt.xticks([])
    plt.yticks([])
    plt.show()


    # ============================================================
    # 2. SINGLE-LEVEL 2D DWT & INVERSE DWT (dwt2 / idwt2)
    # ============================================================

    c = pywt.dwt2(image, "db5")
    cA = c[0]
    (cH, cV, cD) = c[1]

    show_bands(cA, cH, cV, cD, title_prefix="Level 1 · ")

    image_rec = pywt.idwt2(c, "db5")

    plt.figure(figsize=(5, 4))
    plt.imshow(image_rec, cmap="gray")
    plt.title("Reconstructed with pywt.idwt2")
    plt.xticks([])
    plt.yticks([])
    plt.show()


    # ============================================================
    # 3. MULTI-LEVEL 2D DWT & RECONSTRUCTION
    # ============================================================

    coeffs = pywt.wavedec2(image, "db5", level=3)
    cA3 = coeffs[0]
    (cH3, cV3, cD3) = coeffs[1]

    show_bands(cA3, cH3, cV3, cD3, title_prefix="Level 3 · ")

    img_rec_multi = pywt.waverec2(coeffs, "db5")

    plt.figure(figsize=(5, 4))
    plt.imshow(img_rec_multi, cmap="gray")
    plt.title("Reconstructed with pywt.waverec2 (3 Levels)")
    plt.xticks([])
    plt.yticks([])
    plt.show()


    # ============================================================
    # 4. STUDENT TASK: 2x2 BLOCK WITH HAAR WAVELET
    # ============================================================

    block = np.array([[1, 2], [3, 4]])
    b_cA, (b_cH, b_cV, b_cD) = pywt.dwt2(block, "haar")

    print("\\n--- 2x2 Block [[1, 2], [3, 4]] ---")
    print("cA:\\n", b_cA)
    print("cH:\\n", b_cH)
    print("cV:\\n", b_cV)
    print("cD:\\n", b_cD)

    block_edge = np.array([[9, 9], [0, 0]])
    e_cA, (e_cH, e_cV, e_cD) = pywt.dwt2(block_edge, "haar")

    print("\\n--- 2x2 Block [[9, 9], [0, 0]] ---")
    print("cA:", e_cA, "cH:", e_cH, "cV:", e_cV, "cD:", e_cD)
'''

    def __init__(self, parent, app=None):
        self.image_path = None
        self.figure_canvases = []
        super().__init__(parent, app)

    def build_ui(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # ---------------- Header ----------------

        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=20, pady=(15, 10))

        ctk.CTkLabel(
            header,
            text="Wavelet Transform",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=TEXT,
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Explore DWT, IDWT, wavelet sub-bands and Haar wavelets.",
            font=ctk.CTkFont(size=13),
            text_color=TEXT_MUTED,
        ).pack(anchor="w", pady=(5, 0))

        # ---------------- Controls ----------------

        controls = ctk.CTkFrame(
            self,
            fg_color=CARD,
            corner_radius=12,
        )
        controls.grid(row=1, column=0, sticky="ew", padx=20, pady=10)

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
            row=0, column=0, padx=15, pady=15
        )

        self.file_label = ctk.CTkLabel(
            controls,
            text="No image selected",
            text_color=TEXT_MUTED,
            anchor="w",
        )
        self.file_label.grid(
            row=0, column=1, padx=10, pady=15, sticky="ew"
        )

        self.run_button = ctk.CTkButton(
            controls,
            text="Run Session 09",
            command=self.run_session,
            fg_color=ACCENT,
            hover_color=ACCENT_HOVER,
            width=150,
        )
        self.run_button.grid(
            row=0, column=2, padx=15, pady=15
        )

        # ---------------- Results ----------------

        self.results_frame = ctk.CTkScrollableFrame(
            self,
            fg_color=CARD,
            corner_radius=12,
        )
        self.results_frame.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=20,
            pady=(5, 20),
        )
        self.results_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self.results_frame,
            text="Results will appear here",
            text_color=TEXT_MUTED,
            font=ctk.CTkFont(size=14),
        ).pack(pady=30)

    # ============================================================
    # CHOOSE IMAGE
    # ============================================================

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

    # ============================================================
    # DISPLAY MATPLOTLIB FIGURES INSIDE THE GUI
    # ============================================================

    def gui_show(self):

        figure_numbers = plt.get_fignums()

        for number in figure_numbers:
            fig = plt.figure(number)

            canvas = FigureCanvasTkAgg(
                fig,
                master=self.results_frame,
            )

            canvas.draw()

            widget = canvas.get_tk_widget()
            widget.pack(fill="x", expand=True, padx=10, pady=10)

            self.figure_canvases.append(canvas)

            plt.close(fig)

    # ============================================================
    # RUN SESSION
    # ============================================================

    def run_session(self):

        if not self.image_path:
            messagebox.showwarning(
                "No Image",
                "Please choose an image first.",
            )
            return

        # Check that OpenCV can read the selected image
        test_image = cv2.imread(
            self.image_path,
            cv2.IMREAD_GRAYSCALE,
        )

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

        # Capture printed output
        output = StringIO()

        execution_globals = {
            "__builtins__": __builtins__,
            "selected_image_path": self.image_path,
            "plt": plt,
        }

        execution_globals["plt"].show = self.gui_show

        try:
            with redirect_stdout(output):
                exec(
                    self.INSTRUCTOR_CODE,
                    execution_globals,
                )

            printed_text = output.getvalue()

            if printed_text.strip():
                output_box = ctk.CTkTextbox(
                    self.results_frame,
                    height=220,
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
                    pady=15,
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
