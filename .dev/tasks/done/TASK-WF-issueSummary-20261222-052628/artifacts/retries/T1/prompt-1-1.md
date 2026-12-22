45a366e74e631af21d31a0c5dc0d62de1218163e
Review one task for spec compliance.

Task brief: Task 1: Request the trigger label in the create Wave 5 steps. Edit src/superclaude/skills/sc-issue-protocol/refs/create.md, Wave 5, in three places: (a) Step 1 (labels, currently "Labels = the mode label only"): rewrite it so the wanted labels are the mode label (`enhancement` for feature, `bug` for bug) and `issue-watch:trigger`, each intersected with the repo labels in `scout.md`; the step must say the trigger label is requested whether or not `--prepare` was typed, that it is the watcher's discovery marker only and grants no assignment, Status, Pipeline or approval, and that a missing label is listed in the final output, never created (B7) and never stops the issue from being created; keep "No label for the area or for the complexity is requested." (b) Step 3 (`gh issue create`): pass the mode label and the trigger label as two separate `--label "<name>"` arguments, each only when step 1 kept that label. (c) Step 6b (prepare): add one sentence saying that with `--prepare` the trigger label is normally already on the issue, so the helper reports it as already present, and that only `--prepare` assigns the issue or sets Status or Pipeline.
AC ids:
- T1.AC1: `refs/create.md` step 1 names `enhancement`, `bug` and `issue-watch:trigger`, contains the exact words "whether or not `--prepare` was typed" and "grants no assignment, Status, Pipeline or approval", and still says a missing label is "never created".
- T1.AC2: `refs/create.md` step 3 shows two `--label` arguments, one per wanted label, and still carries `--type "<name>"` handling unchanged.
- T1.AC3: The `not applied: label missing in repo` prefix is still present in `refs/create.md` (the existing test `test_create_md_uses_the_output_line_prefixes_and_the_type_and_field_reasons` keeps passing).
- T1.AC4: Step 6b still says `--prepare` runs only for an existing issue and never for the Duplicate stop or the comment-instead branch.
- T1.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:11
Global constraints:
- Edit only these files: `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `src/superclaude/skills/sc-issue-protocol/refs/labels.md`, `src/superclaude/skills/sc-issue-protocol/refs/prepare.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `src/superclaude/commands/issue.md`, `tests/skills/test_issue_protocol.py` and `tests/commands/test_issue_command.py`. The source's 150-line diff budget is an estimate; if the change needs clearly more, stop and report instead of widening scope.
- The trigger label name is the fixed built-in `issue-watch:trigger` (the value of `BUILTIN_TRIGGER_LABEL` in `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`). shortcut: a repository whose watcher config names another trigger label is not covered; upgrade when such a repository files issues through `--create`.
- Do not edit `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` or anything under `src/superclaude/cli/issue_watch/`; the watcher's eligibility rules (assignment, human approval, eligible Status, nonempty Pipeline for Ready and Implement) stay unchanged. Do not call `issue_prepare.py` by default to obtain the label, because it also assigns the issue.
- Do not add a `gh label create` line anywhere: the skill never creates a label, and an existing test pins the one-time creation lines to `bug` and `enhancement`.
- Edit only under `src/` and `tests/`; the `.claude/` copies are regenerated from `src/` by the repository's sync step and are not edited or staged.
- Known follow-up, not edited here (R1:F3): `docs/user-guide/flags.md` (line 259) and `docs/designs/sc-issue-command.md` (line 228) describe create as applying only the mode label and will be stale; mention both in the pull request description.
Start sha: 45a366e74e631af21d31a0c5dc0d62de1218163e
Diff against the start snapshot: git diff 45a366e74e631af21d31a0c5dc0d62de1218163e -- src/superclaude/skills/sc-issue-protocol/refs/create.md, changed lines only (unchanged context lines omitted; the file is at the path above and may be read). Three hunks, all in Wave 5 of the file:
-1. Labels = the mode label only (`enhancement` for feature, `bug` for bug), intersected with the repo labels in `scout.md`. A missing one is listed in the final output, never created (B7). No label for the area or for the complexity is requested.
+1. Labels = the mode label (`enhancement` for feature, `bug` for bug) and the trigger label `issue-watch:trigger`, each intersected with the repo labels in `scout.md`. The trigger label is requested whether or not `--prepare` was typed: it is the watcher's discovery marker only and grants no assignment, Status, Pipeline or approval. A missing one is listed in the final output, never created (B7), and never stops the issue from being created. No label for the area or for the complexity is requested.
-3. `gh issue create --repo <R> --title "<prefix><title>" --body-file <D>/issue-body.md --label "<label>"` (give `--label` only when step 1 kept the label; omit it when the repo lacks the label; plus `--type "<name>"` when step 2 allows it), with the prefix `[FEATURE] ` or `[BUG] ` (default D21). Failure -> STOP `E-CREATE-FAILED`; the draft directory is kept.
+3. `gh issue create --repo <R> --title "<prefix><title>" --body-file <D>/issue-body.md --label "<mode label>" --label "issue-watch:trigger"` (give each `--label` only when step 1 kept that label; omit it when the repo lacks that label; plus `--type "<name>"` when step 2 allows it), with the prefix `[FEATURE] ` or `[BUG] ` (default D21). Failure -> STOP `E-CREATE-FAILED`; the draft directory is kept.
-6b. ... keep its stdout lines for step 8. A helper exit of 1 or 2 is one warning line, ...
+6b. ... keep its stdout lines for step 8. The trigger label is normally already on the issue from step 3, so the helper reports it as already present; only `--prepare` assigns the issue or sets Status or Pipeline. A helper exit of 1 or 2 is one warning line, ...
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
