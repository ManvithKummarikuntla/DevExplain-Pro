# app/rules/fix_rules.py
"""
Static, taxonomy-based fix suggestions.
Fixer Agent will extend these with deeper logic.
"""

RULE_FIXES = {
    "DockerBuildError": [
        "Check disk usage with `docker system df`.",
        "Clean unused layers using `docker system prune -af`.",
        "Ensure COPY source paths exist inside build context.",
        "Verify Dockerfile syntax and indentation.",
        "Run build without cache: `docker build --no-cache -t app .`",
    ],

    "DockerDaemonError": [
        "Verify Docker daemon is running: `systemctl status docker`.",
        "Restart Docker Desktop / Docker Engine.",
        "Ensure your user is in the docker group: `sudo usermod -aG docker $USER`.",
    ],

    "ContainerStartError": [
        "Check container logs: `docker logs <container>` or `kubectl logs <pod>`.",
        "Verify Dockerfile ENTRYPOINT and CMD are correct.",
        "Ensure required environment variables are provided.",
        "Clean stale docker images: `docker system prune -af`.",
        "Check image architecture compatibility (amd64 / arm64).",
    ],

    "YamlSyntaxError": [
        "Validate YAML using `yamllint`.",
        "Fix indentation levels.",
        "Ensure colons and hyphens are properly placed.",
        "Confirm required keys are present.",
    ],

    "AuthError": [
        "Verify token/credentials are correct.",
        "Refresh OAuth tokens.",
        "Ensure correct permission scopes.",
        "Check environment variables for secrets.",
        "`gh auth login` or `docker login` if applicable.",
    ],

    "DependencyError": [
        "Check dependency names and versions.",
        "Upgrade pip: `pip install --upgrade pip setuptools wheel`.",
        "Clear npm/yarn/pnpm caches.",
        "Delete lockfiles and reinstall dependencies.",
    ],

    "TimeoutError": [
        "Increase timeout in CI/CD pipeline settings.",
        "Investigate network latency or slow operations.",
    ],

    "TestFailure": [
        "Re-run tests locally using `pytest -vv`.",
        "Fix failing assertions or incorrect expected values.",
        "Check mocks/stubs for external dependencies.",
        "Review code changes related to failing tests.",
    ],

    "Unknown": [
        "Review the error log carefully to identify the failing component.",
        "Enable verbose logging in CI pipeline.",
    ],
}
