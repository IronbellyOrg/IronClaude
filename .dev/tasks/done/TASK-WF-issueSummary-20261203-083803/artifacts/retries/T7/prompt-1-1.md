f72be8180e0849efecd8a38fd556a406ae079a74
Review one task for spec compliance.

Task brief: Task T7 (Task 7). Section of the plan:

## Task 7: Let the paid caps, the admission ceilings and the failed-case limit be raised by environment for this issue's runs

In `tests/paid/budget.py`, `CAP_USD = 25.0` and `CAP_CALLS = 600` (about lines 31-33) are fixed constants, `admit()` (about lines 151-161) refuses a case past `ADMIT_USD = 22.0` or `ADMIT_CALLS = 540` (about lines 32 and 34), and `MAX_FAILED_CASES = 2` (about line 35) halts the suite after two failed cases. The owner lifted the budget for this issue's paid runs, so overriding only the two caps would leave admission refusing at 22 USD or 540 calls. Add optional overrides read from the environment at call time through one small helper (the environment value when set, else the module constant; call time, so tests can set the environment without re-importing the module): `IRONCLAUDE_PAID_CAP_USD`, `IRONCLAUDE_PAID_CAP_CALLS`, `IRONCLAUDE_PAID_ADMIT_USD`, `IRONCLAUDE_PAID_ADMIT_CALLS` and `IRONCLAUDE_PAID_MAX_FAILED_CASES`, and use them where the constants are compared (about lines 146, 148, 153, 158 and 165). A value that does not parse raises a `ValueError` naming the variable; it never falls back silently to the default. Leave `MAX_RETRIES` and the no-Opus rule unchanged, and keep every default as it is when the variables are unset.

Add tests in `tests/paid/test_budget.py`: the defaults with no variables set; an override of each of the five; admission above the old 22 USD and 540-call ceilings when the admission overrides are set; and an invalid value raising a `ValueError` that names the variable.

Acceptance criteria:
T7.AC1: `uv run pytest tests/paid/test_budget.py -v` passes with the default, override, admission-above-old-ceiling and invalid-value tests.
T7.AC2: With no variables set the caps, the admission ceilings, the failed-case limit and the existing budget tests behave exactly as before.
Global constraints: ## Constraints

- Start from origin/integration (PR 1117 is merged, commit 806810a3a); this worktree already has it.
- The owner lifted the budget cap for this issue's paid runs, and live model runs that are part of this plan are approved. Any flip of a setting still needs its own card.
- Work only on the four findings, the `[ASK-RELAY]` line, the cap overrides the lifted budget needs and the paid rerun. The four findings are fixed and unit-tested without paid spend before any paid run.
- Decision on how the `[ASK-RELAY]` line is produced (the source says it must be taken before any paid rerun): the owner's approval of this plan, given by running its implement command, is that decision. It is option a (keep the model coordinator and harden its brief) plus option c (a missing line fails with the coordinator's reply attached). Having the harness print the line itself (option b) changes what case C1 proves and is not used without the owner's approval in chat. The relay body needs no change: its first line already is the `[ASK-RELAY]` line (`tests/asks/test_asks.py:288`).
- Paid cases C0 to C6 run under the suite's existing rules: `--paid-run` and `IRONCLAUDE_PAID_RUN=1`, no Opus model id, a skipped case is never a pass.
- Python is run with `uv run` only.
Start sha: f72be8180e0849efecd8a38fd556a406ae079a74
Diff against the start snapshot: diff --git a/tests/paid/budget.py b/tests/paid/budget.py
index d63df3e7a..5a232230c 100644
--- a/tests/paid/budget.py
+++ b/tests/paid/budget.py
@@ -18,6 +18,7 @@ record count as the call count.
 from __future__ import annotations
 
 import json
+import os
 from collections.abc import Mapping
 from dataclasses import dataclass, field
 from pathlib import Path
@@ -35,6 +36,34 @@ ADMIT_CALLS = 540
 MAX_FAILED_CASES = 2
 MAX_RETRIES = 2
 
