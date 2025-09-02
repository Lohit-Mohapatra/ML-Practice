import json
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parent.parent
NOTEBOOKS = sorted(p for p in ROOT.glob("*.ipynb"))


@pytest.mark.parametrize("nb_path", NOTEBOOKS, ids=[p.name for p in NOTEBOOKS])
def test_notebook_is_valid_json_and_has_cells(nb_path: Path):
    # Load notebook as JSON without extra dependencies
    with nb_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    # Basic nbformat structure checks
    assert isinstance(data, dict)
    assert "nbformat" in data and isinstance(data["nbformat"], int)
    assert "cells" in data and isinstance(data["cells"], list)
    assert len(data["cells"]) > 0, "Notebook should contain at least one cell"

    # Spot check a few cell fields
    for cell in data["cells"]:
        assert "cell_type" in cell
        assert cell["cell_type"] in {"markdown", "code"}
        # 'source' should be present and be a string or list of strings depending on writer
        assert "source" in cell
        src = cell["source"]
        assert isinstance(src, (str, list))
