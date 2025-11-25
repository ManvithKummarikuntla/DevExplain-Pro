# app/agents/fixer_agent.py
"""
Fixer Agent
-----------
Generates actionable fix suggestions using:
  • Rule-based suggestions (taxonomy)
  • Analyzer findings (context-aware)
  • Optional local LLM (Ollama)
  • Safe fallback logic
"""

from app.config.settings import USE_LOCAL_LLM
from app.agents.ollama_client import call_ollama
from app.rules.fix_rules import RULE_FIXES


def suggest_fix(log_text: str, label: str, analysis: dict):
    if not isinstance(log_text, str):
        log_text = str(log_text)
    fixes = []

    # ---------------------------------------------------
    # 1. RULE-BASED FIXES (taxonomy driven)
    # ---------------------------------------------------
    rule_based = RULE_FIXES.get(label, [])
    fixes.extend(rule_based)

    # ---------------------------------------------------
    # 2. ANALYZER FINDINGS (context-aware improvements)
    # ---------------------------------------------------

    findings = analysis.get("findings", [])
    stage = analysis.get("stage", "unknown")

    # Context: Docker daemon down
    if any("daemon" in f.lower() for f in findings):
        fixes.append("Ensure Docker daemon is running: `systemctl status docker` or Docker Desktop ON.")

    # Context: Disk full
    if any("disk" in f.lower() or "space" in f.lower() for f in findings):
        fixes.append("Free up disk space using `docker system prune -af` or clean CI workspace.")

    # Context: YAML issue
    if any("yaml" in f.lower() for f in findings):
        fixes.append("Validate YAML file using `yamllint` and fix indentation levels.")

    # Context: Network errors
    if any("connect" in f.lower() or "network" in f.lower() for f in findings):
        fixes.append("Check proxy, VPN, or firewall rules that might block connections.")

    # Context: NPM-related failure
    if any("npm" in f.lower() for f in findings):
        fixes.append("Clear NPM cache using `npm cache clean --force`.")

    # Pipeline stage-specific
    if stage == "build":
        fixes.append("Enable verbose Docker build logs using `--progress=plain` for analysis.")

    if stage == "test":
        fixes.append("Re-run failed tests locally to reproduce and isolate the issue.")

    if stage == "deploy":
        fixes.append("Check cluster context and kubeconfig: `kubectl config view`.")

    # ---------------------------------------------------
    # 3. OPTIONAL LOCAL LLM (Ollama)
    # ---------------------------------------------------
    if USE_LOCAL_LLM:
        llm_fix = call_ollama(log_text, label, stage)
        if llm_fix:
            fixes.append(llm_fix)

    # ---------------------------------------------------
    # 4. FAIL-SAFE FALLBACK
    # ---------------------------------------------------
    if not fixes:
        fixes.append("Review the error log carefully to identify the failing component.")

    return fixes
