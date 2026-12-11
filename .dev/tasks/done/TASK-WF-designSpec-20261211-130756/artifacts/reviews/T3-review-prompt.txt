0956edb660e320a18c4d7ab8950c7f0cc37fe1c4
Review one task for spec compliance.

Task brief: 
## Task 3: Record image pickup and the rendered launch prompt in `docs/designs/peer-coordinator-real-prompt-check.md`

Depends on: Task 1

Covers: REQ-1091005

Fill parts (a) and (b) of the first record of the real-prompt file following merged requirements section 3.5 and `./source.md` section 4.5; order is fixed, pickup before the prompt result. R1 and R2: read `~/.claude/WORKER-CONTRACT.md` (host path) with the Read tool and record the `### WC-18` heading line, the `### Issue pipeline duties` heading line and its opening sentence, with the file modification time as context only. R3: compare the WC-18 section and the opening sentence of "Issue pipeline duties" of the installed file with the same section and sentence in `git show origin/integration:src/superclaude/core/WORKER-CONTRACT.md` using the local ref (no `git fetch`); record "identical" or each differing line; also run a whole-file comparison and record any difference outside those two parts with its line range (on 2026-12-11 the installed file equalled this worktree's copy, 46 commits behind `origin/integration`, and differed from integration at line 102, outside both parts); record the ref's commit hash and the `sha256sum` of each file as identifiers; state that content identity proves content, not the image build identity or receipt by a running coordinator. R4: copy lines 39-41 of the `PROMPT_TEMPLATE` heredoc of `/usr/local/bin/coordinator-ensure` (host path, lines 38-42, anchor `PROMPT_TEMPLATE`) verbatim into a fenced `text` block, then render by hand replacing each `{repo}` with the literal name `IronClaude` (do not call `orca repo list`; line 79 is the substitution). R5: record, each as observed, that the rendered text contains `Issue pipeline duties`, that the pointer "section 4" resolves (the heading sits at line 424 inside section 4, lines 81-480), that the rendered text does not itself name WC-18, and that it tells the coordinator to read `~/.claude/WORKER-CONTRACT.md`; label the result "static real-prompt check, no launch"; a demonstrated mismatch is an answer with the divergent lines quoted, not a pass. Record the line drift of the prompt (lines 33-38 in the 2026-12-02 record at `.dev/tasks/done/TASK-WF-issueSummary-20261202-052131/artifacts/launch-surface.md` versus lines 38-42 now) with the anchor.

Acceptance criteria:
- T3.AC1: `docs/designs/peer-coordinator-real-prompt-check.md` verifies, after image pickup, the installed WC-18, the opening sentence of "Issue pipeline duties" and the rendered launch prompt, and names its evidence file through its `Index` field and the index row.
- T3.AC2: Pickup is recorded before the prompt result (line order in the file), by an exact section comparison against `origin/integration`, with whole-file differences recorded and not treated as failure.
- T3.AC3: The rendered prompt is shown with `IronClaude` substituted and labelled "static real-prompt check, no launch"; no coordinator or other session was started, and `coordinator-ensure` was not run or sourced.
- T3.AC4: R1 to R5 have findings with classes, and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes.
Global constraints: 
- Documentation only. The only files created or changed outside `.dev/tasks/` are these six under `docs/designs/`: `peer-coordinator-discovery-check.md`, `peer-coordinator-reply-wakeup-check.md`, `peer-coordinator-permission-modes-check.md`, `peer-coordinator-hook-feasibility-check.md`, `peer-coordinator-real-prompt-check.md` and `peer-coordinator-checks.md` (the index). Nothing under `src/`, `plugins/`, `tests/` or `.claude/` changes, and no rule text (`WORKER-CONTRACT.md`, `HOW-WE-WORK.md`) changes. This plan makes no commit, push or pull request.
- The detailed requirements are in `.dev/brainstorms/20261211-peer-coordinator-checks/merged-requirements.md` (called "the merged requirements" below); section references such as 3.1, G5 or TR3 point into it. The design that adjusts it is `./source.md` (adjustments ADJ-1 to ADJ-4 apply).
- Every evidence file uses the record skeleton of merged requirements section 4: H1 first line; a `Grounding:` line; a field table (`Check id`, `Acceptance criterion`, `Latest record`, `Status`, `Index`); a `## Question` section listing the sub-question ids; one record headed `### PCC-<letter>-R1 record of 2026-12-11` with the sub-headings `Operations not performed`, `Sources` (columns Source id, Path or tool, Anchor, Line, Read at, Source kind, Coverage), `Findings` (columns Finding id, Sub-question, Answer, Class, Source ids), `Result`, `Limits`, `Status`, `Follow-up`, `Deferred probes`, `Re-check commands`, `Amendments`. Every cited line number carries an anchor. Verbatim source quotes sit in fenced `text` blocks. Every fenced block has a language word, and lists and tables have blank lines around them.
- Evidence classes are exactly `observed`, `documented` and `unverified`. A check is `answered` only when every sub-question has an `observed` answer or a `documented` answer with a cited source; one `unverified` or partial sub-question makes the check `inconclusive`, and an `inconclusive` check is never worded as an answer. A tool description or a relayed claim alone cannot answer a wake-up, approval or expiry sub-question (G5, G7). A wait time, expiry or count appears only if a source states it or it was measured, or it is labelled `spec choice` (G4).
- Executor boundaries (G1, G2, G6): never start a coordinator or any session; never run or source `/usr/local/bin/coordinator-ensure` (host path; read it as text); never run `orca agent launch`, `orca worktree create`, any `orca` send command or any `orca` terminal-read command; never send a message to another project; never contact SuperClaude upstream; never read another project's terminal or worktree. A guard block or a missing tool is recorded verbatim under `Limits` and the dependent sub-question becomes `inconclusive`; it is never worked around.
- No new file may contain a Markdown link (also inside a fenced block) to a path on the retired list of `tests/docs/test_retired_docs_absent.py`; that test (`test_no_markdown_link_points_at_a_retired_file`) reads every `*.md` under `docs/`.
- Rows and names of other projects are never copied into a file; only counts per name pattern. No token, credential or transcript text is copied.
Start sha: 0956edb660e320a18c4d7ab8950c7f0cc37fe1c4
Diff against the start snapshot: 
The unified diff against the start snapshot is saved at /home/coder/workspaces/worktrees/IronClaude/issue-1091/.dev/tasks/to-do/TASK-WF-designSpec-20261211-130756/artifacts/reviews/T3-diff.patch (Read it). The first entry is docs/designs/peer-coordinator-real-prompt-check.md compared with its skeleton in the start snapshot (the file was untracked, so it is compared against the copy stored in the snapshot tree); the next two entries are new files of the package: ./artifacts/t3-pickup-compare.txt (the saved output of the comparison commands of the pickup check) and ./artifacts/t3-retired-link-test.log (the saved log of the retired-link test, extra for AC4). The edited file also exists in the worktree. Touched set: docs/designs/peer-coordinator-real-prompt-check.md, and in the package .dev/tasks/to-do/TASK-WF-designSpec-20261211-130756/ the two files ./artifacts/t3-pickup-compare.txt and ./artifacts/t3-retired-link-test.log.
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
