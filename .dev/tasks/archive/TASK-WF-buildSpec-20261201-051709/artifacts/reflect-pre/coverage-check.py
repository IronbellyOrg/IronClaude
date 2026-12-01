"""Pass 1 (ID regex) and Pass 2 (quote-pinned inference) containment match, one recorded stopword set.

Run from the package folder's reflect-pre directory:  uv run python -I coverage-check.py
Each inferred row is a verbatim quote of source.md; its line is found by searching the source.
"""
import json
import re
from pathlib import Path

STOP = set("a an the and or but if as at by for from in into of on to with without is are was were be been being can could do does did has have had may might must shall should will would it its this that these those such only not no then than when where whether also".split())
ID = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")

QUOTES = [
    "Do NOT build the three follow-up issues",
    "Do NOT edit workflow's reflect call or Waves 0 and 2",
    "Do not change reflect's `SKILL.md`, contract (stays 1.9.0), rubric or parser.",
    "After the edits run `make sync-dev` and `make verify-sync`.",
    "Installed primitives must not name `src/superclaude/` paths",
    "`body_sha256` is the SHA-256 of the UTF-8 bytes of the decoded issue body",
    "`items_sha256` is the SHA-256 of the rendered bullet lines joined with `\\n`",
    "With zero items the block is the two marker lines only",
    "more than 999 items is an error",
    "Nested items fold into their parent, joined with `; `",
    "A sentence that merely contains such a word is kept.",
    "the first is kept and ordinals stay contiguous",
    "the hyphen of every token that `ID_REGEX` matches",
    "on any failure it removes an earlier `--out` file, so no stale criteria survive",
    "`append` refuses (exit 3, nothing written) a criteria file whose bullets do not match its own marker",
    "the step fails open and never stops a claim or a chain",
    "A failure is one warning line in the final output, never a STOP",
    "every `/sc:design` step gets `--output <design file>`",
    "the row count stays 6",
    "The append replaces any block already in the design file",
    "put the IDs a task delivers on one `Covers:` line in that task's body",
    "every `REQ-` ID that block defines appears on a `Covers:` line inside a `## Task N:` body",
    "reflect never reads the summary's `Complexity:` or `Effort estimate:` lines",
    "no field is added or redefined",
    "pins the `ID_REGEX` line",
    "the two `plugins/superclaude/skills/sc-workflow-protocol/refs/` files equal their `src/` copies",
    "`pre-issue-criteria-cited`: a summary-shaped spec with a block",
    "`pre-issue-criteria-uncited`: the same spec with no `Covers:` lines",
    "`pre-issue-criteria-id-only`: `Covers:` lines name every ID",
    "`pre-issue-criteria-id-in-constraints`: an ID only under Constraints",
    "`pre-issue-criteria-escalation`: valid, cited criteria",
    "`pre-no-block-invariance`: the existing `pre-trivial-coverage-gap` input rerun",
    "stage `src/`, `plugins/` and `tests/` only, never `.claude/`",
    "No carry is needed where the plan is made from the summary itself",
    "A re-claim (allowed and idempotent, `:43`) rewrites the summary from its template and appends again",
]


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.casefold())) - STOP


def best(quote, tasks):
    tokens = words(quote)
    ratios = [len(tokens & words(task)) / len(tokens) if tokens else 0 for task in tasks]
    index = max(range(len(tasks)), key=ratios.__getitem__)
    return (index + 1 if ratios[index] >= 0.6 else None), round(ratios[index], 4)


assert best("the alpha and beta", ["alpha beta", "alpha"])[0] == 1
assert best("alpha beta gamma delta", ["alpha beta", "other"])[0] is None

root = Path(__file__).resolve().parent
pkg = root.parent.parent
source_lines = (pkg / "source.md").read_text().splitlines()
plan = (pkg / "TASK-WF-buildSpec-20261201-051709.md").read_text()
tasks = re.split(r"^## Task \d+:.*$", plan, flags=re.M)[1:]
assert len(tasks) == 11, len(tasks)

# Pass 1: IDs outside fenced code
parsed, fence = {}, None
for number, line in enumerate(source_lines, 1):
    stripped = line.lstrip()
    mark = re.match(r"(```|~~~)", stripped)
    if mark:
        fence = None if fence and stripped.startswith(fence) else (fence or mark.group(1))
        continue
    if fence:
        continue
    for token in ID.findall(line):
        parsed.setdefault(token, number)
parsed_rows = [dict(id=t, line=n, task=best(t, tasks)[0]) for t, n in parsed.items()]

# Pass 2: inferred rows
rows = []
for index, quote in enumerate(QUOTES, 1):
    hits = [n for n, line in enumerate(source_lines, 1) if quote in line]
    assert hits, f"quote not found: {quote}"
    task, ratio = best(quote, tasks)
    rows.append(dict(id=f"INF-{index:03d}", quote=quote, line=hits[0], task=task, ratio=ratio))
matched = sum(r["task"] is not None for r in rows)
out = dict(
    stopwords=sorted(STOP),
    parsed=len(parsed_rows),
    parsed_rows=parsed_rows,
    inferred=len(rows),
    matched=matched,
    coverage_degraded="parsed-sparse" if len(rows) > len(parsed_rows) else None,
    coverage_pct_union=round(matched / len(rows), 4),
    S_dev_density=round(1 - matched / len(rows), 4),
    rows=rows,
)
print(json.dumps(out, indent=2))
