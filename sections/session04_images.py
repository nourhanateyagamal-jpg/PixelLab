# ============================================================================
# Course: Multimedia Systems & Programming
# Session: 04 - Digital Images with OpenCV
# Instructor: Eng. Muhammad Ali Abdul Kareem — Sinai University
# PixelLab GUI Version
# ============================================================================

import tkinter as tk
from tkinter import filedialog, messagebox

import customtkinter as ctk
import cv2
from PIL import Image
import matplotlib.pyplot as plt

from sections.base_section import (
    BaseSection,
    CARD,
    CARD_LIGHT,
    ACCENT,
    ACCENT_HOVER,
    TEXT,
    TEXT_MUTED,
    SUCCESS,
)


class ImagesSection(BaseSection):

    title = "Session 04: Digital Images"
    subtitle = "Digital Images with OpenCV"

    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)

        # Original image and processed images
        self.img = None
        self.gray = None
        self.binary = None
        self.resized = None
        self.rotated_90 = None
        self.rotated_180 = None

        self.original_image = None
        self.processed_image = None

        self.original_preview = None
        self.processed_preview = None

        # Layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # --------------------------------------------------------------------
        # Page heading
        # --------------------------------------------------------------------
        ctk.CTkLabel(
            self,
            text="Session 04: Digital Images",
            font=ctk.CTkFont(size=26, weight="bold"),
            text_color=TEXT,
        ).grid(
            row=0, column=0, sticky="w",
            padx=24, pady=(20, 5)
        )

        ctk.CTkLabel(
            self,
            text="Read, process, resize, rotate, and display images using OpenCV.",
            text_color=TEXT_MUTED,
        ).grid(
            row=1, column=0, sticky="w",
            padx=24, pady=(0, 12)
        )

        # --------------------------------------------------------------------
        # Main content
        # --------------------------------------------------------------------
        body = ctk.CTkFrame(self, fg_color="transparent")
        body.grid(
            row=2, column=0, sticky="nsew",
            padx=24, pady=(0, 20)
        )

        body.grid_columnconfigure(0, weight=0, minsize=245)
        body.grid_columnconfigure(1, weight=1)
        body.grid_rowconfigure(0, weight=1)

        # --------------------------------------------------------------------
        # Controls panel
        # --------------------------------------------------------------------
        self.controls = ctk.CTkScrollableFrame(
            body,
            width=225,
            fg_color=CARD,
            corner_radius=14,
        )
        self.controls.grid(
            row=0, column=0, sticky="nsew",
            padx=(0, 12)
        )

        self.controls.grid_columnconfigure(0, weight=1)

        ctk.CTkButton(
            self.controls,
            text="1. Choose Image",
            command=self.load_image,
            fg_color=ACCENT,
            hover_color=ACCENT_HOVER,
        ).grid(
            row=0, column=0, sticky="ew",
            padx=12, pady=(14, 8)
        )

        self.info_label = ctk.CTkLabel(
            self.controls,
            text="Image properties will appear here.",
            text_color=TEXT_MUTED,
            justify="left",
            anchor="w",
            wraplength=210,
        )
        self.info_label.grid(
            row=1, column=0, sticky="ew",
            padx=12, pady=8
        )

        # --------------------------------------------------------------------
        # Image operations
        # --------------------------------------------------------------------
        self.add_heading("2. Grayscale Conversion", 2)

        self.add_button(
            "Convert to Grayscale",
            self.grayscale,
            3
        )

        self.add_heading("3. Binary Threshold", 4)

        ctk.CTkLabel(
            self.controls,
            text="Threshold value (0-255)",
            text_color=TEXT_MUTED,
        ).grid(
            row=5, column=0, sticky="w",
            padx=12, pady=(4, 0)
        )

        self.threshold_value = tk.IntVar(value=127)

        self.threshold_label = ctk.CTkLabel(
            self.controls,
            text="127",
            text_color=ACCENT,
        )
        self.threshold_label.grid(
            row=6, column=0, sticky="w",
            padx=12
        )

        ctk.CTkSlider(
            self.controls,
            from_=0,
            to=255,
            number_of_steps=255,
            variable=self.threshold_value,
            command=self.update_threshold_label,
        ).grid(
            row=7, column=0, sticky="ew",
            padx=12, pady=6
        )

        self.add_button(
            "Apply Threshold",
            self.threshold,
            8
        )

        self.add_heading("4. Resize Image", 9)

        self.width_entry = ctk.CTkEntry(
            self.controls,
            placeholder_text="Width",
        )
        self.width_entry.insert(0, "300")
        self.width_entry.grid(
            row=10, column=0, sticky="ew",
            padx=12, pady=4
        )

        self.height_entry = ctk.CTkEntry(
            self.controls,
            placeholder_text="Height",
        )
        self.height_entry.insert(0, "300")
        self.height_entry.grid(
            row=11, column=0, sticky="ew",
            padx=12, pady=4
        )

        self.add_button(
            "Resize Image",
            self.resize_image,
            12
        )

        self.add_heading("5. Rotate Image", 13)

        self.add_button(
            "Rotate 90° Clockwise",
            self.rotate_clockwise,
            14
        )

        self.add_button(
            "Rotate 90° Counterclockwise",
            self.rotate_counterclockwise,
            15
        )

        self.add_button(
            "Rotate 180°",
            self.rotate_180,
            16
        )

        self.add_heading("6. Student Practice", 17)

        self.add_button(
            "Threshold = 100",
            self.practice_threshold,
            18
        )

        self.add_button(
            "Resize to 150 x 150",
            self.practice_resize,
            19
        )

        self.add_button(
            "Show with Matplotlib",
            self.show_matplotlib,
            20
        )

        self.add_button(
            "Reset Image",
            self.reset_image,
            21
        )

        self.status_label = ctk.CTkLabel(
            self.controls,
            text="Choose an image to begin.",
            text_color=TEXT_MUTED,
            wraplength=210,
            justify="left",
        )
        self.status_label.grid(
            row=22, column=0, sticky="ew",
            padx=12, pady=16
        )

        # --------------------------------------------------------------------
        # Original and processed image previews
        # --------------------------------------------------------------------
        previews = ctk.CTkFrame(
            body,
            fg_color="transparent"
        )
        previews.grid(
            row=0, column=1, sticky="nsew"
        )

        previews.grid_columnconfigure((0, 1), weight=1)
        previews.grid_rowconfigure(0, weight=1)

        self.original_card = ctk.CTkFrame(
            previews,
            fg_color=CARD,
            corner_radius=14,
        )
        self.original_card.grid(
            row=0, column=0, sticky="nsew",
            padx=(0, 6)
        )

        self.result_card = ctk.CTkFrame(
            previews,
            fg_color=CARD,
            corner_radius=14,
        )
        self.result_card.grid(
            row=0, column=1, sticky="nsew",
            padx=(6, 0)
        )

        ctk.CTkLabel(
            self.original_card,
            text="Original Image",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=TEXT,
        ).pack(pady=14)

        ctk.CTkLabel(
            self.result_card,
            text="Processed Image",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=TEXT,
        ).pack(pady=14)

        self.original_label = ctk.CTkLabel(
            self.original_card,
            text="No image selected",
            text_color=TEXT_MUTED,
        )
        self.original_label.pack(
            expand=True, fill="both",
            padx=8, pady=8
        )

        self.result_label = ctk.CTkLabel(
            self.result_card,
            text="Your result will appear here",
            text_color=TEXT_MUTED,
        )
        self.result_label.pack(
            expand=True, fill="both",
            padx=8, pady=8
        )

    # =========================================================================
    # Helper functions for the GUI
    # =========================================================================

    def add_heading(self, text, row):
        ctk.CTkLabel(
            self.controls,
            text=text,
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color=TEXT,
        ).grid(
            row=row, column=0, sticky="w",
            padx=12, pady=(14, 5)
        )

    def add_button(self, text, command, row):
        ctk.CTkButton(
            self.controls,
            text=text,
            command=command,
            fg_color=CARD_LIGHT,
            hover_color=ACCENT_HOVER,
            text_color=TEXT,
        ).grid(
            row=row, column=0, sticky="ew",
            padx=12, pady=4
        )

    def check_image(self):
        if self.img is None:
            messagebox.showwarning(
                "No Image",
                "Please choose an image first."
            )
            return False

        return True

    def update_threshold_label(self, value):
        self.threshold_label.configure(
            text=str(int(float(value)))
        )

    # =========================================================================
    # 1. READ IMAGE & NUMPY ARRAY PROPERTIES (cv2.imread)
    # =========================================================================

    def load_image(self):
        image_path = filedialog.askopenfilename(
            title="Choose an image",
            filetypes=[
                (
                    "Image files",
                    "*.png *.jpg *.jpeg *.bmp *.tif *.tiff"
                ),
                ("All files", "*.*"),
            ],
        )

        if not image_path:
            return

        # OpenCV reads the image in BGR order
        img = cv2.imread(image_path)

        # Check whether the image loaded successfully
        if img is None:
            messagebox.showerror(
                "Error",
                f"Could not load image from '{image_path}'."
            )
            return

        self.img = img
        self.original_image = img.copy()
        self.processed_image = img.copy()

        # Image properties from the doctor's code
        height, width = img.shape[:2]
        channels = img.shape[2] if len(img.shape) == 3 else 1

        info = (
            f"Image shape: {img.shape}\n"
            f"Data type: {img.dtype}\n"
            f"Pixel [0, 0]: {img[0, 0]}\n"
            f"Width: {width}\n"
            f"Height: {height}\n"
            f"Channels: {channels}"
        )

        self.info_label.configure(text=info)

        # Reset saved processing results for the new image
        self.gray = None
        self.binary = None
        self.resized = None
        self.rotated_90 = None
        self.rotated_180 = None

        self.display_original()
        self.display_result(self.img.copy())

        self.status_label.configure(
            text="Image loaded successfully.",
            text_color=SUCCESS
        )

    # =========================================================================
    # Display images inside the PixelLab GUI
    # =========================================================================

    def convert_to_pil(self, img):
        if len(img.shape) == 2:
            return Image.fromarray(img)

        # Convert BGR to RGB for correct colors
        img_rgb = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2RGB
        )

        return Image.fromarray(img_rgb)

    def display_original(self):
        pil_img = self.convert_to_pil(
            self.original_image
        )

        pil_img.thumbnail((350, 430))

        self.original_preview = ctk.CTkImage(
            light_image=pil_img,
            dark_image=pil_img,
            size=pil_img.size,
        )

        self.original_label.configure(
            image=self.original_preview,
            text=""
        )

    def display_result(self, img):
        self.processed_image = img

        pil_img = self.convert_to_pil(img)
        pil_img.thumbnail((350, 430))

        self.processed_preview = ctk.CTkImage(
            light_image=pil_img,
            dark_image=pil_img,
            size=pil_img.size,
        )

        self.result_label.configure(
            image=self.processed_preview,
            text=""
        )

    # =========================================================================
    # 2. CONVERT BGR TO GRAYSCALE (cv2.cvtColor)
    # =========================================================================

    def grayscale(self):
        if not self.check_image():
            return

        self.gray = cv2.cvtColor(
            self.img,
            cv2.COLOR_BGR2GRAY
        )

        print("\n=== 2. Grayscale Conversion ===")
        print("Gray shape :", self.gray.shape)
        print("Gray pixel :", self.gray[0, 0])

        self.display_result(self.gray)

        self.status_label.configure(
            text="Grayscale conversion completed.",
            text_color=SUCCESS
        )

    # =========================================================================
    # 3. CONVERT GRAYSCALE TO BINARY (cv2.threshold)
    # =========================================================================

    def threshold(self):
        if not self.check_image():
            return

        # Convert to grayscale first
        gray = cv2.cvtColor(
            self.img,
            cv2.COLOR_BGR2GRAY
        )

        threshold_value = int(
            self.threshold_value.get()
        )

        max_value = 255

        _, binary = cv2.threshold(
            gray,
            threshold_value,
            max_value,
            cv2.THRESH_BINARY
        )

        self.binary = binary

        print("\n=== 3. Binary Thresholding ===")
        print("Binary shape :", binary.shape)
        print("Binary values: only 0 and 255")

        self.display_result(binary)

        self.status_label.configure(
            text=f"Binary threshold applied: {threshold_value}.",
            text_color=SUCCESS
        )

    # =========================================================================
    # 4. RESIZE IMAGE (cv2.resize)
    # =========================================================================

    def resize_image(self):
        if not self.check_image():
            return

        try:
            width = int(self.width_entry.get())
            height = int(self.height_entry.get())

            if width <= 0 or height <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Size",
                "Width and height must be positive whole numbers."
            )
            return

        # Note: size order is (Width, Height)
        new_size = (width, height)

        self.resized = cv2.resize(
            self.img,
            new_size
        )

        print("\n=== 4. Resizing Image ===")
        print("Resized shape:", self.resized.shape)

        self.display_result(self.resized)

        self.status_label.configure(
            text=f"Resized image to {width} x {height}.",
            text_color=SUCCESS
        )

    # =========================================================================
    # 5. ROTATE IMAGE (cv2.rotate)
    # =========================================================================

    def rotate_clockwise(self):
        if not self.check_image():
            return

        self.rotated_90 = cv2.rotate(
            self.img,
            cv2.ROTATE_90_CLOCKWISE
        )

        print("\nRotated 90 degrees clockwise")
        print("Rotated shape:", self.rotated_90.shape)

        self.display_result(self.rotated_90)

        self.status_label.configure(
            text="Rotated 90 degrees clockwise.",
            text_color=SUCCESS
        )

    def rotate_counterclockwise(self):
        if not self.check_image():
            return

        rotated = cv2.rotate(
            self.img,
            cv2.ROTATE_90_COUNTERCLOCKWISE
        )

        print("\nRotated 90 degrees counterclockwise")
        print("Rotated shape:", rotated.shape)

        self.display_result(rotated)

        self.status_label.configure(
            text="Rotated 90 degrees counterclockwise.",
            text_color=SUCCESS
        )

    def rotate_180(self):
        if not self.check_image():
            return

        self.rotated_180 = cv2.rotate(
            self.img,
            cv2.ROTATE_180
        )

        print("\nRotated 180 degrees")
        print("Rotated shape:", self.rotated_180.shape)

        self.display_result(self.rotated_180)

        self.status_label.configure(
            text="Rotated 180 degrees.",
            text_color=SUCCESS
        )

    # =========================================================================
    # 6. PLOT IMAGES WITH MATPLOTLIB (plt.imshow)
    # =========================================================================

    def show_matplotlib(self):
        if not self.check_image():
            return

        img = self.processed_image

        plt.figure(figsize=(5, 4))

        if len(img.shape) == 2:
            # Grayscale and binary images need cmap="gray"
            plt.imshow(img, cmap="gray")
        else:
            # Matplotlib expects RGB, not BGR
            img_rgb = cv2.cvtColor(
                img,
                cv2.COLOR_BGR2RGB
            )

            plt.imshow(img_rgb)

        plt.title("Processed Image")
        plt.axis("off")
        plt.show()

    # =========================================================================
    # 7. STUDENT PRACTICE TASKS
    # =========================================================================

    def practice_threshold(self):
        if not self.check_image():
            return

        gray = cv2.cvtColor(
            self.img,
            cv2.COLOR_BGR2GRAY
        )

        # Task 1: Threshold value = 100
        threshold_value = 100
        max_value = 255

        _, binary_100 = cv2.threshold(
            gray,
            threshold_value,
            max_value,
            cv2.THRESH_BINARY
        )

        self.binary = binary_100

        print("\n=== Student Practice: Threshold 100 ===")
        print("Binary shape:", binary_100.shape)

        self.display_result(binary_100)

        self.status_label.configure(
            text="Student practice: Threshold = 100.",
            text_color=SUCCESS
        )

    def practice_resize(self):
        if not self.check_image():
            return

        # Task 2: Resize to (150, 150)
        new_size = (150, 150)

        task_resized = cv2.resize(
            self.img,
            new_size
        )

        print("\n=== Student Practice: Resize ===")
        print("task_resized.shape:", task_resized.shape)

        self.resized = task_resized

        self.display_result(task_resized)

        self.status_label.configure(
            text="Student practice: Resize to 150 x 150.",
            text_color=SUCCESS
        )

    # =========================================================================
    # Reset image to the original version
    # =========================================================================

    def reset_image(self):
        if not self.check_image():
            return

        self.display_result(
            self.original_image.copy()
        )

        self.status_label.configure(
            text="Original image restored.",
            text_color=SUCCESS
        )