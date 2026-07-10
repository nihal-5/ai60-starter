"""Day 1 — prove your toolchain works. Run: python day01_setup/hello.py"""
import sys, platform

def main() -> None:
    print(f"Hello from Python {sys.version.split()[0]} on {platform.system()}")
    print("ai60 starts now. 60 days. Ship every day.")

if __name__ == "__main__":
    main()
