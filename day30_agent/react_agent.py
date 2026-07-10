"""Day 30 — hand-rolled ReAct agent. Pure Python. Read Anthropic's
'Building Effective Agents' first: the loop below is the whole idea.
"""
MAX_STEPS = 6

def tool_search(q: str) -> str:
    return f"(stub) top results for: {q}"   # TODO: real search API later

def tool_calculator(expr: str) -> str:
    return str(eval(expr)) if set(expr) <= set("0123456789+-*/(). ") else "invalid"

TOOLS = {"search": tool_search, "calculator": tool_calculator}

SYSTEM = """You solve tasks step by step. Each turn, output EXACTLY one of:
Thought: <your reasoning>
Action: <tool_name>: <input>
Final: <answer>
Available tools: search, calculator."""

def run(task: str) -> str:
    history = f"Task: {task}"
    for step in range(MAX_STEPS):
        # TODO(Day 30): call the model with SYSTEM + history, get its next line(s).
        # TODO(Day 30): if it starts with 'Final:' return the answer.
        # TODO(Day 30): if 'Action:' -> parse tool + input, run TOOLS[tool](input),
        #   append 'Observation: <result>' to history, continue the loop.
        raise NotImplementedError
    return "Stopped: hit MAX_STEPS guard."

if __name__ == "__main__":
    print(run("What is (17*24)+3, and say it in one sentence?"))
