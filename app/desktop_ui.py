# app/desktop_ui.py

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import subprocess
import webbrowser

# Splash imports
from app.ui.splash_loader import SplashScreen, preload_heavy_components


# -------------------------------------------------------------------
# LAZY IMPORTS (do not block UI)
# -------------------------------------------------------------------
def lazy_imports():
    global run_full_analysis, USE_LOCAL_LLM, set_llm_mode, evaluate_policies

    from app.core.pipeline import run_full_analysis
    from app.config.settings import USE_LOCAL_LLM, set_llm_mode
    from app.security.policy_checker import evaluate_policies


# -------------------------------------------------------------------
# ANALYSIS
# -------------------------------------------------------------------
def analyze_logs(input_box, output_box):
    text = input_box.get("1.0", tk.END).strip()

    if not text:
        messagebox.showinfo("DevExplain Pro", "Please paste CI/CD logs.")
        return

    lazy_imports()

    def worker():
        try:
            result = run_full_analysis(text)
        except Exception as e:
            result = f"❌ Error occurred: {e!r}"

        output_box.config(state="normal")
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, result)
        output_box.config(state="disabled")

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, "⏳ Analyzing logs...\n")
    output_box.config(state="disabled")

    threading.Thread(target=worker, daemon=True).start()


# -------------------------------------------------------------------
# OLLAMA CONTROLS
# -------------------------------------------------------------------
def toggle_ollama(var, label):
    lazy_imports()

    set_llm_mode(bool(var.get()))
    label.config(
        text="Ollama mode: ON (Local LLM active)" if var.get()
        else "Ollama mode: OFF (Pure Offline Mode)"
    )


def check_ollama():
    try:
        cp = subprocess.run(
            ["ollama", "--version"],
            capture_output=True, text=True, timeout=5
        )
        if cp.returncode == 0:
            messagebox.showinfo("Ollama Installed", cp.stdout)
            return
    except:
        pass

    if messagebox.askyesno("Ollama Missing", "Install Ollama?"):
        webbrowser.open("https://ollama.com/download")


# -------------------------------------------------------------------
# OLD UI (exact same layout you liked)
# -------------------------------------------------------------------
def build_ui(root):
    root.title("DevExplain Pro – Offline CI/CD Debugger")
    root.geometry("1000x700")

    main = ttk.Frame(root, padding=12)
    main.pack(fill="both", expand=True)

    ttk.Label(main, text="Paste CI/CD Logs:", font=("Segoe UI", 11)).pack(anchor="w")

    input_box = tk.Text(main, height=10, wrap="word")
    input_box.pack(fill="x", pady=5)

    controls = ttk.Frame(main)
    controls.pack(fill="x", pady=5)

    output_box = tk.Text(main, height=20, wrap="word", state="disabled")

    ttk.Button(
        controls, text="Analyze Logs",
        command=lambda: analyze_logs(input_box, output_box)
    ).pack(side="left", padx=5)

    llm_var = tk.BooleanVar(value=False)

    llm_label = ttk.Label(main, text="Ollama mode: OFF (Pure Offline Mode)")

    ttk.Checkbutton(
        controls, text="Use Local LLM", variable=llm_var,
        command=lambda: toggle_ollama(llm_var, llm_label)
    ).pack(side="left", padx=5)

    ttk.Button(
        controls, text="Check Ollama", command=check_ollama
    ).pack(side="left", padx=5)

    llm_label.pack(anchor="w", pady=4)

    ttk.Label(main, text="Analysis Output:", font=("Segoe UI", 11)).pack(anchor="w")
    output_box.pack(fill="both", expand=True)

    return root


# -------------------------------------------------------------------
# FINAL: SPLASH → LOAD MODELS → SHOW MAIN UI
# -------------------------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()  # Hide main UI initially

    # Create splash as separate window
    splash = SplashScreen(tk.Toplevel())

    def loader():
        preload_heavy_components(splash.update_status)
        splash.close()

        # Show main UI
        root.deiconify()
        build_ui(root)

    threading.Thread(target=loader, daemon=True).start()

    root.mainloop()
