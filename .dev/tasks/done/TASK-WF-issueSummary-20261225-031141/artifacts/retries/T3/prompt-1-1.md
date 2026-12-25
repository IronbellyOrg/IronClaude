2f5c6fc8840e5f380bf4ad8734ec9e4908ea70b5
Review one task for spec compliance.

Task brief: 
## Task 3: Give the conflict cycle's VAL the same mode choice

Depends on: Task 2

Covers: REQ-1247001, REQ-1247004

Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`, section `## 6. VAL for a conflict cycle` (lines 132-152). Keep every existing line (Trust limit, Tier 1, Tier 2, the fenced command block, the retry and red-after-retry rules) as the Python default, and add:

- The mode is chosen as in the VAL section of `SKILL.md` (same base-branch reads, same `validation_mode` call), once per conflict cycle.
- Mode `python_default`: unchanged, `validation_status := conflict_validation_status(tier, results)`. A `failed` status also prints the interim-rule sentences of the VAL section (N1).
- Every mode, both tiers (F3): VG-5, when it applies to the merged paths, runs and is judged. In `declared` and `none` modes its command joins `selected` for `declared_validation_status`; in `python_default` a failed or missing VG-5 result makes the status `failed`.
- Mode `declared`, Tier 1: the selected commands are those matching the resolved paths, plus the regeneration rule's own check command when the cycle has one; `validation_status := superclaude.pr_submit.fsm.declared_validation_status(selected, results)`.
- Mode `declared`, Tier 2: every command of the declaration is selected, whatever its glob (a merge is a wide change; this stands where the mandatory full test run stands in the Python default), plus the regeneration rule's check when a `regen:*` path is in the cycle; the status comes from the same function.
- Nothing selected in mode `none` or `declared`, VG-5 included (F3): no command runs, the status is `validated`, `no_applicable_command: true` is recorded on `validation_completed`, and the report line is "No check command applies to the changed paths; no tests ran. CI on the merge head is the test signal."
- The Trust limit bullet gains the words "or the repository's declared commands" in its list of what runs on the merged tree.

Add a test function to `tests/pr_submit/test_conflict_sync_protocol.py` that isolates section 6 of the ref and asserts it contains `validation_mode`, `declared_validation_status`, `conflict_validation_status`, `no_applicable_command`, "Every mode, both tiers" (N2), "every command of the declaration", and still contains `uv lock --check` and `make test`.

Acceptance criteria:
- [T3.AC1] Section 6 runs the repository's declared commands for a conflict cycle in declared mode and keeps the Python checks, including the mandatory full run for Tier 2, in the Python default.
- [T3.AC2] A failing or missing result for a selected command gives `failed` (through `declared_validation_status`), so the conflict push gate at `src/superclaude/pr_submit/conflicts.py:1178` still blocks publication. In every mode an applicable VG-5 that fails or has no result also gives `failed`, and a cycle in which VG-5 ran never reports the no-check sentence (F3).
- [T3.AC3] `src/superclaude/pr_submit/conflicts.py` has no diff.
- [T3.AC4] `uv run pytest tests/pr_submit/test_conflict_sync_protocol.py tests/pr_submit/test_conflicts_core.py tests/pr_submit/test_conflict_e2e.py tests/pr_submit/test_worktree_protocol.py -q` passes, including the new test.
- [T3.AC5] After `make sync-dev`, `make verify-sync` exits 0.

Global constraints: 
## Constraints

