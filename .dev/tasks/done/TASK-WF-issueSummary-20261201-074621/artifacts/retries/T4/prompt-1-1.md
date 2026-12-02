e6f59d94ed9dd378656179b0e1f7fefb38095250
Review one task for spec compliance.

Task brief: ## Task 4: Describe the group in the sweep command text

Depends on: Task 2

In `src/superclaude/commands/sweep.md`, add one sentence at the line-14 description of what the report contains (the `could not determine` class is named there): workers that settled in Orca but have no readable contract are listed under "Settled workers with no contract read" inside "could not determine", and they are never treated as finished or as safe to close. `src/superclaude/skills/sc-sweep-protocol/SKILL.md` only prints the counts and the report path and does not describe the classes, so it is not edited. Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria (ids Ti.ACk in order):
T4.AC1: `src/superclaude/commands/sweep.md` contains the heading text `Settled workers with no contract read` exactly once and no `src/superclaude/` path.
T4.AC2: `make verify-sync` exits 0 and `git status --short` shows no staged `.claude/` path.

Global constraints: - Scope is the sweep subsystem only (`src/superclaude/cli/sweep/`, `tests/sweep/`, the sweep command and skill text). Do not build contract storage or retention; that is open issue 954.
- Do not reimplement the delivered fixes of PRs 937, 945 and 948 (paged worker list, demand-sized reads, relative contract paths, removed-worktree reason). Reuse their tests.
- Keep the eight class names in `src/superclaude/cli/sweep/models.py` (`CLASSES`) and the JSON `summary` key set unchanged: `tests/sweep/test_cli_contract.py` pins both exactly. A settled worker without a parsed contract stays classed "could not determine" and is never reported as finished.
- The sweep stays read-only. Keep the five-minute minimum between coordinator sweeps and no cleanup or retry from a label (WC-16).
- Accepted limitations FIN-F7 and D-01 on parent issue 534 and the 194 contracts accepted as lost on issue 766 stay out of scope.
- Edit `src/superclaude/` sources only, then run `make sync-dev`; never stage `.claude/` mirrors. Primitive text names installed paths, not `src/superclaude/...`.
Start sha: e6f59d94ed9dd378656179b0e1f7fefb38095250
Diff against the start snapshot: diff --git a/src/superclaude/commands/sweep.md b/src/superclaude/commands/sweep.md
index 7093328fc..4cebc1976 100644
--- a/src/superclaude/commands/sweep.md
+++ b/src/superclaude/commands/sweep.md
@@ -11,7 +11,7 @@ allowed-tools: Skill
 
 # /sc:sweep: Read-only Report on Orca Runs, Worktrees and Sessions
 
-Reads the Orca Runs you name (or the Run bound to this terminal), the worktrees of this checkout and the Claude Code sessions in the activity window, and publishes one Markdown report under `<root>/.dev/sweeps/`. The report puts every session into one of eight classes (for example working, waiting on a person, idle, finished, stalled (proved), or could not determine), lists what waits on a person and why, and lists every source it could not read. It only reads: it changes nothing in Orca, in git or in any worktree, and the report is the one file it adds.
+Reads the Orca Runs you name (or the Run bound to this terminal), the worktrees of this checkout and the Claude Code sessions in the activity window, and publishes one Markdown report under `<root>/.dev/sweeps/`. The report puts every session into one of eight classes (for example working, waiting on a person, idle, finished, stalled (proved), or could not determine), lists what waits on a person and why, and lists every source it could not read. Workers that settled in Orca but have no readable contract are listed under "Settled workers with no contract read" inside could not determine; they are never treated as finished or as safe to close. It only reads: it changes nothing in Orca, in git or in any worktree, and the report is the one file it adds.
 
 The report also states, as facts to review, `Safe to close`, `Removable` and `Next inspection` (what to read next); these are observations, not advice, and the coordinator or person decides. In Phase 1 the classes stalled (proved) and fenced are not observed, so a zero count there means nothing; the report says so.
 

Codegraph context: index_state: fresh, checked_at: 2026-12-01T21:33:31Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-590, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-590. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: none (a Markdown command file; codegraph does not index Markdown). Extras observed by the orchestrator after the edit: `make sync-dev` ran; `make verify-sync` exited 0 ("All components in sync."); `git diff --cached --name-only` printed nothing (no staged path); `grep -c "Settled workers with no contract read" src/superclaude/commands/sweep.md` printed 1; `grep -c "src/superclaude" src/superclaude/commands/sweep.md` printed 0. `src/superclaude/skills/sc-sweep-protocol/SKILL.md` was left unedited on purpose, as the task says.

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
