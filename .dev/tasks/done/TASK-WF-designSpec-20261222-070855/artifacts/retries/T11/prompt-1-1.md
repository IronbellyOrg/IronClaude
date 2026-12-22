492f9d1c8bb289219391744bd88598aeadd9e7b0
Review one task for spec compliance.

Task brief: ## Task 11: Implement the object and rule-file stages P1 to P4

Depends on: Task 10

In `l2_paths` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` add four stages, in this order, each through `l2_budget` and `l2_git`, with every failure refusing at once. Stage P1 `l2_objects`: one `cat-file --batch-check` with every local and remote oid on stdin; a missing remote oid refuses `L2-PATHS-UNKNOWN` with the why "the remote branch has commits this clone lacks; fetch, then push again", a missing local oid with "object missing". Stage P2 `l2_rule_bytes`: for each distinct pushed tip, `ls-tree -r -z <tip> -- ':(glob)**/.gitignore'` (more than 256 rule files refuses "rule files over the cap"); each listed file must exist on disk as a regular non-symlink file (`[[ -f $p && ! -L $p ]]`), and one `hash-object --no-filters -- <paths>` call must print the same blob ids in order; any mismatch or missing file refuses `L2-IGNORE-RULES`. Stage P3 `l2_rule_changes`: for each update record `diff --raw -z --no-renames <remote oid> <tip> -- ':(glob)**/.gitignore'` and `diff -U0 --no-renames` of the same range refuse `L2-IGNORE-RULES` when a status letter is not `A` or `M`, a hunk line starts with `-` (other than the `---` header), an added line starts with `+!`, or git reports a binary difference; for a new ref, `log --name-only -z --no-renames --format= -c <new locals> --not --remotes -- ':(glob)**/.gitignore'` printing anything refuses. Stage P4 `l2_rule_untracked`: `ls-files -z -o --exclude-standard -- ':(glob)**/.gitignore'` listing any file refuses `L2-IGNORE-RULES` ("untracked ignore file"), reading no content. Apply the fallbacks of `./artifacts/t4-probe-decisions.md` for probes 8, 9 and 12 (for example: refuse any rule change on update records too if probe 8 failed; drop untracked rule files whose directory `check-ignore` reports ignored if probe 9 failed).

Acceptance criteria:
- T11.AC1: The rule-trust tests of Task 8 (`rule_truth`, `refused_rules_*`, `allowed_rules_line_added`, `allowed_tool_folder_rules`) and the `refused_unknown_base_oid` test of Task 7 pass; `uv run pytest tests/hooks/test_launch_level_pre_push.py -q -k "rule or unknown_base"` is green.
- T11.AC2: A worktree that holds an untracked `.codegraph/.gitignore` (excluded from the root) is not refused by stage P4, and the real repository's `.gitignore` line 280 (`.codegraph/`) is the reason recorded in a code comment.
- T11.AC3: Stage order is objects, rule bytes, rule changes, untracked rules; a failing earlier stage exits before a later one runs, and every refusal uses `l2_refuse`.
- T11.AC4: The hook still calls no git for ordinary actors, unknown actors, delete-only pushes or earlier refusals, and writes no file.
- T11.AC5: Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:238
Global constraints: ## Constraints

- Scope: the only behaviour change is one new stage, `l2_paths`, in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` and its byte-equal plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`. The first-layer guard `src/superclaude/hooks/scripts/launch-level-guard.sh` (version 6) is not edited; its xargs and parallel refusal (lines 324-327) and its tests (`tests/hooks/test_launch_level_guard.py` lines 2403-2411) stay as they are. No pre-commit hook, no change to the claim's install logic in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` except the version constant, no unknown-actor policy change, no content scanning, no network call from the hook, no file written by the hook.
- Owner choices: the five open owner decisions of the source (new-ref route, unknown actors, stale-hook replacement, a `.gitignore` negation for issue logs, residual sentences) are built at their recommended defaults, which keep today's behaviour. Nothing in this plan waits on an owner answer; a non-default choice is a separate change.
- Source of truth: edit `src/superclaude/` and `plugins/superclaude/` only. `.claude/` holds gitignored copies made by `make sync-dev`; nothing under `.claude/` is ever staged.
- Python and tests: all Python runs through `uv run` (`uv run pytest <path> -v`); never `python -m`, bare `pip` or `python script.py`.
- The agent's own shell runs under the launch guard, which refuses forced adds and other git forms. Every git operation of a test (preparing leak shapes with `git add -f`, plumbing commits, probes) runs inside pytest through Python `subprocess`, the way the `Repo` fixture in `tests/hooks/test_launch_level_pre_push.py` already does; the plan never asks the agent to run a forced add in its own shell.
- Test environment and evidence: a red gate is fixed by fixing the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as mode 755). Run one full test run alone, in the background, and wait on the process itself or bound the wait. Keep only the summary and failure lines of full test runs as evidence in `./artifacts/` (never a whole verbose log). A failure that remains is shown to fail identically on a clean copy of `origin/integration` and is named.
- Git: feature branch only, never `master` or `main`; `.dev/tasks/` is staged by the executor; no commit or push happens inside these tasks.
- Every behavioural test is written before the hook change and must fail against the version 4 hook; a probe that contradicts the source's design records the fallback named in the source's probe table and the later tasks follow it.
- Version constants move with the hook: Task 10 changes `L2_VERSION_LINE` in `orca_worktree.py` and in the `tests/cli` install-hooks test file together with the hook's own version line, so the `Repo` fixture can still install the hook. From Task 10 until Task 14 re-pins the sha256, exactly two digest-pin tests are expected to fail because the hook bytes change with every edit: `test_t23_hook_sha256_pinned_with_version_line` in `tests/hooks/test_launch_level_pre_push.py` and the sha256 pin test of the `tests/cli` install-hooks test file. Every pytest acceptance of Tasks 10 to 12 that runs `tests/hooks/test_launch_level_pre_push.py` adds `-k "not test_t23_hook_sha256_pinned_with_version_line"`; the pin tests of the `tests/cli` folder are run only in Tasks 13 and 14, selected with `-k "launch_level_pre_push_script"`, and show the sha256 pin failing until Task 14.
- Shell commands and the launch guard: the agent's shell refuses any command whose text contains the name of the install-hooks test file (the guard reads it as tampering with hooks). No shell command in any task names that file: run the `tests/cli` folder (`uv run pytest tests/cli -q`) or select with `-k`, and read or edit the file only with the file tools. If a file tool is also refused for it, stop that task, report blocked with the guard's text and do not work around it.
Start sha: 492f9d1c8bb289219391744bd88598aeadd9e7b0
Diff against the start snapshot: diff --git a/src/superclaude/hooks/scripts/launch-level-pre-push.sh b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
index 8c8fda30e..7e6dcbca6 100755
--- a/src/superclaude/hooks/scripts/launch-level-pre-push.sh
+++ b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
@@ -285,10 +285,173 @@ l2_refuse() {
     exit 1
 }
 
