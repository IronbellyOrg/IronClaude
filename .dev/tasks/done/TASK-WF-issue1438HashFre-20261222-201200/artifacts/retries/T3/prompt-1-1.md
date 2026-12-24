f6f569f6d40b7681b69e2d2f2e5702a5a1a84bd6
Review one task for spec compliance.

Task brief: ## Task 3: Add the consensus and average aggregation module

Depends on: Task 2

Create `src/superclaude/cli/review/grader.py` with pure functions and no model call: `aggregate(seat_verdicts, mode)` takes a mapping of seat id to a mapping of claim id to a blocking boolean and returns, per claim id, the verdict (True, False or None for a tie), the score (the share of seats saying blocking) and the votes; modes are `majority`, `unanimous` and `average` as the analysis plan defines them; `GraderError` is raised for an unknown mode, no seats, or seats that do not grade the same claim ids. The module imports nothing from `src/superclaude/cli/review/decide/`. It is part of the frozen scorer set, so it must be final and formatter-stable (`scripts/ruff.sh format --check` clean) before Task 9. Create `tests/review/test_review_grader.py`.

Covers: REQ-1438002

Acceptance criteria:
T3.AC1: `aggregate` returns the consensus or average verdict for one, two and three seats in each of the three modes, with a tie giving None, and the result does not depend on seat order.
T3.AC2: `tests/review/test_review_grader.py` tests every mode, the tie cases, the three refusals of `GraderError`, and determinism; the file fails with an import error before `src/superclaude/cli/review/grader.py` exists and passes after.
T3.AC3: `uv run pytest tests/review/test_review_grader.py -v` passes and the module has no import from `superclaude.cli.review.decide`.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: f6f569f6d40b7681b69e2d2f2e5702a5a1a84bd6
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t3-test.log b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t3-test.log
new file mode 100644
index 000000000..70ec3015f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t3-test.log
@@ -0,0 +1,6 @@
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+======================== 22 passed, 1 warning in 1.47s =========================
+2 files already formatted
+All checks passed!
diff --git a/src/superclaude/cli/review/grader.py b/src/superclaude/cli/review/grader.py
new file mode 100644
index 000000000..424c3cb2c
--- /dev/null
+++ b/src/superclaude/cli/review/grader.py
@@ -0,0 +1,74 @@
+"""Consensus and average aggregation of grader verdicts (issue 1438).
+
+Pure functions, no model call. A seat is one grader call; each seat grades the same claim
+ids with a boolean (True means blocking). `aggregate` combines the seats per claim:
+
+- `majority`: True when more than half of the seats say blocking, False when more than half say
+  minor, None (a tie) otherwise; only an exact tie of an even seat count gives None.
+- `unanimous`: True when every seat says blocking, False when every seat says minor, None otherwise.
+- `average`: the score is the share of seats saying blocking; True above 0.5, False below, None at
+  exactly 0.5. With boolean seat verdicts this equals `majority`; it stays a separate mode because
+  the score is reported and a seat may later give a graded answer.
+
+The result does not depend on seat order. Standard library only; nothing is imported from the
+Decide evaluation package, so this module can join a frozen scorer set.
+"""
+
+from __future__ import annotations
+
+from collections.abc import Mapping
+from dataclasses import dataclass
+from fractions import Fraction
+
+MODES = ("majority", "unanimous", "average")
+
+
+class GraderError(Exception):
+    """An aggregation was refused: unknown mode, no seats, mismatched claim ids or a non-boolean verdict."""
+
+
+@dataclass(frozen=True)
+class ClaimResult:
+    """The aggregate of one claim: `verdict` (True, False or None for a tie), `score` (the share of
+    seats saying blocking) and `votes` (blocking and minor counts)."""
+
+    verdict: bool | None
+    score: float
+    votes: tuple[int, int]
+
+
+def _decide(mode: str, blocking: int, seats: int) -> bool | None:
+    minor = seats - blocking
+    if mode == "majority":
+        return True if 2 * blocking > seats else False if 2 * minor > seats else None
+    if mode == "unanimous":
+        return True if blocking == seats else False if minor == seats else None
+    share = Fraction(blocking, seats)
+    return True if share > Fraction(1, 2) else False if share < Fraction(1, 2) else None
+
+
+def aggregate(
+    seat_verdicts: Mapping[str, Mapping[str, bool]], mode: str
+) -> dict[str, ClaimResult]:
+    """Combine the seats into one `ClaimResult` per claim id (claim ids in sorted order)."""
+    if mode not in MODES:
+        raise GraderError(f"unknown mode {mode!r}; expected one of {', '.join(MODES)}")
+    if not seat_verdicts:
+        raise GraderError("no seats to aggregate")
+    claim_sets = {frozenset(claims) for claims in seat_verdicts.values()}
+    if len(claim_sets) != 1:
+        raise GraderError("seats do not grade the same claim ids")
+    ids = sorted(next(iter(claim_sets)))
+    seats = len(seat_verdicts)
+    out: dict[str, ClaimResult] = {}
+    for cid in ids:
+        votes = [claims[cid] for claims in seat_verdicts.values()]
+        if any(not isinstance(v, bool) for v in votes):
+            raise GraderError(f"claim {cid}: a seat verdict is not a boolean")
+        blocking = sum(votes)
+        out[cid] = ClaimResult(
+            _decide(mode, blocking, seats),
+            blocking / seats,
+            (blocking, seats - blocking),
+        )
+    return out
diff --git a/tests/review/test_review_grader.py b/tests/review/test_review_grader.py
new file mode 100644
index 000000000..d3fdfa8f6
--- /dev/null
+++ b/tests/review/test_review_grader.py
@@ -0,0 +1,117 @@
+"""Consensus and average aggregation of grader verdicts (issue 1438, Task 3)."""
+
+import itertools
+import re
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.review.grader import MODES, GraderError, aggregate
+
+MODULE = Path(__file__).resolve().parents[2] / "src/superclaude/cli/review/grader.py"
+
+
+def seats(*rows):
+    """Seats s1..sN, each a mapping of claim c1..cK to a boolean."""
+    return {
+        f"s{i}": {f"c{j}": v for j, v in enumerate(row, 1)}
+        for i, row in enumerate(rows, 1)
+    }
+
+
+def verdicts(result):
+    return {cid: r.verdict for cid, r in result.items()}
+
+
+@pytest.mark.parametrize("mode", MODES)
+def test_one_seat_returns_its_own_verdict(mode):
+    assert verdicts(aggregate(seats((True, False)), mode)) == {
+        "c1": True,
+        "c2": False,
+    }
+
+
+@pytest.mark.parametrize(
+    "mode,expected",
+    [
+        ("majority", {"c1": True, "c2": False, "c3": None, "c4": None}),
+        ("unanimous", {"c1": True, "c2": False, "c3": None, "c4": None}),
+        ("average", {"c1": True, "c2": False, "c3": None, "c4": None}),
+    ],
+)
+def test_two_seats_split_is_a_tie(mode, expected):
+    two = seats((True, False, True, False), (True, False, False, True))
+    assert verdicts(aggregate(two, mode)) == expected
+
+
+@pytest.mark.parametrize(
+    "mode,expected",
+    [
+        ("majority", {"c1": True, "c2": True, "c3": False, "c4": False}),
+        ("unanimous", {"c1": True, "c2": None, "c3": None, "c4": False}),
+        ("average", {"c1": True, "c2": True, "c3": False, "c4": False}),
+    ],
+)
+def test_three_seats(mode, expected):
+    three = seats(
+        (True, True, False, False),
+        (True, True, True, False),
+        (True, False, False, False),
+    )
+    assert verdicts(aggregate(three, mode)) == expected
+
+
+def test_score_and_votes_are_the_blocking_share():
+    result = aggregate(seats((True,), (True,), (False,)), "majority")
+    assert result["c1"].score == pytest.approx(2 / 3)
+    assert result["c1"].votes == (2, 1)
+    assert result["c1"].verdict is True
+
+
+@pytest.mark.parametrize("mode", MODES)
+def test_result_does_not_depend_on_seat_order(mode):
+    base = seats((True, False, True), (False, False, True), (True, True, False))
+    names = list(base)
+    expected = aggregate(base, mode)
+    for order in itertools.permutations(names):
+        assert aggregate({n: base[n] for n in order}, mode) == expected
+
+
+@pytest.mark.parametrize("mode", MODES)
+def test_is_deterministic(mode):
+    one = seats((True, False), (False, False))
+    assert aggregate(one, mode) == aggregate(one, mode)
+
+
+def test_claim_ids_come_back_in_sorted_order():
+    swapped = {"s1": {"b": True, "a": False}}
+    assert list(aggregate(swapped, "majority")) == ["a", "b"]
+
+
+def test_unknown_mode_is_refused():
+    with pytest.raises(GraderError, match="unknown mode"):
+        aggregate(seats((True,)), "median")
+
+
+def test_no_seats_is_refused():
+    with pytest.raises(GraderError, match="no seats"):
+        aggregate({}, "majority")
+
+
+def test_seats_with_different_claim_ids_are_refused():
+    with pytest.raises(GraderError, match="same claim ids"):
+        aggregate({"s1": {"a": True}, "s2": {"b": True}}, "majority")
+    with pytest.raises(GraderError, match="same claim ids"):
+        aggregate({"s1": {"a": True, "b": True}, "s2": {"a": True}}, "majority")
+
+
+def test_a_non_boolean_verdict_is_refused():
+    with pytest.raises(GraderError, match="not a boolean"):
+        aggregate({"s1": {"a": 1}}, "majority")
+
+
+def test_module_does_not_import_the_decide_package():
+    text = MODULE.read_text(encoding="utf-8")
+    assert not re.search(
+        r"^\s*(from|import)\s+superclaude\.cli\.review\.decide", text, re.M
+    )

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
