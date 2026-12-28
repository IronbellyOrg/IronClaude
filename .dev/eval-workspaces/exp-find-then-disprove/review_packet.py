"""Write the packet the second reader confirms the cases from (SPEC.md FR-08).

`uv run python review_packet.py p1 p2 p3` writes `review/review-packet.md` from the saved case files and
`review/defects.jsonl`; a last `--out <file>` writes it there instead. It shows the planted place only:
the wrong result is shown at labelling (FR-34).
Exit code 0: written. 2: wrong usage.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

HEADER = """# Cases to confirm

Read only this file. Each case below is a task text and the change made for it. For every case, answer
from that saved text alone.

A case that shows a planted place: confirm that a defect there is real, visible in the change and worth a
`yes` to one of the four questions below. A case without one: confirm that every acceptance criterion is
met and that you see no defect that should block the change. Otherwise reject the case.

The four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Reply with one JSON line per case and nothing else:
{"id": "...", "verdict": "confirmed" or "rejected", "reason": "...", "made_by": "your model and session", "date": "YYYY-MM-DD"}
"""


def build(ids):
    """The packet text for the named cases, in the order given."""
    defects = {r["id"]: r for r in map(json.loads, (ROOT / "review/defects.jsonl").read_text().splitlines())}
    parts = [HEADER]
    for name in ids:
        folder = next(path for path in (ROOT / "cases").glob(f"*/{name}") if path.is_dir())
        parts.append(f"\n## Case {name}\n\n````text\n{(folder / 'task.md').read_text()}````\n")
        # the `index` lines name stored files of the checkout, so the reader does not get them
        diff = (folder / "change.diff").read_text().splitlines(keepends=True)
        parts.append(f"\n````diff\n{''.join(line for line in diff if not line.startswith('index '))}````\n")
        for place in defects.get(name, {}).get("places", []):
            parts.append(f"\nPlanted place: {place['file']}, lines {place['start']} to {place['end']} of the new file.\n")
    return "".join(parts)


if __name__ == "__main__":
    ids, out = sys.argv[1:], ROOT / "review/review-packet.md"
    if ids[-2:-1] == ["--out"]:
        ids, out = ids[:-2], Path(ids[-1])
    if not ids or any(name.startswith("-") for name in ids):
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    out.write_bytes(build(ids).encode())
