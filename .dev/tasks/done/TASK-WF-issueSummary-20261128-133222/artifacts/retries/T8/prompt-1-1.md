6f6e1779e77507ff6d9cf6cd7f6fd18d2c1e66fe
Review one task for spec compliance.

Task brief: ## Task 8: Write the live acceptance check for the coordinator

Depends on: Task 7

Write `./artifacts/live-acceptance.md` for the coordinator or person session (WC-16 in `src/superclaude/core/WORKER-CONTRACT.md` keeps the sweep read there): the exact `/sc:sweep` invocation against a large live Run, the fields to record (worker count collected, coverage rows, unknown count, which rows changed class, wall time), and the statement that the old 99 of 100 figures are not an expected baseline. This worker does not run the live sweep.

Acceptance criteria:
- `./artifacts/live-acceptance.md` names the invocation and every field to record, and marks the live run as not yet done.
- Current live counts and timings are written as "Not known yet".

AC ids (source order):
T8.AC1: `./artifacts/live-acceptance.md` names the invocation and every field to record, and marks the live run as not yet done.
T8.AC2: Current live counts and timings are written as "Not known yet".
Global constraints: - Keep all changes inside `src/superclaude/cli/sweep/` and `tests/sweep/`. Sweep collection stays read-only; permitted-root checks, the outside-root rejection in `_read_contracts` and the ambiguous-contract protections stay as they are.
- Two decisions belonged to the owner; both were ruled on 2026-11-28 in chat and are recorded by Tasks 2 and 3: (A) incomplete transcript-tail evidence may not override a worker proven finished by independent evidence (the answer was Yes to allowing the finished worker to keep its class), and (B) option A of the paging question: add one narrowly validated read-only worker-list cursor form to `ALLOWED_ORCA`, which waives the source's "keep exactly ten templates" line for that one call only.
- Preserve explicit-Run and bound-Run precedence, the saved Run-ledger fallback, the report source header and the separate ledger writer in `src/superclaude/cli/sweep/ledger.py`. Do not replace the collector with the ledger runner.
- Dated figures in the source (99 of 100 unknown, 35 bad paths, 61 overridden matches, 4.6x speed-up) are historical evidence, not a current baseline.
Start sha: 6f6e1779e77507ff6d9cf6cd7f6fd18d2c1e66fe
Diff against the start snapshot: 
--- new file .dev/tasks/to-do/TASK-WF-issueSummary-20261128-133222/artifacts/live-acceptance.md ---
# Live acceptance check for issue 766 (for the coordinator or a person)

Status: NOT DONE. This worker did not run a live sweep. WC-16 (`src/superclaude/core/WORKER-CONTRACT.md`) keeps `/sc:sweep` in the coordinator or person session; `/sc:sweep` is on the never-as-worker list.

## What to run

Run it from the checkout that holds this change, against a Run that has more than 100 workers (the issue's own Run `run_3c5063203944` had 101 workers on 2026-11-24 if it still exists; any large live Run does), once with the old code and once with the new code if both can be built, or at least once with the new code:

```text
/sc:sweep --run <large Run id> --window 6h
```

or the same through the CLI, which prints one JSON object that names the report path:

```text
uv run superclaude sweep run --run <large Run id> --window 6h
```

The report is written under `<root>/.dev/sweeps/`. Read the Markdown report and, if you ran the CLI, the JSON object it printed.

## What to record

Write each value below next to its name; write "Not known yet" until you have read it.

- Worker count in the Run: `page.total` of `orca orchestration worker-list --run <id> --json` read by hand, and the worker rows the report shows (`rows` with an `orca:` id).
- Coverage of the worker list: the `orca worker-list <id>` source rows in `## Source coverage` (the first page, each `page N` row, and any `orca worker-list <id> rows` gap row with its reason such as `100 of 101 workers read`, `page cursor missing`, `page cursor repeated`, `page cursor refused`, `more than 50 pages`, or a time-budget reason).
- Whether the header line `[Orca rows: worker list not read in full; total is a lower bound (see Source coverage)]` is present (it means a worker was not read).
- Shows: the count of `orca worker-show` source rows that are read, and the count that are unscanned with each reason (`show cap reached`, `time budget reached (90 s)`, `orca unavailable`, call failed).
- The `bound_reached` count and `total_is_lower_bound` in the JSON summary.
- Unknown count: the count of rows whose class is `could not determine`, and how many of those carry the note `session start not observable: transcript tail only` and how many carry `outside root` in a contract source row.
- Class changes: which rows are now `finished` that the old code reported as `could not determine` (compare with a report from before this change, or with the dated figures of the issue).
- Wall time of the sweep (start to the printed report path), and whether it stayed under the 90-second time budget.

## What to compare against

The issue's figures (99 of 100 workers `could not determine`, 35 `outside root` contract rows, 61 finished matches overridden by the tail rule, 5 threads about 4.6 times faster) are dated measurements from 2026-11-24 on an older build. They are not a baseline this check must reproduce. Current live counts and timings: Not known yet.

## Open point the live run can settle

No capture of a real second page of `worker-list` exists in the repository: the issue's capture showed `total: 101` with `hasMore: false` and 98 to 100 workers read. If the live Run shows such a `total` above the rows read with `hasMore` false, the sweep reports it as `orca worker-list <id> rows` with `N of M workers read`. Record that as found, and do not treat it as a defect of the paging code until the cause is known. Also record whether Orca accepts `--limit` and `--cursor` together with `--run` on the live CLI (the change relies on that form, taken from `src/superclaude/cli/sweep/ledger.py` and `src/superclaude/cli/observe/adapter.py`); a refusal appears as a `page 2` row with the call's reason.


Codegraph context
index_state: fresh
checked_at: 2026-11-29T04:09:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-766
Standing line: call codegraph only when index_state: fresh, never to widen scope
Q2b: no code symbol is touched; the only new file is the one above. The command it names is documented in src/superclaude/commands/sweep.md (flags --run, --window, --root, --output) and the CLI is 'superclaude sweep run'. WC-16 is in src/superclaude/core/WORKER-CONTRACT.md.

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
