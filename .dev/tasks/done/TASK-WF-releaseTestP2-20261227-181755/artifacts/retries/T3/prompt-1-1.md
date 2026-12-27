99ecaba18667b60d46f05af0be9d90e2575c31e8
Review one task for spec compliance.

Task brief: ## Task 3: Check the values and protect the saved environment in the live-session script

In `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh`. C-0839: refuse with a usage error a `--workspace`, `--version`, `--folder` or `--terminal` value that starts with a dash or holds a control character; limit workspace and version to plain names (workspace may hold one `/`). C-0840: state the provenance file path and the remote port in the header, and when the installed commit cannot be read, say in the `commit_differs` line that the file at that path could not be read. C-0841: in the save step of `setup`, set `umask 077`; for both outputs (the env file and `settings.local.json`) create the temporary file with `mktemp` beside its target, move it into place with `mv -T`, and remove it when the save fails, so no existing file or symbolic link at a predictable temporary name is written through (a folder at the target then fails the save, so the fixture of `test_setup_refuses_when_the_save_cannot_write` changes to make `$S.rt-env` a folder), and say in the comment that values from the `--source` file are saved on purpose. The umask must not change the permissions of files the caller's block creates: set it only inside the save step, after the block has run. Keep `SKILL.md` text that describes these flags or files true.

Acceptance criteria:
- T3.AC1: New tests in `tests/skills/test_release_testing_live_session.py` fail on the old code for: an option-shaped workspace, version, folder and terminal; a control character; a workspace or version that is not a plain name; the saved env file and `settings.local.json` being readable by group or others; and a symbolic link at the old temporary name of either output being written through. The workspace `clay/rt-staging-1478` is still accepted. The permission test runs the script under `umask 022`.
- T3.AC2: A test fails when the header no longer names the provenance file and the remote port, or the `commit_differs` line of an unreadable commit does not name the file.
- T3.AC3: The existing tests of that file pass.
- T3.AC4: `uv run pytest tests/skills tests/release_prep -q` passes.
- T3.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:58
- T3.AC6: `./artifacts/outcomes-part2.md` has a line for C-0839, C-0840 and C-0841.
Global constraints: - One pull request against `integration` on `IronbellyOrg/IronClaude`; its body says `Refs IronbellyOrg/IronClaude#1782`.
- Each task records one line per statement it handles in `./artifacts/outcomes-part2.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). No follow-up issues are filed. These lines go into the pull request body, where each `fixed` line also names its commit id. A security statement left open is marked `SECURITY OPEN`.
- Read the real code first. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint`, `uv run ruff format --check src/ tests/` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.
Start sha: 99ecaba18667b60d46f05af0be9d90e2575c31e8
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-releaseTestP2-20261227-181755/artifacts/outcomes-part2.md b/.dev/tasks/to-do/TASK-WF-releaseTestP2-20261227-181755/artifacts/outcomes-part2.md
index 799d2b4104..eba17fa456 100644
--- a/.dev/tasks/to-do/TASK-WF-releaseTestP2-20261227-181755/artifacts/outcomes-part2.md
+++ b/.dev/tasks/to-do/TASK-WF-releaseTestP2-20261227-181755/artifacts/outcomes-part2.md
@@ -3,3 +3,6 @@
 - C-0957: fixed. The role-flag exceptions are stated alike in `sc-release-testing-protocol/SKILL.md` (two places) and `src/superclaude/commands/release-testing.md`; test `tests/commands/test_release_testing_command.py` quotes the new sentence.
 - C-0838: fixed. `scripts/file-tests.sh` keeps one `Expansion` paragraph, with the sentence on when a row is for a human moved into it; the `select_rows` comment in `scripts/common.sh` no longer names a `GnnC` row. `docs/testing/release/a6-baseline.md` rows moved with the removed lines; `tests/skills/test_release_testing_baselines.py` passes.
 - C-0837: fixed. `scripts/build-template.sh` reads the dispatch list again after the run scan; a run unfinished at either read stops the call, and the baseline ids come from the second read. Tests in `tests/skills/test_release_testing_build_template.py`. Known note: a build that both starts and finishes between the two reads can still be duplicated, as before.
