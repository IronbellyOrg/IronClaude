3106a49d23f74d8a4e29e122c6f5dc9fb534a9a5
Review one task for spec compliance.

Task brief: Task 1 (id T1): Add the guide loader script. Create `src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh` (bash, `set -u -o pipefail`, executable). It runs `orca skills get orchestration` under `timeout "${LOAD_GUIDE_TIMEOUT:-60}"`, captures standard output in a shell variable (never a file in the repository or in `/tmp`), and: exits 0 and prints the captured guide to standard output only when the command exited 0 and the output holds at least one non-whitespace character; exits 3 and prints `E-COORD-NO-GUIDE: command failed (exit <n>)` to standard error when the command is missing, times out or exits non-zero; exits 4 and prints `E-COORD-NO-GUIDE: empty guide text` to standard error when the command exits 0 with empty or whitespace-only output. The script contains no guide text, takes no arguments, reads only the one environment variable `LOAD_GUIDE_TIMEOUT` and runs no other `orca` verb.
AC ids:
T1.AC1: `src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh` exists, is executable and contains the single `orca skills get orchestration` call, the `LOAD_GUIDE_TIMEOUT` default of 60 and the two refusal messages above.
T1.AC2: Running it with a fake `orca` that prints text exits 0 with that text on standard output; with a failing or blank fake it exits 3 or 4 with the matching `E-COORD-NO-GUIDE:` line on standard error and nothing on standard output (checked by Task 3).
Global constraints: No copy, excerpt or paraphrase of Orca's guide is stored under `src/superclaude/skills/sc-coordinator-protocol/` or `tests/`; the guide text lives only in the loader's standard output at run time. The refusal code `E-COORD-NO-GUIDE` is provisional until issue 783 names its row; it lives only in the loader and the Wave 0 reference, never in the worker contract. Do not edit `src/superclaude/core/WORKER-CONTRACT.md` or `src/superclaude/hooks/scripts/launch-level-guard.sh`. Do not add a coordinator command, Run startup logic or per-step verb lists. Do not touch the Coder repository, and do not create or comment on a GitHub issue. Edit distributable primitives under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
Start sha: 3106a49d23f74d8a4e29e122c6f5dc9fb534a9a5
Diff against the start snapshot: New untracked file `src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh` (mode 0755, 829 bytes, the only file changed). Read it from disk at that path (full contents are its diff). Codegraph context: index_state: unresolved; checked_at: 2026-12-03T08:26Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-785; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-785. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: none (the skill directory did not exist before this task; Q2b ran on the Grep/Read floor).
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
