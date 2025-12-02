# app/agents/analyzer_agent.py
"""
Analyzer Agent
Extracts findings + pipeline stage for better fix generation.
"""

import re

def analyze_issue(log_text: str, label: str):
    if not isinstance(log_text, str):
        log_text = str(log_text)

    findings = []
    t = log_text.lower()

    # Docker
    if "docker" in t:
        findings.append("Docker-related failure detected.")

    if "docker daemon" in t or "docker.sock" in t:
        findings.append("Docker daemon connectivity issue.")

    if "failed to start container" in t or "container failed" in t:
        findings.append("Container start failure detected.")

    if "failed to solve" in t:
        findings.append("Docker build layer failed to execute.")

    if "no space left" in t:
        findings.append("Agent disk is full.")

    # YAML
    if "yaml" in t or "mapping values" in t:
        findings.append("YAML formatting or indentation issue.")

    # NPM/Node
    if "npm err" in t or "node" in t:
        findings.append("NPM or Node.js dependency problem.")

    # Network
    if "connection refused" in t or "cannot connect" in t:
        findings.append("Network or connectivity failure.")

    # Permission
    if "permission denied" in t:
        findings.append("Permission issue detected.")

    # ML/DL label
    if label:
        findings.append(f"ML/DL classification suggests: {label}")

    # Pipeline stage detection
    if "docker build" in t or "build" in t:
        stage = "build"
    elif "pytest" in t or "test" in t:
        stage = "test"
    elif "kubectl" in t or "deploy" in t or "helm" in t:
        stage = "deploy"
    else:
        stage = "unknown"

    return {
        "findings": findings,
        "stage": stage,
    }
