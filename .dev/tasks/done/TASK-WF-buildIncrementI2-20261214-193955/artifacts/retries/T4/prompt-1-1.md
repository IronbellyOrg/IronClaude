3df61bf77ec16c98d4ab60e46f73fec1ae8339bf
Review one task for spec compliance.

Task brief: ## Task 4: Stop `run_reads` deleting the earlier round's files

Section 11 says the skill deletes nothing in the run folder. `<skill>/scripts/lib/qa.py` `run_reads` (line 560) unlinks every file in `qa/live/<target>/` (lines 563 to 566) before writing a round's reads. Remove the unlink loop: each round overwrites the files it writes (same names), returns only the files this round wrote, and the pointer lists and the candidate name only those, so a file left by an earlier round is never listed to a reviewer. Caller: `iterplan.py` `_qa_round` (line 1913).

Failing-first test in `<tests>/test_review_loop.py`: after round 1 wrote `comments-WEB-1.md`, a round 2 whose live set no longer includes WEB-1 leaves that file on disk, returns a list without it, and the round's prompt does not name it; a file the second round does write holds the new bytes.

Acceptance criteria:
- No `unlink` or `rmtree` remains in `<skill>/scripts/lib/qa.py`; the new test fails on the base commit and passes after.
- `<nolive> uv run pytest <tests>/test_review_loop.py <tests>/test_checks_cards_buckets_links.py -q` passes.
- `<skill>/refs/review.md` is within 60 lines and does not say the folder is cleared.

AC ids (source order):
T4.AC1: No `unlink` or `rmtree` remains in `<skill>/scripts/lib/qa.py`; the new test fails on the base commit and passes after.
T4.AC2: `<nolive> uv run pytest <tests>/test_review_loop.py <tests>/test_checks_cards_buckets_links.py -q` passes.
T4.AC3: `<skill>/refs/review.md` is within 60 lines and does not say the folder is cleared.
Global constraints: ## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, `<nolive>` is `env -u ITERPLAN_LIVE_CONFIG -u ITERPLAN_LIVE_WRITE_ITEM -u ITERPLAN_LIVE_WRITE_APPROVED_OK`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (its section 7.8 describes `apply` row by row).
- Every test command in this plan is run as `<nolive> uv run pytest ...`, so no inherited setting can turn the opt-in live smoke test on. No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (its autouse fixture makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md`). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses (`E-ITER-LIVE-STALE`) unless the newest live read is later than the approval and the write plan is current, and each row is read again right before its write, so an issue that closed or changed since the live read is `skipped-closed` or `drift`. A repeat of `apply --approved` runs without a new `live` (a new `live` shows the approved issue and changes the plan).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.
Start sha: 3df61bf77ec16c98d4ab60e46f73fec1ae8339bf
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py
index c00c9bca3..cf941f37b 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py
@@ -565,12 +565,10 @@ def link_report_facts(run: state.Run) -> tuple[list[str], list[str]]:
 
 
 def run_reads(run: state.Run, cfg: dict, g: ghmod.Gh, target: str) -> list[str]:
-    """Write the target's reads into `qa/live/<target>/`, the folder cleared first; returns the run-relative files written."""
+    """Write the target's reads into `qa/live/<target>/`; returns the run-relative files this round wrote. The skill deletes nothing in a
+    run folder (design section 11): a file of an earlier round stays, is overwritten when this round writes it again, and is never
+    listed to a reviewer unless this round wrote it."""
     r = _Reads(run, cfg, g, target)
-    if r.folder.is_dir():
-        for f in r.folder.glob("*"):
-            if f.is_file():
-                f.unlink()
     r.folder.mkdir(parents=True, exist_ok=True)
     r.cards = _cards_by_key(run)
     if target == "plan":
diff --git a/tests/skills/iteration_plan/test_review_loop.py b/tests/skills/iteration_plan/test_review_loop.py
index 5e33e53e3..2f4416330 100644
--- a/tests/skills/iteration_plan/test_review_loop.py
+++ b/tests/skills/iteration_plan/test_review_loop.py
@@ -10,6 +10,7 @@ from pathlib import Path
 import iterplan  # noqa: E402
 import pytest
 from click.testing import CliRunner
+from lib import gh as ghmod  # noqa: E402
 from lib import intake, qa, review, state, tables, workers  # noqa: E402
 
 from superclaude.cli.review import findings as engine_findings
@@ -452,6 +453,33 @@ def test_a_blocker_repository_that_is_not_an_owner_and_name_makes_the_read_unkno
     assert rows["WEB-13"]["blocked_by"] == "unknown"  # never read as no blocker
 
 
+def test_a_later_round_deletes_nothing_and_lists_only_the_files_it_wrote(plan_box):
+    run = plan_box.run
+    cfg = iterplan.Ctx(args=None, run=run, session="s1").config()
+    first = qa.run_reads(run, cfg, ghmod.Gh(cfg), "plan")
+    old = "qa/live/plan/comments-WEB-12.md"
+    assert old in first and run.p("qa", "live", "plan", "comments-WEB-12.md").is_file()
+    run.p("qa", "live", "plan", "issues.tsv").write_text("stale\n", encoding="utf-8")
+    run.p(
+        "cards", "batch-01.md"
+    ).write_text(  # round 2: no card asks a question any more
+        "Status: complete\n\n" + card_text("WEB-12") + card_text("WEB-13"),
+        encoding="utf-8",
+    )
+    second = qa.run_reads(run, cfg, ghmod.Gh(cfg), "plan")
+    assert old not in second and "qa/live/plan/issues.tsv" in second
+    assert run.p("qa", "live", "plan", "comments-WEB-12.md").is_file()  # kept, unlisted
+    assert (
+        run.p("qa", "live", "plan", "issues.tsv").read_text(encoding="utf-8")
+        != "stale\n"
+    )  # a file the round does write holds the new bytes
+
+
+def test_no_script_of_the_skill_deletes_a_file_of_the_run_folder():
+    text = (SKILL / "scripts" / "lib" / "qa.py").read_text(encoding="utf-8")
+    assert ".unlink(" not in text and "rmtree" not in text
+
+
 def test_reads_only(plan_box, capsys):
     link_box(plan_box)
     plan_box.qa(capsys)


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): `run_reads` is called only by iterplan.py `_qa_round` (not in the diff), which builds the pointer lists and the prompt from the returned list; a Grep of refs/, SKILL.md and data/qa-reads.json finds no text that says the folder is cleared (refs/review.md is 23 lines, unchanged). The acceptance command passes (227 passed, includes test_iteration_plan_protocol.py).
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
