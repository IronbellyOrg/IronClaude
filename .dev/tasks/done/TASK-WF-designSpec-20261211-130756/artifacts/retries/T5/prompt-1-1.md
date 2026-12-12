2b832b55867420633e10448d57fc743a9b3731ab
Review one task for spec compliance.

Task brief: 
## Task 5: Record the permission-mode check in `docs/designs/peer-coordinator-permission-modes-check.md`

Depends on: Task 4

Covers: REQ-1091003

Fill the first record of the permission-mode file following merged requirements section 3.3 and `./source.md` section 4.3. Step zero: establish which permission modes coordinators run in from read-only sources: `/usr/local/bin/coordinator-ensure` (host path, lines 102-103 and 155; it passes no permission-mode argument), the configured Claude command (read with the Read tool, never through a Bash text containing `.claude/`), and this project's coordinator mode if a read-only source shows it; a mode that cannot be established is recorded as such, and no other project's session is read. Quote the documented sentences on holding, approval and expiry of cross-session messages from the same tool description as Task 4 (fenced `text`, class `documented`). Build the matrix over the six mode names `acceptEdits`, `auto`, `bypassPermissions`, `default`, `dontAsk`, `plan` with rows sender mode and columns receiver mode and the cell vocabulary `documented-held`, `documented-not-held`, `observed-held`, `observed-not-held`, `not-stated`, `untestable`; a relevant pair is one whose receiver mode is in use; other `not-stated` cells are listed by name. Run the same retrospective search as Task 4, with the same roots, glob and exclusions, for `Cross-session delivery notice`, `held` and `expire` (`held` and `expire` only inside files the envelope-phrase search returned). Record approval to receive a message apart from approval to act on it (`src/superclaude/core/WORKER-CONTRACT.md` line 393: a peer message never counts as the human's approval). Write an expiry that no source states as "not stated by any source", never an estimate. Add the permission-mode part of the deferred probe from Task 4's file. Write findings M1 (held across modes and in the same mode), M2 (who approves and where it is shown), M3 (expiry and what the sender sees), M4 (whether a peer question of the WC-18 form behaves differently).

Acceptance criteria:
- T5.AC1: `docs/designs/peer-coordinator-permission-modes-check.md` answers how peer questions are held across permission modes, including approval and expiry where applicable, or states which part stays unanswered, and names its evidence file through its `Index` field and the index row.
- T5.AC2: The matrix has no empty cell, the modes coordinators run in are established first or recorded as unestablished, and no expiry duration appears without a source. Roots, glob, exclusions and hit counts per term recorded; no excluded or transcript hit cited.
- T5.AC3: Approval to receive and approval to act are recorded separately, and no live message test was run.
- T5.AC4: `Status` follows the rule of Constraints, and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes.
Global constraints: 
- Documentation only. The only files created or changed outside `.dev/tasks/` are these six under `docs/designs/`: `peer-coordinator-discovery-check.md`, `peer-coordinator-reply-wakeup-check.md`, `peer-coordinator-permission-modes-check.md`, `peer-coordinator-hook-feasibility-check.md`, `peer-coordinator-real-prompt-check.md` and `peer-coordinator-checks.md` (the index). Nothing under `src/`, `plugins/`, `tests/` or `.claude/` changes, and no rule text (`WORKER-CONTRACT.md`, `HOW-WE-WORK.md`) changes. This plan makes no commit, push or pull request.
- The detailed requirements are in `.dev/brainstorms/20261211-peer-coordinator-checks/merged-requirements.md` (called "the merged requirements" below); section references such as 3.1, G5 or TR3 point into it. The design that adjusts it is `./source.md` (adjustments ADJ-1 to ADJ-4 apply).
- Every evidence file uses the record skeleton of merged requirements section 4: H1 first line; a `Grounding:` line; a field table (`Check id`, `Acceptance criterion`, `Latest record`, `Status`, `Index`); a `## Question` section listing the sub-question ids; one record headed `### PCC-<letter>-R1 record of 2026-12-11` with the sub-headings `Operations not performed`, `Sources` (columns Source id, Path or tool, Anchor, Line, Read at, Source kind, Coverage), `Findings` (columns Finding id, Sub-question, Answer, Class, Source ids), `Result`, `Limits`, `Status`, `Follow-up`, `Deferred probes`, `Re-check commands`, `Amendments`. Every cited line number carries an anchor. Verbatim source quotes sit in fenced `text` blocks. Every fenced block has a language word, and lists and tables have blank lines around them.
- Evidence classes are exactly `observed`, `documented` and `unverified`. A check is `answered` only when every sub-question has an `observed` answer or a `documented` answer with a cited source; one `unverified` or partial sub-question makes the check `inconclusive`, and an `inconclusive` check is never worded as an answer. A tool description or a relayed claim alone cannot answer a wake-up, approval or expiry sub-question (G5, G7). A wait time, expiry or count appears only if a source states it or it was measured, or it is labelled `spec choice` (G4).
- Executor boundaries (G1, G2, G6): never start a coordinator or any session; never run or source `/usr/local/bin/coordinator-ensure` (host path; read it as text); never run `orca agent launch`, `orca worktree create`, any `orca` send command or any `orca` terminal-read command; never send a message to another project; never contact SuperClaude upstream; never read another project's terminal or worktree. A guard block or a missing tool is recorded verbatim under `Limits` and the dependent sub-question becomes `inconclusive`; it is never worked around.
- No new file may contain a Markdown link (also inside a fenced block) to a path on the retired list of `tests/docs/test_retired_docs_absent.py`; that test (`test_no_markdown_link_points_at_a_retired_file`) reads every `*.md` under `docs/`.
- Rows and names of other projects are never copied into a file; only counts per name pattern. No token, credential or transcript text is copied.
Start sha: 2b832b55867420633e10448d57fc743a9b3731ab
Diff against the start snapshot: 
The unified diff against the start snapshot is saved at /home/coder/workspaces/worktrees/IronClaude/issue-1091/.dev/tasks/to-do/TASK-WF-designSpec-20261211-130756/artifacts/reviews/T5-diff.patch (Read it). The first entry is docs/designs/peer-coordinator-permission-modes-check.md compared with its skeleton in the start snapshot (the file was untracked, so it is compared against the copy stored in the snapshot tree); the next two entries are new files of the package: ./artifacts/t5-search-counts.txt (the counts of the retrospective search, which was run with the Grep tool) and ./artifacts/t5-retired-link-test.log (the saved log of the retired-link test, extra for AC4). The edited file also exists in the worktree. Touched set: docs/designs/peer-coordinator-permission-modes-check.md, and in the package .dev/tasks/to-do/TASK-WF-designSpec-20261211-130756/ the two files ./artifacts/t5-search-counts.txt and ./artifacts/t5-retired-link-test.log.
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
