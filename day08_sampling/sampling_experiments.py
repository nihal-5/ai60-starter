"""Day 8 — NOTEBOOK DAY. Open in VS Code and run cells with the '# %%' markers.
Goal: see with your own eyes what temperature and top_p do.
"""
# %%
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI()
PROMPT = "Invent a name and one-line pitch for a coffee shop for programmers."

# %% Run the same prompt at 3 temperatures. What changes?
for temp in (0.0, 0.7, 1.3):
    r = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": PROMPT}],
        temperature=temp,
    )
    print(f"--- temperature={temp}\n{r.choices[0].message.content}\n")

# %% TODO(Day 8): repeat with top_p in (0.1, 0.9), temperature fixed at 1.0.
# %% TODO(Day 8): write your findings to day08_sampling/FINDINGS.md (3 bullets).
