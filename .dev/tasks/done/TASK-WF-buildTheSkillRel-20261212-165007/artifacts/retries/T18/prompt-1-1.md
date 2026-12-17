ab249277420f0b3878a05cea5e7983f9a34c8271
Review one task for spec compliance.

Task brief: Task 18 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 18: Write the held pull request split and the real-record-script rerun note", plan lines 276-289; read it).
AC ids in bullet order:
T18.AC1: `./artifacts/pr-split-hold.md` exists and names A, B, C and D with files and the landing order A, B (D already merged).
T18.AC2: The note lists Tasks 2, 4, 6, 7 and 10 as the tasks to rerun against the real `record.sh` and Tasks 15 and 16 as the tasks whose page line and pinned row are compared with the real usage line, and it names the hand-run fallback.
T18.AC3: The note says the restored `.dev/designs/20261210-release` and `.dev/brainstorms/20261210-release` folders are in no pull request file list, and that `release.sh open` is named only in the `CLAUDE.md` patch (waits for the issue 769 owner); pull request B either waits for it or is opened with the gap named in its body (meanwhile the general clause of `CLAUDE.md:152` covers `release.sh open`).
T18.AC4: As the last action the task runs `git add .dev/tasks`; `git status --short .dev/tasks | grep -v -e 'artifacts/retries/' -e 'artifacts/superseded-prompts/'` prints no `??` line, so `artifacts/build-notes.md`, `known-failures.md`, `claude-md-patch.md`, `pr-split-hold.md` and the ledgers are staged.
T18.AC5: `git ls-remote --heads origin clayphi/issue-1269` prints nothing, `git log origin/integration..HEAD` lists no commit, and no `gh pr create` or `gh pr merge` call was made by any task.
Also required by the task text: the note lists the per-PR branch name, files and building task; the steps (commit each PR's files on its own branch cut from `origin/integration`, rebase, rerun the named pytest command plus `make lint` and `make lint-architecture` with `RELEASE_TEST_RECORD_SH` pointing at a full copy of the real skill folder), and states that no pull request was opened, nothing was pushed and nothing was merged. Note: after the plan was written the coordinator told the builder (14 Dec 2026) that pull request 1357 with the real record.sh is merged into integration; the note mentions this later order.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach. In particular: open no pull request, push nothing, merge nothing; nothing under `.claude/` staged; `.dev/issues/` never staged.
Start sha: ab249277420f0b3878a05cea5e7983f9a34c8271
Diff against the start snapshot: New file only (untracked before `git add .dev/tasks`, staged now): `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/artifacts/pr-split-hold.md`. Start snapshot tree ab249277420f0b3878a05cea5e7983f9a34c8271. Read the file in full, then verify its claims against disk: the file lists in sections A and B against `git status --short` (modified and untracked product files), and the commands `git status --short .dev/tasks | grep -v -e 'artifacts/retries/' -e 'artifacts/superseded-prompts/'` (expect no `??` line), `git ls-remote --heads origin clayphi/issue-1269` (expect no output) and `git log origin/integration..HEAD --oneline` (expect no output). Also confirm `git diff --cached --name-only | grep -v '^.dev/tasks/'` prints nothing.
Delta diff from the previous reviewed tree (empty on the first review): (none; first review)
Earlier blocking findings of this start (empty on the first review): (none)
Saved-probe re-check hit locations (may be empty): (none)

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
