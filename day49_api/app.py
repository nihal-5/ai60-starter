"""Day 49 — ship it as an API.  Run: uvicorn day49_api.app:app --reload"""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="ai60 - my AI service")

class Ask(BaseModel):
    question: str

@app.get("/health")
def health() -> dict:
    return {"status": "ok"}

@app.post("/ask")
def ask(body: Ask) -> dict:
    # TODO(Day 49): wire in your best project (Docs Copilot or agent).
    # TODO(Day 49): add an SSE /ask/stream endpoint that streams tokens.
    return {"answer": f"(stub) you asked: {body.question}"}
