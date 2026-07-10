"""Day 45 — trace everything. Sign up free at https://cloud.langfuse.com,
put keys in .env, then instrument your Docs Copilot like this.
"""
from langfuse import observe   # uv pip install langfuse

@observe()
def retrieve(query: str) -> list[str]:
    ...  # your Day 29 retrieval

@observe()
def generate(query: str, context: list[str]) -> str:
    ...  # your Day 29 generation

@observe()
def rag_pipeline(query: str) -> str:
    return generate(query, retrieve(query))

# TODO(Day 45): run 10 real queries, open the Langfuse UI, and report in NOTES.md:
#   (1) slowest span, (2) biggest cost driver, (3) one fix you'll make.
