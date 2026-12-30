"""Check that every checked-in notebook is structurally readable, without executing cells."""
import json
from pathlib import Path

notebooks = sorted(Path(".").rglob("*.ipynb"))
assert notebooks, "No notebooks found"
for path in notebooks:
    with path.open(encoding="utf-8") as handle:
        doc = json.load(handle)
    assert isinstance(doc.get("nbformat"), int), f"{path}: missing notebook format"
    assert isinstance(doc.get("cells"), list), f"{path}: missing cells"
    for i, cell in enumerate(doc["cells"]):
        assert cell.get("cell_type") in ("code", "markdown", "raw"), f"{path}: invalid cell {i}"
        assert isinstance(cell.get("source"), (list, str)), f"{path}: missing cell source {i}"
    print(f"Validated {path}")
print(f"PASS {len(notebooks)} notebooks structurally readable; cells were not executed.")
