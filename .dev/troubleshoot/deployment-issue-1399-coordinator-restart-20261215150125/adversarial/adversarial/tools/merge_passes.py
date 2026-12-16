"""Check both scoring passes and list the criterion-variant pairs where they disagree.

Reads scoring/pass{1,2}-variant-N.json (30 rows each), writes disagreements.json.
Exit 1 and a message on any invalid or incomplete pass file.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
VARIANTS = ["variant-1", "variant-2", "variant-3"]
RUBRIC_TEXT = (
    Path.home() / ".claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md"
)


def rubric_ids() -> list[str]:
    text = (
        RUBRIC_TEXT.read_text(encoding="utf-8")
        .split("## A.2 ", 1)[1]
        .split("## A.3 ", 1)[0]
    )
    return re.findall(r"^[1-5]\. \[([A-Z]+-[1-5])\]", text, re.M)


def load(path: Path, ids: list[str]) -> dict[str, dict]:
    rows = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(rows, list):
        raise ValueError(f"{path.name}: not a list")
    got = [r.get("id") for r in rows]
    if sorted(got) != sorted(ids) or len(set(got)) != len(got):
        missing = sorted(set(ids) - set(got))
        extra = sorted(set(got) - set(ids))
        raise ValueError(
            f"{path.name}: ids wrong; missing={missing} extra={extra} count={len(got)}"
        )
    for r in rows:
        if r.get("verdict") not in ("MET", "NOT MET"):
            raise ValueError(
                f"{path.name}/{r.get('id')}: bad verdict {r.get('verdict')!r}"
            )
        for field in ("claim", "evidence"):
            if not isinstance(r.get(field), str) or not r[field].strip():
                raise ValueError(f"{path.name}/{r.get('id')}: empty {field}")
        if r["verdict"] == "MET" and r["evidence"].strip().casefold().startswith(
            "no evidence found"
        ):
            raise ValueError(f"{path.name}/{r['id']}: MET with no-evidence text")
    return {r["id"]: r for r in rows}


def main() -> int:
    ids = rubric_ids()
    assert len(ids) == 30, len(ids)
    out = []
    summary = {}
    try:
        for v in VARIANTS:
            n = v.split("-")[1]
            p1 = load(BASE / "scoring" / f"pass1-variant-{n}.json", ids)
            p2 = load(BASE / "scoring" / f"pass2-variant-{n}.json", ids)
            diff = [i for i in ids if p1[i]["verdict"] != p2[i]["verdict"]]
            summary[v] = {
                "pass1_met": sum(r["verdict"] == "MET" for r in p1.values()),
                "pass2_met": sum(r["verdict"] == "MET" for r in p2.values()),
                "disagreements": diff,
            }
            for i in diff:
                out.append({"variant": v, "id": i, "pass_1": p1[i], "pass_2": p2[i]})
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"INVALID: {exc}")
        return 1
    (BASE / "scoring" / "disagreements.json").write_text(
        json.dumps(out, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
