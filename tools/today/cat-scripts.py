# Joins every inline <script> block of index.html into one file so `node --check`
# can read the whole app at once (bb-rock-solid: a single-file app has no module
# boundaries, so checking one block proves nothing about the next).
# Usage:  python3 tools/today/cat-scripts.py && node --check tools/today/all.js
import io, os, re
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(os.path.dirname(here))
s = io.open(os.path.join(root, "index.html"), encoding="utf-8").read()
blocks = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", s, re.S)
out = "\n;\n".join(blocks)
dest = os.path.join(here, "all.js")
io.open(dest, "w", encoding="utf-8").write(out)
print(len(blocks), "blocks,", len(out), "bytes ->", dest)
