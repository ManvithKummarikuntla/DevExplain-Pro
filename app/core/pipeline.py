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

from app.parsers.json_html_parser import parse_structured_logs
from app.parsers.dependency_detector import detect_dependency_issue


NO_ERROR_KEYWORDS = [
    "error", "failed", "exception", "traceback", "fatal",
    "panic", "unable", "segfault", "crash", "timed out",
]


def is_plain_command(text: str) -> bool:
    common_cmd = ["docker", "kubectl", "pip", "npm", "node", "pytest", "aws", "az", "gcloud"]
    t = text.strip().lower()
    return any(t.startswith(c) for c in common_cmd)


def run_full_analysis(log_text: str) -> str:
    log_text = (log_text or "").strip()

    # -------------------------
    # Command handling first
    # -------------------------
    if is_plain_command(log_text):
        return f"""
🔍 Command Detected  
This appears to be a CLI command, not an error log.

📘 Command:
{log_text}

ℹ If this command failed, please paste the full error output.
"""

    # -------------------------
    # Structured data handler
    # -------------------------
    structured = parse_structured_logs(log_text)
    if structured:
        log_text = structured  # Replace with extracted plain text

    # -------------------------
    # Dependency metadata issues
    # -------------------------
    dep_issue = detect_dependency_issue(log_text)

    if dep_issue:
        return f"""
🔍 Dependency Resolution Error Detected

📌 Issue Type:
{dep_issue}

🧠 This is a dependency metadata problem.

🛠 Suggested Fixes:
  • Verify version numbers in requirements/package.json.
  • Ensure package name has no typos.
  • Clean caches:
      pip: pip cache purge
      npm: npm cache clean --force
      yarn: yarn cache clean
      pnpm: pnpm store prune
  • Remove lockfiles & reinstall:
      rm -rf node_modules package-lock.json
      npm install
  • Ensure Python/Node version supports the dependency.

🧾 Log Preview:
{log_text[:400]}
"""

    # -------------------------
    # No error signature?
    # -------------------------
    lower = log_text.lower()
    if not any(k in lower for k in NO_ERROR_KEYWORDS):
        return f"""
ℹ No obvious error signatures detected.

Input snippet:
{log_text[:200]}

If you expect a failure, please include:
  • stacktrace
  • error lines
  • CI/CD failure section
"""

    # -------------------------
    # Security preprocessing
    # -------------------------
    cleaned = sanitize_log(log_text)
    redacted_result = redact_secrets(cleaned)
    safe_log = redacted_result["safe_text"]

    policy_result = evaluate_policies(safe_log)
    safe_log = policy_result.get("safe_text", safe_log)
    policy_issues = policy_result.get("policy_issues", [])

    # -------------------------
    # RULES → ML → DL
    # -------------------------
    rule_label = detect_error_by_rules(safe_log)
    ml_label, ml_conf = classify_error(safe_log)
    dl_label, dl_conf = classify_incident_deep(safe_log)

    # Fusion
    candidates = []
    if rule_label: candidates.append(("RULE", rule_label, 1.0))
    if ml_label:   candidates.append(("ML", ml_label, ml_conf))
    if dl_label:   candidates.append(("DL", dl_label, dl_conf))

    candidates.sort(key=lambda x: x[2], reverse=True)
    final_label = candidates[0][1] if candidates else "Unknown"

    # -------------------------
    # Analyzer
    # -------------------------
    analysis = analyze_issue(safe_log, final_label)

    # -------------------------
    # Fixer
    # -------------------------
    fixes = suggest_fix(safe_log, final_label, analysis)
    sandbox_results = validate_fix_commands(fixes)

    # -------------------------
    # Reviewer
    # -------------------------
    review = review_fix(safe_log, final_label, analysis, fixes)

    return f"""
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
{chr(10).join("  • " + p for p in policy_issues) if policy_issues else "  • No security issues detected."}

🛡 Sandbox Validation:
{chr(10).join("  " + x for x in sandbox_results)}

🧪 Reviewer Summary:
  • Risk level: {review['risk_level']}
  • Coverage: {review['coverage_comment']}
  • Safety: {review['safety_comment']}

🧾 Log Preview:
{safe_log[:600]}
"""
