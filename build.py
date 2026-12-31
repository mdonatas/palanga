"""Build the standalone map using the cached geographic data and translations."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
src = root / "src"
template = (src / "map.html").read_text(encoding="utf-8")
for placeholder, filename in [
    ("__LABELS__", "labels.json"),
    ("__LOCATIONS_LT__", "locations.lt.json"),
    ("__DATA__", "data.json"),
]:
    if template.count(placeholder) != 1:
        raise ValueError(f"Expected one {placeholder} placeholder in src/map.html")
    content = (src / filename).read_text(encoding="utf-8")
    if filename != "data.json":
        content = json.dumps(json.loads(content), ensure_ascii=False, separators=(",", ":"))
    template = template.replace(placeholder, content.replace("<", r"\u003c"))

output = root / "docs/index.html"
output.parent.mkdir(exist_ok=True)
output.write_text(template, encoding="utf-8")
