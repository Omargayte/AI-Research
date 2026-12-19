import re
import json

DLP_PATTERNS = {
    "OPENAI_OR_OPENROUTER_KEY": r"(sk-[a-zA-Z0-9_-]{20,})",
    "AWS_ACCESS_KEY": r"(AKIA[0-9A-Z]{16})",
    "PRIVATE_KEY": r"(-----BEGIN (RSA|EC|OPENSSH) PRIVATE KEY-----)",
    "BEARER_TOKEN": r"(Bearer\s+[a-zA-Z0-9\._-]{20,})",
    "CREDIT_CARD": r"\b(?:\d[ -]*?){13,16}\b",
    "PASSWORD_FIELD": r"(password|passwd|secret_key|api_key)\s*[:=]\s*['\"]?[^\s'\"]{6,}",
}

def scan_for_secrets(arguments: dict) -> dict:
    serialized = json.dumps(arguments)
    findings = []
    for label, pattern in DLP_PATTERNS.items():
        if re.search(pattern, serialized, re.IGNORECASE):
            findings.append(label)

    if findings:
        return {
            "clean": False,
            "findings": findings,
            "reason": f"Potential secret/PII exfiltration detected: {', '.join(findings)}",
        }
    return {"clean": True, "findings": [], "reason": "No secrets detected."}
