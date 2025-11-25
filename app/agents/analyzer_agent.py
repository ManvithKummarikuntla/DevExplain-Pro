# app/agents/analyzer_agent.py
"""
Analyzer Agent
--------------
Reads the cleaned log and extracts:
 - Findings (what the log indicates)
 - Pipeline stage (build/test/deploy/unknown)
 - Additional signal keywords (used by Fixer Agent)

This agent is rule-based so that even if ML/DL models fail,
we ALWAYS have a deterministic analysis layer.
"""

import re


def analyze_issue(log_text: str, label: str):
    # Ensure log_text is always a string
    if not isinstance(log_text, str):
        log_text = str(log_text)

    findings = []
    text = log_text.lower()


    # ------------------------------------------
    # 1. Pattern-based Findings
    # ------------------------------------------

    if "docker" in text:
        findings.append("Docker-related failure detected.")

    if "docker daemon" in text or "docker.sock" in text:
        findings.append("Docker daemon connectivity issue.")

    if "permission denied" in text:
        findings.append("Permission issue detected.")

    if "timeout" in text or "timed out" in text:
        findings.append("Timeout or slow job detected.")

    if "yaml" in text or "mapping values" in text:
        findings.append("YAML formatting or indentation issue.")

    if "npm err" in text or "node" in text:
        findings.append("NPM or Node.js dependency problem.")

    if "cannot connect" in text or "connection refused" in text:
        findings.append("Network or connectivity failure.")

    if "failed to solve" in text:
        findings.append("Docker build layer failed to execute.")

    if "no space left" in text:
        findings.append("Agent disk is full (storage exhausted).")

    if "invalid" in text or "unexpected" in text:
        findings.append("Unexpected or invalid configuration detected.")

    # If ML label detected a type, include it in findings
    if label:
        findings.append(f"ML/DL classification suggests: {label}")

    # ------------------------------------------
    # 2. Stage Detection (very important)
    # ------------------------------------------

    if "build" in text or "docker build" in text:
        stage = "build"
    elif "test" in text or "pytest" in text or "assert" in text:
        stage = "test"
    elif "deploy" in text or "kubectl" in text or "helm" in text:
        stage = "deploy"
    else:
        stage = "unknown"

    # ------------------------------------------
    # 3. Output Structure
    # ------------------------------------------

    return {
        "findings": findings,
        "stage": stage,
    }