+- C-0839: fixed. `scripts/live-session.sh` refuses a `--workspace`, `--version`, `--folder` or `--terminal` value that starts with a dash or holds a control character, and limits workspace and version to plain names; tests in `tests/skills/test_release_testing_live_session.py`.
+- C-0840: fixed. The header of `scripts/live-session.sh` names the provenance file and the port, and the `commit_differs` line names the file when it cannot be read; same test file.
+- C-0841: fixed. The save step writes both files through new temporary names with owner-only permissions; same test file.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
index 332ab40139..7f460a048e 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
@@ -15,6 +15,8 @@
 #           below; ready refuses while it holds one and never changes the template's active version.
 # Bounds  : seconds below; test-only settings RELEASE_TESTING_LIVE_IDLE_BOUND, _READY_BOUND,
 #           _FORWARD_BOUND and _POLL shorten them.
+# Site    : the installed commit is the git_sha= line of /etc/aidev02/ironclaude-provenance on
+#           the workspace, and the paired Orca server listens there on port 6768.
 
 set -f -u -o pipefail # -f: the ? names in TAKES must never match files
 
@@ -57,6 +59,13 @@ for name in ${TAKES[$VERB]}; do # every flag without a ? is needed; only send's
     [[ "$name" == *\? || -n "${F[$name]:-}" || ("$VERB.$name" == send.line && -n "${F[line]+x}") ]] ||
         usage_error "missing --$name"
 done
