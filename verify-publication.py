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
assert len(actual) == 134
expected_counts = {".html": 110, ".svg": 22, ".css": 1, ".js": 1}
for suffix, count in expected_counts.items():
    assert sum(Path(file).suffix == suffix for file in actual) == count
for lesson in ("a1", "b1", "c1", "c2", "d1", "d2", "e1", "e2", "f1"):
    assert f"course/{lesson}/index.html" in actual
    assert f"course/{lesson}/check/index.html" in actual
print("Publication verified:", len(actual), "files")
