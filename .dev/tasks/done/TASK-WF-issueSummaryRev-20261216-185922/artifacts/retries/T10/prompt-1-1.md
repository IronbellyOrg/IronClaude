1238c90c57741b82c5b823416201dc947e6e90fb
Review one task for spec compliance.

Task brief: Task 10 of the plan /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/TASK-WF-issueSummaryRev-20261216-185922.md (the section "## Task 10"; read that section in the file, it is the task text with its list of leads). AC ids: T10.AC1 = "The runbook and the B1 row name no untracked file as a thing the reader must open; `git ls-files` lists every path the runbook cites as a source (checked in `./artifacts/t10-paths.log`)." T10.AC2 = "The ledger holds `OG-1` and `OG-2` as described, the updated Counts line, the corrected M12, N4, M11, M3 and M7 text, and `uv run pytest tests/skills/test_release_protocol.py -q -k "ledger"` passes." `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/artifacts/ (files t10-reads.log and t10-paths.log). The edited files are /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/issues/1385/artifacts/rehearsal-runbook-B1.md, .dev/issues/1385/findings-ledger.md and a dated section at the end of .dev/issues/1385/progress.md. Do your own audit on the live repository, independent of the logs: count lines only at newlines (grep -n, awk NR, sed -n; never a Unicode-aware line splitter); check every bullet of the plan section's list (runbook line 7 and the B1 row, M12, N4 including whether promote.sh really "uses -b only", the OG-1 and OG-2 rows, the Counts line, M11, M3, M7, the dated N4 line, the ledger test staying green); re-read each new or changed citation against the live file (tests/skills/test_release_protocol.py, release.sh and promote.sh under src/superclaude/skills/, poll-ci-checks.sh); check the facts the OG rows state against the design copy (`git show origin/clayphi/release-skill:.dev/designs/20261210-release/design.md`, lines 58, 64, 133, 160) and against the governing choices in .dev/issues/1385/progress.md and the ledger rows B2, B3, M7, M9, M10; check issue 1269 line 24 (`gh issue view 1269 --repo IronbellyOrg/IronClaude --json body`, read only); run the ledger test.
Global constraints: Plan "## Constraints" section of the plan file named above (read it). In short: owner-gated work is not done; editing other owners' design files or issue bodies is out of scope; a ledger edit keeps what the file already says honestly; a cited line number is checked against the live file before it is written; no line cap or size limit is added; the work makes no commit, push or merge. Task 10 also says edit the runbook, the ledger and one dated line of progress.md only, and edit no design copy and no issue body.
Start sha: 1238c90c57741b82c5b823416201dc947e6e90fb
Diff against the start snapshot: Output of `git diff 1238c90c57741b82c5b823416201dc947e6e90fb -- .dev/issues/1385` (read it yourself; three tracked files changed). Files created by earlier tasks and still untracked show as deleted when diffed against the snapshot tree; ignore that, it is not part of this task. Untracked package files under .dev/tasks/to-do/ are the ledger and artifacts.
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
