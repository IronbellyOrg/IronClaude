f36e82d99bb6ed3a85ac2486ef45f0de04205c11
Review one task for spec compliance.

Task brief: ## Task 8: Add the failing wording pins for the skill and its fallback reference

Covers review findings CR-03, CR-04, CR-10, CR-11 and CR-14 (see ./source.md section 7 rows CR-03, CR-04, CR-10, CR-11, CR-14).

In `tests/pr_submit/test_static_grep.py` (it reads `SKILL.md` of `src/superclaude/skills/sc-pr-submit-protocol/` through `SKILL_DIR`) add tests that pin these exact phrases, which Task 9 writes. The command file is not pinned here: its pins are written inside Task 10, test first. All of these are defect cases, because the phrases are absent today:

- the wave map line for Wave 6b says `Wave 6b: (L1+) decline`, and the Wave 6b bullet starts `- **Wave 6b (L1+ decline fallback`; neither `(L3) decline` nor `L2+ decline fallback` remains
- the Wave 6b bullet contains `At L1 the fallback review's verified findings are only proposed` and `a frozen run passes `--no-remediation-offer` instead of `--remediation-offer``
- `refs/auggie-fallback.md` contains `a frozen run passes `--no-remediation-offer`` as well as the byte-exact `--depth quick --remediation-offer`
- the Wave 4 bullet (it starts `- **Wave 4:**`) contains `With `--frozen-head` the Wave 0 frozen head bullet's report replaces this offer`, and still contains the existing substring that the current test at about line 728 pins
- the Wave 0 frozen head bullet contains `pr_conflicting` and does not contain `item PS-1b of the design`
- the Will Not line that starts `- With `--frozen-head`, at any `--monitor` value` contains `the local checkout may be rebased at level 0; the pull request head is not`

Run them against the unmodified files and save the output as `./artifacts/t8-before.log`.

