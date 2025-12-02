# app/agents/fixer_agent.py
"""
Fixer Agent (FINAL)
Adds:
  • Rule-based fixes
  • Dependency metadata fixes
  • Context-aware fixes
  • Optional LLM fixes
"""

from app.config.settings import USE_LOCAL_LLM
from app.agents.ollama_client import call_ollama
from app.rules.fix_rules import RULE_FIXES


def suggest_fix(log_text: str, label: str, analysis: dict):
    if not isinstance(log_text, str):
        log_text = str(log_text)

    fixes = []
    lower = log_text.lower()

    # -------------------------
    # 1. RULE FIXES
    # -------------------------
    fixes.extend(RULE_FIXES.get(label, []))

    # -------------------------
    # 2. MISSING MODULE FIXES
    # -------------------------
    if "no module named" in lower:
        module = lower.split("no module named")[-1].strip()
        fixes.append(f"Install missing Python module:\n  pip install {module}")

    if "cannot find module" in lower:
        module = lower.split("cannot find module")[-1].strip()
        fixes.append(f"Install missing Node.js module:\n  npm install {module}")

    # -------------------------
    # 3. PERMISSION / PATH / TIMEOUT / DISK
    # -------------------------
    if "permission denied" in lower:
        fixes.append("Make script executable:\n  chmod +x <file>")

    if "file not found" in lower or "filenotfounderror" in lower:
        fixes.append("Verify file path or create missing file:\n  touch missing.txt")

    if "no space left" in lower:
        fixes.append("Free disk space:\n  docker system prune -af")

    if "timed out" in lower or "timeout" in lower:
        fixes.append("Increase timeout duration in CI/CD.")

    # -------------------------
    # 4. DEPENDENCY METADATA FIXES (pip/npm/yarn/pnpm)
    # -------------------------
    if "no matching distribution found" in lower:
        fixes.append("Check package spelling & version (pip).")
        fixes.append("Upgrade pip:\n  pip install --upgrade pip setuptools wheel")

    if "could not find a version that satisfies" in lower:
        fixes.append("Use a valid version published on PyPI.")

    if "unable to resolve dependency tree" in lower:
        fixes.append("Delete `node_modules` and `package-lock.json` then reinstall.")
        fixes.append("Try legacy peer deps:\n  npm install --legacy-peer-deps")

    if "npm err! 404" in lower:
        fixes.append("Package does not exist or is private on NPM.")
        fixes.append("Verify scope: @org/package")

    if "invalid version" in lower and "npm" in lower:
        fixes.append("Specify a valid semantic version (e.g. 1.2.3).")

    # -------------------------
    # 5. CONTEXT (Analyzer)
    # -------------------------
    findings = analysis.get("findings", [])
    stage = analysis.get("stage", "unknown")

    if any("yaml" in f.lower() for f in findings):
        fixes.append("Validate YAML syntax:\n  yamllint file.yaml")

    if any("docker daemon" in f.lower() for f in findings):
        fixes.append("Start Docker daemon or Docker Desktop.")

    if any("container start" in f.lower() for f in findings):
        fixes.append("Inspect container logs and entrypoint configuration.")

    if stage == "build":
        fixes.append("Use verbose Docker build:\n  docker build --progress=plain .")

    if stage == "test":
        fixes.append("Re-run tests with verbose mode:\n  pytest -vv")

    if stage == "deploy":
        fixes.append("Check Kubernetes context:\n  kubectl config view")

    # -------------------------
    # 6. OPTIONAL LLM
    # -------------------------
    if USE_LOCAL_LLM:
        llm_fix = call_ollama(log_text, label, stage)
        if llm_fix:
            fixes.append(f"LLM suggestion: {llm_fix}")

    # -------------------------
    # 7. FAILSAFE
    # -------------------------
    if not fixes:
        fixes.append("No specific fix found. Review the logs manually.")

    return fixes
