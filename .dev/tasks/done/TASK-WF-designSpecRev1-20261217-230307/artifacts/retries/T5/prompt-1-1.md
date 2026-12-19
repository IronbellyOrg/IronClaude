422bdb4ef1993c5c720b16f24bcc7ed9e97baca4
Review one task for spec compliance.

Task brief: ## Task 5: Share the machine-prefix and nudge lists from the sweep detector

In `src/superclaude/cli/sweep/asks.py` expose the tuple at line 35 (`_INJECTED_PREFIXES`) as the public name `MACHINE_PREFIXES` and the frozenset at line 44 (`_NUDGES`) as the public name `NUDGES`, keeping the private names as aliases so behavior does not change. The only uses are `_is_human_reply` at lines 83 and 85 (Grep over `src` and `tests`: no other use). `detect_asks` reaches 36 symbols (mostly tests), so run the sweep tests after the change. Extend `tests/sweep/test_asks.py` with a test that the public names equal the private ones and that `_is_human_reply` still rejects every prefix and nudge.

Acceptance criteria:
- `uv run pytest tests/sweep tests/skills/test_turn_end_marker.py -q` passes unchanged in behavior.
- `MACHINE_PREFIXES` and `NUDGES` are importable from `superclaude.cli.sweep.asks`, and the private names still exist.
- No new module imports `coord_watch` at top level from this file (import-cycle caution of `src/superclaude/cli/asks/module.py:101-103`).

AC ids (source order): T5.AC1; T5.AC2; T5.AC3
T5.AC1 = `uv run pytest tests/sweep tests/skills/test_turn_end_marker.py -q` passes unchanged in behavior.
T5.AC2 = `MACHINE_PREFIXES` and `NUDGES` are importable from `superclaude.cli.sweep.asks`, and the private names still exist.
T5.AC3 = No new module imports `coord_watch` at top level from this file (import-cycle caution of `src/superclaude/cli/asks/module.py:101-103`).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 422bdb4ef1993c5c720b16f24bcc7ed9e97baca4
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index 891ac96c0..ad8494db5 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -32,7 +32,7 @@ MARKER = "DECISION NEEDED:"
 _FENCE = re.compile(r"^\s{0,3}(```|~~~)")
 _ALIAS = re.compile(r"\[ask_id=([^\]\s]+)\]")
 # Injected user records (hooks, system reminders, interrupts) are not a person's reply.
-_INJECTED_PREFIXES = (
+MACHINE_PREFIXES = (
     "<system-reminder>",
     "<command-",
     "<local-command",
@@ -41,7 +41,10 @@ _INJECTED_PREFIXES = (
     "Caveat:",
 )
 # A bare nudge does not answer a question.
-_NUDGES = frozenset({"continue", "go on", "keep going", "status", "?"})
+NUDGES = frozenset({"continue", "go on", "keep going", "status", "?"})
+# Private aliases keep the old names; the decision ledger reads the public ones (issue 989).
+_INJECTED_PREFIXES = MACHINE_PREFIXES
+_NUDGES = NUDGES
 
 ParseTime = Callable[[object], "datetime | None"]
 
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 30b760104..23f3693e4 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -624,3 +624,18 @@ def test_a_later_independent_marker_with_the_same_words_is_still_an_ask(tmp_path
     assert tail.asks[0].ask_id.startswith(
         f"ask1:{SID}:rec:"
     )  # the new marker, not the old copy
+
+
+def test_machine_prefixes_and_nudges_are_public_and_still_reject_replies():
+    """Issue 989: the decision ledger reads the public names; the private aliases stay."""
+    from superclaude.cli.sweep import asks as sweep_asks
+
+    assert sweep_asks.MACHINE_PREFIXES is sweep_asks._INJECTED_PREFIXES
+    assert sweep_asks.NUDGES is sweep_asks._NUDGES
+    assert sweep_asks.MACHINE_PREFIXES and sweep_asks.NUDGES
+    for prefix in sweep_asks.MACHINE_PREFIXES:
+        assert not sweep_asks._is_human_reply(_text("user", f"{prefix} body"))
+    for nudge in sweep_asks.NUDGES:
+        assert not sweep_asks._is_human_reply(_text("user", nudge))
+        assert not sweep_asks._is_human_reply(_text("user", nudge.upper() + "."))
+    assert sweep_asks._is_human_reply(_text("user", "Yes, ship it."))


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep, rows are leads confirmed by Read): the old private names _INJECTED_PREFIXES and _NUDGES are read only by _is_human_reply at src/superclaude/cli/sweep/asks.py:86 and :88, which the diff keeps (it now reads the aliases of the public names); no other use in src or tests. The only other readers of the public names are the new test lines tests/sweep/test_asks.py:633-638, in the diff.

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
