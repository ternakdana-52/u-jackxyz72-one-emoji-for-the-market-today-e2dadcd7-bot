import os

# One emoji only, no words: the market today is a bloodbath
# (BTC crashed from ~$59,448 to ~$43,858 in three days).
LINE = "\U0001fa78"

# Gate: entry.txt must be UTF-8 text of 1 to 280 characters, not only white space.
assert 1 <= len(LINE) <= 280 and LINE.strip(), "line fails the gate"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
