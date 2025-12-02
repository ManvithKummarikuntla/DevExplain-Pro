import time
import os
import sys
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk


# =========================================================
# RESOURCE PATH FUNCTION (IMPORTANT FOR EXE)
# =========================================================
def resource_path(relative_path):
    """
    Get absolute path to resource, works for dev and PyInstaller EXE.
    """
    try:
        # When running in EXE mode
        base_path = sys._MEIPASS
    except Exception:
        # When running normally from Python
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


# =========================================================
# SPLASH SCREEN CLASS
# =========================================================
class SplashScreen:
    def __init__(self, window):
        self.root = window
        self.root.overrideredirect(True)

        # -----------------------------------------
        # Load splash logo using EXE-safe path
        # -----------------------------------------
        logo_path = resource_path("app/assets/splash_logo.png")
        img = Image.open(logo_path)
        img = img.resize((350, 350), Image.LANCZOS)
        self.logo = ImageTk.PhotoImage(img)

        # -----------------------------------------
        # Window size (balanced)
        # -----------------------------------------
        w, h = 400, 480
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw - w) // 2
        y = (sh - h) // 2
        self.root.geometry(f"{w}x{h}+{x}+{y}")

        # -----------------------------------------
        # Background frame
        # -----------------------------------------
        frame = tk.Frame(self.root, bg="white")
        frame.pack(fill="both", expand=True)

        # -----------------------------------------
        # Centered Logo
        # -----------------------------------------
        logo_lbl = tk.Label(frame, image=self.logo, bg="white")
        logo_lbl.pack(pady=(25, 10))

        # -----------------------------------------
        # Main loading text
        # -----------------------------------------
        self.title = tk.Label(
            frame,
            text="Loading DevExplain Pro...",
            font=("Segoe UI", 13, "bold"),
            bg="white",
            fg="#444"
        )
        self.title.pack(pady=(5, 10))

        # -----------------------------------------
        # Progress bar
        # -----------------------------------------
        self.pb = ttk.Progressbar(frame, mode="indeterminate", length=260)
        self.pb.pack(pady=(5, 5))
        self.pb.start(15)

        # -----------------------------------------
        # Status text (updates dynamically)
        # -----------------------------------------
        self.status = tk.Label(
            frame,
            text="Initializing...",
            font=("Segoe UI", 10),
            bg="white",
            fg="#555"
        )
        self.status.pack()

    def update_status(self, text):
        """Update loading status message."""
        self.status.config(text=text)
        self.root.update_idletasks()

    def close(self):
        """Safely close the splash screen."""
        try:
            self.root.destroy()
        except:
            pass


# =========================================================
# HEAVY LOADING LOGIC
# =========================================================
def preload_heavy_components(update_fn):
    """
    Load ML models, TF, LLM settings,
    and update splash text dynamically.
    """
    try:
        update_fn("Importing TensorFlow...")
        import tensorflow as tf

        update_fn("Loading ML classifier...")
        from app.dl_models.ml_error_classifier import load_ml_components
        load_ml_components()

        update_fn("Loading Deep Learning model...")
        from app.dl_models.deep_incident_classifier import load_lstm_components
        load_lstm_components()

        update_fn("Preparing UI...")
        time.sleep(0.5)

    except Exception as e:
        print("🔥 ERROR DURING PRELOAD:", e)
        raise
