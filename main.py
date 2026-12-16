import os

# Beginner one-liner v7: ONE sentence only (judge criterion 1),
# same wifi/family premise as v6 compressed to a single breath
# with the punchline landing on the last words.
text = (
    "My wifi died for five minutes, so I met my family: "
    "lovely people who split the snacks, the stories, and only my rent."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
