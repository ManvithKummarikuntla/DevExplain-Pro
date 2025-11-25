# app/security/sanitizer.py
"""
Sanitizer — Cleans raw CI/CD logs before any processing.
Protects all agents and ML/DL models from:
- ANSI escape sequences
- Terminal noise
- Prompt injection attempts
- Extremely long logs
"""

import re
from app.config.settings import MAX_LOG_CHARS_FOR_LLM


# ---------------------------------------------------------
# Remove ANSI/terminal codes
# ---------------------------------------------------------
ANSI_ESCAPE = re.compile(r"""
    \x1B    # ESC
    (?:     # 7-bit C1 Fe (except CSI)
        [@-Z\\-_]
    |
        \[  # CSI
        [0-?]*  # Parameter bytes
        [ -/]*  # Intermediate bytes
        [@-~]   # Final byte
    )
""", re.VERBOSE)


def remove_ansi(text: str) -> str:
    return ANSI_ESCAPE.sub("", text)


# ---------------------------------------------------------
# Remove control characters
# ---------------------------------------------------------
def remove_control_chars(text: str) -> str:
    return re.sub(r"[\x00-\x1F\x7F]", "", text)


# ---------------------------------------------------------
# Basic prompt-injection prevention
# ---------------------------------------------------------
def strip_prompt_injection(text: str) -> str:
    injection_patterns = [
        r"(?i)ignore previous instructions",
        r"(?i)system:",
        r"(?i)assistant:",
        r"(?i)user:"
    ]
    for pat in injection_patterns:
        text = re.sub(pat, "", text)
    return text


# ---------------------------------------------------------
# Normalizer
# ---------------------------------------------------------
def normalize_whitespace(text: str) -> str:
    text = text.replace("\t", "    ")
    text = re.sub(r" +", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


# ---------------------------------------------------------
# MASTER sanitizing function
# ---------------------------------------------------------
def sanitize_log(text: str) -> str:
    if not text:
        return ""

    clean = text

    # Remove ANSI sequences
    clean = remove_ansi(clean)

    # Control chars
    clean = remove_control_chars(clean)

    # Prevent prompt injection
    clean = strip_prompt_injection(clean)

    # Normalize whitespace
    clean = normalize_whitespace(clean)

    # Hard-limit size (safety)
    if len(clean) > MAX_LOG_CHARS_FOR_LLM:
        clean = clean[:MAX_LOG_CHARS_FOR_LLM] + "\n... (trimmed)"

    return clean
