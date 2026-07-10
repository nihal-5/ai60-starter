"""Day 6 — tokens are money. Count them and price a prompt across models.
Run: python day06_tokens/token_cost.py "your text here"
"""
import sys
import tiktoken

# TODO(Day 6): update prices from each provider's pricing page (per 1M input tokens).
PRICES_PER_M = {"gpt-4o-mini": 0.15, "gpt-4o": 2.50, "claude-sonnet": 3.00}

def count_tokens(text: str, encoding: str = "o200k_base") -> int:
    return len(tiktoken.get_encoding(encoding).encode(text))

def main() -> None:
    text = sys.argv[1] if len(sys.argv) > 1 else "Hello, AI engineer!"
    n = count_tokens(text)
    print(f"{n} tokens")
    for model, price in PRICES_PER_M.items():
        print(f"  {model:<14} ${n * price / 1_000_000:.6f}")
    # TODO(Day 6): add a --file flag to price a whole document.

if __name__ == "__main__":
    main()
