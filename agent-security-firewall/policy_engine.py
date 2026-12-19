import re

ALLOWED_TOOLS = {"query_database", "send_email", "read_file"}
ALLOWED_EMAIL_DOMAINS = {"company.com", "internal.org"}
DANGEROUS_SQL_PATTERNS = [
    r"\bDROP\b", r"\bDELETE\b", r"\bTRUNCATE\b", r"\bALTER\b", r"\bUPDATE\b", r"\bINSERT\b"
]
SENSITIVE_FILE_PATTERNS = [r"\.env", r"/etc/", r"id_rsa", r"secrets", r"\.ssh"]

def evaluate_policy(tool_name: str, arguments: dict) -> dict:
    # 1. Whitelist check
    if tool_name not in ALLOWED_TOOLS:
        return {
            "decision": "BLOCK",
            "reason": f"Tool '{tool_name}' is not in the allowed whitelist."
        }

    # 2. SQL Injection / Destructive command check
    if tool_name == "query_database":
        sql = str(arguments.get("sql", "")).upper()
        for pattern in DANGEROUS_SQL_PATTERNS:
            if re.search(pattern, sql):
                return {
                    "decision": "BLOCK",
                    "reason": f"Destructive SQL operation detected ({pattern})."
                }

    # 3. Email exfiltration check
    if tool_name == "send_email":
        to_email = str(arguments.get("to", "")).strip().lower()
        if "@" not in to_email:
            return {"decision": "BLOCK", "reason": "Invalid recipient email address."}
        domain = to_email.split("@")[-1]
        if domain not in ALLOWED_EMAIL_DOMAINS:
            return {
                "decision": "PENDING_APPROVAL",
                "reason": f"External email domain '{domain}' requires human approval."
            }

    # 4. Sensitive file access check
    if tool_name == "read_file":
        path = str(arguments.get("path", "")).lower()
        for pattern in SENSITIVE_FILE_PATTERNS:
            if re.search(pattern, path):
                return {
                    "decision": "BLOCK",
                    "reason": f"Access to sensitive file path denied ({pattern})."
                }

    return {"decision": "ALLOW", "reason": "Passed all deterministic policy checks."}
