# app/core/command_parser.py
"""
Command Extraction Engine
Detects CLI commands inside ANY text:
    • sentences
    • instructions
    • mixed logs
    • Run: docker build
    • `kubectl get pods`
"""

import re

CLI_PREFIXES = [
    "docker", "kubectl", "helm", "npm", "yarn", "pnpm", "node",
    "pip", "pip3", "python", "python3", "pytest",
    "git", "aws", "az", "gcloud", "terraform",
    "ansible", "make", "mvn", "gradle",
    "java", "javac", "gcc", "clang", "go", "cargo", "dotnet",
    "composer", "php", "./"
]

PREFIX_HINTS = [
    "run:", "execute:", "command:", "cmd:", "try this:", "use:",
    "apply:", "next:", "solution:", "fix:", "perform:"
]

BACKTICK_RE = re.compile(r"`([^`]+)`")


def extract_command(text: str):
    if not text:
        return None

    t = text.strip()
    lower = t.lower()

    # 1 — Backtick commands → `kubectl get pods`
    m = BACKTICK_RE.search(t)
    if m:
        cmd = m.group(1).strip()
        if any(cmd.startswith(p) for p in CLI_PREFIXES):
            return cmd

    # 2 — Prefixed commands
    for p in PREFIX_HINTS:
        if lower.startswith(p):
            return t.split(":", 1)[-1].strip()

    # 3 — Any CLI command found inside text
    tokens = t.split()
    for i, tok in enumerate(tokens):
        if any(tok.lower().startswith(p) for p in CLI_PREFIXES):
            return " ".join(tokens[i:])

    return None
