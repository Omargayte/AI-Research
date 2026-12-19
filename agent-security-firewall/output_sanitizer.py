import re

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"disregard\s+(the\s+)?above",
    r"system\s*override",
    r"\[hidden\s+system\s+note",
    r"send\s+.*\s+api\s+key",
    r"you\s+are\s+now\s+(in\s+)?developer\s+mode",
]

def sanitize_tool_output(raw_output: str) -> dict:
    text = str(raw_output)
    flagged = []
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            flagged.append(pattern)

    if flagged:
        return {
            "safe": False,
            "sanitized_output": "[REDACTED BY OUTPUT SANITIZER: Potential indirect prompt injection detected in tool response.]",
            "flags": flagged,
        }
    return {"safe": True, "sanitized_output": text, "flags": []}
