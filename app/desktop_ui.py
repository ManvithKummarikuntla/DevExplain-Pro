# app/desktop_ui.py

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import subprocess
import webbrowser

from app.core.pipeline import run_full_analysis
from app.config import settings
from app.security.policy_checker import evaluate_policies


def analyze_logs(input_widget, output_widget):
    """Runs the DevExplain pipeline in a background thread."""
    text = input_widget.get("1.0", tk.END).strip()
    if not text:
        messagebox.showinfo("DevExplain Pro", "Please paste CI/CD logs.")
        return

    def worker():
        try:
            result = run_full_analysis(text)
        except Exception as e:
            result = f"❌ An error occurred while analyzing logs:\n{e!r}"

        output_widget.config(state="normal")
        output_widget.delete("1.0", tk.END)
        output_widget.insert(tk.END, result)
        output_widget.config(state="disabled")

    output_widget.config(state="normal")
    output_widget.delete("1.0", tk.END)
    output_widget.insert(tk.END, "⏳ Analyzing logs, please wait...\n")
    output_widget.config(state="disabled")

    t = threading.Thread(target=worker, daemon=True)
    t.start()


def toggle_ollama(var, label):
    """Switch between Offline ML/DL mode and Local LLM mode."""
    use_llm = bool(var.get())
    set_llm_mode(use_llm)

    if use_llm:
        label.config(text="Ollama mode: ON (Local LLM active)")
    else:
        label.config(text="Ollama mode: OFF (Pure Offline Mode)")


def check_ollama():
    """Check if 'ollama' CLI is installed."""
    try:
        completed = subprocess.run(
            ["ollama", "--version"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if completed.returncode == 0:
            messagebox.showinfo("Ollama", f"Ollama is installed:\n\n{completed.stdout}")
        else:
            raise RuntimeError()
    except Exception:
        resp = messagebox.askyesno(
            "Ollama Not Found",
            "Ollama is not installed.\nOpen download page?"
        )
        if resp:
            webbrowser.open("https://ollama.com/download")


def build_ui():
    root = tk.Tk()
    root.title("DevExplain Pro – Offline CI/CD Assistant")
    root.geometry("1000x700")

    main = ttk.Frame(root, padding=10)
    main.pack(fill="both", expand=True)

    # INPUT BOX
    ttk.Label(main, text="Paste CI/CD logs:").pack(anchor="w")
    input_text = tk.Text(main, height=12, wrap="word")
    input_text.pack(fill="x", pady=5)

    # CONTROLS FRAME
    controls = ttk.Frame(main)
    controls.pack(fill="x", pady=5)

    output_text = tk.Text(main, height=20, wrap="word", state="disabled")

    ttk.Button(
        controls,
        text="Analyze Logs",
        command=lambda: analyze_logs(input_text, output_text)
    ).pack(side="left", padx=5)

    # OLLAMA CHECKBOX
    llm_var = tk.BooleanVar(value=False)
    ttk.Checkbutton(
        controls,
        text="Use Local LLM (Ollama)",
        variable=llm_var,
        command=lambda: toggle_ollama(llm_var, llm_status),
    ).pack(side="left", padx=5)

    ttk.Button(
        controls,
        text="Check Ollama",
        command=check_ollama
    ).pack(side="left", padx=5)

    # STATUS LABEL
    llm_status = ttk.Label(main, text="Ollama mode: OFF (Pure Offline Mode)")
    llm_status.pack(anchor="w", pady=5)

    # OUTPUT
    ttk.Label(main, text="Analysis Output:").pack(anchor="w")
    output_text.pack(fill="both", expand=True)

    return root


if __name__ == "__main__":
    app = build_ui()
    app.mainloop()