Acceptance criteria (ids in source order):
T8.AC1: Every new pin fails on the unmodified skill and reference, for the stated reason, with the output saved; this task has no preservation case.
T8.AC2: The existing pins in the same file (the frozen bullet test at about lines 900 to 927, the Wave 4 substring test at about lines 728 to 733, and the auggie-review presence check at about lines 275 to 279) are not edited in this task.
T8.AC3: No new test asserts a line count, word count or file count.
Global constraints: ## Constraints
- Add no size, line-count or file-count limit anywhere: no new test, constant or sentence that caps a skill, command, reference, plan or diff. Existing assertions and guidance of that kind are for issue 1379 and pull request 1381 to remove or keep; this plan edits none of them and does not remove the developer guide's real size guidance (group C of the review's section 6). Judge the pr-submit skill against the practice of the eight top skills (issue, brainstorm, workflow, implement, pr-submit, post-release, troubleshoot, reflect) and the developer guide checklist, not against figures.
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and confirm with `make verify-sync`. Stage no path of the project's `.claude` mirror except `.claude/settings.json`. Do not edit `CLAUDE.md` (guard tests tied to issue 769 refuse it); any patch it needs goes under `./artifacts/` and is listed in the pull request body as waiting for the issue 769 owner.
- Use `uv run` for every Python and test command. Use no `rm` command: scratch folders come from `mktemp -d` and stay; a test may remove its own temporary files with Python code inside `tmp_path`.
- Shared files (`tests/skills/test_worker_contract.py`, `src/superclaude/core/HOW-WE-WORK.md`, `CHANGELOG.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`) are edited by other workers at the same time: keep every addition on a conflict and merge `origin/integration` before each push.
- Phases 1, 2 and 5 touch the runbook, the parity script, their tests and the disposition records. Phases 3 and 4 touch the pr-submit skill, command, references, user guides and `tests/pr_submit`. The two groups share no file, so they may go out as separate pull requests, each cut from `origin/integration` and never stacked on another pull request's branch, each opened through `/sc:pr-submit --monitor 3`. Nothing is merged. The only writes to GitHub that the tasks make themselves are the one issue filed in Task 14 and the one comment posted in Task 15; every other GitHub write goes through the pull requests.
- Create nothing on GitHub for OI-1: the staging branch, its ruleset, the hook install, the vendor bot settings and the parity run are owner-run admin work and stay OWNER-GATED. Issue 1268 stays open and no text says staging is ready.
- Owner choices taken without asking, on the authority of the launch prompt of issue 1388 and rule 4 of the brief (take the review's recommendation, or the safer option, and record it with what flipping it would change): they are recorded under "Answered by the builder" in `.dev/issues/1388/progress.md`. CR-02 records the freeze by reusing the existing `run_started` event (a lost flag fails open to level 3, so recording is the safer option); CR-03 gives the fallback review the level `L1+` and a frozen run passes `--no-remediation-offer`; CR-04 appends one clause to the Wave 4 bullet and leaves the plan gate line and its registry key alone; CR-05 rejects an empty reference instead of picking another merged pull request; CR-09 adds the pattern test and leaves the three loaders as they are.
- Tests are split by what they guard. A defect case guards a behaviour that is wrong today: it fails before the change and passes after it. A preservation case guards a behaviour that already works and must keep working: it passes before and after the change. Each task that adds tests names its preservation cases in its acceptance criteria and saves the run taken before the fix as `./artifacts/t<N>-before.log` (N is the task number; the log shows the defect cases failing and the preservation cases passing); the fix saves the passing run as `./artifacts/t<N>-after.log`. A task whose tests are all preservation cases says so and gives its own proof that the tests can fail.
- The final whole-plan checks belong to the executor: the full repository suite, lint (`make lint`), the format check and `make verify-sync`, with the actual command output saved under `./artifacts/`. They also include a search of `./artifacts/` and of the pull request body text written at the pull request step, which must find no sentence that calls the reference-model tests a live run (P1).
Start sha: f36e82d99bb6ed3a85ac2486ef45f0de04205c11
Diff against the start snapshot: diff --git a/tests/pr_submit/test_static_grep.py b/tests/pr_submit/test_static_grep.py
index 382fed9ff..89d442347 100644
--- a/tests/pr_submit/test_static_grep.py
+++ b/tests/pr_submit/test_static_grep.py
@@ -956,3 +956,58 @@ def test_frozen_head_is_named_in_command_skill_and_state_machine_ref():
 
     assert "**Frozen head (`--frozen-head`" in machine
     assert "adds no new state" in machine
+
+
+# Issue 1388 (CR-03, CR-04, CR-10, CR-11, CR-14): the frozen-run text of the skill agrees with itself.
+def _skill_line(prefix):
+    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
+    return next(ln for ln in skill.splitlines() if ln.startswith(prefix))
+
+
+def test_wave_6b_runs_at_l1_and_above_in_the_wave_map_and_the_bullet():
+    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
+    assert "Wave 6b: (L1+) decline" in _skill_line("Wave 6b:")
+    assert _skill_line("- **Wave 6b").startswith("- **Wave 6b (L1+ decline fallback")
+    assert "(L3) decline" not in skill
+    assert "L2+ decline fallback" not in skill
+
+
+def test_wave_6b_says_what_a_level_1_fallback_does_and_passes_no_offer_when_frozen():
+    bullet = _skill_line("- **Wave 6b")
+    assert "At L1 the fallback review's verified findings are only proposed" in bullet
+    assert (
+        "a frozen run passes `--no-remediation-offer` instead of `--remediation-offer`"
+        in bullet
+    )
+
+
+def test_the_auggie_fallback_ref_passes_no_offer_when_frozen():
+    ref = (SKILL_DIR / "refs" / "auggie-fallback.md").read_text(encoding="utf-8")
+    assert "a frozen run passes `--no-remediation-offer`" in ref
+    assert "--depth quick --remediation-offer" in ref
+
+
+def test_wave_4_says_the_frozen_report_replaces_its_offer_and_keeps_its_pinned_text():
+    bullet = _skill_line("- **Wave 4:**")
+    assert (
+        "With `--frozen-head` the Wave 0 frozen head bullet's report replaces this offer"
+        in bullet
+    )
+    assert (
+        "Before the cycle's first edit, record the operator's pending files "
+        "(`git status --porcelain=v1 -z --untracked-files=all`"
+    ) in bullet
+
+
+def test_the_frozen_bullet_names_the_conflict_skip_and_no_design_item_id():
+    bullet = _skill_line("- **Wave 0 frozen head")
+    assert "pr_conflicting" in bullet
+    assert "item PS-1b of the design" not in bullet
+
+
+def test_the_frozen_will_not_line_says_the_checkout_may_be_rebased_at_level_0():
+    line = _skill_line("- With `--frozen-head`, at any `--monitor` value")
+    assert (
+        "the local checkout may be rebased at level 0; the pull request head is not"
+        in line
+    )

--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t8-before.log
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.3.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.3.0
collected 35 items

tests/pr_submit/test_static_grep.py .............................FFFFFF  [100%]

=================================== FAILURES ===================================
E   AssertionError: assert 'Wave 6b: (L1+) decline' in 'Wave 6b: (L3) decline → auggie fallback           ← loads refs/auggie-fallback.md (S5b, strict-once)'
     +  where 'Wave 6b: (L3) decline → auggie fallback           ← loads refs/auggie-fallback.md (S5b, strict-once)' = _skill_line('Wave 6b:')
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_static_grep.py:969: AssertionError: assert 'Wave 6b: (L1+) decline' in 'Wave 6b: (L3) decline → auggie fallback           ← loads refs/auggie-fallback.md (S5b, strict-once)'
E   assert "At L1 the fallback review's verified findings are only proposed" in '- **Wave 6b (L2+ decline fallback, FR-9/FR-10):** load `refs/auggie-fallback.md`. When the classifier returns `declin...gie-review` — a review, no `--fix` — so it does NOT conflict with the severity-routing STOP on `--depth quick --fix`.)'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_static_grep.py:977: assert "At L1 the fallback review's verified findings are only proposed" in '- **Wave 6b (L2+ decline fallback, FR-9/FR-10):** load `refs/auggie-fallback.md`. When the classifier returns `declin...gie-review` — a review, no `--fix` — so it does NOT conflict with the severity-routing STOP on `--depth quick --fix`.)'
E   assert 'a frozen run passes `--no-remediation-offer`' in "# Auggie Fallback (AF) — the oversized-PR `/sc:auggie-review` fallback (R2/R3 / FR-9/FR-10)\n\nThis ref documents the...al findings remain after the one clamped cycle. No new status enum is\nadded (the spec's OQ-2 reuse recommendation).\n"
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_static_grep.py:986: assert 'a frozen run passes `--no-remediation-offer`' in "# Auggie Fallback (AF) — the oversized-PR `/sc:auggie-review` fallback (R2/R3 / FR-9/FR-10)\n\nThis ref documents the...al findings remain after the one clamped cycle. No new status enum is\nadded (the spec's OQ-2 reuse recommendation).\n"
E   assert "With `--frozen-head` the Wave 0 frozen head bullet's report replaces this offer" in '- **Wave 4:** load `refs/troubleshoot-dispatch.md`; for VERIFIED findings only, `> Skill sc:troubleshoot-protocol` fo...e cycle\'s first edit, also run the impact warning of `refs/troubleshoot-dispatch.md` ("Impact warning before a fix").'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_static_grep.py:992: assert "With `--frozen-head` the Wave 0 frozen head bullet's report replaces this offer" in '- **Wave 4:** load `refs/troubleshoot-dispatch.md`; for VERIFIED findings only, `> Skill sc:troubleshoot-protocol` fo...e cycle\'s first edit, also run the impact warning of `refs/troubleshoot-dispatch.md` ("Impact warning before a fix").'
E   AssertionError: assert 'pr_conflicting' in '- **Wave 0 frozen head (`--frozen-head`; the clamp applies before any wave, so apply it before the Wave 0 bullets abo...ge, and this run does not act on any remediation offer that review prints. Type `--frozen-head` again with `--resume`.'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_static_grep.py:1004: AssertionError: assert 'pr_conflicting' in '- **Wave 0 frozen head (`--frozen-head`; the clamp applies before any wave, so apply it before the Wave 0 bullets abo...ge, and this run does not act on any remediation offer that review prints. Type `--frozen-head` again with `--resume`.'
E   AssertionError: assert 'the local checkout may be rebased at level 0; the pull request head is not' in '- With `--frozen-head`, at any `--monitor` value: edit, commit, push, reply, resolve, re-trigger a reviewer, toggle draft state or merge the base into the PR head.'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_static_grep.py:1010: AssertionError: assert 'the local checkout may be rebased at level 0; the pull request head is not' in '- With `--frozen-head`, at any `--monitor` value: edit, commit, push, reply, resolve, re-trigger a reviewer, toggle draft state or merge the base into the PR head.'
=========================== short test summary info ============================
FAILED tests/pr_submit/test_static_grep.py::test_wave_6b_runs_at_l1_and_above_in_the_wave_map_and_the_bullet
FAILED tests/pr_submit/test_static_grep.py::test_wave_6b_says_what_a_level_1_fallback_does_and_passes_no_offer_when_frozen
FAILED tests/pr_submit/test_static_grep.py::test_the_auggie_fallback_ref_passes_no_offer_when_frozen
FAILED tests/pr_submit/test_static_grep.py::test_wave_4_says_the_frozen_report_replaces_its_offer_and_keeps_its_pinned_text
FAILED tests/pr_submit/test_static_grep.py::test_the_frozen_bullet_names_the_conflict_skip_and_no_design_item_id
FAILED tests/pr_submit/test_static_grep.py::test_the_frozen_will_not_line_says_the_checkout_may_be_rebased_at_level_0
========================= 6 failed, 29 passed in 2.26s =========================

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: tests only, no product symbol changed. This task adds six tests to tests/pr_submit/test_static_grep.py; the existing pins of that file are not edited (git diff shows additions only after the last existing test).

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
