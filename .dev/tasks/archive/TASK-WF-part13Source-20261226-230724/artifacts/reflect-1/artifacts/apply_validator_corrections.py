"""Apply the evidence validator's corrections, each exactly once per file. Run from the checkout root."""
from pathlib import Path

O = Path(".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/artifacts/reflect-1")
D = O / "adversarial/adversarial"

N1_NEW = ("Among changelog lines, source line 23 allows the plugin's name only in released ones, "
          "while source line 16 requires a new Unreleased entry that names the change; "
          "plan line 140 already lists the new part 13 entry as an allowed hit.")
N1_OLD = ("Source line 23 allows the plugin's name only in released changelog lines, "
          "while source line 16 requires a new Unreleased entry that names the change; "
          "plan line 140 already lists the new part 13 entry as an allowed hit.")
BOTH = [
    ('plan line 24 says "the tests an acceptance check names as failing".',
     'plan line 24 should say "the tests an acceptance check names as failing" where it now says "Changed tests".'),
    ('plan line 124 says "plain top-level settings".',
     'plan line 124 should say "plain top-level settings" where it now says "top-level keys without the catalog".'),
    ("The executor updates the description when it builds Task 3",
     "The executor can update the description when it builds Task 3"),
    (N1_OLD, N1_NEW),
]
EDITS = {
    D / "merged-verdict.yaml": BOTH + [("line_start: 1386, line_end: 1418}", "line_start: 1386, line_end: 1436}")],
    D / "refactor-plan.md": BOTH + [("test file 1386-1418.", "test file 1386-1436.")],
    O / "artifacts/build_report.py": [
        ("Read literally the source allows the plugin's name only in released changelog lines, yet requires a new entry under Unreleased.",
         "Among changelog lines, source line 23 allows the plugin's name only in released ones, yet source line 16 requires a new entry under Unreleased."),
    ],
}
for path, pairs in EDITS.items():
    text = path.read_text()
    for old, new in pairs:
        assert text.count(old) == 1, (str(path), old[:60], text.count(old))
        text = text.replace(old, new)
    path.write_text(text)
    print("ok", path.name, len(pairs))
