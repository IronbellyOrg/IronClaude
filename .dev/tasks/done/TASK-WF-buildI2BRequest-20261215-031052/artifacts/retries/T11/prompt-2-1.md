cca94bf641e78aaa288d9a81f5dbc613d8fc4b8d
Review one task for spec compliance.

Task brief: the task text and its AC ids are in the file /tmp/i2b-review/T11/brief.md (Read it first; the AC ids are the bracketed Ti.ACk ids)
Global constraints: the plan's Constraints section is in the file /tmp/i2b-review/T11/constraints.md
Start sha: cca94bf641e78aaa288d9a81f5dbc613d8fc4b8d
Diff against the start snapshot: the complete diff is in the file /tmp/i2b-review/T11/diff-2-1.patch (Read it; it also holds the full contents of new untracked files; the changed files are: src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md, src/superclaude/skills/sc-iteration-plan-protocol/refs/themes.md, src/superclaude/skills/sc-iteration-plan-protocol/refs/links.md, src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md)
Delta diff from the previous reviewed tree (empty on the first review): Delta since the first review, in src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md: the last sentence of step 1 now reads "The driver writes the allowed words of the closed-list fields into the prompt, and takes the areas and capability tags from the team file." instead of "the driver writes the allowed words of each field into the prompt". Nothing else changed.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md:5 anchor=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:125-144 chk=n,y,n,n family=cards-prompt-claim fix=say the driver writes the allowed words of the closed-list fields into the prompt and takes area and needs from the team file, or drop of each field first=A1 origin=new: the sentence says the driver writes the allowed words of each field into the prompt, but vocabulary_text lists words for 11 closed-list fields only; the other fields get a one-line description and area and needs come from the team file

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
