"""Deterministic quantitative scoring (base-selection step) for the W11 spec variants.

Heuristics, fixed here so that two runs on the same files give the same numbers.
Run: uv run python -I score_quant.py <variant files...>
"""

import re
import sys
from pathlib import Path

# Source requirements = the four success criteria and the hard constraints of seed-brief.md,
# each as one regex that must match somewhere in the variant.
REQUIREMENTS = {
    "where the retry runs": r"next cycle|same cycle",
    "how the record remembers the spent retry": r"retry_at|retry_spent|spent",
    "what each Orca reply does": r"reply|replay.*(success|refus|lost)",
    "unverified list with live-test step": r"FU-1",
    "unverified fallback": r"unfavourable|fallback|if unfavourable|Fallback",
    "Q2 with answer lines": r"Q2",
    "named test: first reply lost then success": r"lost.*(then|and).*(success|launched)|first_reply_lost|first_lost",
    "named test: retry also lost": r"also[_ ]lost|RetryReplyAlsoLost",
    "named test: unknown id": r"unknown[_ ]?(or[_ ]expired)?[_ ]?id|UnknownOrExpiredId|refused_unknown",
    "named test: first launch had succeeded": r"marker[_ ]present|FirstLaunchActuallySucceeded|marker_present",
    "id-path prerequisite": r"OPERATION_ID_PATHS",
    "never a fresh launch": r"fresh (launch|relaunch)",
    "at most one retry": r"one retry|one replay|at most one|never retried again|no second",
    "day cap unchanged": r"day.cap",
    "claim marker first": r"marker",
}

VAGUE = re.compile(
    r"\b(appropriate|as needed|properly|adequate|should consider|might|various|etc\.|best practices)\b",
    re.I,
)
CONCRETE = re.compile(
    r"`[^`]+`"  # a named identifier, path or value
    r"|\b\d+(?:\.\d+)?[- ]?(?:s|seconds?|minutes?|hours?|h|ms|words?)\b"
    r"|\b[A-Z]{1,3}-\d+\b"  # FR-1, T-14, INV-3 style ids
)


def h2_count(text: str) -> int:
    return len(re.findall(r"^## ", text, re.M))


def dependency_completeness(text: str) -> tuple[int, int]:
    defined_fr = set(re.findall(r"^[-*]?\s*\**(FR-\d+)", text, re.M))
    refs_fr = [m for m in re.findall(r"\b(FR-\d+)\b", text)]
    defined_t = set(re.findall(r"\|\s*(T-\d+)\s*\|", text)) | set(
        re.findall(r"^[-*]?\s*\**(T-\d+)", text, re.M)
    )
    refs_t = re.findall(r"\b(T-\d+)\b", text)
    # T-1..T-13 live in the design document, not in the variant: external, excluded.
    refs_t = [r for r in refs_t if int(r[2:]) >= 14]
    refs = refs_fr + refs_t
    resolved = [r for r in refs if r in defined_fr or r in defined_t]
    return len(resolved), len(refs)


def main() -> None:
    rows = []
    for name in sys.argv[1:]:
        text = Path(name).read_text(encoding="utf-8")
        matched = sum(1 for rx in REQUIREMENTS.values() if re.search(rx, text, re.I | re.S))
        concrete = len(CONCRETE.findall(text))
        vague = len(VAGUE.findall(text))
        ok, total = dependency_completeness(text)
        rows.append(
            {
                "file": Path(name).name,
                "RC": matched / len(REQUIREMENTS),
                "matched": matched,
                "SR": concrete / (concrete + vague) if concrete + vague else 0.0,
                "concrete": concrete,
                "vague": vague,
                "DC": ok / total if total else 1.0,
                "refs": f"{ok}/{total}",
                "h2": h2_count(text),
            }
        )
    top = max(r["h2"] for r in rows)
    for r in rows:
        r["SC"] = r["h2"] / top
    for r in rows:
        print(
            f"{r['file']}: RC={r['RC']:.3f} ({r['matched']}/{len(REQUIREMENTS)}) "
            f"SR={r['SR']:.3f} (concrete {r['concrete']}, vague {r['vague']}) "
            f"DC={r['DC']:.3f} ({r['refs']}) SC={r['SC']:.3f} (H2 {r['h2']})"
        )


main()
