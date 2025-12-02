# app/agents/command_explainer.py
"""
Hybrid Command Explanation Engine (FINAL)
-----------------------------------------

Handles ALL cases:
    ✓ Known commands (offline rules)
    ✓ Unknown commands with Ollama enhancement
    ✓ Unknown commands offline (smart heuristic guess)
"""

from app.config.settings import USE_LOCAL_LLM
from app.agents.ollama_client import call_ollama


# ---------------------------
# 1. Known offline commands
# ---------------------------
COMMAND_EXPLANATIONS = {
    # Docker
    "docker build": "Builds a Docker image using a Dockerfile.",
    "docker run": "Runs a Docker container.",
    "docker pull": "Downloads an image from a registry.",
    "docker push": "Uploads an image to a registry.",
    "docker logs": "Displays logs from a container.",
    "docker system prune": "Cleans unused containers, images, and cache.",

    # Kubernetes
    "kubectl get pods": "Lists pods in the cluster.",
    "kubectl logs": "Shows logs for a Kubernetes pod.",
    "kubectl apply": "Applies Kubernetes configuration files.",
    "kubectl describe": "Shows detailed info about a Kubernetes resource.",

    # Git
    "git clone": "Clones a remote repository.",
    "git pull": "Fetches latest updates.",
    "git push": "Sends local commits to the remote repo.",
    "git status": "Shows modified/untracked files.",

    # Python
    "python": "Executes a Python script.",
    "python3": "Executes a Python 3 script.",
    "pip install": "Installs Python packages.",

    # Node
    "npm install": "Installs Node.js dependencies.",
    "npm run": "Runs a script defined in package.json.",
    "node": "Executes a Node.js file.",
}


# ---------------------------
# 2. Heuristic Guess Engine
# ---------------------------
def guess_unknown_command(cmd: str) -> str:
    c = cmd.lower()

    if c.startswith("aws "):
        return "This looks like an AWS CLI command for cloud resource management."

    if c.startswith("az "):
        return "This appears to be an Azure CLI command for managing Azure resources."

    if c.startswith("gcloud "):
        return "This is a Google Cloud CLI command."

    if c.startswith("terraform "):
        return "This seems like a Terraform command used for IaC (Infrastructure-as-Code)."

    if c.startswith("helm "):
        return "This is likely a Helm command used for Kubernetes package management."

    if c.endswith(".sh"):
        return "This looks like a shell script being executed."

    if "--help" in c:
        return "This command prints help or usage information."

    if "/" in c or "\\" in c:
        return "This is likely a file path or script execution."

    return "This appears to be a CLI command, but its exact purpose is unknown."


# ---------------------------
# 3. Master Explanation Function
# ---------------------------
def explain_command(cmd: str) -> str:
    cmd_lower = cmd.lower().strip()

    # --- (A) Rule-based offline match ---
    for key in COMMAND_EXPLANATIONS:
        if cmd_lower.startswith(key):
            offline_explanation = COMMAND_EXPLANATIONS[key]
            break
    else:
        offline_explanation = guess_unknown_command(cmd)

    # --- (B) Enhance with LLM if enabled ---
    if USE_LOCAL_LLM:
        llm_expl = call_ollama(
            f"Explain this command in two sentences:\n{cmd}",
            label="Command",
            stage="N/A"
        )
        if llm_expl:
            return (
                f"Offline meaning:\n{offline_explanation}\n\n"
                f"Ollama enhancement:\n{llm_expl}"
            )

    # --- (C) Offline fallback ---
    return offline_explanation
