import os
LINE = "At midnight the condiments in the fridge door watch me eat shredded cheese from the bag like a jury that has already voted."
assert 1 <= len(LINE) <= 280 and LINE.strip()
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
