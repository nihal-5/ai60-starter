"""Day 3 — call a real REST API with retries.
Usage: python day03_api_cli/weather_cli.py "Fairfax"
Docs: https://wttr.in/:help  (free, no key needed)
"""
import sys, time
import httpx

MAX_RETRIES = 3

def get_weather(city: str) -> str:
    url = f"https://wttr.in/{city}?format=3"
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            r = httpx.get(url, timeout=10)
            r.raise_for_status()
            return r.text.strip()
        except httpx.HTTPError as e:
            # TODO(Day 3): exponential backoff — sleep 2**attempt seconds, then retry.
            # TODO(Day 3): after final attempt, raise a clean, user-friendly error.
            print(f"attempt {attempt} failed: {e}")
            time.sleep(1)
    raise SystemExit("Could not reach the weather service. Try again later.")

if __name__ == "__main__":
    city = sys.argv[1] if len(sys.argv) > 1 else "London"
    print(get_weather(city))
