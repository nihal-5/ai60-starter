"""Day 13 — structured outputs: unstructured text in, validated JSON out."""
from pydantic import BaseModel, Field

class Job(BaseModel):
    title: str
    company: str
    years: float = Field(ge=0)

class Resume(BaseModel):
    name: str
    email: str | None = None
    skills: list[str]
    experience: list[Job]

SAMPLE = """Priya Sharma - priya@example.com
Skills: Python, RAG, FastAPI.
Experience: ML Engineer at Acme (2.5 yrs); Data Analyst at Beta Corp (2 yrs)."""

def extract(text: str) -> Resume:
    # TODO(Day 13): call the model with a JSON-schema/structured-output request
    #   built from Resume.model_json_schema(), parse with Resume.model_validate_json,
    #   and RETRY ONCE with the validation error appended if parsing fails.
    raise NotImplementedError

if __name__ == "__main__":
    print(extract(SAMPLE).model_dump_json(indent=2))
