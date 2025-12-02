# app/core/explain_command.py

def explain_command(cmd: str) -> str:
    lower = cmd.lower()

    if lower.startswith("chmod"):
        return "Changes file permissions so it can be executed."

    if lower.startswith("docker build"):
        return "Builds a Docker image from the Dockerfile."

    if lower.startswith("docker system prune"):
        return "Deletes unused containers, images, volumes to free space."

    if lower.startswith("kubectl get"):
        return "Retrieves Kubernetes resources."

    if lower.startswith("pip install"):
        return "Installs a Python package from PyPI."

    if lower.startswith("npm install"):
        return "Installs a Node.js dependency."

    if lower.startswith("./"):
        return "Executes a local shell script."

    return "This looks like a CLI command, but exact meaning is unknown."
