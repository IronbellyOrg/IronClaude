8f62635fee3e6bd83f4d8c9deb99a4ca563f7a46
Review one task for spec compliance.

Task brief: 
## Task 6: Add one paragraph under section 5.2 of the state-machine reference

Depends on: Task 1

Covers D19.6 row for `state-machine.md`. In `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` add one paragraph after the "G-verify is a CONTENT gate" paragraph that ends at line 93 and before heading 5.2a (line 95), saying that a frozen-head run clamps the requested ordinal to at most 1 and the conflict tier to 0 before the three gates are compared, so the gates behave as at L1, that no state, gate or override is added, and that the plan gate is skipped. Use no shell or version-control command tokens and no code-fenced commands.

Acceptance criteria:
- T6.AC1: The paragraph exists once in section 5.2 and names the frozen-head clamp, the unchanged gate table and "no new state".
- T6.AC2: `uv run pytest tests/pr_submit/test_static_grep.py -k test_tn50_core_pure_no_gh_git_tokens` passes unchanged.
Global constraints: 
## Constraints

- Scope is design section 19 (D19.1 to D19.6, with separable item PS-1b) and nothing else. Sources, in the order they were read: the closed design `.dev/designs/20261210-release-testing/design.md` section 19, section 12 items PS-1 and PS-1b, section 15 rows 26 and 27 (what was cut) and `summary.md` section 4, all in the release-testing-skill worktree; the brainstorm `.dev/brainstorms/20261210-release-testing/merged-requirements.md`; the pr-submit research `.dev/designs/20261210-release-testing/research/pr-submit.md` section 8 candidate A; the issue 1276 body, whose acceptance criteria name the 10 tests. Line numbers in the research are from 10 Dec and have moved; this plan uses the lines read in this checkout on 11 Dec.
- Do not re-add cut items: no hook that blocks a push, no replies or resolves on a frozen pull request, no rule keyed on a branch name, no new state or event that records a finding and opens a fix pull request. The clamp is a protocol rule the model follows, not a mechanical block.
- Do not reword the existing Wave 4, Wave 6 or Wave 6b bullets of the pr-submit skill, the existing Wave 0 plan gate bullet or the Wave 0 merge-guard bullet: tests pin them. New text goes in new bullets, rows and lines.
- `src/superclaude/pr_submit/fsm.py` is the reference model that tests call; the model-run waves live in the skill prose. `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` must stay free of shell and version-control tokens (`test_tn50_core_pure_no_gh_git_tokens` stays green unchanged).
- No edit to `CLAUDE.md`, `docs/developer-guide/release-procedure.md` or any release-testing file. No run-log event, state or persisted field is added, so nothing records the flag for a resumed run.
- Edit only under `src/superclaude/`, `docs/user-guide/` and `tests/pr_submit/`. `.claude/` copies come from `make sync-dev` only and are never staged.
- The pull request is opened later by `/sc:pr-submit --monitor 3` (not frozen), targeting integration and naming issue 1276 in the body; no gate or validator file is touched, so no Generator-Constraint section is expected.
Start sha: 8f62635fee3e6bd83f4d8c9deb99a4ca563f7a46
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
index e2811ada2..e166f70e9 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
@@ -92,6 +92,13 @@ INV-001's increment edge is unchanged: the round counter ticks only at
 `S5_AWAITING_REREVIEW → S2_CLASSIFY`, and the round-budget gate is still evaluated at
 `S2_CLASSIFY`; verification merely filters which findings (if any) open the fix cycle.
 
+**Frozen head (`--frozen-head`, issue 1276).** The flag adds no new state, gate or override and
+leaves the gate table above unchanged. Before the three gates are compared, the requested ordinal
+is capped at 1 (0 stays 0) and the conflict tier is forced to 0, so the table is read at L1: the run
+arms, verifies and diagnoses, and makes no edit, commit, push, reply, resolve, re-trigger or draft
+change. The plan gate is skipped. At the L1 ceiling the frozen report replaces the "fix these? y/n"
+offer of `PROPOSED`: it says the head is frozen and that the fixes belong in a separate pull request.
+
 ### 5.2a L2 ceiling behavior — `S3_FIXING → S7_VALIDATING → S4'_HALT_BEFORE_PUSH`
 
 At **L2** (`G-edit` passes, `G-push` does not) the skill **applies the diagnosed edits ITSELF** in

Codegraph context
index_state: fresh (graph:unresolved: dependents below come from Grep and Read)
checked_at: 2026-12-11T20:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
projectPath: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: refs/state-machine.md is one of the files scanned by test_tn50_core_pure_no_gh_git_tokens (tests/pr_submit/test_static_grep.py:136-147; the file list is at :37-55); the rule is "no word gh and no word git" per line. Other tests read this ref for pinned sentences (for example test_static_grep.py near line 896: "The parent check applies only when the cycle applied edits"). The whole tests/pr_submit folder passed: ./artifacts/t6-test.log:6.
Evidence log (package artifact, cite as ./artifacts/t6-test.log:<line>): /home/coder/workspaces/worktrees/IronClaude/release-frozen-head/.dev/tasks/to-do/TASK-WF-implementIssue12-20261211-192428/artifacts/t6-test.log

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
