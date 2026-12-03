ed50d9f6a55a1d9cacd089a0eb8f0388f1430c59
Review one task for spec compliance.

Task brief: ## Task 13: Update WC-16 and WC-19 in `WORKER-CONTRACT.md` and their pins

In `src/superclaude/core/WORKER-CONTRACT.md` replace four sentences and leave every other line of WC-16 and WC-19 as it is.
- Line 324 (last sentence of WC-16). Old: "Rows of the `/sc:sweep` report that belong to another project are ignored under WC-19, because the report's discovery of worktrees is host-wide." New: "The `/sc:sweep` report holds only the coordinator's own project, because the sweep command reads only the project of its checkout root; a row that still looks foreign is ignored under WC-19."
- Line 328 (second sentence of WC-19). Old: "The Orca inbox, terminal, worktree and prompt-wait listings cover every project on the host, and the worktree discovery behind the `/sc:sweep` report is host-wide too, so a listing shows sessions of projects that are not the coordinator's." New: "The Orca inbox, terminal, worktree and prompt-wait listings cover every project on the host, so a listing shows sessions of projects that are not the coordinator's."
- Line 334. Old: "A coordinator MUST filter the rows of the `/sc:sweep` report the same way before it reads or acts on any row of it, because its discovery of worktrees is host-wide." New: "A coordinator MUST run `/sc:sweep` from its own project's checkout, with no `--root` or `--run` of another project, and MUST still check each row of the report the same way before it acts on it."
- Line 335. Old: "The sweep command's own collection still reads every worktree it discovers, because the sweep CLI has no project filter. This rule covers what the coordinator reads, relays and acts on from the report, not what the command collects; a project filter inside the sweep CLI is a separate follow-up." New: "The sweep command's own collection MUST read only the project of its checkout root: it admits a worktree by this rule before any git, contract, transcript or worker read, reads only the root when the project of the root cannot be established, and keeps every other project's paths, rows and text out of the report."

Neither new sentence may contain the word "may". In `tests/skills/test_worker_contract.py` update the pins in `RULE_PHRASES`: the phrase of `scope-sweep-report-filtered` (line 785) becomes "A coordinator MUST run `/sc:sweep` from its own project's checkout, with no `--root` or `--run` of another project, and MUST still check each row of the report the same way before it acts on it."; the entry `scope-sweep-collection-host-wide` (lines 788 to 793) is renamed `scope-sweep-collection-own-project` and its phrase becomes "The sweep command's own collection MUST read only the project of its checkout root"; the phrase of `scope-pointer-in-wc16` (line 827) becomes the new line-324 sentence.

Acceptance criteria (ids):
T13.AC1: `grep -n "host-wide\|no project filter\|every worktree it discovers\|discovery of worktrees" src/superclaude/core/WORKER-CONTRACT.md` prints nothing.
T13.AC2: `uv run pytest tests/skills/test_worker_contract.py -q` passes, including `test_scope_rule_section_never_says_may` and the parametrized MUST-to-may checks over `_SCOPE_MUST_RULES`.
Global constraints: - The sweep stays read-only: no new subprocess, no entry added to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py`, no new flag on `superclaude sweep run`, no new key anywhere in the JSON v1 output (the golden tests in `tests/sweep/test_cli_contract.py` pin the exact key sets, for example the 12 top-level keys and `scope` = `{runs, root, worktrees}`).
- `probes.collect(ctx, runs, root, budget)` keeps its signature. `ledger.py`, `classify.py` and the `worktree ps` / `worker-list` call order in `collect` are not changed.
- Edit source files under `src/superclaude/`, `tests/` and `docs/` only. Run `make sync-dev` for the `.claude/` copies and never stage anything under `.claude/`. Do not commit anything under `.dev/issues/`.
- Python commands use UV (`uv run pytest`, `uv run python -c`); never bare `python` or `pip`.
- Project identity rule used everywhere: a path belongs to the project when its resolved path is inside the project's main checkout M, its Orca worktree folder W (`W = M.parent / "worktrees" / M.name`) or is the `--root` itself (the root may be a linked worktree that lies outside both, for example one made with `git worktree add ../x`); a repo id never admits a path alone; anything that cannot be tied to the project is foreign and is not read.
- Trust rule for Runs: a Run named with `--run` is always printed (the person asked for it) and is read for its `worker-list` only unless it is tied; a Run from the ledger is kept only when at least one of its worker rows has a path inside the scope (it is tied); the bound Run (the one `bind_run` found) is trusted even when untied. Ready Tasks that have no worker are published for the bound Run only.
- The design that this plan implements is the local file `.dev/issues/1103/design/design-spec.md` (not committed); every task below repeats the rules it needs.
Start sha: ed50d9f6a55a1d9cacd089a0eb8f0388f1430c59
Diff against the start snapshot: The diff is saved in /tmp/impl1103_diff_T13.txt; read it. Touched: src/superclaude/core/WORKER-CONTRACT.md, tests/skills/test_worker_contract.py. tests/skills/test_worker_contract.py: all pass; the old-wording grep prints nothing. Tasks 1 to 12 exist.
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
