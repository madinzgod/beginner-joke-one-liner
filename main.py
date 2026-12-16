import os

# Beginner one-liner v8: fresh premise, single sentence, economical.
# Setup borrows tech language, punchline reassigns it to the jeans,
# landing on the final word.
text = "I don't need a fitness tracker; my jeans send me very honest daily notifications."

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
