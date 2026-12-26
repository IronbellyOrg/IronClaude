"""Apply the evidence validator's corrections to the merged verdict and the refactor plan, each exactly once.

Run once from the checkout root. A second run fails on the first assert (the old text is gone).
"""

from pathlib import Path

D = Path(__file__).resolve().parent.parent / "adversarial" / "adversarial"
V = D / "merged-verdict.yaml"
R = D / "refactor-plan.md"

BOTH = [
    ("No key: as the first case, but the old entry has no `NAME`; the output does not hold",
     "No key: same setup as the first case, but the old entry has no `NAME`; the result is `True` and the output does not hold"),
    ("A Claude Code that fills in the variable when a server is added would still end",
     "A Claude Code that fills in the variable when a server is added, and also fills in references when it starts a server, would still end"),
    ("the fault-finder agrees that the wording covers both paths (INV-013).",
     "the fault-finder (INV-013) says the wording \"os and pytest\" covers both paths only if this note is applied, and a Note is not repaired by the review route."),
    ("(installer lines 1152-1158) can no longer be reached; plan line 89 has its comment rewritten but leaves the branch.",
     "(installer lines 1152-1158) runs only when the second lookup fails or times out after the first one succeeded; its comment (installer lines 1153-1155) still speaks of a substring match, and plan line 89 names only the comment at installer lines 1145-1149 for rewriting, while the criterion of plan line 94 covers the left-over comment."),
    ("None. Dead code that changes no behaviour; the executor may remove the branch when it rewrites the comment.",
     "None by the review route. The branch stays, because the second lookup returns nothing when `claude mcp get` fails or times out; the executor rewrites the branch's comment under the criterion of plan line 94."),
]
ONLY_V = [
    ("line_start: 1188, line_end: 1193}", "line_start: 1188, line_end: 1229}"),
    ("line_start: 89, line_end: 89}", "line_start: 89, line_end: 94}"),
    ('"Returned as ADDRESSED; needs no change. Supports N3."',
     '"Returned as ADDRESSED on the condition that the note N3 is applied; N3 is a Note and is not repaired by the review route."'),
]
ONLY_R = [
    ("installer 1188-1193;", "installer 1188-1229;"),
    ("- Citations: plan 89; installer 1150-1158.", "- Citations: plan 89-94; installer 1150-1158."),
    ("INV-013 supports N3", "INV-013 holds only if the note N3 is applied"),
]


def apply(path, pairs):
    text = path.read_text(encoding="utf-8")
    for old, new in pairs:
        assert text.count(old) == 1, (path.name, text.count(old), old[:60])
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")
    print(path.name, len(pairs), "replacements")


apply(V, BOTH + ONLY_V)
apply(R, BOTH + ONLY_R)
