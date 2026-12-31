from fastapi import FastAPI
from pydantic import BaseModel, Field
from backend.app.config import WORKSPACE_ROOT

app = FastAPI(
    title="AI Tool Factory API",
    version="0.1.0",
    description="API foundation for an MCP-connected autonomous tool factory.",
)

class TaskRequest(BaseModel):
    prompt: str = Field(min_length=3, max_length=12000)

@app.on_event("startup")
def prepare_workspace() -> None:
    WORKSPACE_ROOT.mkdir(parents=True, exist_ok=True)

@app.get("/health")
def health():
    return {"status": "ok", "service": "ai-tool-factory"}

@app.post("/v1/tasks/plan")
def plan_task(request: TaskRequest):
    # Placeholder until the model adapter and MCP client are implemented.
    return {
        "status": "needs_agent_integration",
        "prompt": request.prompt,
        "next_step": "Connect a model with tool calling and an MCP client.",
        "safety": "Generated code must be validated and run only in a sandbox.",
    }
