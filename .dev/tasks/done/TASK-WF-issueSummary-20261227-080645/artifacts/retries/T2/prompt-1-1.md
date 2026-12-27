76d5b7521120495159f7a8df8e981fd7f2123e28
Review one task for spec compliance.

Task brief: Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1790. T2.AC1 to T2.AC3 are the three acceptance bullets, in order, of this task:
## Task 2: Write the retention rule and remove the contradiction

Create `docs/testing/README.md`: every release record folder stays in the tree and none is deleted; old records are history and are not edited to make them current; some edits exist already: a model name line that a test forces, a warning banner, and dated notes about later repairs; `release/` is the maintained release test. Say that the keep-everything rule was chosen on 2026-12-27 by an automated decision run under the owner's order for open questions. Then make the other statements agree. In `docs/testing/release/README.md`, section `## Reusing the 5.0.0 guides`, replace the sentence that says the old guides are never edited, add that maintained copies live in `release/guides/` and are used when one exists, and list `guides/` in the file table as copies exempt from this folder's writing rules; never put `reuse:` and `v5.0.0` on the same new line. Remove the words "never edited" from line 5 of `docs/testing/release/G15-freshness-hooks.md`, `G17-session-ccsession.md` and `G18-installer-doctor.md`, keeping each sentence otherwise as it is, and correct the same claim in decision D5.7 of `docs/designs/sc-release-testing.md` (line 235).

Acceptance criteria:
- `docs/testing/README.md` states the keep-every-record rule, that some edits to old records exist already, and who chose the rule.
- `grep -rn 'never edited' docs/testing/release docs/designs/sc-release-testing.md` shows no statement about the old guides.
- `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` still prints 41 after this task.

## Phase 2: First two maintained guides
Global constraints: Old records under docs/testing/v*/ and docs/testing/master-51f0c9a1/ are not edited. Do not delete or move any file. Change nothing under src/.
Start sha: 76d5b7521120495159f7a8df8e981fd7f2123e28
Diff against the start snapshot: run git diff 76d5b7521120495159f7a8df8e981fd7f2123e28 -- docs/ and read the new file docs/testing/README.md in full.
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
