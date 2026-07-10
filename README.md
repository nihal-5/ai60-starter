# ai60 — Student Starter Kit

Welcome to **AI Engineer in 60 Days**. This repo is your workspace for the whole course.

## Setup (Day 1)
1. Install Python 3.11+, VS Code (+ Python & Jupyter extensions), Git.
2. Install uv: https://docs.astral.sh/uv
3. `uv venv && source .venv/bin/activate` (Windows: `.venv\Scripts\activate`)
4. `uv pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and add your API keys. **Never commit `.env`.**
6. Push this repo to your GitHub as a **public** repo named `ai60`.

## The daily protocol
1. **RECALL** — copy `templates/NOTES_TEMPLATE.md` into today's folder, answer the 2 recall questions BEFORE coding.
2. **BUILD** — do the day's homework (see the syllabus for the task + links).
3. **SHIP** — commit + push, and add one line to `LOG.md`.
4. **SUBMIT** — on project/checkpoint days, post your repo link in #submissions.

## AI-assistant rules
- Days 1–16: AI = tutor. It explains and reviews; **you type every line**.
- Days 17–43: AI = pair. It drafts boilerplate; you write core logic. You must be able to explain every line.
- Days 44–60: AI = agent (Claude Code / Cursor). You own architecture, evals, review.
- Weekly: one 30-min no-AI kata.

## Per-phase extra installs
- Phase 4 (RAG): `uv pip install chromadb`
- Phase 5 (Agents): `uv pip install langgraph langchain`
- Phase 6 (Fine-tune): use Google Colab + Unsloth notebooks
- Phase 7 (Observability): `uv pip install langfuse ragas`
- Phase 8 (Ship): `uv pip install fastapi uvicorn streamlit`
- Evals: `npm install -g promptfoo` (Node 18+)
