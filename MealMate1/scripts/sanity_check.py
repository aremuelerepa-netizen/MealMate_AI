"""
Sanity check for env vars used by the app.
Usage:
    python scripts/sanity_check.py
Exits with status 0 if key present, 1 otherwise.
"""
import os
import sys

def main():
    key = os.environ.get("GROQ_API_KEY") or os.environ.get("OPENAI_API_KEY")
    if not key:
        print("MISSING: GROQ_API_KEY (or OPENAI_API_KEY) is not set — app will not start.")
        return 1
    print("OK: GROQ_API_KEY is present (value hidden).")
    return 0

if __name__ == "__main__":
    code = main()
    sys.exit(code)