- OPEN DECISION A (proposed here, sent to the coordinator as a question before any build; the tasks below assume the proposal): the declaration is the file `.github/pr-submit-checks.conf`. Each rule is one line `<path glob> => <command>`. Blank lines and lines starting with `#` are ignored. A glob is matched against each changed repo-relative path with Python `fnmatch.fnmatchcase`, so `*` also crosses `/` and `*.sh` matches at any depth. A repository with no declaration is treated as a Python repository, and keeps today's gate list, when the base branch holds a root `pyproject.toml` or any `.py` file (F2). A repository with no declaration and neither of these has no applicable command; one with only a stray `.py` helper keeps the gate list until it declares checks (F2).
- OPEN DECISION B (proposed here, sent to the coordinator as a question before any build; the tasks below assume the proposal): the declaration and the Python marker (F2) are read from the pull request's base branch (`git show origin/<base>:<path>`, the same way `SKILL.md` already reads `.github/branch-roles.conf`), never from the checkout, after a fetch of that ref in the same cycle; a failed fetch fails validation and nothing is pushed (F1). A pull request therefore cannot change or weaken its own checks; a new or edited declaration takes effect only after it is merged into the base branch. The commands still run against the checkout's files.
- Plan decision (smaller of the two options in the analysis file, finding 4): the outcome "no command applies" (no rule matches and VG-5 does not apply, F3) keeps the status string `validated`, because both push conditions (`src/superclaude/pr_submit/fsm.py:239`, `src/superclaude/pr_submit/conflicts.py:1178`) accept only that string; the `validation_completed` run-log event and the end report carry `no_applicable_command: true` and the fixed sentence "No check command applies to the changed paths; no tests ran." No report text may say tests passed for such a cycle.
- Plan decision (F7): a declaration with no rule counts as no declaration, so the Python marker decides. A declaration with at least one rule replaces the Python gate list (VG-1 to VG-4) for every path, so a path no rule matches gets no command (VG-5 aside), also in a Python repository.
- `src/superclaude/pr_submit/conflicts.py` is not changed: `tests/pr_submit/test_conflicts_core.py:2526` allows it to import only `run_validation_gates` from `fsm`. In declared mode the conflict ref calls the new `fsm` function directly; the Python path keeps `conflict_validation_status`.
- The Python default path stays byte-for-byte in behaviour: `run_validation_gates`, `VALIDATION_GATES`, `MANDATORY_GATES`, `is_cross_cutting` and `conflict_validation_status` are not edited, and every existing test in `tests/pr_submit/` keeps passing unchanged.
- The core stays free of shell execution: new `fsm.py` functions take text, lists and results, and run nothing. No line added to `fsm.py` or to `refs/state-machine.md` may contain the standalone words `gh` or `git` (`tests/pr_submit/test_static_grep.py:136`).
- The PR-target check (VG-6), the Wave 0 plan gate, the Wave 0 evidence range check, the Wave 6 guards and the Wave 8 CI wait are not weakened or made conditional on the validation mode.
- Edit only under `src/superclaude/`, `tests/` and `docs/`; never edit or stage a `.claude/` mirror. Run `make sync-dev` after skill or command edits.
- The facts about IronbellyOrg/Coder are reported and unverified: every example taken from them is labelled "reported, not verified" and is tested only on made-up fixture paths. That repository is not read or changed.
- Not in scope: a cross-cutting escalation rule for declared mode (a repository can declare a `*` rule), per-repository overrides of VG-5 or VG-6, and any change to `--frozen-head` or monitor levels.

Start sha: 2f5c6fc8840e5f380bf4ad8734ec9e4908ea70b5
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md
index 3fb2818d3..5e6630e7d 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md
@@ -131,7 +131,7 @@ Steps 10 to 12 are section 7 (Publish); step 13 is section 8 (After the push).
 
 ## 6. VAL for a conflict cycle
 
-- **Trust limit:** conflict resolution and VAL run the project's build and test code on the merged tree (`uv lock`, `uv run pytest`, `make test`, the commit hooks); the step 5 lock trust gate covers only the `pyproject.toml` fields it names. Run sc:pr-submit only on PRs from collaborators you trust with your credentials.
+- **Trust limit:** conflict resolution and VAL run the project's build and test code on the merged tree (`uv lock`, `uv run pytest`, `make test`, the commit hooks, or the repository's declared commands); the step 5 lock trust gate covers only the `pyproject.toml` fields it names. Run sc:pr-submit only on PRs from collaborators you trust with your credentials.
 - **Tier 1:** `VG-1` is the rule's check command (`uv lock --check`; the changed area is the lock file, which has no tests), plus `VG-3`, `VG-4`, and `VG-5` only when a resolved path is under a synced component. The report adds the line "no tests ran for the regenerated lock file; CI on the merge head is the test signal".
 - **Tier 2:** `VG-1` is targeted tests over the resolved paths (plus the rule check when a `regen:*` path is in the cycle), `VG-2` `make test` is mandatory, plus `VG-3`, `VG-4`, `VG-5` when applicable.
 
