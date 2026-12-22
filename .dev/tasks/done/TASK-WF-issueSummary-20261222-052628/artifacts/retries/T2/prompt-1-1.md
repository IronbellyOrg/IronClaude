a5c1ab3a2f65eea082314b18dd8b42fa06951b39
Review one task for spec compliance.

Task brief: Task 2: Describe the default trigger label in labels.md and prepare.md. Edit two files: (1) `src/superclaude/skills/sc-issue-protocol/refs/labels.md`: in the opening paragraph, stop calling the trigger label part of what `--prepare` sets; say create requests it by default as the watcher's discovery marker (not a classification) and that only the Status and the Pipeline remain `--prepare` setup. Add a `## Trigger label` section after `## Mode label` stating that every created feature or bug issue requests `issue-watch:trigger`, with or without `--prepare`, that a repository without it gets `not applied: label missing in repo: issue-watch:trigger` and the issue is still created, and that the label is created by the watcher's repository setup, never by this skill. In `## At run time` step 1, make the wanted labels the mode label and the trigger label, each passed as its own `--label` and each listed as `not applied` when the repo lacks it. Do not add a `gh label create` line, and leave the `not applied: label missing in repo: <name>` line under `## Output lines` exactly as written. (2) `src/superclaude/skills/sc-issue-protocol/refs/prepare.md`: in `## When it runs`, add one bullet saying that for create the trigger label is already requested by default at Wave 5 step 1, so the helper's label write is a no-op (`already:`) when the label is on the issue and a first application when it is not, and that the default path never runs the helper's assignee, Status or Pipeline writes. Leave `## Never` and `## Repeat and partial failure` unchanged.
AC ids:
- T2.AC1: `refs/labels.md` contains a `## Trigger label` heading, the string `issue-watch:trigger` in that section and in `## At run time` step 1, and the exact words "with or without `--prepare`".
- T2.AC2: `gh label create` appears in `refs/labels.md` only for `bug` and `enhancement` (the existing test `test_labels_md_has_no_area_or_complexity_label_and_creates_only_the_mode_labels` keeps passing), and the line `not applied: label missing in repo: <name>` is unchanged (`test_labels_md_carries_the_three_output_lines_exactly` keeps passing).
- T2.AC3: `refs/prepare.md` has the new `## When it runs` bullet, and its `## Never` paragraph still lists writing the `Approved` field, recording a grant row or any approval, and moving a Status that is neither empty nor Backlog.
- T2.AC4: Explicit `--prepare` behavior is unchanged: the helper call, its output lines and its return-contract values in `refs/prepare.md` are untouched.
Global constraints:
- Edit only these files: `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `src/superclaude/skills/sc-issue-protocol/refs/labels.md`, `src/superclaude/skills/sc-issue-protocol/refs/prepare.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `src/superclaude/commands/issue.md`, `tests/skills/test_issue_protocol.py` and `tests/commands/test_issue_command.py`. The source's 150-line diff budget is an estimate; if the change needs clearly more, stop and report instead of widening scope.
- The trigger label name is the fixed built-in `issue-watch:trigger` (the value of `BUILTIN_TRIGGER_LABEL` in `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`). shortcut: a repository whose watcher config names another trigger label is not covered; upgrade when such a repository files issues through `--create`.
- Do not edit `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` or anything under `src/superclaude/cli/issue_watch/`; the watcher's eligibility rules (assignment, human approval, eligible Status, nonempty Pipeline for Ready and Implement) stay unchanged. Do not call `issue_prepare.py` by default to obtain the label, because it also assigns the issue.
- Do not add a `gh label create` line anywhere: the skill never creates a label, and an existing test pins the one-time creation lines to `bug` and `enhancement`.
- Edit only under `src/` and `tests/`; the `.claude/` copies are regenerated from `src/` by the repository's sync step and are not edited or staged.
- Known follow-up, not edited here (R1:F3): `docs/user-guide/flags.md` (line 259) and `docs/designs/sc-issue-command.md` (line 228) describe create as applying only the mode label and will be stale; mention both in the pull request description.
Start sha: a5c1ab3a2f65eea082314b18dd8b42fa06951b39
Diff against the start snapshot: git diff a5c1ab3a2f65eea082314b18dd8b42fa06951b39 -- src/superclaude/skills/sc-issue-protocol/refs/labels.md src/superclaude/skills/sc-issue-protocol/refs/prepare.md, changed lines only (unchanged context lines omitted; both files are at those paths and may be read). labels.md (4 hunks, 8 insertions, 2 deletions in the whole diff) and prepare.md (1 insertion):
labels.md, line 7:
-`--create` classifies the new issue in three ways: a mode label, a GitHub issue type and the Complexity issue field of the organization. These are the only classifications `/sc:issue` ever sets (B7); the trigger label, the Status and the Pipeline that `--prepare` sets are setup, not classification (`refs/prepare.md`). It never creates a label, an issue type or an issue field. `--claim` changes no label, type or field unless `--prepare` is typed (the rules are in `refs/prepare.md`).
+`--create` classifies the new issue in three ways: a mode label, a GitHub issue type and the Complexity issue field of the organization. These are the only classifications `/sc:issue` ever sets (B7). The trigger label, which create requests by default as the watcher's discovery marker, is not a classification, and neither are the Status and the Pipeline that `--prepare` sets: only the Status and the Pipeline stay `--prepare` setup (`refs/prepare.md`). It never creates a label, an issue type or an issue field. `--claim` changes no label, type or field unless `--prepare` is typed (the rules are in `refs/prepare.md`).
labels.md, new section after the Mode label table:
+## Trigger label
+
+Every created feature or bug issue requests the watcher's trigger label `issue-watch:trigger`, with or without `--prepare`. The label is the watcher's discovery marker only: it grants no assignment, Status, Pipeline or approval, and the watcher's other eligibility rules are unchanged. A repository that does not have the label gets `not applied: label missing in repo: issue-watch:trigger` and the issue is still created. The label is created by the watcher's repository setup, never by this skill.
+
labels.md, `## At run time` step 1:
-1. Labels: the wanted label is the mode label. Intersect it with the repo labels that `scout.md` lists (create Wave 1 read them with `gh label list --repo <R> --limit 200 --json name`). Pass it as one `--label "<name>"` to `gh issue create --repo <R>`. List it as `not applied: label missing in repo: <name>` when the repo has no such label. Never create it.
+1. Labels: the wanted labels are the mode label and the trigger label `issue-watch:trigger`. Intersect each with the repo labels that `scout.md` lists (create Wave 1 read them with `gh label list --repo <R> --limit 200 --json name`). Pass each kept label as its own `--label "<name>"` to `gh issue create --repo <R>`. List each missing one as `not applied: label missing in repo: <name>`. Never create one.
prepare.md, `## When it runs`, new third bullet:
+- For create, the trigger label is already requested by default at Wave 5 step 1, so the helper's label write is a no-op (`already:`) when the label is on the issue and a first application when it is not. The default path never runs the helper's assignee, Status or Pipeline writes.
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
