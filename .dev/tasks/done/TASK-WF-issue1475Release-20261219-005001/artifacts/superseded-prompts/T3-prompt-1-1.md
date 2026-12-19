f0b592d0cb63eaadc879cde9196ded5b4e7ab351
Review one task for spec compliance.

Task brief:
## Task 3: Write the runner script

Create `src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh` (mode 755), in the shape of `scripts/record.sh`: `set -u -o pipefail`, `SELF_DIR` and `. "$SELF_DIR/common.sh"`, `USAGE_LINES`, one `dispatch` with `plan` and `run`. Use `parse_flags "row commit staging baseline file"`, `need_set commit staging`, `origin_repo` (gives `<R>`), `catalogue_rows` (row id to step file), `load_steps` (reads the step file at the commit; set `X` to the full sha from `git rev-parse --verify "$COMMIT^{commit}"`), `step_entries` (which headings are in scope: `step_entries ab ""` for a `Gnn` row, `step_entries row "$id"` for a cross-cutting row), `make_work`, `refuse`, `clip`. Usage: `run-test.sh plan --row <id> --commit <sha> --staging <role value> [--baseline <ref>]` and the same with `run` and `--file <evidence file>`.

Refuse as `not_a_runner_row` the rows `R1` and every `GnnC` row (the session runs those as today). Add only the reading that `step_entries` lacks, as one awk program: for each in-scope `####` entry, track the `### Tier A` or `### Tier B` section and collect the fenced blocks between its `**Do:**` label and its `**Expected result:**` label into files `<tier>-<NNN>.sh` in the work folder (tier `row` for a cross-cutting entry), and print one manifest line per entry: `BLOCK`, `NOTRUN` (the heading ends with `[NOT RUN: 16 Nov ruling]`, nothing is taken) or `NOBLOCK` (an entry with no fenced block, such as one that holds only a `reuse:` pointer). An entry that has a `reuse:` line and also a fenced block (G01 Step 1) is a `BLOCK` entry: its block is run. Pass the heading list to awk through the environment, not `-v`.

Fill the placeholders in each block: `<R>` from `origin_repo`, `<staging>` from `--staging`, `<head>` the full commit sha, `<baseline>` from `--baseline`; a block that still holds `<baseline>` with no `--baseline` is refused as `need_baseline`.

`plan` prints, per tier, each entry heading and its filled blocks, then the `NOT RUN` entries (with the reason `16 Nov ruling`) and the entries with no block ("not run by the runner: the session runs it"), and for a group row one line saying the run installs the candidate first. It writes nothing outside the work folder and runs nothing.

`run` needs `--file`. Its outputs folder is `<evidence file>.out`. Steps: make a checkout of the commit as the working folder with `git clone -q --shared --no-checkout`, `git checkout -q --detach <sha>` and `git remote set-url origin` to the session's origin URL (so steps that call `git` see a real repository and the real origin). For a `Gnn` row, first run the candidate's own `docs/testing/release/e2e-install.sh --scenario INSTALL --candidate <sha>` from that checkout, save its output as `install.out`, require `RESULT: GREEN` and `REAL_HOME_UNCHANGED` in it (else `REFUSE install_failed:` naming `install.out`), and read the `ROOT=` line; the throwaway install is then `<root>/inst`. Build one script per tier in the work folder: every block runs as a brace group in that one shell, `{` block `} >"<out>" 2>&1 </dev/null`, then its exit code is written to a `.rc` file, so functions and variables set in an early step are there in a later one and no output is lost. Run each tier script with the checkout as working folder: for a `Gnn` row as `env HOME=<root>/inst/home PATH=<root>/inst/home/.local/bin:<root>/inst/shims:$PATH bash <tier script>` (no `env -i`, so the session's own `gh`, `jq` and `uv` stay on the path, and `superclaude` is the candidate's); for a cross-cutting row as plain `bash <tier script>` with the session's environment, because its steps already carry their own `env -i HOME=...` where they need it and row C1 needs the session's `gh` login. Afterwards remove the install root only when it matches `/tmp/rt-install.????????` (the guard `e2e-install.sh` uses).