+# Optional overrides of five limits (issue 1118: the owner lifted the budget for that issue's paid
+# runs, and a cap override alone would leave admission refusing at 22 USD or 540 calls). Each one
+# is read from the environment when the limit is checked, so a test can set it without importing
+# the module again; unset or empty keeps the constant above. MAX_RETRIES and the no-Opus rule
+# have no override.
+ENV_CAP_USD = "IRONCLAUDE_PAID_CAP_USD"
+ENV_CAP_CALLS = "IRONCLAUDE_PAID_CAP_CALLS"
+ENV_ADMIT_USD = "IRONCLAUDE_PAID_ADMIT_USD"
+ENV_ADMIT_CALLS = "IRONCLAUDE_PAID_ADMIT_CALLS"
+ENV_MAX_FAILED_CASES = "IRONCLAUDE_PAID_MAX_FAILED_CASES"
+
+
+def limit(name: str, default):
+    """The limit ``name``: its environment value when set, else ``default``.
+
+    The value has the type of ``default`` (float or int). A value that does not parse raises a
+    ``ValueError`` that names the variable; it never falls back silently to the default, which
+    would defeat the override."""
+    raw = os.environ.get(name)
+    if raw is None or raw.strip() == "":
+        return default
+    try:
+        return type(default)(raw.strip())
+    except ValueError as exc:
+        raise ValueError(
+            f"{name}={raw!r} is not a valid {type(default).__name__}"
+        ) from exc
+
 
 def switches_on(paid_run_option: bool, env: Mapping[str, str]) -> bool:
     """True only when the option AND the environment variable are both set."""
@@ -143,26 +172,30 @@ class Budget:
             )
         self.usd += summary.cost_usd
         self.calls += summary.calls
-        if self.usd >= CAP_USD:
-            raise BudgetStop(f"cost cap reached: {self.usd:.2f} of {CAP_USD} USD")
-        if self.calls >= CAP_CALLS:
-            raise BudgetStop(f"call cap reached: {self.calls} of {CAP_CALLS} calls")
+        cap_usd = limit(ENV_CAP_USD, CAP_USD)
+        cap_calls = limit(ENV_CAP_CALLS, CAP_CALLS)
+        if self.usd >= cap_usd:
+            raise BudgetStop(f"cost cap reached: {self.usd:.2f} of {cap_usd} USD")
+        if self.calls >= cap_calls:
+            raise BudgetStop(f"call cap reached: {self.calls} of {cap_calls} calls")
 
     def admit(self, expected_usd: float, in_flight_reserve_usd: float = 0.0) -> None:
         """Refuse to start a case that could pass the admission ceiling."""
-        if self.usd + expected_usd + in_flight_reserve_usd > ADMIT_USD:
+        admit_usd = limit(ENV_ADMIT_USD, ADMIT_USD)
+        admit_calls = limit(ENV_ADMIT_CALLS, ADMIT_CALLS)
+        if self.usd + expected_usd + in_flight_reserve_usd > admit_usd:
             raise BudgetStop(
                 f"admission refused: {self.usd:.2f} spent + {expected_usd:.2f} expected + "
-                f"{in_flight_reserve_usd:.2f} reserve is over {ADMIT_USD} USD"
+                f"{in_flight_reserve_usd:.2f} reserve is over {admit_usd} USD"
             )
-        if self.calls >= ADMIT_CALLS:
+        if self.calls >= admit_calls:
             raise BudgetStop(
-                f"admission refused: {self.calls} calls reach {ADMIT_CALLS}"
+                f"admission refused: {self.calls} calls reach {admit_calls}"
             )
 
     def case_failed(self) -> None:
         self.failed_cases += 1
-        if self.failed_cases >= MAX_FAILED_CASES:
+        if self.failed_cases >= limit(ENV_MAX_FAILED_CASES, MAX_FAILED_CASES):
             raise BudgetStop(f"{self.failed_cases} cases failed: the suite stops")
 
     def take_retry(self) -> bool:
diff --git a/tests/paid/test_budget.py b/tests/paid/test_budget.py
index 32dfda30c..e9b9d8049 100644
--- a/tests/paid/test_budget.py
+++ b/tests/paid/test_budget.py
@@ -11,11 +11,96 @@ from tests import conftest as root_conftest
 from tests.paid import budget
 from tests.paid.budget import Budget, BudgetStop, TranscriptSummary
 
+LIMIT_VARIABLES = (
+    budget.ENV_CAP_USD,
+    budget.ENV_CAP_CALLS,
+    budget.ENV_ADMIT_USD,
+    budget.ENV_ADMIT_CALLS,
+    budget.ENV_MAX_FAILED_CASES,
+)
+
+
+@pytest.fixture(autouse=True)
+def no_limit_overrides(monkeypatch):
+    """The default tests below run with none of the five overrides set, whatever the shell holds."""
+    for name in LIMIT_VARIABLES:
+        monkeypatch.delenv(name, raising=False)
+
 
 def summary(calls=10, cost=1.0, models=("claude-haiku-5-5",), unknown=False):
     return TranscriptSummary(calls, frozenset(models), cost, unknown)
 
 
