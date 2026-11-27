import hashlib, json
from pathlib import Path
root = Path(__file__).resolve().parent
manifest = json.loads((root / "publication.json").read_text())
site = root / "site"
actual = {}
for path in site.rglob("*"):
    if path.is_symlink():
        raise SystemExit("symlink forbidden")
    if path.is_file():
        actual[path.relative_to(site).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
assert actual == manifest["files"], "publication content mismatch"
assert "index.html" in actual
assert len([p for p in actual if p.endswith(".html")]) == 81
assert not any(p.endswith((".map", ".md", ".sqlite3", ".toml")) for p in actual)
print("Publication verified:", len(actual), "files")