+for name in workspace version folder terminal; do # these reach coder and orca as words of their own
+    [[ "${F[$name]:-}" != -* && "${F[$name]:-}" != *[[:cntrl:]]* ]] ||
+        usage_error "--$name may not start with a dash or hold a control character"
+done
+PLAIN='[A-Za-z0-9._][A-Za-z0-9._-]*'
+[ -z "${F[workspace]:-}" ] || [[ "${F[workspace]}" =~ ^$PLAIN(/$PLAIN)?$ ]] || usage_error "--workspace needs a plain name, or owner/name"
+[ -z "${F[version]:-}" ] || [[ "${F[version]}" =~ ^$PLAIN$ ]] || usage_error "--version needs a plain name"
 [ -z "${F[head]:-}" ] || [[ "${F[head]}" =~ ^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"
 [ -z "${F[environment]:-}" ] || [[ "${F[environment]}" =~ ^[A-Za-z0-9._-]+$ ]] || usage_error "--environment needs a plain name"
 [ -z "${F[file]:-}" ] || [ -f "${F[file]}" ] || usage_error "--file names no file"
@@ -94,7 +103,7 @@ cmd_ready() {
         coder update "$WS" --template-version "${F[version]}" -y </dev/null 2>&1 || not_ready update_failed "version=${F[version]}"
         began=$SECONDS
         until got=$(installed) && [ "$got" = "${F[head]}" ]; do
-            ((SECONDS - began < READY_BOUND)) || not_ready commit_differs "installed=${got:-unreadable} head=${F[head]}"
+            ((SECONDS - began < READY_BOUND)) || not_ready commit_differs "installed=${got:-unreadable (could not read /etc/aidev02/ironclaude-provenance)} head=${F[head]}"
             sleep "$POLL"
         done
     fi
@@ -119,27 +128,31 @@ cmd_ready() {
 # ended; <folder>.rt-env gets every variable and function that differs from the snapshot taken
 # before the block (never PATH), and <folder>/.claude/settings.local.json is written only when
 # the block exported a variable or --path-first is given (env: the exported values, PATH).
+# Values the --source file or the block set are saved on purpose, secrets included, so both
+# files are readable by their owner only.
 read -r -d '' SAVE <<'EOF'
-set +eu +o pipefail; IFS=$' \t\n'; __rt_dir=$(pwd -P)
+set +euC +o pipefail; IFS=$' \t\n'; umask 077; __rt_dir=$(pwd -P)
 case "$__rt_dir" in /tmp/?*) ;; *) printf '\n__RT_NOT_SCRATCH %s\n' "$__rt_dir"; exit 0 ;; esac
-__rt_bad() { printf '\n__RT_SAVE_FAILED %s\n' "$1"; exit 0; } # a failed write is never __RT_SAVED
-__rt_env=$__rt_dir.rt-env __rt_json='{}' __rt_x=0; : >"$__rt_env.tmp" || __rt_bad env
+__rt_t='' # the temporary file in use: a new name each time, so nothing already there is written
+__rt_bad() { [ -z "$__rt_t" ] || rm -f -- "$__rt_t"; printf '\n__RT_SAVE_FAILED %s\n' "$1"; exit 0; } # a failed write is never __RT_SAVED
+__rt_env=$__rt_dir.rt-env __rt_json='{}' __rt_x=0; __rt_t=$(mktemp "$__rt_env.XXXXXX") || __rt_bad env
 for __rt_n in $(compgen -v); do
     case $__rt_n in __rt_* | BASH* | FUNCNAME | PIPESTATUS | _ | SECONDS | RANDOM | SRANDOM | LINENO | OLDPWD | PWD | PATH | SHLVL | EPOCH* | HISTCMD | COLUMNS | LINES | DIRSTACK | GROUPS | PPID) continue ;; esac
     __rt_d=$(declare -p "$__rt_n" 2>/dev/null) && [ "${__rt_v0[$__rt_n]-}" != "$__rt_d" ] || continue
-    printf '%s\n' "$__rt_d" >>"$__rt_env.tmp" || __rt_bad env
+    printf '%s\n' "$__rt_d" >>"$__rt_t" || __rt_bad env
     __rt_fl=${__rt_d#declare -}
     case ${__rt_fl%% *} in *x*) __rt_json=$(jq -c --arg k "$__rt_n" --arg v "${!__rt_n}" '.[$k] = $v' <<<"$__rt_json") || __rt_bad json; __rt_x=1 ;; esac
 done
 for __rt_n in $(compgen -A function); do
     __rt_d=$(declare -f "$__rt_n")
-    [[ $__rt_n == __rt_* || "${__rt_f0[$__rt_n]-}" == "$__rt_d" ]] || printf '%s\n' "$__rt_d" >>"$__rt_env.tmp" || __rt_bad env
+    [[ $__rt_n == __rt_* || "${__rt_f0[$__rt_n]-}" == "$__rt_d" ]] || printf '%s\n' "$__rt_d" >>"$__rt_t" || __rt_bad env
 done
-mv "$__rt_env.tmp" "$__rt_env" || __rt_bad env
+mv -T -- "$__rt_t" "$__rt_env" || __rt_bad env
+__rt_t=''
 if [ "$__rt_x" = 1 ] || [ -n "$__rt_pf" ]; then
     [ -z "$__rt_pf" ] || __rt_json=$(jq -c --arg v "$__rt_dir/$__rt_pf:$PATH" '.PATH = $v' <<<"$__rt_json") || __rt_bad json
     __rt_s=$__rt_dir/.claude/settings.local.json
-    { mkdir -p "${__rt_s%/*}" && jq '{env: .}' <<<"$__rt_json" >"$__rt_s.tmp" && mv "$__rt_s.tmp" "$__rt_s"; } || __rt_bad settings
+    { mkdir -p "${__rt_s%/*}" && __rt_t=$(mktemp "$__rt_s.XXXXXX") && jq '{env: .}' <<<"$__rt_json" >"$__rt_t" && mv -T -- "$__rt_t" "$__rt_s"; } || __rt_bad settings
 fi
 printf '\n__RT_SAVED %s\n' "$__rt_dir"
 EOF
diff --git a/tests/skills/test_release_testing_live_session.py b/tests/skills/test_release_testing_live_session.py
index c8aef76e02..fb6df261ed 100644
--- a/tests/skills/test_release_testing_live_session.py
+++ b/tests/skills/test_release_testing_live_session.py
@@ -271,14 +271,20 @@ def test_setup_refuses_when_the_settings_file_cannot_be_written(live: Live) -> N
 
 
 def test_setup_refuses_when_the_save_cannot_write(live: Live) -> None:
-    # a folder where the env file's temporary file must go: the write fails
+    # a folder where the env file must go: the save fails and leaves no temporary file
     res = live.setup(
-        f'S=$(mktemp -d {live.scratch}.XXXXXX)\nmkdir "$S.rt-env.tmp"\ncd "$S"\n'
+        f'S=$(mktemp -d {live.scratch}.XXXXXX)\nmkdir "$S.rt-env"\ncd "$S"\n'
     )
     assert res.returncode == 1
     assert last(res).startswith("LIVE refuse ssh_failed: ")
     assert "__RT_SAVE_FAILED" in last(res)
     assert live.calls("orca") == []
+    assert list(Path("/tmp").glob(f"{live.scratch.name}.*.rt-env.*")) == []
+    assert [
+        f
+        for d in Path("/tmp").glob(f"{live.scratch.name}.*.rt-env")
+        for f in d.iterdir()
+    ] == []
 
 
 def test_setup_refuses_a_folder_outside_tmp(live: Live) -> None:
@@ -377,3 +383,74 @@ def test_close_drops_the_handle_only_when_the_terminal_is_proved_gone(
     assert res.returncode == 0, res.stdout
     assert last(res) == "LIVE closed terminal=term_a"
     assert live.run_file().read_text() == ""
+
+
+@pytest.mark.parametrize(
+    "verb,flag,value",
+    [
+        ("ready", "--workspace", "-x"),
+        ("ready", "--workspace", "a/b/c"),
+        ("ready", "--workspace", "a b"),
+        ("ready", "--version", "-x"),
+        ("ready", "--version", "v1;ls"),
+        ("ready", "--version", "v1\nv2"),
+        ("open", "--folder", "-x"),
+        ("open", "--folder", "/tmp/a\tb"),
+        ("send", "--terminal", "-x"),
+        ("close", "--terminal", "term\x1b"),
+    ],
+)
+def test_a_value_that_could_be_read_as_an_option_is_a_usage_error(
+    live: Live, verb: str, flag: str, value: str
+) -> None:
+    flags = {
+        "ready": {"--workspace": WS, "--head": HEAD, "--version": "stg-v2"},
+        "open": {"--folder": "/tmp/rt-x", "--line": "x", "--out": "s.txt"},
+        "send": {"--terminal": "term_a", "--line": "x", "--out": "s.txt"},
+        "close": {"--terminal": "term_a"},
+    }[verb]
+    flags = {"--environment": "rt-env", **flags, flag: value}
+    res = live.run(verb, *[word for pair in flags.items() for word in pair])
+    assert res.returncode == 2, (res.stdout, res.stderr)
+    assert live.log.read_text() == ""
+
+
+def test_the_workspace_the_skill_names_is_still_accepted(live: Live) -> None:
+    block = live.tmp / "check.sh"
+    block.write_text("true\n", encoding="utf-8")
+    res = live.run("check", "--workspace", "clay/rt-staging-1478", "--file", str(block))
+    assert res.returncode == 0, (res.stdout, res.stderr)
+
+
+def test_setup_keeps_both_saved_files_to_their_owner(live: Live) -> None:
+    res = live.setup(
+        f'umask 022\nS=$(mktemp -d {live.scratch}.XXXXXX)\nexport G_A=1\ncd "$S"\n'
+    )
+    assert res.returncode == 0, res.stdout
+    folder = last(res).split()[2].removeprefix("folder=")
+    for path in (
+        Path(f"{folder}.rt-env"),
+        Path(folder, ".claude", "settings.local.json"),
+    ):
+        assert path.stat().st_mode & 0o077 == 0, path
+
+
+def test_setup_never_writes_through_a_link_at_a_guessable_name(live: Live) -> None:
+    res = live.setup(
+        f'S=$(mktemp -d {live.scratch}.XXXXXX)\nmkdir "$S/.claude"\n'
+        'ln -s "$S/seen-env" "$S.rt-env.tmp"\n'
+        'ln -s "$S/seen-settings" "$S/.claude/settings.local.json.tmp"\n'
+        'export G_A=1\ncd "$S"\n'
+    )
+    assert res.returncode == 0, res.stdout
+    folder = Path(last(res).split()[2].removeprefix("folder="))
+    assert not (folder / "seen-env").exists()
+    assert not (folder / "seen-settings").exists()
+
+
+def test_the_site_specific_file_and_port_are_named(live: Live) -> None:
+    header = SCRIPT.read_text().split("\nset -f", 1)[0]
+    assert "/etc/aidev02/ironclaude-provenance" in header and "6768" in header
+    res = live.ready(RELEASE_TESTING_LIVE_READY_BOUND="0")  # no provenance file
+    assert res.returncode == 1
+    assert "could not read /etc/aidev02/ironclaude-provenance" in last(res)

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
