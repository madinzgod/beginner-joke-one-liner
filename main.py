import os

# Beginner one-liner: short, clean, lands in one breath.
text = (
    "I told my suitcase there'd be no holiday this year. Now I'm "
    "dealing with emotional baggage, and it won't zip because I "
    "packed for a life I can't afford."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
