99b9d70b56f80135fda5aa842ee708a0912f0fda
Review one task for spec compliance.

Task brief: Task 3: Align SKILL.md and the command file with the new default. Edit two files: (1) `src/superclaude/skills/sc-issue-protocol/SKILL.md`: in the `--create` bullet of the intro, add that the watcher's `issue-watch:trigger` label is requested by default and that assignment, Status, Pipeline and approval need `--prepare` (keep "no self-assignment except with `--prepare` (B6)"); in Create mode step 6 (Wave 5, post) replace "apply only the mode label, and only when it exists in `<R>`" with applying the mode label and `issue-watch:trigger`, each only when it exists in `<R>`; in the return contract paragraph change "`labels_applied` and `labels_missing` cover the mode label only" to say they cover the mode label and, in create mode, the trigger label; in the Error handling table change the row "The mode label is missing in the repo" to cover the mode label or the trigger label with the same `not applied: label missing in repo: <name>` output; add one bullet under `## Will` for the default trigger label request. Keep every `--prepare` line, including the `## Will` and `## Will Not` lines about `--prepare`, unchanged. (2) `src/superclaude/commands/issue.md`: add the trigger label to the `--create` bullet (the line that ends "and a mode label" in the intro) and rewrite the `**Will:**` line "On create: set the issue type and the Complexity field, apply only the mode label that already exists in the repo" so it applies the mode label and the `issue-watch:trigger` label, each only when it already exists in the repo. In the `--prepare` row of the Options table add that create already requests the trigger label by default. Do not change the `**Will:**` line that starts "With `--prepare`: assign the issue, apply the watcher's trigger label" or any `**Will Not:**` line. Leave the front-matter `description` unchanged.
AC ids:
- T3.AC1: `SKILL.md` contains the exact words "`labels_applied` and `labels_missing` cover the mode label and, in create mode, the trigger label" and no longer contains "apply only the mode label".
- T3.AC2: `SKILL.md` still contains "no self-assignment except with `--prepare` (B6)", and its `## Will Not` bullet "With `--prepare`: write the `Approved` field, record a grant row or any approval" is unchanged.
- T3.AC3: `commands/issue.md` names `issue-watch:trigger` in the intro `--create` bullet and in the create `**Will:**` line, no longer contains "apply only the mode label", and `test_prepare_boundaries_keep_every_old_will_not_line` keeps passing.
- T3.AC4: Callers of the command text keep working: `test_prepare_examples_outputs_and_default_level_are_documented` and the `--prepare` row checks in `tests/commands/test_issue_command.py` keep passing with the Options table row edited.
- T3.AC5: Start state: none, launch path unchanged: src/superclaude/commands/issue.md:16
Global constraints:
- Edit only these files: `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `src/superclaude/skills/sc-issue-protocol/refs/labels.md`, `src/superclaude/skills/sc-issue-protocol/refs/prepare.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `src/superclaude/commands/issue.md`, `tests/skills/test_issue_protocol.py` and `tests/commands/test_issue_command.py`. The source's 150-line diff budget is an estimate; if the change needs clearly more, stop and report instead of widening scope.
- The trigger label name is the fixed built-in `issue-watch:trigger` (the value of `BUILTIN_TRIGGER_LABEL` in `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`). shortcut: a repository whose watcher config names another trigger label is not covered; upgrade when such a repository files issues through `--create`.
- Do not edit `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` or anything under `src/superclaude/cli/issue_watch/`; the watcher's eligibility rules (assignment, human approval, eligible Status, nonempty Pipeline for Ready and Implement) stay unchanged. Do not call `issue_prepare.py` by default to obtain the label, because it also assigns the issue.
- Do not add a `gh label create` line anywhere: the skill never creates a label, and an existing test pins the one-time creation lines to `bug` and `enhancement`.
- Edit only under `src/` and `tests/`; the `.claude/` copies are regenerated from `src/` by the repository's sync step and are not edited or staged.
- Known follow-up, not edited here (R1:F3): `docs/user-guide/flags.md` (line 259) and `docs/designs/sc-issue-command.md` (line 228) describe create as applying only the mode label and will be stale; mention both in the pull request description.
Start sha: 99b9d70b56f80135fda5aa842ee708a0912f0fda
Diff against the start snapshot: git diff 99b9d70b56f80135fda5aa842ee708a0912f0fda -- src/superclaude/skills/sc-issue-protocol/SKILL.md src/superclaude/commands/issue.md, changed lines only (unchanged context lines and the unchanged tails of two very long lines are omitted and marked "..."; both files are at those paths and may be read). Eight single-line hunks in total (4 in SKILL.md at lines 18, 123, 128, 213, plus 1 inserted line at 231; 3 in issue.md at lines 17, 46, 109):
issue.md line 17:
-- `--create` turns a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field and a mode label. Before it posts, ...
+- `--create` turns a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field, a mode label and, by default, the watcher's `issue-watch:trigger` label (each label only when the repository has it; assignment, Status and Pipeline still need `--prepare`). Before it posts, ...
issue.md line 46 (Options table row of `--prepare`):
-| `--prepare` | both | off | no value | The person's yes to the four setup writes for this issue: assign it, apply the watcher's trigger label, set the Project Status, set the Project Pipeline. It never sets `Approved` and records no grant row or approval. ...
+| `--prepare` | both | off | no value | The person's yes to the four setup writes for this issue: assign it, apply the watcher's trigger label, set the Project Status, set the Project Pipeline (on `--create` the trigger label is already requested by default). It never sets `Approved` and records no grant row or approval. ...
issue.md line 109 (`**Will:**`):
-- On create: set the issue type and the Complexity field, apply only the mode label that already exists in the repo, and list everything it could not set.
+- On create: set the issue type and the Complexity field, apply the mode label and the `issue-watch:trigger` label, each only when it already exists in the repo, and list everything it could not set.
SKILL.md line 18:
-- **`--create "<description>"`**: turn a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field and a mode label, and post it. GitHub only: no ClickUp task and no self-assignment except with `--prepare` (B6).
+- **`--create "<description>"`**: turn a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field and a mode label, and post it. The watcher's `issue-watch:trigger` label is requested by default; assignment, Status and Pipeline need `--prepare`, and approval is never recorded. GitHub only: no ClickUp task and no self-assignment except with `--prepare` (B6).
SKILL.md line 123 (Create mode step 6):
-... ends with STOP `E-COMMENT-INSTEAD`. Otherwise apply only the mode label, and only when it exists in `<R>`; `gh issue create --repo <R> ...
+... ends with STOP `E-COMMENT-INSTEAD`. Otherwise apply the mode label and the trigger label `issue-watch:trigger`, each only when it exists in `<R>`; `gh issue create --repo <R> ...
SKILL.md line 128:
-... The block below is printed first; the mode's added fields follow it. `labels_applied` and `labels_missing` cover the mode label only:
+... The block below is printed first; the mode's added fields follow it. `labels_applied` and `labels_missing` cover the mode label and, in create mode, the trigger label:
SKILL.md line 213 (Error handling table row):
-| The mode label is missing in the repo | Skip it; list it as `not applied: label missing in repo: <name>` in the final output |
+| The mode label or the trigger label is missing in the repo | Skip it; list it as `not applied: label missing in repo: <name>` in the final output; the issue is still created |
SKILL.md inserted line 231 (new first bullet before the `--prepare` bullet under `## Will`):
+- On create, request the watcher's `issue-watch:trigger` label next to the mode label, with no `--prepare` needed, each only when the repository already has it.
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
