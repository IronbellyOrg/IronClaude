b866f7a3b7a6dbeb59104caf16f3393861c27369
Review one task for spec compliance.

Task brief: ## Task 6: Say in the module headers what the approval checks do not prove

Finding C-0861: both approval checks rest on values the calling agent supplies (`--by` is compared with the approver id from the team file, the approval line with a code the script printed, and an approver-only ruling only needs quoted words in its source). No stronger tie exists in the skill scripts today and this part adds none. State that plainly in the headers of `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`, `scripts/lib/rulings.py` and `scripts/lib/brief.py` of the planning skill, and in the approval section of the ClickUp skill's `SKILL.md`: the checks stop mistakes and stale previews, they do not prove a person sent the words; the protection is the skill's instructions and the account that is allowed to write.

Covers: REQ-1778002

Acceptance criteria:
- T6.AC1: Each of the four headers and the ClickUp `SKILL.md` says the checks do not prove that a person approved; a test reads the four module docstrings for that statement and fails on the unchanged code.
- T6.AC2: No check, stop code or behaviour changes, and the finding is recorded as open: the stronger tie (a stored chat message id or dashboard answer) is not built.
Global constraints: - This plan is part 1 of 3 and delivers one pull request. Part 1 is the eight findings of the ClickUp skill: C-0724, C-0819, C-0820, C-0821, C-0822, C-0851, C-0852, C-0861.
- Part 2 (planning skill, bad input refused instead of crashing): C-0725, C-0727, C-0728, C-0729, C-0730, C-0731, C-0825. Part 3 (planning skill, refresh and run files): C-0726, C-0823, C-0824, C-0826, C-0827, C-0828, C-0829, C-0862, C-0863. Parts 2 and 3 stay inside issue 1778; no sub-issue and no follow-up issue is filed.
- The pull request refers to the issue with "Refs", never with a closing word.
- Edit under `src/superclaude/` only, then `make sync-dev`. Nothing under `.claude/` is staged. No new dependency; the skill scripts stay standard library only.
- Every result word, stop code and exit code that the skill texts promise stays true: the code and `SKILL.md` and `refs/` change together.
- The full `make test` is not run locally; the hosted checks are the full gate.
Start sha: b866f7a3b7a6dbeb59104caf16f3393861c27369
Diff against the start snapshot: read the file .dev/evidence/TASK-WF-issueSummary-20261227-163043/T6.diff (this task's own changes; later tasks and a formatter run may have changed the same files, so cite the current files)
Codegraph context: index_state: fresh, access: none, use Grep and Read only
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
