"""Build the standalone map using the cached geographic data."""
from pathlib import Path

root = Path(__file__).resolve().parent
template = (root / "src/map.html").read_text(encoding="utf-8")
data = (root / "src/data.json").read_text(encoding="utf-8")
if template.count("__DATA__") != 1:
    raise ValueError("Expected one __DATA__ placeholder in src/map.html")
output = root / "outputs/palanga-parking.html"
output.parent.mkdir(exist_ok=True)
output.write_text(template.replace("__DATA__", data.replace("<", r"\u003c")), encoding="utf-8")
