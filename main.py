# viral-joke: one-line entry for "Viral AI One-Line Jokes".
# Writes the line to /output/entry.txt (and prints it).
import os

LINE = "I asked AI to write a joke, and it said: 'I'm still waiting for my programmer to debug my sense of humor.'"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
