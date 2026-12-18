import os

LINE = "Day 3 update: I set a five-minute timer for this task; it has since graduated, moved out, and no longer calls home."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, mode=0o755, exist_ok=True)
try:
    os.chmod(out_dir, 0o755)
except OSError:
    pass
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
os.chmod(path, 0o644)
