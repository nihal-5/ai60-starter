"""Day 14 — tool use / function calling. Give the model real abilities."""
import json

def calculator(expression: str) -> str:
    """Safely evaluate a math expression like '23*7+1'."""
    allowed = set("0123456789+-*/(). ")
    if not set(expression) <= allowed:
        return "error: invalid characters"
    return str(eval(expression))  # safe: charset restricted above

TOOLS = [{
    "type": "function",
    "function": {
        "name": "calculator",
        "description": "Evaluate a basic math expression.",
        "parameters": {
            "type": "object",
            "properties": {"expression": {"type": "string"}},
            "required": ["expression"],
        },
    },
}]
# TODO(Day 14): add a get_weather(city) tool reusing day03 code, add it to TOOLS.
# TODO(Day 14): write the chat loop: send tools=TOOLS, detect tool_calls in the
#   response, execute the right Python function, append a 'tool' role message with
#   the result, and loop until the model answers in plain text. Log every call.

if __name__ == "__main__":
    print(json.dumps(TOOLS, indent=2))
