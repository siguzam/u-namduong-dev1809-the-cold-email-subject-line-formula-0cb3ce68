import os

# Formula first, then one filled example a busy stranger can picture.
formula = "[Name], [number] [specific leak] costing [peer] [loss], fixed without [hated step]"
example = "Maya, 3 checkout leaks costing stores $8k/mo, fixed without a redesign"
line = formula + " — e.g. '" + example + "'"

assert len(line.split()) < 40, len(line.split())
assert 1 <= len(line) <= 280, len(line)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
