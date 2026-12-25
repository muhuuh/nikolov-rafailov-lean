"""Compare the 104 proof files and the statement with the originals on Left to Solve.

python check_sources.py            against the recorded checksums
python check_sources.py --online   also against the public commit of 10 December 2026 (about 15 MB)
"""
import hashlib
import json
from pathlib import Path
import re
import sys
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parent
record = json.loads((ROOT / "sources.json").read_text("utf-8"))
blob = lambda data: hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
count = 0
for r in record["files"]:
    data = (ROOT / "lean" / r["file"]).read_bytes()
    assert hashlib.sha256(data).hexdigest() == r["sha256"], "changed: " + r["file"]
    if "original" not in r:
        continue
    if r["file"].startswith("Steps/"):
        # Undo the only change: the content was put into a namespace.
        name = "Step_" + r["file"][6:-5]
        text = data.decode("utf-8")
        head, tail = f"\nnamespace {name}\n\n", f"\nend {name}\n"
        assert text.count(head) == 1 and text.endswith(tail), r["file"]
        data = text.replace(head, "\n", 1)[:-len(tail)].encode("utf-8")
    assert blob(data) == r["git_blob"], "differs from the original: " + r["file"]
    if "--online" in sys.argv:
        url = f"https://raw.githubusercontent.com/{record['repository']}/{record['commit']}/" + urllib.parse.quote(r["original"])
        with urllib.request.urlopen(url, timeout=60) as answer:
            assert answer.read() == data, "differs online: " + r["original"]
    count += 1
print(count, "files are identical to the originals of 10 December 2026", "(compared online)" if "--online" in sys.argv else "")
