# app/core/input_classifier.py

from app.core.command_parser import extract_command


ERROR_KEYWORDS = [
    "error", "failed", "exception", "traceback", "fatal",
    "panic", "unable", "segfault", "crash", "timed out",
    "denied", "unauthorized", "forbidden", "cannot",
    "module not found", "no module named", "dependency", "npm err",
    "cannot find module", "core dumped", "syntaxerror", "valueerror",
    "typeerror", "referenceerror"
]


def classify_input_type(text: str) -> str:
    t = (text or "").strip()
    lower = t.lower()

    if not t:
        return "junk"

    # COMMAND DETECTION FIRST (super rule)
    if extract_command(t):
        return "command"

    # ERROR DETECTION
    if any(k in lower for k in ERROR_KEYWORDS):
        return "error"

    # NO SIGNALS → junk/log/info
    return "info"