+def test_with_no_variable_set_every_limit_is_its_constant():
+    assert budget.limit(budget.ENV_CAP_USD, budget.CAP_USD) == 25.0
+    assert budget.limit(budget.ENV_CAP_CALLS, budget.CAP_CALLS) == 600
+    assert budget.limit(budget.ENV_ADMIT_USD, budget.ADMIT_USD) == 22.0
+    assert budget.limit(budget.ENV_ADMIT_CALLS, budget.ADMIT_CALLS) == 540
+    assert budget.limit(budget.ENV_MAX_FAILED_CASES, budget.MAX_FAILED_CASES) == 2
+    assert budget.MAX_RETRIES == 2  # no override for the retries
+
+
+def test_an_empty_variable_keeps_the_constant(monkeypatch):
+    monkeypatch.setenv(budget.ENV_CAP_USD, "  ")
+    assert budget.limit(budget.ENV_CAP_USD, budget.CAP_USD) == 25.0
+
+
+def test_the_cost_cap_override_raises_the_stop(monkeypatch):
+    monkeypatch.setenv(budget.ENV_CAP_USD, "100")
+    b = Budget()
+    b.record(summary(cost=30.0))  # over the default 25.0, under the override
+    with pytest.raises(BudgetStop, match=r"cost cap reached: 130\.00 of 100\.0 USD"):
+        b.record(summary(cost=100.0))
+
+
+def test_the_call_cap_override_raises_the_stop(monkeypatch):
+    monkeypatch.setenv(budget.ENV_CAP_CALLS, "1000")
+    b = Budget()
+    b.record(summary(calls=700, cost=1.0))  # over the default 600, under the override
+    with pytest.raises(BudgetStop, match="of 1000 calls"):
+        b.record(summary(calls=300, cost=1.0))
+
+
+def test_the_admission_overrides_lift_the_old_ceilings(monkeypatch):
+    # past the old 22 USD and 540-call ceilings: refused by default, admitted with the overrides
+    b = Budget(usd=23.0, calls=541)
+    with pytest.raises(BudgetStop, match="admission"):
+        b.admit(expected_usd=1.0)
+    monkeypatch.setenv(budget.ENV_ADMIT_USD, "60")
+    with pytest.raises(
+        BudgetStop, match="541 calls reach 540"
+    ):  # the calls ceiling is still 540
+        b.admit(expected_usd=1.0)
+    monkeypatch.setenv(budget.ENV_ADMIT_CALLS, "900")
+    b.admit(expected_usd=1.0)
+    with pytest.raises(BudgetStop, match=r"is over 60\.0 USD"):
+        b.admit(
+            expected_usd=40.0
+        )  # a raised ceiling is still a ceiling, named in the message
+
+
+def test_the_failed_case_limit_override(monkeypatch):
+    monkeypatch.setenv(budget.ENV_MAX_FAILED_CASES, "7")
+    b = Budget()
+    for _ in range(6):
+        b.case_failed()  # the default limit of 2 would have stopped the suite
+    with pytest.raises(BudgetStop, match="7 cases failed"):
+        b.case_failed()
+
+
+@pytest.mark.parametrize("name", LIMIT_VARIABLES)
+def test_a_value_that_does_not_parse_raises_naming_the_variable(name, monkeypatch):
+    monkeypatch.setenv(name, "lots")
+    with pytest.raises(ValueError, match=name):
+        budget.limit(name, 1.0 if name.endswith("_USD") else 1)
+    # the call sites read it, so a bad value stops the check; it never falls back to the default
+    with pytest.raises(ValueError, match=name):
+        b = Budget()
+        b.record(summary())
+        b.admit(1.0)
+        b.case_failed()
+
+
 def test_the_counter_stops_at_the_cost_cap():
     b = Budget()
     b.record(summary(cost=20.0))

Codegraph context
index_state: fresh
checked_at: 2026-12-03T08:53:38Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1118
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1118
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor, `\bCAP_USD\b|\bCAP_CALLS\b|\bADMIT_USD\b|\bADMIT_CALLS\b|\bMAX_FAILED_CASES\b` over tests and src): these constants are used only inside tests/paid/budget.py (in the diff) and, through the `Budget` methods `record`, `admit` and `case_failed`, by tests/paid/harness.py (`check_budget`, `admit` at case start) and tests/paid/test_terminal_asks_real.py (`case_failed` in the `case` context manager), which call the methods with unchanged signatures. `MAX_RETRIES` and the no-Opus rule are untouched.

Task-owned evidence file that the AC name (package folder /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-083803, cite as ./artifacts/<file>:<line>): ./artifacts/t7-budget.log (pytest of tests/paid/test_budget.py). Read it yourself; it is task output, not a verdict.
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
