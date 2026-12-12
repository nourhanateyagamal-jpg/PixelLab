
import os
import customtkinter as ctk
import cv2
import numpy as np
import matplotlib.pyplot as plt

from tkinter import filedialog, messagebox
from io import StringIO
from contextlib import redirect_stdout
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


class QuantizationSection(BaseSection):

    title = "Session 07: Image Quantization"
    subtitle = "Image Quantization with Python, NumPy & OpenCV"

    def build_ui(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        self.image_path = None
        self.canvases = []

        # =========================
        # Header
        # =========================

        header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        header.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=28,
            pady=(25, 5)
        )

        ctk.CTkLabel(
            header,
            text=self.title,
            font=ctk.CTkFont(size=25, weight="bold"),
            text_color=TEXT
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text=self.subtitle,
            font=ctk.CTkFont(size=13),
            text_color=TEXT_MUTED
        ).pack(anchor="w", pady=(4, 0))

        # =========================
        # Controls
        # =========================

        controls = ctk.CTkFrame(
            self,
            fg_color=CARD,
            corner_radius=12
        )
        controls.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=28,
            pady=10
        )

        ctk.CTkButton(
            controls,
            text="Choose Image",
            command=self.choose_image,
            fg_color=CARD_LIGHT,
            hover_color=ACCENT_HOVER,
            text_color=TEXT,
            height=38
        ).pack(side="left", padx=(14, 8), pady=12)

        self.file_label = ctk.CTkLabel(
            controls,
            text="No image selected — instructor sample fallback will be used",
            text_color=TEXT_MUTED,
            font=ctk.CTkFont(size=11)
        )
        self.file_label.pack(
            side="left",
            padx=8,
            pady=12,
            expand=True,
            fill="x"
        )

        ctk.CTkButton(
            controls,
            text="Run Session 07",
            command=self.run_session,
            fg_color=ACCENT,
            hover_color=ACCENT_HOVER,
            text_color="#FFFFFF",
            height=38
        ).pack(side="right", padx=14, pady=12)

        # =========================
        # Results
        # =========================

        self.results = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            corner_radius=0
        )
        self.results.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=28,
            pady=(4, 20)
        )
        self.results.grid_columnconfigure(0, weight=1)

        self.output = ctk.CTkTextbox(
            self.results,
            height=155,
            fg_color=CARD,
            text_color=TEXT,
            font=ctk.CTkFont(family="Consolas", size=12),
            corner_radius=10
        )
        self.output.pack(fill="x", pady=(8, 16))

        self.output.insert(
            "end",
            "Run Session 07 to display the quantization results.\n"
        )

        self.output.configure(state="disabled")

    # =========================
    # Choose Image
    # =========================

    def choose_image(self):

        path = filedialog.askopenfilename(
            title="Choose an image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.tif *.tiff"),
                ("All files", "*.*")
            ]
        )

        if path:
            self.image_path = path

            self.file_label.configure(
                text=os.path.basename(path),
                text_color=TEXT
            )

    # =========================
    # Run Session
    # =========================

    def run_session(self):

        for canvas in self.canvases:
            canvas.get_tk_widget().destroy()

        self.canvases.clear()
        plt.close("all")

        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.configure(state="disabled")

        captured = StringIO()
        figures = []

        def gui_print(*args, **kwargs):
            print(*args, file=captured, **kwargs)

        def gui_show():
            figures.append(plt.gcf())

        try:

            with redirect_stdout(captured):

                exec(
                    compile(
                        INSTRUCTOR_CODE,
                        "session07_instructor_code.py",
                        "exec"
                    ),
                    {
                        "os": os,
                        "cv2": cv2,
                        "np": np,
                        "plt": plt,
                        "self": self,
                        "gui_print": gui_print,
                        "gui_show": gui_show,
                    }
                )

            self.output.configure(state="normal")
            self.output.insert("end", captured.getvalue())
            self.output.configure(state="disabled")

            for fig in figures:

                canvas = FigureCanvasTkAgg(
                    fig,
                    master=self.results
                )

                canvas.draw()

                canvas.get_tk_widget().configure(
                    highlightthickness=0,
                    background="#FFFFFF"
                )

                canvas.get_tk_widget().pack(
                    fill="x",
                    expand=True,
                    pady=10
                )

                self.canvases.append(canvas)

        except Exception as error:

            self.output.configure(state="normal")
            self.output.insert("end", captured.getvalue())
            self.output.configure(state="disabled")

            messagebox.showerror(
                "Session 07 Error",
                f"Something went wrong while running Session 07:\n{error}"
            )


# ============================================================
# INSTRUCTOR ORIGINAL CODE - SESSION 07
# ============================================================

