"""Day 10 — terminal chatbot with conversation memory.
Run: python day10_chatbot/chat.py   (type 'quit' to exit)
"""
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()
SYSTEM = "You are a concise, helpful assistant."

def main() -> None:
    messages = [{"role": "system", "content": SYSTEM}]
    print("Chatbot ready. Type 'quit' to exit.")
    while True:
        user = input("you > ").strip()
        if user.lower() in {"quit", "exit"}:
            break
        messages.append({"role": "user", "content": user})
        r = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
        reply = r.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})
        print(f"bot > {reply}\n")
        # TODO(Day 12): switch to streaming and print tokens as they arrive.
        # TODO(Day 12): track running cost with usage data; print on exit.
        # TODO(Day 11): add --provider claude using the anthropic SDK or litellm.

if __name__ == "__main__":
    main()
