ef677b037623711ecb6643b7b2d7a6c46b769441
Review one task for spec compliance.

Task brief: 
## Task 1: Create the six evidence-set files with the common skeleton

Create the six files named in Constraints under `docs/designs/` (none exists today). For each of the five check files write the skeleton of Constraints with the sub-question ids of its check: D1 to D3 (discovery), W1 to W4 (reply wake-up), M1 to M4 (permission modes), H1 to H6 (hook feasibility), R1 to R6 (real prompt, R6 optional). Fill `Check id` (`PCC-D`, `PCC-W`, `PCC-M`, `PCC-H`, `PCC-R`), `Acceptance criterion` (the matching REQ identifier from the table in merged requirements section 5.1), `Latest record` (`PCC-<letter>-R1`), `Status` (`inconclusive` until the check task sets it) and `Index` (`docs/designs/peer-coordinator-checks.md`). For the index write the five parts of merged requirements 2.4 in order (grounding line; the `Checks` table with columns id, file, REQ, latest record id, latest record date, `record present`, `check status`, `evidence basis`, `REQ disposition (met or open)`, `remaining blocker`; the acceptance table; the rule-text guard and how-to-cite sections; the regression results section) with one row per check and empty result cells marked `pending` for Task 9 to fill. Pending markers are the only placeholders allowed and each later task removes its own.

Acceptance criteria:
- T1.AC1: The six files exist under `docs/designs/` with the exact names of Constraints, each starting with an H1; each of the five check files holds every skeleton heading of merged requirements section 4; the index holds the five parts of 2.4 (checked by reading the files).
- T1.AC2: Every check file names the index `docs/designs/peer-coordinator-checks.md`, and the index lists all five check files by exact path.
- T1.AC3: No file contains a Markdown link to a retired path, so `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes when run alone with `uv run pytest tests/docs/test_retired_docs_absent.py`.
Global constraints: 
- Documentation only. The only files created or changed outside `.dev/tasks/` are these six under `docs/designs/`: `peer-coordinator-discovery-check.md`, `peer-coordinator-reply-wakeup-check.md`, `peer-coordinator-permission-modes-check.md`, `peer-coordinator-hook-feasibility-check.md`, `peer-coordinator-real-prompt-check.md` and `peer-coordinator-checks.md` (the index). Nothing under `src/`, `plugins/`, `tests/` or `.claude/` changes, and no rule text (`WORKER-CONTRACT.md`, `HOW-WE-WORK.md`) changes. This plan makes no commit, push or pull request.
- The detailed requirements are in `.dev/brainstorms/20261211-peer-coordinator-checks/merged-requirements.md` (called "the merged requirements" below); section references such as 3.1, G5 or TR3 point into it. The design that adjusts it is `./source.md` (adjustments ADJ-1 to ADJ-4 apply).
- Every evidence file uses the record skeleton of merged requirements section 4: H1 first line; a `Grounding:` line; a field table (`Check id`, `Acceptance criterion`, `Latest record`, `Status`, `Index`); a `## Question` section listing the sub-question ids; one record headed `### PCC-<letter>-R1 record of 2026-12-11` with the sub-headings `Operations not performed`, `Sources` (columns Source id, Path or tool, Anchor, Line, Read at, Source kind, Coverage), `Findings` (columns Finding id, Sub-question, Answer, Class, Source ids), `Result`, `Limits`, `Status`, `Follow-up`, `Deferred probes`, `Re-check commands`, `Amendments`. Every cited line number carries an anchor. Verbatim source quotes sit in fenced `text` blocks. Every fenced block has a language word, and lists and tables have blank lines around them.
- Evidence classes are exactly `observed`, `documented` and `unverified`. A check is `answered` only when every sub-question has an `observed` answer or a `documented` answer with a cited source; one `unverified` or partial sub-question makes the check `inconclusive`, and an `inconclusive` check is never worded as an answer. A tool description or a relayed claim alone cannot answer a wake-up, approval or expiry sub-question (G5, G7). A wait time, expiry or count appears only if a source states it or it was measured, or it is labelled `spec choice` (G4).
- Executor boundaries (G1, G2, G6): never start a coordinator or any session; never run or source `/usr/local/bin/coordinator-ensure` (host path; read it as text); never run `orca agent launch`, `orca worktree create`, any `orca` send command or any `orca` terminal-read command; never send a message to another project; never contact SuperClaude upstream; never read another project's terminal or worktree. A guard block or a missing tool is recorded verbatim under `Limits` and the dependent sub-question becomes `inconclusive`; it is never worked around.
- No new file may contain a Markdown link (also inside a fenced block) to a path on the retired list of `tests/docs/test_retired_docs_absent.py`; that test (`test_no_markdown_link_points_at_a_retired_file`) reads every `*.md` under `docs/`.
- Rows and names of other projects are never copied into a file; only counts per name pattern. No token, credential or transcript text is copied.
Start sha: ef677b037623711ecb6643b7b2d7a6c46b769441
Diff against the start snapshot: 
The unified diff against the start snapshot is saved at /home/coder/workspaces/worktrees/IronClaude/issue-1091/.dev/tasks/to-do/TASK-WF-designSpec-20261211-130756/artifacts/reviews/T1-diff.patch (Read it). All six files under docs/designs/ are new and untracked, so each is shown whole as a new file; the last entry is the saved log of the retired-link test run (the extra for AC3). The files also exist in the worktree under docs/designs/. Touched set: docs/designs/peer-coordinator-checks.md, docs/designs/peer-coordinator-discovery-check.md, docs/designs/peer-coordinator-hook-feasibility-check.md, docs/designs/peer-coordinator-permission-modes-check.md, docs/designs/peer-coordinator-real-prompt-check.md, docs/designs/peer-coordinator-reply-wakeup-check.md, and the log ./artifacts/t1-retired-link-test.log of the package .dev/tasks/to-do/TASK-WF-designSpec-20261211-130756/.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