INSTRUCTOR_CODE = r'''
# ============================================================================
# Course: Multimedia Systems & Programming
# Session: 07 - Image Quantization with Python, NumPy & OpenCV
# Instructor: Eng. Muhammad Ali Abdul Kareem — Sinai University
# ============================================================================

import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

# ============================================================================
# 1. READ IMAGE & PREPARE ENVIRONMENT
# ============================================================================
# Colab: upload file to /content/flowers.jpg; Local: flowers.jpg in folder
image_path = self.image_path if self.image_path else ('/content/flowers.jpg' if os.path.exists('/content/flowers.jpg') else 'flowers.jpg')
bgr_image = cv2.imread(image_path)

if bgr_image is None:
    gui_print(f"Warning: '{image_path}' not found! Generating a synthetic sample image for demonstration.")
    # Create a synthetic 300x300 colorful test image with smooth gradient & shapes
    x = np.linspace(0, 255, 300, dtype=np.uint8)
    gradient = np.tile(x, (300, 1))
    bgr_image = cv2.merge([gradient, gradient.T, 255 - gradient])
    cv2.circle(bgr_image, (150, 150), 60, (255, 255, 255), -1)

# Convert BGR (OpenCV default) to RGB (Matplotlib default)
image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2RGB)
gui_print(f"Input image shape: {image.shape}, Max pixel value: {image.max()}")

# ============================================================================
# 2. IMAGE QUANTIZATION PIPELINE (5, 4, 3, 2 BITS)
# ============================================================================
# Quantization reduces the number of distinct intensity levels to 2 ** bits.
# Step 1: np.linspace creates evenly spaced bin edges from 0 to image.max()
# Step 2: np.digitize assigns each pixel to its corresponding bin index (1-based)
# Step 3: np.vectorize maps the bin indices (minus 1) back to the bin edge values

# --- 5-bit Quantization (32 levels) ---
bins_5 = np.linspace(0, image.max(), 2**5)
image1_digitization = np.digitize(image, bins_5)
image1_digitization = (np.vectorize(bins_5.tolist().__getitem__)(image1_digitization - 1).astype(int))

# --- 4-bit Quantization (16 levels) ---
bins_4 = np.linspace(0, image.max(), 2**4)
image2_digitization = np.digitize(image, bins_4)
image2_digitization = (np.vectorize(bins_4.tolist().__getitem__)(image2_digitization - 1).astype(int))

# --- 3-bit Quantization (8 levels) ---
bins_3 = np.linspace(0, image.max(), 2**3)
image3_digitization = np.digitize(image, bins_3)
image3_digitization = (np.vectorize(bins_3.tolist().__getitem__)(image3_digitization - 1).astype(int))

# --- 2-bit Quantization (4 levels) ---
bins_2 = np.linspace(0, image.max(), 2**2)
image4_digitization = np.digitize(image, bins_2)
image4_digitization = (np.vectorize(bins_2.tolist().__getitem__)(image4_digitization - 1).astype(int))

# ============================================================================
# 3. DISPLAY RESULTS (ORIGINAL + QUANTIZED DEPTHS)
# ============================================================================
plt.figure(figsize=(15, 6))

plt.subplot(2, 3, 1)
plt.imshow(image)
plt.title("Original (8-bit / 256 levels)")
plt.axis("off")

plt.subplot(2, 3, 2)
plt.imshow(image1_digitization)
plt.title("5-bit Quantization (32 levels)")
plt.axis("off")

plt.subplot(2, 3, 3)
plt.imshow(image2_digitization)
plt.title("4-bit Quantization (16 levels)")
plt.axis("off")

plt.subplot(2, 3, 4)
plt.imshow(image3_digitization)
plt.title("3-bit Quantization (8 levels)")
plt.axis("off")

plt.subplot(2, 3, 5)
plt.imshow(image4_digitization)
plt.title("2-bit Quantization (4 levels)")
plt.axis("off")

plt.tight_layout()
gui_show()

# ============================================================================
# 4. STUDENT LAB TASK: 2-BIT & 1-BIT QUANTIZATION ON NUMPY ARRAY
# ============================================================================
gui_print("\n--- Student Task: 2-bit & 1-bit Quantization ---")
test_image = np.array([[0, 50, 100, 150, 200, 255]])
gui_print("Input array:\n", test_image)

# 2-bit (2**2 = 4 levels)
bins_task_2 = np.linspace(0, test_image.max(), 2**2)
task_2bit = np.digitize(test_image, bins_task_2)
task_2bit = (np.vectorize(bins_task_2.tolist().__getitem__)(task_2bit - 1).astype(int))
gui_print("2-bit result:\n", task_2bit)

# 1-bit (2**1 = 2 levels)
bins_task_1 = np.linspace(0, test_image.max(), 2**1)
task_1bit = np.digitize(test_image, bins_task_1)
task_1bit = (np.vectorize(bins_task_1.tolist().__getitem__)(task_1bit - 1).astype(int))
gui_print("1-bit result:\n", task_1bit)
'''
