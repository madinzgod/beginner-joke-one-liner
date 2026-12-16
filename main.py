import os

# Beginner one-liner: short, clean, lands in one breath.
text = (
    "My wifi died for five minutes, so I met my family. Lovely "
    "people - they split snacks, stories, and the rent. My "
    "wallet is still laughing, but quieter."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
