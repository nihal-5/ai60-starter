"""Day 25 — naive RAG from raw parts. NO frameworks. This is the interview classic.
Pipeline: load -> chunk -> embed -> store -> retrieve -> answer with citations.
"""
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

def load(path: str) -> str:
    return open(path, encoding="utf-8").read()

def chunk(text: str, size: int = 800, overlap: int = 120) -> list[str]:
    # TODO(Day 25): sliding window with overlap; return list of chunks.
    raise NotImplementedError

def embed(texts: list[str]) -> list[list[float]]:
    r = client.embeddings.create(model="text-embedding-3-small", input=texts)
    return [d.embedding for d in r.data]

def retrieve(query: str, chunks: list[str], vectors: list[list[float]], k: int = 4) -> list[tuple[int, str]]:
    # TODO(Day 25): embed the query, cosine-similarity against vectors (numpy),
    #   return top-k as (chunk_index, chunk_text).
    raise NotImplementedError

def answer(query: str, hits: list[tuple[int, str]]) -> str:
    context = "\n\n".join(f"[{i}] {t}" for i, t in hits)
    # TODO(Day 25): prompt the model to answer ONLY from context and cite [i].
    raise NotImplementedError

if __name__ == "__main__":
    doc = load("your_document.txt")
    chunks = chunk(doc)
    vectors = embed(chunks)
    while True:
        q = input("ask > ").strip()
        if q in {"quit", "exit"}: break
        print(answer(q, retrieve(q, chunks, vectors)))
