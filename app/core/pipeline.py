# app/core/pipeline.py

from app.security.sanitizer import sanitize_log
from app.security.secret_redactor import redact_secrets
from app.security.policy_checker import evaluate_policies
from app.security.sandbox import validate_fix_commands

from app.rules.error_rules import detect_error_by_rules
from app.dl_models.ml_error_classifier import classify_error
from app.dl_models.deep_incident_classifier import classify_incident_deep

from app.agents.analyzer_agent import analyze_issue
from app.agents.fixer_agent import suggest_fix
from app.agents.reviewer_agent import review_fix

def run_full_analysis(log_text: str) -> str:
    log_text = (log_text or "").strip()
    if not log_text:
        return "Please paste some logs to analyze."

    # --------------------------------------
    # 0. Security Pre-processing
    # --------------------------------------
    cleaned = sanitize_log(log_text)
    redacted_result = redact_secrets(cleaned)
    redacted = redacted_result["safe_text"]
    redact_issues = redacted_result["issues"]

    policy_result = evaluate_policies(redacted)
    safe_log = policy_result["safe_text"]
    policy_issues = policy_result["policy_issues"]

    policy_issues = policy_result.get("policy_issues", [])
    safe_log = policy_result.get("safe_text", redacted)

    # --------------------------------------
    # 1. RULE-BASED DETECTION
    # --------------------------------------
    rule_label = detect_error_by_rules(safe_log)   # FIXED HERE

    # --------------------------------------
    # 2. ML & Deep Learning Predictions
    # --------------------------------------
    ml_label, ml_conf = classify_error(safe_log)
    dl_label, dl_conf = classify_incident_deep(safe_log)

    # ------------------------------------------
    # 4. FUSION LAYER
    # ------------------------------------------
    candidates = []
    if rule_label:
        candidates.append(("RULE", rule_label, 1.00))
    if dl_label:
        candidates.append(("DL", dl_label, dl_conf))
    if ml_label:
        candidates.append(("ML", ml_label, ml_conf))

    candidates.sort(key=lambda x: x[2], reverse=True)
    final_label = candidates[0][1] if candidates else "Unknown"

    # ------------------------------------------
    # 5. ANALYZER
    # ------------------------------------------
    analysis = analyze_issue(safe_log, final_label)

    # ------------------------------------------
    # 6. FIXER AGENT
    # ------------------------------------------
    fixes = suggest_fix(safe_log, final_label, analysis)
    sandbox_results = validate_fix_commands(fixes)

    # ------------------------------------------
    # 7. REVIEWER
    # ------------------------------------------
    review = review_fix(
        log_text=safe_log,
        label=final_label,
        analysis=analysis,
        fixes=fixes
    )

    # ------------------------------------------
    # 8. OUTPUT
    # ------------------------------------------
    result = f"""
🔍 DevExplain Pro – Analysis

🚦 Final interpreted error type: **{final_label}**

🧠 ML prediction: {ml_label} ({ml_conf:.2%})  
🤖 DL prediction: {dl_label} ({dl_conf:.2%})  

📌 Key Findings:
{chr(10).join("  • " + f for f in analysis["findings"])}

🧱 Likely pipeline stage: **{analysis['stage']}**

🛠 Suggested Fix Steps:
{chr(10).join("  • " + f for f in fixes)}

🔒 Security Review:
{chr(10).join("  • " + issue for issue in policy_issues) if policy_issues else "  • No security issues detected."}

🛡 Sandbox Validation:
{chr(10).join("  " + s for s in sandbox_results)}

🧾 Log Preview:
{safe_log[:600]}
"""
    return result
