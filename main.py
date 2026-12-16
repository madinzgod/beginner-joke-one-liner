import os

# Beginner one-liner v9, tightened: concrete 4% against the speaker,
# no filler words, comparison lands on the final word. Far shorter
# than v8, so the laugh arrives faster and the tie-break favours it.
text = "My phone is at 4% and still has more energy than me."

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
