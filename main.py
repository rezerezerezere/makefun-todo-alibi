# The TODO survives every upgrade; this program just reads out its alibi.
import os

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "line.txt"), encoding="utf-8") as f:
    line = f.read().strip()

assert line and "\n" not in line, "the alibi must be exactly one line"
assert len(line) <= 200, "keep the alibi to one breath"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "line.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")

print(line)