-# The committed-path check for a governed push. Stages P1 to P6 follow; for now only the gate
-# in the main flow below decides whether it runs. SECONDS is reset because bash -p imports it.
+L2_OUT=()    # the records of the last l2_run
+L2_SHOWN=    # a path safe to print, set by l2_show
+
+# Refuse at once when the 30-second total is spent.
+l2_tick() {
+    l2_budget || l2_refuse PATHS-UNKNOWN 'budget exhausted'
+}
+
+# $1 is the exit status of a failed l2_git call: refuse with the why it stands for.
+l2_gitfail() {
+    case $1 in
+    127) l2_refuse PATHS-UNKNOWN 'git missing' ;;
+    124) l2_refuse PATHS-UNKNOWN 'git timed out' ;;
+    *) l2_refuse PATHS-UNKNOWN 'git failed' ;;
+    esac
+}
+
+# l2_run <delimiter> <git arguments...>: run l2_git and keep what it prints, split at the
+# delimiter ('' is NUL), in L2_OUT. No file and no pipeline: the status comes from wait, and any
+# status but 0 refuses, so a list cut short by a failing git is never taken for a whole one.
+# Stdin is the caller's (a redirect on the l2_run call reaches git). Call it only in the main
+# shell: l2_refuse exits, and L2_OUT is lost in a subshell.
+l2_run() {
+    local d=$1 fd pid rc
+    shift
+    l2_tick
+    exec {fd}< <(l2_git "$@")
+    pid=$!
+    mapfile -d "$d" -t L2_OUT <&"$fd"
+    exec {fd}<&-
+    wait "$pid"
+    rc=$?
+    (( rc == 0 )) || l2_gitfail "$rc"
+}
+
+# Set L2_SHOWN to $1, or to "a path" when it has no text or a control byte (the shown-path rule).
+l2_show() {
+    L2_SHOWN=$1
+    [[ -n $1 && $1 != *[[:cntrl:]]* ]] || L2_SHOWN='a path'
+}
+
+# Probe 11 (F11): GIT_NO_REPLACE_OBJECTS does not switch info/grafts off, so a graft in the
+# common git directory could show an innocent history. The directory is relative to $L2_WT in
+# a main worktree and absolute in a linked one.
+l2_grafts() {
+    local dir
+    l2_run $'\n' rev-parse --git-common-dir
+    (( ${#L2_OUT[@]} == 1 )) && [[ -n ${L2_OUT[0]} ]] || l2_refuse PATHS-UNKNOWN 'git failed'
+    dir=${L2_OUT[0]}
+    [[ $dir == /* ]] || dir=$L2_WT/$dir
+    [[ ! -e $dir/info/grafts && ! -L $dir/info/grafts ]] || l2_refuse PATHS-UNKNOWN 'history grafts present'
+}
+
+# P1: every pushed object must be in this clone. batch-check prints "<oid> missing" and exits 0.
+l2_objects() {
+    local line oid r
+    l2_run $'\n' cat-file --batch-check < <(printf '%s\n' "${L2_UPD_LOCAL[@]}" "${L2_NEW_LOCAL[@]}" "${L2_UPD_REMOTE[@]}")
+    for line in "${L2_OUT[@]}"; do
+        [[ $line == *' missing' ]] || continue
+        oid=${line% missing}
+        for r in "${L2_UPD_REMOTE[@]}"; do
+            [[ $r != "$oid" ]] || l2_refuse PATHS-UNKNOWN 'the remote branch has commits this clone lacks; fetch, then push again'
+        done
+        l2_refuse PATHS-UNKNOWN 'object missing'
+    done
+}
+
+# P2: each rule file of a pushed tip must be on disk as that tip has it, since git reads the disk.
+# The rule files of a tip are listed with an empty-tree diff (probe 12: ls-tree rejects a :(glob)
+# pathspec, and a full listing is unbounded); the empty tree id is asked of git, never hardcoded.
+l2_rule_bytes() {
+    local empty tip i n p tips=() paths ids
+    l2_run $'\n' hash-object -t tree --stdin </dev/null
+    empty=${L2_OUT[0]}
+    [[ ${#L2_OUT[@]} == 1 && $empty =~ ^([0-9a-f]{40}|[0-9a-f]{64})$ ]] || l2_refuse PATHS-UNKNOWN 'git failed'
+    for tip in "${L2_UPD_LOCAL[@]}" "${L2_NEW_LOCAL[@]}"; do
+        [[ " ${tips[*]} " == *" $tip "* ]] || tips+=("$tip")
+    done
+    for tip in "${tips[@]}"; do
+        l2_run '' diff --raw -z --no-abbrev --no-renames --no-ext-diff --no-textconv "$empty" "$tip" -- ':(glob)**/.gitignore'
+        n=${#L2_OUT[@]}
+        (( n % 2 == 0 )) || l2_refuse PATHS-UNKNOWN 'git failed'
+        (( n <= 512 )) || l2_refuse PATHS-UNKNOWN 'rule files over the cap'
+        paths=()
+        ids=()
+        for (( i = 0; i < n; i += 2 )); do
+            # ":<old mode> <new mode> <old oid> <new oid> <status>"; set -f makes the split safe
+            set -- ${L2_OUT[i]#:}
+            p=${L2_OUT[i + 1]}
+            l2_show "$p"
+            # a symlinked rule file shows mode 120000; only plain files are read as rules
+            [[ $5 == A && ( $2 == 100644 || $2 == 100755 ) && -f $p && ! -L $p ]] ||
+                l2_refuse IGNORE-RULES "rule file $L2_SHOWN differs from the pushed tip"
+            paths+=("$p")
+            ids+=("$4")
+        done
+        (( ${#paths[@]} > 0 )) || continue
+        l2_run $'\n' hash-object --no-filters -- "${paths[@]}"
+        for i in "${!paths[@]}"; do
+            if [[ ${L2_OUT[i]} != "${ids[i]}" ]]; then
+                l2_show "${paths[i]}"
+                l2_refuse IGNORE-RULES "rule file $L2_SHOWN differs from the pushed tip"
+            fi
+        done
+    done
+}
+
+# P3: a push may add rule lines but never remove or negate one. An update is compared with its
+# remote tree; a new ref has no remote tree, so any commit of the range touching a rule file refuses.
+l2_rule_changes() {
+    local i n rec fd pid rc line hdr=0
+    for i in "${!L2_UPD_LOCAL[@]}"; do
+        l2_run '' diff --raw -z --no-renames --no-ext-diff --no-textconv "${L2_UPD_REMOTE[i]}" "${L2_UPD_LOCAL[i]}" -- ':(glob)**/.gitignore'
+        for (( n = 0; n < ${#L2_OUT[@]}; n += 2 )); do
+            set -- ${L2_OUT[n]#:}
+            [[ $5 == A || $5 == M ]] || l2_refuse IGNORE-RULES 'a rule file is deleted, renamed or retyped'
+        done
+        # The text diff is read line by line. In a hunk every line starts with + - space or a
+        # backslash, and a header line never does, so a "-" line there is a removed rule line and
+        # the "---" file header (before the first @@ of a file) is told apart by state.
+        l2_tick
+        exec {fd}< <(l2_git diff -U0 --no-renames --no-ext-diff --no-textconv "${L2_UPD_REMOTE[i]}" "${L2_UPD_LOCAL[i]}" -- ':(glob)**/.gitignore')
+        pid=$!
+        while IFS= read -r -u "$fd" line; do
+            case $line in
+            'diff '*) hdr=1 ;;
+            '@@'*) hdr=0 ;;
+            'Binary files '*|'GIT binary patch'*) l2_refuse IGNORE-RULES 'a rule file change is binary' ;;            -*) [[ $hdr == 1 ]] || l2_refuse IGNORE-RULES 'a rule line is removed' ;;
+            '+!'*) [[ $hdr == 1 ]] || l2_refuse IGNORE-RULES 'a negation rule line is added' ;;
+            esac
+        done
+        exec {fd}<&-
+        wait "$pid"
+        rc=$?
+        (( rc == 0 )) || l2_gitfail "$rc"
+    done
+    (( ${#L2_NEW_LOCAL[@]} > 0 )) || return 0
+    l2_run '' log --name-only -z --no-renames --format= -c "${L2_NEW_LOCAL[@]}" --not --remotes -- ':(glob)**/.gitignore'
+    for rec in "${L2_OUT[@]}"; do
+        [[ -z $rec ]] || l2_refuse IGNORE-RULES 'a commit of the new branch changes a rule file'
+    done
+}
+
+# P4: an untracked rule file that git reads can hide a leaked name. The listing reads no content.
+# The real repository's .gitignore line 280 (.codegraph/) excludes that folder from the root, so git
+# never reads an untracked .codegraph/.gitignore and --exclude-standard does not list it (probe 9):
+# that file is not listed here and is not refused.
+l2_rule_untracked() {
+    local f
+    l2_run '' ls-files -z -o --exclude-standard -- ':(glob)**/.gitignore'
+    for f in "${L2_OUT[@]}"; do
+        [[ -n $f ]] || continue
+        l2_show "$f"
+        l2_refuse IGNORE-RULES "untracked ignore file $L2_SHOWN"
+    done
+}
+
+# The committed-path check for a governed push: stages P1 to P4 so far (P5 and P6 follow). Each
+# stage refuses at once, so a later stage runs only when the earlier ones passed. The gate in the
+# main flow below decides whether it runs. SECONDS is reset because bash -p imports it.
 l2_paths() {
     SECONDS=0
+    l2_grafts
+    l2_objects
+    l2_rule_bytes
+    l2_rule_changes
+    l2_rule_untracked
     return 0
 }
diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index c22d5d523..40f0a13d9 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -1391,7 +1391,13 @@ def prepare_leak(repo, shape):
     elif shape == "stdin_feeding":
         _sh(repo, "printf '%s\\n' -f .env | xargs git add")
     elif shape == "intent_to_add":
-        _sh(repo, "git apply -N -", stdin=ENV_PATCH)
+        # git 2.47 `apply -N` without --index rewrites the index with only the new file, so
+        # `commit -a` would also delete every other tracked file; put the HEAD entries back.
+        _sh(
+            repo,
+            "git apply -N - && git ls-tree -r HEAD | git update-index --index-info",
+            stdin=ENV_PATCH,
+        )
         repo.git("commit", "-q", "-a", "-m", message)
         return repo.git("rev-parse", "refs/heads/feature")
     else:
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
