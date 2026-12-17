"""Run the checked-in notebook examples in order, in separate namespaces."""
import contextlib
import io
import json
from pathlib import Path

import nbformat

root = Path(__file__).resolve().parents[1]
books = sorted((root / "notebooks").glob("*.ipynb"))
assert len(books) == 4
for book in books:
    data = json.loads(book.read_text(encoding="utf8"))
    nbformat.validate(data)
    namespace = {"__name__": "__main__"}
    count = 0
    for i, cell in enumerate(data["cells"]):
        if cell["cell_type"] != "code":
            continue
        count += 1
        assert all(o["output_type"] != "error" for o in cell["outputs"])
        code = compile("".join(cell["source"]), f"{book.name} cell {i+1}", "exec")
        with contextlib.redirect_stdout(io.StringIO()):
            exec(code, namespace)
    print(book.name, count, "cells passed")
