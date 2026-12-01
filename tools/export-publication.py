"""Export exact UTF-8 repository text as ASCII-safe JSON for connector writes."""
import hashlib
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
source_bytes = (root / "smooth-desktop-icons-auto-hide.wh.cpp").read_bytes()
readme_bytes = (root / "README.md").read_bytes()
source = source_bytes.decode("utf-8", errors="strict")
readme = readme_bytes.decode("utf-8", errors="strict")
embedded = re.search(
    r"// ==WindhawkModReadme==\s*/\*\s*(.*?)\s*\*/", source, re.S
).group(1)
if embedded.strip() != readme.strip():
    raise SystemExit("Repository and embedded README differ")
if not readme.isascii():
    raise SystemExit("This English README must use ASCII punctuation")

def blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()

print(json.dumps({
    "source": source,
    "readme": readme,
    "sourceSha256": hashlib.sha256(source_bytes).hexdigest(),
    "sourceBlob": blob_sha(source_bytes),
    "readmeBlob": blob_sha(readme_bytes),
}, ensure_ascii=True))
