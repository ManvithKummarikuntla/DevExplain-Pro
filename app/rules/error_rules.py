import re

# RULE PATTERNS → Always return string ONLY
RULE_PATTERNS = [
    (r"docker build|failed to solve|no space left", "DockerBuildError"),
    (r"docker daemon|docker.sock|cannot connect to docker", "DockerDaemonError"),
    (r"yaml|yml|mapping values|scannererror|parsererror", "YamlSyntaxError"),
    (r"permission denied|unauthorized|forbidden|auth", "AuthError"),
    (r"timeout|timed out|deadline exceeded|took too long", "TimeoutError"),
    (r"npm err|node|package.json|registry", "DependencyError"),
]

def detect_error_by_rules(log_text: str):
    """Return ONLY a label string, never a tuple."""
    if not isinstance(log_text, str):
        log_text = str(log_text)

    text = log_text.lower()

    for pattern, label in RULE_PATTERNS:
        if re.search(pattern, text):
            return label  # <── FIX: return ONLY the string

    return None  # No rule match
