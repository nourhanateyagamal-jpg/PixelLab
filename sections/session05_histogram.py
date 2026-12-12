
import os
import tkinter as tk
from tkinter import filedialog, messagebox

import customtkinter as ctk
import cv2
import numpy as np
import matplotlib.pyplot as plt

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from sections.base_section import (
    BaseSection,
    CARD,
    CARD_LIGHT,
    ACCENT,
    ACCENT_HOVER,
    TEXT,
    TEXT_MUTED,
)


class HistogramSection(BaseSection):

    title = "Image Histogram"
    subtitle = "Explore image intensity distributions using Python and OpenCV"

    def build_ui(self):

        # =========================
        # Main Layout
        # =========================

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=25, pady=(20, 10))

        ctk.CTkLabel(
            header,
            text="Session 05 | Image Histogram",
            font=ctk.CTkFont(size=25, weight="bold"),
            text_color=TEXT,
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Analyze grayscale and color image histograms",
            font=ctk.CTkFont(size=13),
            text_color=TEXT_MUTED,
        ).pack(anchor="w", pady=(5, 0))

        # Body
        body = ctk.CTkFrame(self, fg_color="transparent")
        body.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)

        body.grid_columnconfigure(0, weight=0)
        body.grid_columnconfigure(1, weight=1)
        body.grid_rowconfigure(0, weight=1)

        # =========================
        # Left Controls
        # =========================

        controls = ctk.CTkScrollableFrame(
            body,
            width=250,
            fg_color=CARD,
            corner_radius=12,
        )
        controls.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        ctk.CTkLabel(
            controls,
            text="CONTROLS",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color=TEXT_MUTED,
        ).pack(anchor="w", padx=15, pady=(15, 10))

        self.image_label = ctk.CTkLabel(
            controls,
            text="No image selected",
            text_color=TEXT_MUTED,
            wraplength=210,
        )
        self.image_label.pack(fill="x", padx=12, pady=8)

        self.add_button(controls, "Choose Image", self.load_image)

        ctk.CTkLabel(
            controls,
            text="GRAYSCALE HISTOGRAMS",
            text_color=TEXT_MUTED,
            font=ctk.CTkFont(size=11, weight="bold"),
        ).pack(anchor="w", padx=15, pady=(18, 5))

        self.add_button(
            controls,
            "plt.hist",
            lambda: self.plot_hist("plt_hist"),
        )

        self.add_button(
            controls,
            "Manual Counting",
            lambda: self.plot_hist("manual"),
        )

        self.add_button(
            controls,
            "OpenCV calcHist",
            lambda: self.plot_hist("opencv"),
        )

        ctk.CTkLabel(
            controls,
            text="COLOR HISTOGRAM",
            text_color=TEXT_MUTED,
            font=ctk.CTkFont(size=11, weight="bold"),
        ).pack(anchor="w", padx=15, pady=(18, 5))

        self.add_button(
            controls,
            "Color Histogram (BGR)",
            lambda: self.plot_hist("color"),
        )

        ctk.CTkLabel(
            controls,
            text="MASKING",
            text_color=TEXT_MUTED,
            font=ctk.CTkFont(size=11, weight="bold"),
        ).pack(anchor="w", padx=15, pady=(18, 5))

        self.add_button(
            controls,
            "Masked Histogram",
            lambda: self.plot_hist("masked"),
        )

        ctk.CTkLabel(
            controls,
            text="PRACTICE TASKS",
            text_color=TEXT_MUTED,
            font=ctk.CTkFont(size=11, weight="bold"),
        ).pack(anchor="w", padx=15, pady=(18, 5))

        self.add_button(
            controls,
            "16-Bin Histogram",
            lambda: self.plot_hist("16_bins"),
        )

        self.add_button(
            controls,
            "Top Half Histogram",
            lambda: self.plot_hist("top_half"),
        )

        self.add_button(
            controls,
            "Verify Pixel Count",
            self.verify_pixel_count,
        )

        # Separate Matplotlib window
        self.add_button(
            controls,
            "Open in Matplotlib",
            self.open_matplotlib,
            color=CARD_LIGHT,
        )

        # =========================
        # Right Chart Area
        # =========================

        chart_frame = ctk.CTkFrame(
            body,
            fg_color=CARD,
            corner_radius=12,
        )
        chart_frame.grid(row=0, column=1, sticky="nsew")

        chart_frame.grid_columnconfigure(0, weight=1)
        chart_frame.grid_rowconfigure(1, weight=1)

        self.chart_title = ctk.CTkLabel(
            chart_frame,
            text="Histogram Preview",
            font=ctk.CTkFont(size=17, weight="bold"),
            text_color=TEXT,
        )
        self.chart_title.grid(
            row=0,
            column=0,
            sticky="w",
            padx=18,
            pady=15,
        )

        self.figure = Figure(figsize=(6, 4), dpi=100)
        self.figure.patch.set_facecolor("#2b2b35")

        self.ax = self.figure.add_subplot(111)
        self.style_axes(self.ax)
        self.ax.set_title("Choose an image to begin")

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=chart_frame,
        )
        self.canvas.get_tk_widget().grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=12,
            pady=12,
        )

        self.status_label = ctk.CTkLabel(
            chart_frame,
            text="Waiting for image...",
            text_color=TEXT_MUTED,
        )
        self.status_label.grid(
            row=2,
            column=0,
            sticky="w",
            padx=18,
            pady=(0, 12),
        )

        self.img = None
        self.gray = None
        self.current_plot = None
        self.current_title = ""

    # =========================
    # Button Helper
    # =========================

    def add_button(self, parent, text, command, color=ACCENT):

        button = ctk.CTkButton(
            parent,
            text=text,
            command=command,
            height=36,
            corner_radius=8,
            fg_color=color,
            hover_color=ACCENT_HOVER,
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=12),
        )

        button.pack(fill="x", padx=12, pady=4)

    # =========================
    # Read Images
    # =========================

    def load_image(self):

        image_path = filedialog.askopenfilename(
            title="Choose an Image",
            filetypes=[
                ("Image Files", "*.jpg *.jpeg *.png *.bmp"),
                ("All Files", "*.*"),
            ],
        )

        if not image_path:
            return

        self.gray = cv2.imread(image_path, 0)
        self.img = cv2.imread(image_path)

        if self.gray is None or self.img is None:
            messagebox.showerror(
                "Error",
                "Could not read the selected image.",
            )
            return

        flat = self.gray.ravel()

        print("gray.shape:", self.gray.shape)
        print("flat.shape:", flat.shape)

        self.image_label.configure(
            text=os.path.basename(image_path),
            text_color=TEXT,
        )

        self.status_label.configure(
            text=f"Image loaded | Size: {self.gray.shape[1]} x {self.gray.shape[0]}"
        )

        self.current_plot = None
        self.current_title = ""

        self.ax.clear()
        self.style_axes(self.ax)
        self.ax.set_title("Choose a histogram operation")
        self.canvas.draw()

    # =========================
    # Plot Styling
    # =========================

    def style_axes(self, ax):

        ax.set_facecolor("#353541")
        ax.tick_params(colors="#f0f0f5")
        ax.xaxis.label.set_color("#f0f0f5")
        ax.yaxis.label.set_color("#f0f0f5")
        ax.title.set_color("#f0f0f5")

        for spine in ax.spines.values():
            spine.set_color("#777788")

    # =========================
    # Draw Histogram
    # =========================

    def plot_hist(self, plot_type):

        if self.gray is None:
            messagebox.showwarning(
                "No Image",
                "Please choose an image first.",
            )
            return

        self.ax.clear()
        self.style_axes(self.ax)

        self.current_plot = plot_type

        # 1. plt.hist
        if plot_type == "plt_hist":

            self.ax.hist(
                self.gray.ravel(),
                bins=256,
                range=(0, 256),
            )

            title = "plt.hist"
            self.ax.set_xlabel("Pixel intensity (0-255)")
            self.ax.set_ylabel("Number of pixels")

        # 2. Manual Counting
        elif plot_type == "manual":

            hist_manual = np.zeros(256, dtype=int)

            for row in self.gray:
                for pixel in row:
                    hist_manual[pixel] += 1

            self.ax.plot(hist_manual)

            title = "Manual Counting Histogram"
            self.ax.set_xlabel("Pixel intensity")
            self.ax.set_ylabel("Number of pixels")

        # 3. OpenCV calcHist
        elif plot_type == "opencv":

            hist = cv2.calcHist(
                [self.gray],
                [0],
                None,
                [256],
                [0, 256],
            )

            print("hist.shape:", hist.shape)
            print("pixels with value 0:", hist[0])

            self.ax.plot(hist)
            self.ax.set_xlim([0, 256])

            title = "calcHist (gray)"
            self.ax.set_xlabel("Pixel intensity")
            self.ax.set_ylabel("Number of pixels")

        # 4. Color Histogram
        elif plot_type == "color":

            for i, col in enumerate(("b", "g", "r")):

                h = cv2.calcHist(
                    [self.img],
                    [i],
                    None,
                    [256],
                    [0, 256],
                )

                self.ax.plot(h, color=col, label=col.upper())

            self.ax.set_xlim([0, 256])
            self.ax.legend()

            title = "calcHist (color)"
            self.ax.set_xlabel("Pixel intensity")
            self.ax.set_ylabel("Number of pixels")

        # 5. Masked Histogram
        elif plot_type == "masked":

            mask = np.zeros(self.gray.shape, np.uint8)
            mask[50:150, 50:150] = 255

            hist_masked = cv2.calcHist(
                [self.gray],
                [0],
                mask,
                [256],
                [0, 256],
            )

            self.ax.plot(hist_masked)

            title = "Masked Region Histogram"

        # 6. 16-Bin Histogram
        elif plot_type == "16_bins":

            hist16 = cv2.calcHist(
                [self.gray],
                [0],
                None,
                [16],
                [0, 256],
            )

            print("Task 1 - 16-bin hist shape:", hist16.shape)

            self.ax.bar(
                range(16),
                hist16.flatten(),
                width=0.8,
            )

            title = "16-Bin Histogram"
            self.ax.set_xlabel("Bin")
            self.ax.set_ylabel("Number of pixels")

        # 7. Top Half Histogram
        elif plot_type == "top_half":

            mask_top = np.zeros(self.gray.shape, np.uint8)
            mask_top[:self.gray.shape[0] // 2, :] = 255

            top_hist = cv2.calcHist(
                [self.gray],
                [0],
                mask_top,
                [256],
                [0, 256],
            )

            print("Task 3 - Top half pixels:", top_hist.sum())

            self.ax.plot(top_hist)

            title = "Top Half Histogram"

        self.current_title = title

        self.ax.set_title(title)
        self.figure.tight_layout()
        self.canvas.draw()

        self.chart_title.configure(text=title)
        self.status_label.configure(text=f"Displaying: {title}")

    # =========================
    # Verify Total Pixel Count
    # =========================

    def verify_pixel_count(self):

        if self.gray is None:
            messagebox.showwarning(
                "No Image",
                "Please choose an image first.",
            )
            return

        hist_all = cv2.calcHist(
            [self.gray],
            [0],
            None,
            [256],
            [0, 256],
        )

        total_pixels = self.gray.shape[0] * self.gray.shape[1]

        print(
            "Task 2 - hist.sum() vs H*W:",
            hist_all.sum(),
            total_pixels,
        )

        messagebox.showinfo(
            "Pixel Count Verification",
            f"Histogram Sum: {int(hist_all.sum())}\n"
            f"Image Pixels: {total_pixels}\n\n"
            f"Are they equal? {int(hist_all.sum()) == total_pixels}",
        )

    # =========================
    # Open Separate Matplotlib Window
    # =========================

    def open_matplotlib(self):

        if self.gray is None:
            messagebox.showwarning(
                "No Image",
                "Please choose an image first.",
            )
            return

        if self.current_plot is None:
            messagebox.showwarning(
                "No Histogram",
                "Please display a histogram first.",
            )
            return

        fig, ax = plt.subplots(figsize=(8, 5))

        if self.current_plot == "plt_hist":

            ax.hist(
                self.gray.ravel(),
                bins=256,
                range=(0, 256),
            )
            ax.set_xlabel("Pixel intensity (0-255)")
            ax.set_ylabel("Number of pixels")

        elif self.current_plot == "manual":

            hist_manual = np.zeros(256, dtype=int)

            for row in self.gray:
                for pixel in row:
                    hist_manual[pixel] += 1

            ax.plot(hist_manual)
            ax.set_xlabel("Pixel intensity")
            ax.set_ylabel("Number of pixels")

        elif self.current_plot == "opencv":

            hist = cv2.calcHist(
                [self.gray],
                [0],
                None,
                [256],
                [0, 256],
            )

            ax.plot(hist)
            ax.set_xlim([0, 256])

        elif self.current_plot == "color":

            for i, col in enumerate(("b", "g", "r")):

                h = cv2.calcHist(
                    [self.img],
                    [i],
                    None,
                    [256],
                    [0, 256],
                )

                ax.plot(h, color=col, label=col.upper())

            ax.set_xlim([0, 256])
            ax.legend()

        elif self.current_plot == "masked":

            mask = np.zeros(self.gray.shape, np.uint8)
            mask[50:150, 50:150] = 255

            hist_masked = cv2.calcHist(
                [self.gray],
                [0],
                mask,
                [256],
                [0, 256],
            )

            ax.plot(hist_masked)

        elif self.current_plot == "16_bins":

            hist16 = cv2.calcHist(
                [self.gray],
                [0],
                None,
                [16],
                [0, 256],
            )

            ax.bar(range(16), hist16.flatten(), width=0.8)

        elif self.current_plot == "top_half":

            mask_top = np.zeros(self.gray.shape, np.uint8)
            mask_top[:self.gray.shape[0] // 2, :] = 255

            top_hist = cv2.calcHist(
                [self.gray],
                [0],
                mask_top,
                [256],
                [0, 256],
            )

            ax.plot(top_hist)

        ax.set_title(self.current_title)
        ax.set_xlabel("Pixel intensity")
        ax.set_ylabel("Number of pixels")

        fig.tight_layout()
        plt.show(block=False)