Write the evidence file from the pieces: line 1 `RESULT <id> <sha> {{VERDICT}}` (left for the session; `{{VERDICT}}` makes `record.sh result` refuse the file until the session replaces it), then `who: run-test.sh run, <where>` (a throwaway HOME with the candidate installed, or the session's own environment, in a checkout of the commit), one `cmd: <first line of the block, clipped> (exit <n>) output: <path>` line per block and per tier shell, `not run: <heading>: NOT RUN: 16 Nov ruling` for each marked step, and `not run: <heading>: no fenced Do block, the session runs it` for each entry with no block. Print one last line, `RAN <id> evidence=<file> outputs=<folder>`; the script exits 0 whatever the exit codes of the blocks were, because it decides no verdict.

Nothing may tie it to this machine: no absolute path except `/tmp` guards, no user name, no host name, no repository name (sub-issue 8 runs it on the Coder test workspace).

Dependents: `refs/run.md` (Task 4) names it. It calls `e2e-install.sh --scenario INSTALL` (Task 1) and `parse_flags --baseline` (Task 2).

Acceptance criteria:
- T3.AC1: `run-test.sh plan` of a row prints every filled block with `<R>`, `<staging>`, `<head>` and `<baseline>` replaced, lists the not run entries, and starts no command of a block.
- T3.AC2: `run-test.sh run` of a cross-cutting row writes an evidence file whose first line the session replaces with a `RESULT` line, after which `record.sh result` accepts the file; a block without `env -i` sees the session's environment variables.
- T3.AC3: `run-test.sh run` of a group row runs each tier with `HOME` and `PATH` of the throwaway install, `superclaude` resolves to the candidate's, the later steps of a tier see functions defined in its first step, `install.out` holds `REAL_HOME_UNCHANGED`, and the install root is gone afterwards.
- T3.AC4: `bash -n` passes and the script has no `integration`, `master`, `main` or version tag literal in its code lines.
- T3.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:135

Depends on: Task 1, Task 2


Global constraints:

- Clay's "Build small" order of 18 Dec binds this plan: reuse what exists (`step_entries`, `load_steps`, `catalogue_rows`, `origin_repo`, `make_work`, `parse_flags`, the evidence form `record.sh result` checks, and `e2e-install.sh`), copy no stage logic, and add no framework, option, configuration file, module or test the issue does not ask for.
- Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`. The models for shape and size are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Tests cover script behaviour only: one small test per behaviour the issue names, added to an existing test file where one fits. No test pins prose, no test per error code, no broken copy tests, no edge case matrix.
- Prose says what the session does; rules live in the script. No new rules and no new rules file about how skills are designed.
- Plain English, plain ASCII punctuation (no em or en dashes) in every changed text. A script types no branch name and no version tag (`tests/skills/test_release_testing_e2e_install.py` checks the install script for both).
- The new `CHANGELOG.md` heading under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.
- Edit under `src/superclaude/` and `docs/` only, never under `.claude/`; run `make sync-dev` and `make verify-sync` afterwards.
- Only the sub-issue 7 work: the runner does not run Tier C, `GnnC` rows, row `R1` or any `[PERSON]` step, and it decides no verdict.


Start sha: f0b592d0cb63eaadc879cde9196ded5b4e7ab351

Diff against the start snapshot (produced by: git diff <start tree> <current tree>, untracked files included, the package folder .dev/tasks and .dev/issues left out; the repository root is the current directory):
```diff
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh
new file mode 100755
index 000000000..5409ced9a
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh
@@ -0,0 +1,235 @@
+#!/bin/bash
+# run-test.sh: print (plan) or run (run) the scripted steps of one release test row.
+#
+# Usage   : run-test.sh plan --row <id> --commit <sha> --staging <role value> [--baseline <ref>]
+#           run-test.sh run  --row <id> --commit <sha> --staging <role value> [--baseline <ref>] --file <evidence file>
+# Run it from the repo root of the session's folder. <id> is a group row (Gnn: its Tier A and B
+# steps) or a cross-cutting row (not R1: the session reads that one from the pr-submit result block).
+# GnnC rows (Tier C, a live session) and [PERSON] steps are not run by this script.
+#
+# What it reads: step_entries (common.sh) says which entries of the step file at <sha> are in scope;
+#   the awk below adds the fenced blocks between each **Do:** label and its **Expected result:** label.
+#   <R>, <staging>, <head> and <baseline> are filled in as docs/testing/release/README.md says.
+# plan : prints the filled blocks and the entries it would not run. Runs nothing.
+# run  : makes a checkout of <sha> and runs the blocks from it, one shell per tier (one shell for a
+#        cross-cutting entry), each block's output and exit code in files next to the evidence file
+#        (<evidence file>.out/). A group row first installs the candidate with
+#        docs/testing/release/e2e-install.sh --scenario INSTALL and runs every tier with the HOME and PATH of
+#        that install; a cross-cutting row runs as written, in the session's environment (its steps
+#        carry their own env -i where they need it, and C1 needs the session's gh login).
+#        It writes the evidence file in the form record.sh result accepts, except that line 1 keeps
+#        {{VERDICT}}: the session compares each output with the step's expected result, sets the
+#        verdict and adds the FINDING lines. The script decides no verdict and exits 0 when it ran.
+# Output  : plan: the plan on stdout. run: one line, RAN <id> evidence=<file> outputs=<folder>.
+#           REFUSE <token>: <reason> exit 1 (not_a_runner_row bad_commit no_row no_steps need_baseline
+#           no_file out_exists clone_failed install_failed, and the tokens of common.sh); usage text exit 2.
+
+set -u -o pipefail
+
+SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
+# shellcheck source=common.sh
+. "$SELF_DIR/common.sh"
+USAGE_LINES=(
+    'usage: run-test.sh plan --row <id> --commit <sha> --staging <role value> [--baseline <ref>]'
+    '       run-test.sh run --row <id> --commit <sha> --staging <role value> [--baseline <ref>] --file <evidence file>'
+)
+
+GROUP=0          # 1 for a Gnn row
+INSTALL_ROOT=""  # the root e2e-install.sh made for a group row
+
+# read_blocks <dir> <headings> <ab|row>: the fenced blocks of the in-scope entries go to <dir>/<tier>-<NNN>.sh;
+# one manifest line per block or entry: <BLOCK|NOTRUN|NOBLOCK> TAB <tier> TAB <file or -> TAB <heading>.
+read_blocks() {
+    HEADS=$2 awk -v dir="$1" -v mode="$3" '
+        BEGIN { n = split(ENVIRON["HEADS"], h, "\n"); for (i = 1; i <= n; i++) want[h[i]] = 1 }
+        function end_entry() { if (cur != "" && !m) printf "NOBLOCK\t%s\t-\t%s\n", tier, cur; cur = "" }
+        { line = $0; sub(/\r$/, "", line) }
+        line ~ /^```/ {
+            if (fence) { fence = 0; close(f); next }
+            fence = 1
+            if (take) { k++; m++; f = sprintf("%s/%s-%03d.sh", dir, tier, k); printf "" > f; printf "BLOCK\t%s\t%s\t%s\n", tier, f, cur }
+            next
+        }
+        fence { if (take) print line > f; next }
+        line ~ /^# / || line ~ /^## / { end_entry(); take = 0; sec = ""; next }
+        line ~ /^### / { end_entry(); take = 0; sec = ""; if (line ~ /^### Tier [AB]([^A-Za-z0-9]|$)/) sec = substr(line, 10, 1); next }
+        line ~ /^#### / {
+            end_entry(); take = 0; m = 0
+            t = substr(line, 6); sub(/[ \t]+$/, "", t)
+            if ((t in want) && (mode == "row" || sec != "")) {
+                tier = (mode == "row") ? "row" : sec
+                if (t ~ /\[NOT RUN: 16 Nov ruling\]/) printf "NOTRUN\t%s\t-\t%s\n", tier, t
+                else cur = t
+            }
+            next
+        }
+        cur != "" && line ~ /^\*\*Do:\*\*/ { take = 1; next }
+        cur != "" && line ~ /^\*\*Expected result:\*\*/ { take = 0; next }
+        END { end_entry() }' <<<"$STEP_TEXT"
+}
+
+# fill_block <file>: the four placeholders of the README replaced in the block.
+fill_block() {
+    local t
+    t=$(<"$1")
+    if [[ "$t" == *'<baseline>'* && -z "$BASELINE_ARG" ]]; then
+        refuse need_baseline "the steps of $ROW_ARG use <baseline>: pass --baseline <ref>"
+    fi
+    t=${t//'<R>'/$R}
+    t=${t//'<staging>'/$STG}
+    t=${t//'<head>'/$X}
+    t=${t//'<baseline>'/$BASELINE_ARG}
+    printf '%s\n' "$t" >"$1"
+}
+
+# prepare: X (the full sha), the step entries of the row and the filled blocks in $WORK/blocks.
+prepare() {
+    local cat steps heads mode path
+    need_set commit staging
+    [ -n "$ROW_ARG" ] || usage_error "missing --row"
+    case "$ROW_ARG" in
+        R1 | G[0-9][0-9]C) refuse not_a_runner_row "$ROW_ARG is not run by this script: the session runs it as refs/run.md says" ;;
+    esac
+    origin_repo
+    X=$(git rev-parse --verify --quiet "$COMMIT^{commit}" </dev/null) ||
+        refuse bad_commit "this checkout does not hold the commit $COMMIT"
+    cat=$(catalogue_rows) || {
+        printf '%s\n' "$cat"
+        exit 1
+    }
+    steps=$(jq -r --arg id "$ROW_ARG" '.[] | select(.id == $id) | .steps' <<<"$cat")
+    [ -n "$steps" ] || refuse no_row "the catalogue has no row $ROW_ARG"
+    load_steps "$steps"
+    if [[ "$ROW_ARG" =~ ^G[0-9][0-9]$ ]]; then
+        GROUP=1
+        mode=ab
+        heads=$(step_entries ab "" <<<"$STEP_TEXT" | cut -f1)
+    else
+        mode=row
+        heads=$(step_entries row "$ROW_ARG" <<<"$STEP_TEXT" | cut -f1)
+    fi
+    [ -n "$heads" ] || refuse no_steps "$steps has no step of $ROW_ARG at $X"
+    make_work
+    mkdir "$WORK/blocks"
+    read_blocks "$WORK/blocks" "$heads" "$mode" >"$WORK/manifest"
+    for path in "$WORK"/blocks/*.sh; do
+        [ ! -e "$path" ] || fill_block "$path"
+    done
+}
+
+cmd_plan() {
+    local kind tier path heading
+    parse_flags "row commit staging baseline" "$@"
+    prepare
+    printf 'PLAN %s commit=%s\n' "$ROW_ARG" "$X"
+    [ "$GROUP" = 0 ] || echo "run: first installs the candidate into a throwaway HOME (e2e-install.sh --scenario INSTALL); every tier runs with that HOME and its PATH"
+    while IFS=$'\t' read -r kind tier path heading; do
+        case "$kind" in
+            BLOCK)
+                if [ "$tier" = row ]; then printf '\n== %s\n' "$heading"; else printf '\n== Tier %s: %s\n' "$tier" "$heading"; fi
+                cat "$path"
+                ;;
+            NOTRUN) printf '\nNOT RUN: %s (16 Nov ruling)\n' "$heading" ;;
+            NOBLOCK) printf '\nNOT RUN BY THE RUNNER: %s (no fenced Do block: the session runs it)\n' "$heading" ;;
+        esac
+    done <"$WORK/manifest"
+}
+
+# cleanup: the install root of a group row, only when it has the shape e2e-install.sh gives it.
+cleanup() {
+    rm -rf -- "$WORK"
+    case "$INSTALL_ROOT" in
+        /tmp/rt-install.????????)
+            chmod -R u+rwX "$INSTALL_ROOT" 2>/dev/null
+            rm -rf -- "$INSTALL_ROOT"
+            ;;
+    esac
+}
+
+cmd_run() {
+    local out co kind tier path heading tiers t n o script rc line where
+    local -a envv=()
+    parse_flags "row commit staging baseline file" "$@"
+    [ -n "$FILE_ARG" ] || usage_error "missing --file"
+    prepare
+    trap cleanup EXIT
+    [ -d "$(dirname "$FILE_ARG")" ] || refuse no_file "the folder of --file does not exist"
+    FILE_ARG=$(cd "$(dirname "$FILE_ARG")" && pwd)/$(basename "$FILE_ARG")
+    out="$FILE_ARG.out"
+    mkdir "$out" 2>/dev/null || refuse out_exists "$out exists: use another --file"
+
+    co="$WORK/checkout"
+    git clone -q --shared --no-checkout "$(git rev-parse --show-toplevel)" "$co" </dev/null >"$out/clone.out" 2>&1 &&
+        git -C "$co" checkout -q --detach "$X" </dev/null >>"$out/clone.out" 2>&1 &&
+        git -C "$co" remote set-url origin "$(git remote get-url origin)" ||
+        refuse clone_failed "cannot make a checkout of $X (see $out/clone.out)"
+
+    where="the session's own environment, in a checkout of the commit"
+    {
+        printf 'RESULT %s %s {{VERDICT}}\n' "$ROW_ARG" "$X"
+        printf 'who: run-test.sh run, %s\n' "$where"
+    } >"$WORK/head"
+    if [ "$GROUP" = 1 ]; then
+        (cd "$co" && bash docs/testing/release/e2e-install.sh --scenario INSTALL --candidate "$X" </dev/null) >"$out/install.out" 2>&1
+        rc=$?
+        INSTALL_ROOT=$(sed -n 's/^ROOT=//p' "$out/install.out" | head -n 1)
+        if [ "$rc" != 0 ] || ! grep -qx 'RESULT: GREEN' "$out/install.out" || ! grep -qx 'REAL_HOME_UNCHANGED' "$out/install.out"; then
+            refuse install_failed "the install of the candidate did not end GREEN with REAL_HOME_UNCHANGED (see $out/install.out)"
+        fi
+        t="$INSTALL_ROOT/inst"
+        envv=(env "HOME=$t/home" "PATH=$t/home/.local/bin:$t/shims:$PATH")
+        sed -i "2s#.*#who: run-test.sh run, a throwaway HOME with the candidate installed, in a checkout of the commit#" "$WORK/head"
+        printf 'cmd: e2e-install.sh --scenario INSTALL --candidate %s (exit %s) output: %s\n' "$X" "$rc" "$out/install.out" >>"$WORK/head"
+    fi
+
+    tiers=$(awk -F'\t' '$1 == "BLOCK" && !seen[$2]++ { print $2 }' "$WORK/manifest")
+    : >"$WORK/cmds"
+    for t in $tiers; do
+        script="$WORK/tier-$t.sh"
+        : >"$script"
+        n=0
+        while IFS=$'\t' read -r kind tier path heading; do
+            [ "$kind" = BLOCK ] && [ "$tier" = "$t" ] || continue
+            n=$((n + 1))
+            o="$out/$t-$(printf '%03d' "$n")"
+            { printf '{\n'; cat "$path"; printf '} >%q 2>&1 </dev/null\necho $? >%q\n' "$o.out" "$o.rc"; } >>"$script"
+            printf '%s\t%s\n' "$o" "$(clip "$(grep -m1 '[^[:space:]]' "$path")" | cut -c1-120)" >>"$WORK/cmds-$t"
+        done <"$WORK/manifest"
+        (cd "$co" && ${envv[@]+"${envv[@]}"} bash "$script" </dev/null >"$out/$t.shell.out" 2>&1)
+        rc=$?
+        while IFS=$'\t' read -r o line; do
+            if [ -f "$o.rc" ]; then
+                printf 'cmd: %s (exit %s) output: %s\n' "$line" "$(<"$o.rc")" "$o.out" >>"$WORK/cmds"
+            else
+                printf 'cmd: %s (not finished: the shell of tier %s ended first) output: %s\n' "$line" "$t" "$o.out" >>"$WORK/cmds"
+            fi
+        done <"$WORK/cmds-$t"
+        printf 'cmd: the shell of tier %s (exit %s) output: %s\n' "$t" "$rc" "$out/$t.shell.out" >>"$WORK/cmds"
+    done
+
+    {
+        cat "$WORK/head" "$WORK/cmds"
+        while IFS=$'\t' read -r kind tier path heading; do
+            case "$kind" in
+                NOTRUN) printf 'not run: %s: NOT RUN: 16 Nov ruling\n' "$heading" ;;
+                NOBLOCK) printf 'not run: %s: no fenced Do block, the session runs it\n' "$heading" ;;
+            esac
+        done <"$WORK/manifest"
+    } >"$FILE_ARG"
+    printf 'RAN %s evidence=%s outputs=%s\n' "$ROW_ARG" "$FILE_ARG" "$out"
+}
+
+dispatch() {
+    if [ $# -eq 0 ]; then
+        usage_error "a subcommand is needed (plan, run)"
+    fi
+    SUBCMD=$1
+    shift
+    case "$SUBCMD" in
+        plan) cmd_plan "$@" ;;
+        run) cmd_run "$@" ;;
+        *) usage_error "unknown subcommand: $SUBCMD" ;;
+    esac
+}
+
+dispatch "$@"
```
Codegraph context: index_state: absent; checked_at: 2026-12-19T00:53:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1475; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1475. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: no dependents outside the touched files were found by the orchestrator beyond the ones named in the task.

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
