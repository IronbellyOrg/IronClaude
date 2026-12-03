9ef80d675ee65b5cd0520bca54cad45e32e7dc31
Review one task for spec compliance.

Task brief: ## Task 15: Document the project scope in the sweep command, skill and user guides

Edit four files; read each section before editing it.
- `src/superclaude/commands/sweep.md` (options table, line 39), `docs/user-guide/commands.md` (table row at line 606) and `docs/user-guide/orchestrator-mode.md` (table row at line 52): the `--root <dir>` row becomes "The checkout root; it must hold `.git`. It also decides which project is read."
- After the flag table in each of those three files add this paragraph: "**Which project it reads.** The sweep reads only the project of `--root`: that project's main checkout and the worktrees Orca keeps for it under `<workspaces>/worktrees/<Repo>/`. It reads no other project's worktrees, transcripts, Runs or tabs, and its report names none. There is no flag to read every project; to sweep another project, run it with that project's `--root`. When the checkout is not recognised, the sweep reads the root alone and the report says `Project folders: <root> only`. A Run found only through the ledger is kept when one of its workers works inside the project; a ledger Run with no worker rows is not listed, and the ready Tasks of ledger Runs are not shown. A Run named with `--run` is always listed, but its ready Tasks are shown only when it is the Run the coordinator is bound to; the report counts the ones it hides. The ledger lists Runs by their worker identifiers, so the sweep still asks Orca about a ledger Run that has no worker identifiers (it publishes nothing from it unless one of its workers works inside the project). The ready Tasks of the bound Run are shown without an ownership check, because the bound Run is the project's own."
- `docs/user-guide/commands.md` (line 609) and `docs/user-guide/orchestrator-mode.md` (line 55): "`git status` in each worktree" becomes "`git status` in each worktree of the project".
- `src/superclaude/skills/sc-sweep-protocol/SKILL.md` (Inputs, line 19): append the sentence "The command reads only the project of `--root`; the skill adds no flag for another project."
- Leave `docs/designs/orchestrator-mode.md` unchanged (its line 561 describes Phase 1 calls, not scope).
Afterwards run `make sync-dev`.

Acceptance criteria (ids):
T15.AC1: `grep -n "Which project it reads" src/superclaude/commands/sweep.md docs/user-guide/commands.md docs/user-guide/orchestrator-mode.md` prints three lines, and the SKILL.md sentence is present.
T15.AC2: `make sync-dev` then `make verify-sync` exit 0, `make lint` exits 0, and `uv run pytest tests/sweep/ tests/skills/test_worker_contract.py tests/core/test_how_we_work_routing_table.py -q` passes.
T15.AC3: `git status --short` shows no path under `.claude/` staged.
Global constraints: - The sweep stays read-only: no new subprocess, no entry added to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py`, no new flag on `superclaude sweep run`, no new key anywhere in the JSON v1 output (the golden tests in `tests/sweep/test_cli_contract.py` pin the exact key sets, for example the 12 top-level keys and `scope` = `{runs, root, worktrees}`).
- `probes.collect(ctx, runs, root, budget)` keeps its signature. `ledger.py`, `classify.py` and the `worktree ps` / `worker-list` call order in `collect` are not changed.
- Edit source files under `src/superclaude/`, `tests/` and `docs/` only. Run `make sync-dev` for the `.claude/` copies and never stage anything under `.claude/`. Do not commit anything under `.dev/issues/`.
- Python commands use UV (`uv run pytest`, `uv run python -c`); never bare `python` or `pip`.
- Project identity rule used everywhere: a path belongs to the project when its resolved path is inside the project's main checkout M, its Orca worktree folder W (`W = M.parent / "worktrees" / M.name`) or is the `--root` itself (the root may be a linked worktree that lies outside both, for example one made with `git worktree add ../x`); a repo id never admits a path alone; anything that cannot be tied to the project is foreign and is not read.
- Trust rule for Runs: a Run named with `--run` is always printed (the person asked for it) and is read for its `worker-list` only unless it is tied; a Run from the ledger is kept only when at least one of its worker rows has a path inside the scope (it is tied); the bound Run (the one `bind_run` found) is trusted even when untied. Ready Tasks that have no worker are published for the bound Run only.
- The design that this plan implements is the local file `.dev/issues/1103/design/design-spec.md` (not committed); every task below repeats the rules it needs.
Start sha: 9ef80d675ee65b5cd0520bca54cad45e32e7dc31
Diff against the start snapshot: The diff is saved in /tmp/impl1103_diff_T15.txt; read it. Touched: src/superclaude/commands/sweep.md, docs/user-guide/commands.md, docs/user-guide/orchestrator-mode.md, src/superclaude/skills/sc-sweep-protocol/SKILL.md. make sync-dev, make verify-sync and make lint exit 0; the three test files pass (1984 passed); no dev-copy path is staged or listed. Known deviation, on purpose: the plan sentence about --run ready Tasks ("shown only when it is the Run the coordinator is bound to") contradicts Task 9 and the code (explicit --run ids are never bound, so their workerless ready Tasks are never shown); the paragraph says so as the code behaves. Tasks 1 to 14 exist.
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
