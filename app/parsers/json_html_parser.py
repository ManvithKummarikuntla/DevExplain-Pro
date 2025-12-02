# app/parsers/json_html_parser.py

"""
JSON & HTML Error Extraction
---------------------------
This module extracts human-readable text from:
    • Raw JSON API responses
    • Nested JSON objects
    • HTML error pages (500, nginx, gateway errors)

Goal:
    - Convert structured logs into plain text for the main pipeline.
    - Improve error detection inside API responses, HTML responses,
      Docker daemon JSON logs, Kubernetes admission failures, etc.
"""

import json
import re
from html import unescape


def extract_from_json(text: str) -> str:
    text = text.strip()

    # Detect if it's JSON-like
    if not (text.startswith("{") or text.startswith("[")):
        return ""

    try:
        data = json.loads(text)
    except Exception:
        return ""

    flat = []

    def flatten(obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                flat.append(str(k))
                flatten(v)
        elif isinstance(obj, list):
            for x in obj:
                flatten(x)
        else:
            flat.append(str(obj))

    flatten(data)
    return "\n".join(flat)


def extract_from_html(text: str) -> str:
    if "<html" not in text.lower():
        return ""

    # Remove tags
    cleaned = re.sub(r"<[^>]+>", " ", text)
    cleaned = unescape(cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned.strip()


def parse_structured_logs(text: str) -> str:
    """
    Main entry point:
        - If JSON detected → flatten it.
        - If HTML detected → strip tags.
    """

    json_part = extract_from_json(text)
    if json_part:
        return json_part

    html_part = extract_from_html(text)
    if html_part:
        return html_part

    return ""   # no structured data
