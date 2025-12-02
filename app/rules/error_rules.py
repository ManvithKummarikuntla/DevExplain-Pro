# app/rules/error_rules.py
"""
Rule-Based Error Detection
--------------------------
This provides the highest priority classification.
If RULE detects an error label → that becomes FINAL.
"""

def detect_error_by_rules(log_text: str) -> str:
    if not isinstance(log_text, str):
        return ""

    t = log_text.lower()

    # ------------------------------
    # Docker Build Errors
    # ------------------------------
    if "failed to solve" in t or "docker build" in t and "error" in t:
        return "DockerBuildError"

    # ------------------------------
    # Docker Daemon Errors
    # ------------------------------
    if "docker daemon" in t or "docker.sock" in t or "cannot connect to the docker daemon" in t:
        return "DockerDaemonError"

    # ------------------------------
    # Container Start Errors (NEW)
    # ------------------------------
    if "failed to start container" in t or "container failed to start" in t:
        return "ContainerStartError"

    if "failed to create container" in t or "unable to start container" in t:
        return "ContainerStartError"

    if "back-off restarting failed container" in t:
        return "ContainerStartError"

    if "containerd" in t and "error" in t:
        return "ContainerStartError"

    # ------------------------------
    # Dependency Errors
    # ------------------------------
    if "no matching distribution found" in t:
        return "DependencyError"

    if "unable to resolve dependency tree" in t:
        return "DependencyError"

    # ------------------------------
    # YAML Errors
    # ------------------------------
    if "mapping values are not allowed" in t or "yaml" in t and "error" in t:
        return "YamlSyntaxError"

    # ------------------------------
    # Auth Errors
    # ------------------------------
    if "permission denied" in t or "unauthorized" in t or "forbidden" in t:
        return "AuthError"

    # ------------------------------
    # Timeout Errors
    # ------------------------------
    if "timed out" in t or "timeout" in t:
        return "TimeoutError"

    # ------------------------------
    # Test Errors
    # ------------------------------
    if "assert" in t or "pytest" in t or "test failed" in t:
        return "TestFailure"

    # ------------------------------
    # Default
    # ------------------------------
    return ""
