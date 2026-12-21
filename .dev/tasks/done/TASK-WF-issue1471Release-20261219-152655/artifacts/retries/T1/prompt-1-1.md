a3fee797e00fab43c5e211ab0418d9d0d36b601f
Review one task for spec compliance.

Task brief: (the task text below; its acceptance criteria are the bullets under 'Acceptance criteria:', numbered T1.AC1, T1.AC2 ... in order; the plan is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/TASK-WF-issue1471Release-20261219-152655.md and the spec it answers is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/source.md)
## Task 1: Move the prep checkout of `promote.sh` into `common.sh`

Add `prep_at <commit> <release_prep.py arguments...>` to `<skill>/scripts/common.sh`. It makes a private temporary folder under `${TMPDIR:-/tmp}`, adds a detached checkout of the commit there with `git worktree add --detach`, runs `uv run --no-project python scripts/release_prep.py <arguments>` inside it, prints the last output line, removes the checkout (never forced; a checkout that stays is named on stderr) and the folder. It withholds `GH_TOKEN` and `GITHUB_TOKEN` unless `PREP_WITH_GH=1` is set (the `check --at` call reads git only; `propose` and `check --pr` call `gh`). It never runs the working tree's copy of `release_prep.py`.

In `<skill>/scripts/promote.sh`, `check_prep` (the inline checkout at lines 122 to 136) calls `prep_at "$X" check --at "$X"` and keeps its `CHECKED_OK` parse and its `version_not_ready` refusals; the separate message for a failed `mktemp` folds into the existing "printed no result line" message. Nothing else in `promote.sh` changes in this task.

Acceptance criteria:
- `check_prep` holds no `git worktree add`, `mktemp` or `uv run` of its own; the one copy of that code is `prep_at` in `common.sh`.
- The existing `promote.sh check` tests in `tests/skills/test_release_testing_promote.py` for `version_not_ready` and for the candidate commit's own checker still pass; a test that pinned the old `mktemp` failure message is deleted or follows the new message.
- No new test is added for `prep_at` itself; Task 2 covers it through the preflight.

Global constraints:
## Constraints

- Build small (issue order of Clay, 18 Dec). Delete first. Reuse `common.sh`, `promote.sh`, `record.sh`, `sc-closeout-protocol/scripts/branch-landed.sh` and the issue settings helper's `--no-assign`; write no new wait script. The only new script is `scripts/preflight.sh`.
- One small test per behaviour the issue names, added to an existing test file; a section that is removed takes its tests with it. No test pins the wording of skill or command prose, no test per error code, no matrix of edge cases. `/sc:iteration-plan` and `/sc:iteration-clickup` are not models for anything here; the models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Skill text says the steps and what to tell the person; it does not restate a script verb by verb, and it adds no new rule about how skills are designed.
- Every changed text is plain English with no em or en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Edit `src/superclaude/` only, never the gitignored `.claude/` copies. Not changed: `refs/helpers.md` (it names no removed rule), `docs/designs/sc-release-testing.md` and `docs/testing/v6.4.*` (history).
- All skill paths below are relative to `src/superclaude/skills/sc-release-testing-protocol/` and written `<skill>/...`.

Start sha: a3fee797e00fab43c5e211ab0418d9d0d36b601f
Diff against the start snapshot:
```diff
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
index 6df5e356d..be76eced9 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
@@ -219,6 +219,26 @@ clip() {
     printf '%s' "$1" | tr -d '\000-\037\177' | cut -c1-200
 }
 
+# prep_at <commit> <release_prep.py arguments...>: the last line that scripts/release_prep.py
+# prints as <commit> holds it, run in a private detached checkout of that commit that is removed
+# again, never the working tree's copy (a later commit of the checkout must not run with this
+# operator's environment). GH_TOKEN and GITHUB_TOKEN are withheld unless PREP_WITH_GH=1 (check --at
+# reads git only; propose and check --pr call gh). Prints nothing when the checkout cannot be made.
+prep_at() {
+    local commit=$1 tmp line=""
+    local -a envp=(env -u GH_TOKEN -u GITHUB_TOKEN)
+    shift
+    [ "${PREP_WITH_GH:-}" != 1 ] || envp=(env)
+    tmp=$(mktemp -d "${TMPDIR:-/tmp}/release-prep.XXXXXXXX" </dev/null 2>/dev/null) || return 0
+    if git worktree add --detach "$tmp/checkout" "$commit" </dev/null >/dev/null 2>&1; then
+        line=$(cd "$tmp/checkout" && "${envp[@]}" uv run --no-project python scripts/release_prep.py "$@" </dev/null 2>/dev/null | tail -n 1)
+        # never forced: the check writes nothing, and a checkout that stays is named (stderr only)
+        git worktree remove "$tmp/checkout" </dev/null >/dev/null 2>&1 || printf 'warning: the prep checkout %s stays; remove it with git worktree remove\n' "$tmp/checkout" >&2
+    fi
+    rmdir "$tmp" 2>/dev/null
+    printf '%s\n' "$line"
+}
+
 make_work() {
     WORK=$(mktemp -d "${TMPDIR:-/tmp}/release-testing-open.XXXXXXXX" 2>/dev/null) ||
         refuse gh_failed "cannot make a temporary folder"
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
index 65c551726..98e35fb48 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
@@ -120,15 +120,8 @@ is_ancestor() {
 # GITHUB_TOKEN withheld (its checks use git only; a sandbox is not built here). It reads the last line
 # of that run and refuses version_not_ready on anything but CHECKED_OK. VERSION comes from it.
 check_prep() {
-    local tmp line=""
-    tmp=$(mktemp -d "${TMPDIR:-/tmp}/promote-prep.XXXXXXXX" </dev/null 2>/dev/null) ||
-        refuse version_not_ready "on ${X:0:7} a temporary folder for the prep check could not be made. Run '/sc:release-prep V' for the intended version V, or pass the merge commit of the merged prep pull request as --commit."
-    if git worktree add --detach "$tmp/checkout" "$X" </dev/null >/dev/null 2>&1; then
-        line=$(cd "$tmp/checkout" && env -u GH_TOKEN -u GITHUB_TOKEN uv run --no-project python scripts/release_prep.py check --at "$X" </dev/null 2>/dev/null | tail -n 1)
-        # never forced: the check writes nothing, and a checkout that stays is named (stderr only)
-        git worktree remove "$tmp/checkout" </dev/null >/dev/null 2>&1 || printf 'warning: the prep checkout %s stays; remove it with git worktree remove\n' "$tmp/checkout" >&2
-    fi
-    rmdir "$tmp" 2>/dev/null
+    local line
+    line=$(prep_at "$X" check --at "$X")
     case "$line" in
         "RELEASE_PREP CHECKED_OK "*) VERSION=$(sed -n 's/.* version=\([^ ]*\).*/\1/p' <<<"$line") ;;
         *) refuse version_not_ready "on ${X:0:7} release prep is not ready: ${line:-scripts/release_prep.py of that commit printed no result line (a commit older than the check --at mode has none)}. Run '/sc:release-prep V' for the intended version V, or, if the prep pull request is merged and development moved since, pass the merge commit of that pull request as --commit (the prep check at the start of /sc:release-testing prints it)." ;;
```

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