@@ -142,6 +142,12 @@ make test
 ```
 
 - `validation_status := conflict_validation_status(tier, results)` (Tier 2 without a green `VG-2` is `failed`).
+- **Mode:** the validation mode is chosen once per conflict cycle, as in the VAL section of `SKILL.md` (the same base-branch reads, the same `superclaude.pr_submit.fsm.validation_mode` call, the same `declaration_unreadable` and `declaration_invalid` failures). The Tier 1 and Tier 2 lines above and the `conflict_validation_status` line are mode `python_default` and are unchanged; a `failed` status in that mode also prints the interim-rule sentences of the VAL section.
+- **Every mode, both tiers:** VG-5, when it applies to the merged paths, runs and is judged. In `declared` and `none` modes its command joins `selected` for `declared_validation_status`; in `python_default` a failed or missing VG-5 result makes the status `failed` (record a missing result as `"VG-5": False` before the `conflict_validation_status` call).
+- **Mode `declared`, Tier 1:** the selected commands are those whose rule matches the resolved paths (`superclaude.pr_submit.fsm.select_declared_checks`), plus the regeneration rule's own check command when the cycle has one; `validation_status := superclaude.pr_submit.fsm.declared_validation_status(selected, results)`.
+- **Mode `declared`, Tier 2:** every command of the declaration is selected, whatever its glob (a merge is a wide change; this stands where the mandatory full test run stands in the Python default), plus the regeneration rule's check when a `regen:*` path is in the cycle; the status comes from the same function.
+- **Mode `none`:** `selected` holds only the VG-5 command, and only when it applies; the status comes from the same function, and the report adds the interim-rule sentences of the VAL section.
+- **Nothing selected** in mode `none` or `declared`, VG-5 included: no command runs, the status is `validated`, `no_applicable_command: true` is recorded on `validation_completed`, and the report line is "No check command applies to the changed paths; no tests ran. CI on the merge head is the test signal." A cycle in which VG-5 or any other command ran never prints that line.
 - One retry, which must not introduce changes unrelated to the failure (R-169) and does not tick `round_counter`.
 - Red after the retry: abort, `sync_validation_failed` (Tier 2: `transition(S7_VALIDATING, "validation_failed")` to `VALIDATION_FAIL`). The message notes that a red base can cause this and names the command that shows the checks of `origin/<base>` (OQ-26):
 
diff --git a/tests/pr_submit/test_conflict_sync_protocol.py b/tests/pr_submit/test_conflict_sync_protocol.py
index cc6245b71..daf2e256f 100644
--- a/tests/pr_submit/test_conflict_sync_protocol.py
+++ b/tests/pr_submit/test_conflict_sync_protocol.py
@@ -787,3 +787,23 @@ def test_spec_byte_identical_fragments_survive():
     machine = _prose(STATE_MACHINE_REF)
     assert "the commit to push must have exactly one parent, that same SHA" in machine
     assert "The parent check applies only when the cycle applied edits" in machine
+
+
+def test_section_6_val_chooses_the_mode_and_keeps_the_python_checks():
+    """Issue 1247: a conflict cycle's VAL runs the repository's declared commands in
+    declared mode and keeps the Python checks as the default."""
+    section = _section(
+        _read(MECHANICAL_REF), "## 6. VAL for a conflict cycle", "## 7. Publish"
+    )
+    for token in (
+        "validation_mode",
+        "declared_validation_status",
+        "conflict_validation_status",
+        "no_applicable_command",
+        "Every mode, both tiers",
+        "every command of the declaration",
+        "or the repository's declared commands",
+        "uv lock --check",
+        "make test",
+    ):
+        assert token in section, token

Q2b dependents. Codegraph run state: index_state=fresh access=mcp checked_at=2026-12-25T03:27:04Z. The diff changes no code symbol: it edits one skill reference file and adds one test function. No dependents outside the touched set. Parent check for the python_default VG-5 sentence: conflict_validation_status with results holding "VG-5": False returns "failed".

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
