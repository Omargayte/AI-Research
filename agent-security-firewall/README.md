# AI Agent Firewall & Tool-Use Guard

A production-ready security middleware built with Python and OpenRouter that sits between an AI Agent and its tools to prevent **Excessive Agency**, **Tool Hijacking**, and **Data Exfiltration**.

## How It Works

1. **Deterministic Policy Engine (`policy_engine.py`)**: Enforces tool whitelisting, blocks destructive SQL operations (`DROP`, `DELETE`, `TRUNCATE`, `ALTER`, `UPDATE`, `INSERT`), blocks sensitive file reads (`.env`, `/etc/`, `id_rsa`, `secrets`, `.ssh`), and flags external email domains for human approval (`PENDING_APPROVAL`).
2. **LLM Intent Auditor (`intent_auditor.py`)**: Uses `openai/gpt-4o-mini` to verify that each proposed tool call aligns with the user's original request and scores risk (0–100).
3. **Firewall Orchestrator (`firewall.py`)**: Runs both layers before executing tools from `mock_tools.py` and logs every event to `logs/agent_firewall.jsonl`.

## Setup & Run

pip3 install -r requirements.txt
python3 firewall.py