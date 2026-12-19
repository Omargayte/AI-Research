import time
from collections import defaultdict

MAX_CALLS_PER_WINDOW = 5
WINDOW_SECONDS = 60

_call_history = defaultdict(list)

def check_agent_rate_limit(agent_id: str, tool_name: str) -> dict:
    now = time.time()
    key = f"{agent_id}:{tool_name}"
    cutoff = now - WINDOW_SECONDS
    _call_history[key] = [t for t in _call_history[key] if t > cutoff]

    if len(_call_history[key]) >= MAX_CALLS_PER_WINDOW:
        return {
            "allowed": False,
            "reason": f"Loop/Rate limit exceeded for '{tool_name}' ({MAX_CALLS_PER_WINDOW} calls / {WINDOW_SECONDS}s).",
        }

    _call_history[key].append(now)
    return {"allowed": True, "reason": "Within safe rate limits."}
