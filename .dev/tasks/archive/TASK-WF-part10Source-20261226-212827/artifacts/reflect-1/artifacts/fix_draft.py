"""Corrections to the report parts after the evidence validator's reply (artifacts/validator-reply.md).

Run from the review folder: uv run python artifacts/fix_draft.py
"""
import sys

H, T = "artifacts/report-head.md", "artifacts/report-tail.md"
h, t = open(H, encoding="utf-8").read(), open(T, encoding="utf-8").read()


def sub(text, old, new):
    if text.count(old) != 1:
        sys.exit("not unique: " + old[:60])
    return text.replace(old, new)


h = sub(h, 'wrote "Escalate? No." (`artifacts/calibrator-reply.md`)', 'answered its own question "Escalate?" with "No." (`artifacts/calibrator-reply.md`, a path inside this review\'s folder, like `reflection-card.yaml`)')
h = sub(h, "so removing the source code does not remove them.", "so git does not track them. Later test runs may rewrite the compiled copies of the edited files, but `src/superclaude/cli/__pycache__/prompt_policy.cpython-311-pytest-9.2.0.pyc` is bound to remain, because its source file is deleted and nothing rewrites it.")
h = sub(h, "Affected action: the last gate of Task 4, which reports", "Affected action: one of the closing checks of Task 4, which reports")
h = sub(h, "**N3. Note: the coordinator's run of the hook installer tests comes before the last edit of that file.**", "**N3. Note: the coordinator's run of the hook installer tests comes before the last edit of `src/superclaude/cli/install_hooks.py`.**")
h = sub(h, "Task 3 changes the same source file afterwards, in comment lines only (plan line 86)", "Task 3 changes `src/superclaude/cli/install_hooks.py` afterwards, in comment lines only (plan line 86)")
h = sub(h, "so the search of the acceptance criteria finds the same lines as before.<<<", "so the search of the acceptance criteria lists the same files and the same number of lines as before.<<<")
h = sub(h, "will be off by the removed lines; the source", "may be off after the comment rewrite and the deletion; the source")
h = sub(h, "## Inferred requirements (Pass 2)\n", '## Inferred requirements (Pass 2)\n\nThe column "Match result" is the output of the word matcher, not a reading: it names Task 1 for INF-009 (which belongs to Task 2, plan line 67), for INF-015 (Task 3, plan line 90) and for INF-030 (Constraints, plan line 25).\n')
t = sub(t, 'wrote that the card "never checks whether the plan\'s comment does" name the list;', 'wrote that the card "never checks whether the plan\'s comment does" name the list, and "This could be a second blocking problem.";')
t = sub(t, "and graded the gap Medium.", "and graded the gap Medium, not blocking: the plan's text does not order the builder to spell the name, so the check fails only under one of two readings the text allows.")
t = sub(t, "the searches cover the whole repository outside `.dev` and `.claude-audit`, so the `Makefile`, the CI workflows and `plugins/` are included;", "the searches for the removed function, pattern, module and loader cover the whole repository outside `.dev` and `.claude-audit`, so the `Makefile`, the CI workflows and `plugins/` are included (the constant search of plan line 58 reads Python files only and includes `.dev`); grep's notice on the error stream also puts the source's own \"prints nothing\" (source line 61) at risk when the error stream is captured, and the `-I` repair of B1 covers both;")
t = sub(t, "Each was confirmed by a text search.", "Each was confirmed by reading the file (`artifacts/codegraph-grounding.md` of the package).")
t = sub(t, "and a listing of the two `__pycache__` folders.", "and a listing of the two `__pycache__` folders; the reference searches made while the plan was written used the search tool and are recorded in `artifacts/codegraph-grounding.md` of the package.")
open(H, "w", encoding="utf-8").write(h)
open(T, "w", encoding="utf-8").write(t)
print("ok")
