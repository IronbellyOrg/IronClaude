f53fd962cc67054bcaf25d5c5865900ad5fa9a2f
Review one task for spec compliance.

Task brief: Task 2: Create the record with the transition table and the AC4 and Gate C section. Create `.dev/research/review-panel-unify/rp-14-closeout-record.md` (new file). Start with a header giving the issue (1011, RP-14), the integration commit hash and date from ./artifacts/t1-evidence.md, and one plain sentence saying this is an evidence record that changes no code. Add a four-row table (AC4, AC5, AC6, AC8) with the columns item, what the item asked, status today, and the card answer or evidence it relies on. Then write the section "AC4 and Gate C": Gate C is RP-14's closeout checklist (not RP-4's Gate P), it accepts a written reason for each commit instead of an empty log, and the `git log` range from ./artifacts/t1-evidence.md is the list to account for (13 hashes, 9874d63fb through 8994079e8, when Task 1 finds no change; if the captured range differs, use the captured hashes and say which are new or gone; if it is empty, say so, which meets Gate C). List every captured hash in a table, each with the reason read from section 4 of `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` (landed under another hash, with the #581 or #582 evidence it names). Read that section before copying a reason, and cite RP-1 by path; do not rewrite it. State that deleting the shadow-runs branch is a separate owner decision and is not done here. (The package folder is /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-105626/ and holds ./artifacts/t1-evidence.md.)
Acceptance criteria:
T2.AC1: `test -s .dev/research/review-panel-unify/rp-14-closeout-record.md` succeeds.
T2.AC2: The record names the integration commit hash and quotes the Gate C wording from the issue ("empty, or each listed commit has a written reason").
T2.AC3: Exactly the hashes of the range captured in ./artifacts/t1-evidence.md appear in the AC4 table (13 in the historical comparison; an empty captured range needs no rows and satisfies Gate C), each with a non-empty reason that matches RP-1 section 4; any hash that RP-1 does not cover is flagged in the record as an open discrepancy, not invented.
T2.AC4: `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` is unchanged (`git diff --name-only` does not list it).
Global constraints: - The record is the only product file this plan adds or changes. It is new on integration and should stay near 150 changed lines.
- Evidence commands are read-only: `orca worktree list`, `git branch -a`, `git log`, `git ls-tree`, `gh pr view` and `gh issue view` (each `gh` call passes `--repo IronbellyOrg/IronClaude`). Delete no worktree and no branch. The coordinator already archived and removed issue-549-rpanel, issue-997, issue-695 and issue-998 on 2026-12-02 on the owner's typed instruction; the record states that as completed cleanup.
- Post nothing on any issue. Never touch issues 550, 877, 733, 734 or 890. No Orca `--issue` or `--pr` flags.
- Do not edit `src/superclaude/`, the tier file, panel templates, reflect contract fields, Wave 4R code, `tests/cli/reflect/test_verdict_mapping.py` expectations, or evidence from pull requests 873, 886 and 940. Do not edit the RP-1 record; cite it.
- Where an item depends on an open chain pull request (1075, 1074, 1073, 1072, 1071, 1070, 1068, 1067, 1064), the record writes "waiting for pull request N" and never claims that work as merged or implemented.
- No secrets, tokens or personal data in the record or in the artifacts.

Start sha: f53fd962cc67054bcaf25d5c5865900ad5fa9a2f
Diff against the start snapshot: new untracked file /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/research/review-panel-unify/rp-14-closeout-record.md (read the real current file; it is the whole delivery of this task). The captured evidence it relies on is /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-105626/artifacts/t1-evidence.md and the RP-1 record is /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md (unchanged, section 4 at lines 35-55).
Codegraph context: index_state: fresh; checked_at: 2026-12-02T13:16:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1011; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1011. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the task changes no symbol, so there are no dependents.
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
