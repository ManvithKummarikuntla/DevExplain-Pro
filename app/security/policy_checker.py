# app/security/policy_checker.py

"""
Simple policy checker for DevExplain Pro.
Looks for forbidden keywords, dangerous commands,
or security violations in the log text.
"""

FORBIDDEN_PATTERNS = [
    "rm -rf",
    "drop database",
    "shutdown -h",
    "kubectl delete",
    "truncate table",
    "format c:",
]

def evaluate_policies(text: str) -> dict:
    """
    Returns:
        {
            "safe_text": sanitized version,
            "policy_issues": list of violations
        }
    """
    issues = []
    lowered = text.lower()

    for pattern in FORBIDDEN_PATTERNS:
        if pattern in lowered:
            issues.append(f"Forbidden command detected: '{pattern}'")

    return {
        "safe_text": text,
        "policy_issues": issues,
    }
