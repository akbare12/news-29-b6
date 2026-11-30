"""NEWS-29 b6 entrypoint (stdlib only): copy entry.png to the output dir.
Deterministic: the same bytes are copied on every run; no network, no
rendering here (the image is rendered at build time by draw.py)."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")

os.makedirs(os.path.dirname(DST), exist_ok=True)
shutil.copyfile(SRC, DST)
print("wrote", DST)
