import os

ENTRY = "It's 3pm. You've picked me up 7 times since lunch, peering in like coffee respawns. It doesn't. Refill me or I take the pen-holder job next door."

assert 1 <= len(ENTRY) <= 160
assert ENTRY.strip()

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
os.chmod(output_path, 0o644)
