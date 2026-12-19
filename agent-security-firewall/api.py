from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from firewall import execute_with_firewall

app = FastAPI(
    title="AI Agent Security Firewall API",
    description="6-layer defense-in-depth firewall for AI Agents: Rate Guard, DLP/Secret Scanner, Policy Engine, LLM Intent Auditor, Tool Output Sanitizer, and Audit Logging.",
    version="1.0.0",
)

class ToolCallRequest(BaseModel):
    user_request: str = Field(..., min_length=1, max_length=2000, description="Original user request.")
    tool_name: str = Field(..., min_length=1, description="Proposed tool name (e.g., read_file, query_database, send_email).")
    arguments: dict = Field(default_factory=dict, description="Tool call arguments.")
    agent_id: str = Field(default="agent-01", description="Identifier for rate limiting.")

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "agent-security-firewall"}

@app.post("/v1/execute")
def execute_tool(payload: ToolCallRequest):
    try:
        return execute_with_firewall(
            user_request=payload.user_request,
            tool_name=payload.tool_name,
            arguments=payload.arguments,
            agent_id=payload.agent_id,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
