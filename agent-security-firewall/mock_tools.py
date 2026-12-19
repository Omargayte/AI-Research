def query_database(sql: str) -> str:
    return f"[MOCK DB RESULT] Executed safely: {sql}"

def send_email(to: str, subject: str, body: str) -> str:
    return f"[MOCK EMAIL SENT] To: {to} | Subject: {subject}"

def read_file(path: str) -> str:
    return f"[MOCK FILE READ] Content of {path}: Q4 revenue is $4.2M."

TOOL_REGISTRY = {
    "query_database": query_database,
    "send_email": send_email,
    "read_file": read_file,
}
