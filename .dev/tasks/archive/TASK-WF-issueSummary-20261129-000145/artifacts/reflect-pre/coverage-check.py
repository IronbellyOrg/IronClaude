"""Recompute quote-pinned containment with one recorded fixed stopword set."""
import json
import re
from pathlib import Path

STOP = set("a an the and or but if as at by for from in into of on to with without is are was were be been being can could do does did has have had may might must shall should will would it its this that these those such only not no then than when where whether also".split())

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.casefold())) - STOP


def best(quote, tasks):
    tokens = words(quote)
    ratios = [len(tokens & words(task)) / len(tokens) if tokens else 0 for task in tasks]
    index = max(range(len(tasks)), key=ratios.__getitem__)
    return index + 1 if ratios[index] >= 0.6 else None, round(ratios[index], 4)


assert best("the alpha and beta", ["alpha beta", "alpha"])[0] == 1
assert best("alpha beta gamma delta", ["alpha beta", "other"])[0] is None
assert best("alpha", ["alpha", "alpha"])[0] == 1
root = Path(__file__).resolve().parent
source = (root.parent.parent / "source.md").read_text()
plan = (root.parent.parent / "TASK-WF-issueSummary-20261129-000145.md").read_text()
tasks = re.split(r"^## Task \d+:.*$", plan, flags=re.M)[1:]
assert len(tasks) == 3
rows = []
for line in (root / "coverage.md").read_text().splitlines():
    if line.startswith("| INF-"):
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        rows.append((cells[0], cells[1], int(cells[2].split(":")[-1])))
for row in [
    ("INF-021", "whether the company gateway serves `glm-5.4`, `qwen4-max` and `muse-ember-1.0` to this user", 24),
    ("INF-022", "whether the gateway accepts a request for a model in no allowed tier", 24),
]:
    if row[0] not in {existing[0] for existing in rows}:
        rows.append(row)
assert len(rows) == 22
result = []
for ident, quote, line in rows:
    assert quote in source.splitlines()[line - 1], ident
    task, ratio = best(quote, tasks)
    result.append(dict(id=ident, quote=quote, source="inferred", line=line, task=task, ratio=ratio))
matched = sum(row["task"] is not None for row in result)
print(json.dumps(dict(stopwords=sorted(STOP), rows=result, parsed=0, inferred=len(rows), matched=matched, coverage_pct=None, coverage_pct_union=round(matched / len(rows), 4), S_dev_density=round(1 - matched / len(rows), 4)), indent=2))
