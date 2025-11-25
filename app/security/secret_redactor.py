"""
Secret Redactor — removes sensitive credentials before logs
reach any ML/DL/LLM pipeline.
"""

import re

SECRET_PATTERNS = {
    "API Key": r"(?i)(api[_-]?key\s*[:=]\s*)([A-Za-z0-9_\-]{8,})",
    "Token": r"(?i)(token\s*[:=]\s*)([A-Za-z0-9_\-]{8,})",
    "Password": r"(?i)(password\s*[:=]\s*)([^\s]+)",
    "Bearer": r"(?i)(bearer\s+)([A-Za-z0-9\._\-]{10,})",
    "AWS Key": r"(?i)(aws[_-]?access[_-]?key[_-]?id\s*[:=]\s*)(AKIA[0-9A-Z]{12,})",
    "AWS Secret": r"(?i)(aws[_-]?secret[_-]?access[_-]?key\s*[:=]\s*)([A-Za-z0-9/+=]{20,})",
    "Private Key": r"(?i)(-----BEGIN .*? PRIVATE KEY-----)([\s\S]+?)(-----END .*? PRIVATE KEY-----)",
    "Email": r"([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})",
}

def redact_secrets(text: str) -> dict:
    """
    Returns dict:
    {
        "safe_text": redacted_string,
        "issues": [list of redaction notes]
    }
    """
    if not isinstance(text, str):
        text = str(text)

    issues = []
    redacted_text = text

    for label, pattern in SECRET_PATTERNS.items():
        matches = re.findall(pattern, redacted_text)
        if matches:
            issues.append(f"Redacted {label} ({len(matches)} match(es))")
            redacted_text = re.sub(pattern, r"\1*****", redacted_text)

    return {
        "safe_text": redacted_text,
        "issues": issues
    }
