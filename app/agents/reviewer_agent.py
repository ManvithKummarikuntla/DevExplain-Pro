# app/agents/reviewer_agent.py
"""
Reviewer Agent
--------------
Provides:
  • Risk level assessment
  • Coverage quality
  • Safety commentary
  • Cross-checking fixes with label & analyzer findings

This is the "QA layer" of DevExplain Pro.
"""

def review_fix(log_text: str, label: str, analysis: dict, fixes: list[str]):
    text = log_text.lower()

    findings = analysis.get("findings", [])
    stage = analysis.get("stage", "unknown")

    # -------------------------------------
    # 1. RISK LEVEL ESTIMATION
    # -------------------------------------
    risk = "low"

    # Dangerous signals raise risk level
    if "permission denied" in text:
        risk = "medium"
    if "failed" in text and "docker" in text:
        risk = "medium"
    if "fatal" in text or "panic" in text:
        risk = "high"
    if "unauthorized" in text or "forbidden" in text:
        risk = "high"

    # -------------------------------------
    # 2. COVERAGE COMMENT
    # -------------------------------------
    coverage = ""

    if label in ["DockerBuildError", "DockerDaemonError"]:
        if any("docker" in f.lower() for f in findings):
            coverage = "The fixes correctly address Docker-related issues."
        else:
            coverage = "Fixes do not fully align with detected Docker signals."

    elif label == "YAMLSyntaxError":
        if any("yaml" in f.lower() for f in findings):
            coverage = "Fixes target YAML formatting/indentation correctly."
        else:
            coverage = "Fixes may be incomplete; YAML patterns missing."

    elif label == "DependencyError":
        if any("npm" in f.lower() or "dependency" in f.lower() for f in findings):
            coverage = "Fixes correctly focus on dependency issues."
        else:
            coverage = "Fixes partially relevant but could be sharper."

    else:
        coverage = "General fixes applied due to uncertain classification."

    # -------------------------------------
    # 3. SAFETY COMMENT
    # -------------------------------------
    safety = "No unsafe commands detected."

    # If any fix suggests sudo or rm commands, mark concern (sandbox still blocks)
    if any("sudo" in f.lower() for f in fixes):
        safety = "Some suggestions involve elevated privileges; review carefully."

    if any("rm -rf" in f.lower() for f in fixes):
        safety = "Potentially destructive commands detected; caution required."

    # -------------------------------------
    # OUTPUT STRUCTURE
    # -------------------------------------
    return {
        "risk_level": risk,
        "coverage_comment": coverage,
        "safety_comment": safety
    }
