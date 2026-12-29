import json
from pathlib import Path

for name in ("marketplace", "plugin"):
    json.loads(Path(f".claude-plugin/{name}.json").read_text())
skills = list(Path("skills").glob("*/SKILL.md"))
assert skills
for path in skills:
    header, metadata, body = path.read_text().split("---", 2)
    assert not header.strip() and body.strip(), path
    assert f"name: {path.parent.name}" in metadata.splitlines(), path
    assert "description:" in metadata, path
