"""Fill the inferred-requirements table of the report draft and the union list of the contract."""
import re
import sys
from pathlib import Path

out = Path(sys.argv[1])
rows = []
for line in (out / "artifacts/coverage-matrix.md").read_text().splitlines():
    cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
    if len(cells) == 9 and cells[0].startswith("INF-"):
        rows.append(cells)
assert rows, "no inferred rows parsed"
table = ["| INF id | Verbatim quote | Citation (file:line) | Match result |", "|---|---|---|---|"]
unmapped = []
for c in rows:
    matched = c[2] != "[]"
    if not matched:
        unmapped.append(c[0])
    cite = "source.md:" + c[4].rsplit(":", 1)[1]
    table.append(f"| {c[0]} | {c[8]} | {cite} | {'tasks ' + c[2] if matched else 'unmatched'} |")
draft = out / "REPORT.md.draft"
text = draft.read_text()
assert "{{INF_TABLE}}" in text
draft.write_text(text.replace("{{INF_TABLE}}", "\n".join(table)))
contract = out / "return-contract.yaml"
ctext = contract.read_text()
assert "{{UNMAPPED_UNION}}" in ctext
contract.write_text(ctext.replace("{{UNMAPPED_UNION}}", "[" + ", ".join(unmapped) + "]"))
print(len(rows), len(unmapped), unmapped)
