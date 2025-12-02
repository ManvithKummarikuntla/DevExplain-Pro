# app/parsers/dependency_detector.py

"""
Dependency Metadata Detector
---------------------------
Detects pip / npm / yarn / pnpm dependency errors such as:
    • No matching distribution
    • Could not resolve dependency tree
    • Version conflict
    • Missing module/package
"""

import re


DEP_KEYWORDS = {
    "PIP_VERSION_NOT_FOUND": r"no matching distribution found for ([A-Za-z0-9_.-]+)",
    "PIP_PACKAGE_NOT_FOUND": r"could not find a version that satisfies the requirement",
    "PIP_TYPOS": r"error: invalid requirement",

    "NPM_PACKAGE_NOT_FOUND": r"npm ERR! 404.+not found",
    "NPM_VERSION_CONFLICT": r"ERESOLVE unable to resolve dependency tree",
    "NPM_INVALID_VERSION": r"Invalid version",

    "YARN_NOT_FOUND": r"Couldn't find match for",
    "YARN_CONFLICT": r"Found incompatible module",

    "PNPM_CONFLICT": r"ERR_PNPM",
}


def detect_dependency_issue(text: str) -> str:
    lower = text.lower()

    for issue, pattern in DEP_KEYWORDS.items():
        if re.search(pattern, text, re.IGNORECASE):
            return issue

    return ""
