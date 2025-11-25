# app/rules/fix_rules.py

"""
Static fix suggestions for each error category.
Used by fixer_agent when ML/DL + rules identify the error.
"""

RULE_FIXES = {
    "DockerBuildError": [
        "Check disk usage with `docker system df`.",
        "Clean unused images and layers with `docker system prune -af`.",
        "Ensure Dockerfile syntax is correct.",
        "Check base image availability and architecture compatibility.",
    ],

    "DockerDaemonError": [
        "Verify Docker daemon is running: `systemctl status docker`.",
        "Restart Docker service if necessary.",
        "Ensure user is in docker group: `sudo usermod -aG docker $USER`.",
        "If using Docker Desktop, confirm it is running.",
    ],

    "DependencyError": [
        "Verify version compatibility in package files.",
        "Check for missing modules or external repos.",
        "Clear cache and reinstall dependencies.",
        "Check internet or registry access issues.",
    ],

    "YamlSyntaxError": [
        "Validate YAML structure using yamllint.",
        "Fix indentation levels.",
        "Ensure colons and hyphens are properly placed.",
        "Check missing required keys in YAML.",
    ],

    "AuthError": [
        "Verify authentication tokens or credentials.",
        "Refresh expired OAuth keys.",
        "Ensure correct permission scopes.",
        "Check environment variables storing secrets.",
    ],

    "TimeoutError": [
        "Optimize long-running steps.",
        "Increase timeout limit in CI pipeline.",
        "Check external network latency.",
    ],

    "TestFailure": [
        "Re-run failing tests locally to reproduce.",
        "Review test assertions and expected values.",
        "Check recent code changes affecting the test.",
    ],

    "Unknown": [
        "Review the error log carefully to identify the failing component.",
        "Enable verbose logging in CI pipeline.",
    ],
}
