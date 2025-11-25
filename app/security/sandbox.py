# app/security/sandbox.py
"""
Sandbox — Validates suggested fix steps and blocks unsafe ones.

Goal:
- Ensure DevExplain Pro NEVER outputs destructive commands.
- Protect systems, developers, and CI agents.
- Works for both ML/DL fixes and LLM-generated fixes.
"""

import re


# -----------------------------
# UNSAFE COMMAND PATTERNS
# -----------------------------
UNSAFE = [
    r"rm\s+-rf",                 # delete everything
    r"mkfs\.",                   # format disk
    r"dd\s+if=",                 # raw disk overwrite
    r"sudo\s+rm",                # forced deletion
    r"sudo\s+mkfs",              # formatting disk
    r"sudo\s+systemctl\s+stop",  # stopping critical services
    r"drop\s+database",          # SQL destruction
    r"shutdown\b",
    r"reboot\b",
]


def validate_fix_commands(fixes: list[str]) -> list[str]:
    """
    Input: list of fix suggestions
    Output: list of messages indicating SAFE or UNSAFE
    """
    results = []

    for fix in fixes:
        is_unsafe = False

        for pat in UNSAFE:
            if re.search(pat, fix, flags=re.IGNORECASE):
                results.append(f"❌ UNSAFE: '{fix}'")
                is_unsafe = True
                break

        if not is_unsafe:
            results.append(f"✅ Safe: '{fix}'")

    return results
