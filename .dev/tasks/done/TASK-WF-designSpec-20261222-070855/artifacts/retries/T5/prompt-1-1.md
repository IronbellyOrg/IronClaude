319609fba89d98347f49d78a27ac5af35e691ca3
Review one task for spec compliance.

Task brief: ## Task 5: Add the shared fixtures and shape-preparation helpers to the hook test file

Depends on: Task 4

In `tests/hooks/test_launch_level_pre_push.py`, extend or sit beside `class Repo` (line 93; it builds a bare remote, a clone with the hook installed through `install_l2` at line 157, and a fake launch-level store) with helpers that later tasks use: a fixture step that commits and pushes a `.gitignore` holding `.env`, `*.log`, `secrets/` and `logs/` to the remote as the ordinary actor so the baseline carries the rules; a helper that makes the session a governed full-submit actor on its recorded branch (reuse the mechanism of the existing test `test_l2_full_submit_pushes_its_recorded_branch`, near line 1228); one `prepare_leak(shape)` helper for the five shapes of the issue and a plumbing case, each run through Python `subprocess` outside governance: quoted separator (`git add 'a;b' -f .env` with a file named `a;b` present), ANSI-C quoting (`git add $'\x2df' .env` through a shell), process substitution (`git add --pathspec-from-file=<(printf '.env\n') -f` through bash), intent-to-add (a patch creating `.env` applied with `git apply -N`, then `git commit -a`, or the fallback recorded for probe 16), stdin feeding (`printf '%s\n' -f .env | xargs git add` through a shell) and plumbing (`update-index --add`, `write-tree`, `commit-tree`, `update-ref`); a helper `assert_in_commit(commit, path)` using `ls-tree`; and a helper that replaces the installed hook's `L2_GIT=` line in a copy placed at the hooks entry (the fake-git seam of the source, section 10). The `L2_GIT=` line does not exist in version 4, so the helper is used only by tests added after Task 10 and is checked by its own smoke test then. Also vendor the version 4 hook before Task 10 edits it: copy the unedited `src/superclaude/hooks/scripts/launch-level-pre-push.sh` to `tests/hooks/fixtures/launch-level-pre-push-v4.sh` (create the folder if absent, keep the executable bit) and add `test_vendored_v4_hook_digest`, which asserts the sha256 of that copy equals the digest that `L2_HOOK_SHA256` holds today in the `tests/cli` install-hooks test file (line 1210; read it with the file tools and copy the literal digest into the new test). Task 18's publication test reads its version 4 bytes from this copy.

Acceptance criteria:
- T5.AC1: `tests/hooks/fixtures/launch-level-pre-push-v4.sh` exists, is byte-equal to the version 4 hook as read at the start of Task 5, and `test_vendored_v4_hook_digest` passes.
- T5.AC2: A smoke test for each of the six shapes shows, without any hook involvement, that `.env` is present in the resulting commit (`ls-tree` non-empty); the shapes run outside the launch guard because they run inside pytest.
- T5.AC3: The baseline step leaves the remote holding the `.gitignore` and the existing tests of the file keep their outcomes (`uv run pytest tests/hooks/test_launch_level_pre_push.py -q` matches the baseline of Task 1).
- T5.AC4: Existing helper names and fixtures are unchanged; the new helpers are additive.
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
Start sha: 319609fba89d98347f49d78a27ac5af35e691ca3
Diff against the start snapshot: diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index c295c4f85..cb172273c 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -1291,3 +1291,174 @@ def test_l2_the_branch_rule_is_for_governed_sessions_only(repo, actor):
     set_record(repo, FS_REC)
     (r,) = repo.run(actor, [push("alt")])
     allowed(r)
+
+
+# --- issue 1169: shared fixtures for the committed-path tests -------------------------
+RULES = ".env\n*.log\nsecrets/\nlogs/\n"
+SECRET = "TOKEN=placeholder-not-a-secret\n"
+LEAK_SHAPES = [
+    "quoted_separator",
+    "ansi_c_quoting",
+    "process_substitution",
+    "intent_to_add",
+    "stdin_feeding",
+    "plumbing",
+]
+ENV_PATCH = (
+    "diff --git a/.env b/.env\n"
+    "new file mode 100644\n"
+    "--- /dev/null\n"
+    "+++ b/.env\n"
+    "@@ -0,0 +1 @@\n"
+    f"+{SECRET}"
+)
+# The unedited version 4 hook, vendored before the version 5 edit (plan Task 5).
+V4_HOOK = Path(__file__).parent / "fixtures/launch-level-pre-push-v4.sh"
+V4_HOOK_SHA256 = "dc0af04aaee329fc9d563344da619c2f2ef015083ca4fdfcd1f2dab987b9c0c1"
+HOOK_HAS_SEAM = any(
+    line.startswith("L2_GIT=") for line in HOOK.read_text().splitlines()
+)
+
+
+def seed_rules(repo):
+    """Commit and push a .gitignore with RULES as the ordinary actor.
+
+    The rules land on the four protected branches of the remote, the local
+    ``feature`` branch moves onto that commit, and ``repo.initial`` is refreshed so
+    ``repo.reset`` keeps the baseline. Safe to call twice.
+    """
+    if getattr(repo, "rules_oid", None):
+        return repo.rules_oid
+    (repo.work / ".gitignore").write_text(RULES)
+    repo.git("add", ".gitignore")
+    repo.git("commit", "-q", "-m", "rules")
+    oid = repo.git("rev-parse", "HEAD")
+    # An ordinary process (no launch job in this fixture's store): the hook allows it.
+    repo.git("push", "-q", "origin", *(f"HEAD:refs/heads/{b}" for b in BRANCHES))
+    repo.git("branch", "-f", "feature", oid)
+    repo.initial = repo.refs()
+    repo.rules_oid = oid
+    return oid
+
+
+def governed_full_submit(repo, steps, **kw):
+    """Run steps as a governed full-submit actor whose recorded branch is feature."""
+    set_record(repo, FS_REC)
+    return repo.run("governed", steps, **kw)
+
+
+def _sh(repo, command, stdin=None):
+    done = subprocess.run(
+        ["bash", "-c", command],
+        cwd=repo.work,
+        env=repo.env,
+        input=stdin,
+        capture_output=True,
+        text=True,
+        timeout=20,
+    )
+    assert done.returncode == 0, (command, done.stderr)
+
+
+def prepare_leak(repo, shape):
+    """Commit .env (ignored by the seeded rules) on ``feature``; return the commit.
+
+    Runs through Python subprocess, outside governance and with no push.
+    """
+    assert shape in LEAK_SHAPES, shape
+    seed_rules(repo)
+    repo.git("checkout", "-q", "feature")
+    if shape != "intent_to_add":
+        (repo.work / ".env").write_text(SECRET)
+    message = f"leak-{shape}"
+    if shape == "quoted_separator":
+        (repo.work / "a;b").write_text("x\n")
+        _sh(repo, "git add 'a;b' -f .env")
+    elif shape == "ansi_c_quoting":
+        _sh(repo, r"git add $'\x2df' .env")
+    elif shape == "process_substitution":
+        _sh(repo, "git add --pathspec-from-file=<(printf '.env\\n') -f")
+    elif shape == "stdin_feeding":
+        _sh(repo, "printf '%s\\n' -f .env | xargs git add")
+    elif shape == "intent_to_add":
+        _sh(repo, "git apply -N -", stdin=ENV_PATCH)
+        repo.git("commit", "-q", "-a", "-m", message)
+        return repo.git("rev-parse", "refs/heads/feature")
+    else:
+        blob = repo.git("hash-object", "-w", ".env")
+        repo.git("update-index", "--add", "--cacheinfo", f"100644,{blob},.env")
+        tree = repo.git("write-tree")
+        commit = repo.git("commit-tree", tree, "-p", "HEAD", "-m", message)
+        repo.git("update-ref", "refs/heads/feature", commit)
+        return commit
+    repo.git("commit", "-q", "-m", message)
+    return repo.git("rev-parse", "refs/heads/feature")
+
+
+def assert_in_commit(repo, commit, path):
+    listed = repo.git("ls-tree", commit, "--", path)
+    assert listed.endswith("\t" + path), (commit, path, listed)
+
+
+def install_fake_git(repo, fake):
+    """Point the installed hook's single ``L2_GIT=`` line at ``fake`` (version 5 seam).
+
+    The copy replaces the hooks entry by rename, so no other link to the file changes.
+    """
+    lines = repo.hook.read_text().split("\n")
+    seam = [i for i, line in enumerate(lines) if line.startswith("L2_GIT=")]
+    assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"
+    lines[seam[0]] = f"L2_GIT={q(fake)}"
+    staged = repo.hook.with_name(".pre-push.fake")
+    staged.write_text("\n".join(lines))
+    staged.chmod(0o755)
+    os.replace(staged, repo.hook)
+
+
+def test_vendored_v4_hook_digest():
+    data = V4_HOOK.read_bytes()
+    assert hashlib.sha256(data).hexdigest() == V4_HOOK_SHA256
+    assert data.splitlines()[1] == b"# launch-level-pre-push-version: 4"
+    assert V4_HOOK.stat().st_mode & 0o111
+
+
+def test_seed_rules_leaves_the_rules_on_the_remote(repo):
+    oid = seed_rules(repo)
+    for branch in BRANCHES:
+        assert repo.remote_ref(branch) == oid
+        shown = repo.bare("show", f"refs/heads/{branch}:.gitignore")
+        assert shown.splitlines() == RULES.splitlines()
+    assert repo.git("rev-parse", "feature") == oid
+    assert seed_rules(repo) == oid
+
+
+def test_governed_full_submit_helper_pushes_its_branch(repo):
+    seed_rules(repo)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == repo.rules_oid
+
+
+@pytest.mark.parametrize("shape", LEAK_SHAPES)
+def test_prepare_leak_puts_the_ignored_file_in_a_commit(repo, shape):
+    commit = prepare_leak(repo, shape)
+    assert_in_commit(repo, commit, ".env")
+    assert repo.git("rev-parse", "refs/heads/feature") == commit
+    # The rules really match it, and nothing was pushed.
+    assert repo.git("check-ignore", "--no-index", ".env") == ".env"
+    assert repo.remote_ref("feature") is None
+
+
+@pytest.mark.skipif(
+    not HOOK_HAS_SEAM,
+    reason="the hook has no L2_GIT= line until Task 10 (version 5) adds it",
+)
+def test_install_fake_git_replaces_only_the_seam_line(repo):
+    before = repo.hook.read_text().split("\n")
+    install_fake_git(repo, "/tmp/fake-git")
+    after = repo.hook.read_text().split("\n")
+    assert len(after) == len(before)
+    changed = [(a, b) for a, b in zip(before, after) if a != b]
+    assert changed == [(changed[0][0], "L2_GIT=/tmp/fake-git")]
+    assert changed[0][0].startswith("L2_GIT=")
+    assert repo.hook.stat().st_mode & 0o777 == 0o755
diff --git a/tests/hooks/fixtures/launch-level-pre-push-v4.sh b/tests/hooks/fixtures/launch-level-pre-push-v4.sh
new file mode 100755
index 000000000..21369b4d8
--- /dev/null
+++ b/tests/hooks/fixtures/launch-level-pre-push-v4.sh
@@ -0,0 +1,266 @@
+#!/bin/bash -p
+# launch-level-pre-push-version: 4
+# Launch-level L2 git pre-push hook, IronbellyOrg/IronClaude issue #441.
+# Installed by the claim as <git-common-dir>/hooks/pre-push next to its data
+# file pre-push.launch-level (line 1: pinned HOME, line 2: pinned uv directory).
+# The actor is decided first by the launch-job identity selector; an ordinary
+# push exits 0 at once and silently, without reading stdin. A governed push to
+# refs/heads/main, refs/heads/master, refs/heads/integration or refs/heads/staging is refused; an
+# unknown actor is refused only for those four refs. A governed session whose level record
+# is full-submit (issue 1143) may push only to refs/heads/<the branch on the record's second
+# line>; with no usable branch on the record it pushes nothing. Exit 0 allows, 1 refuses, 2
+# refuses a malformed stream. Arguments are ignored; no file is written and git is never called.
+# -p: bash ignores BASH_ENV, ENV, SHELLOPTS and imported functions. Linux only.
+
+LC_ALL=C
+export LC_ALL
+set -f
+
+L2_PROTECTED=(refs/heads/main refs/heads/master refs/heads/integration refs/heads/staging) # identity-floor
+L2_HOOKS=${0%/*}
+L2_DATA=$L2_HOOKS/pre-push.launch-level
+L2_HOME=
+L2_UVDIR=
+L2_ACTOR=unknown
+L2_WHY=
+L2_RECORD=
+L2_REASON=
+L2_SID=   # the governed session id from the selector
+L2_FS=0   # 1 when that session's level record is full-submit
+L2_BR=    # the branch on a full-submit record; empty when missing or not usable
+L2_OFF=   # the first pushed ref a full-submit session may not push to
+L2_RE_BR='^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$'
+
+# FR-020: two absolute paths, each newline-terminated, in an owned regular file
+# that is neither group- nor other-writable. Sets L2_HOME and L2_UVDIR.
+l2_data() {
+    local meta content line1 line2
+    [[ -f $L2_DATA && ! -L $L2_DATA && -O $L2_DATA ]] || return 1
+    # shortcut: bash has no builtin for mode bits, so /usr/bin/stat reads them
+    # (owner-approved FR-001 exception). Missing, failing or hung stat: untrusted.
+    meta=$(/usr/bin/timeout 5 /usr/bin/stat -c '%a %s' -- "$L2_DATA" </dev/null 2>/dev/null) || return 1
+    [[ $meta =~ ^([0-7]{3,4})\ ([0-9]{1,5})$ ]] || return 1
+    (( (8#${BASH_REMATCH[1]} & 8#022) == 0 && BASH_REMATCH[2] <= 8194 )) || return 1
+    # read -d '' returns 0 only when it meets a NUL byte, which is invalid here.
+    content=
+    IFS= read -r -d '' content <"$L2_DATA" && return 1
+    line1=${content%%$'\n'*}
+    line2=${content#*$'\n'}
+    line2=${line2%%$'\n'*}
+    [[ $content == "$line1"$'\n'"$line2"$'\n' ]] || return 1
+    [[ $line1 == /* && $line2 == /* ]] || return 1
+    L2_HOME=$line1
+    L2_UVDIR=$line2
+    return 0
+}
+
+# FR-021/FR-022: run the selector once with a cleared environment and map its
+# single output line to governed, ordinary or unknown (with a why).
+l2_actor() {
+    local script out rc
+    L2_ACTOR=unknown
+    if ! l2_data; then
+        L2_WHY='no valid data file'
+        return
+    fi
+    script=$L2_HOME/.claude/hooks/launch-job-identity.sh
+    if [[ ! -f $script || ! -x $script ]]; then
+        L2_WHY='identity script missing'
+        return
+    fi
+    # The trailing '.' keeps the selector's own newlines countable.
+    out=$( ( cd / && exec /usr/bin/env -i HOME="$L2_HOME" PATH="$L2_UVDIR:/usr/bin:/bin" UV_NO_CONFIG=1 /usr/bin/timeout 10 "$script" identify "$$" ) </dev/null 2>/dev/null
+        rc=$?
+        printf '.'
+        exit "$rc" )
+    rc=$?
+    if (( rc == 124 )); then
+        L2_WHY='identity check timed out'
+        return
+    fi
+    if (( rc != 0 )); then
+        L2_WHY='identity check failed'
+        return
+    fi
+    L2_WHY='identity unknown'
+    [[ $out == *$'\n.' ]] || return
+    out=${out%$'\n.'}
+    [[ $out != *$'\n'* ]] || return
+    local s1='^\{"status": "ordinary"\}$'
+    local s2='^\{"status": "ordinary", "reason": "released"\}$'
+    local s3='^\{"status": "governed", "session_id": "([A-Za-z0-9][A-Za-z0-9_-]{0,127})"\}$'
+    local s4='^\{"status": "unknown"\}$'
+    # A path with a quote, backslash or control byte cannot be shown safely, so
+    # it falls to the plain unknown why.
+    local s5='^\{"status": "unknown", "reason": "(stale|orphaned|foreign|unreadable)", "record": "(/[^"'"'"'\\[:cntrl:]]*)"\}$'
+    if [[ $out =~ $s1 || $out =~ $s2 ]]; then
+        L2_ACTOR=ordinary
+    elif [[ $out =~ $s3 ]]; then
+        L2_ACTOR=governed
+        L2_SID=${BASH_REMATCH[1]}
+    elif [[ $out =~ $s4 ]]; then
+        L2_WHY='identity unknown'
+    elif [[ $out =~ $s5 ]]; then
+        L2_REASON=${BASH_REMATCH[1]}
+        L2_RECORD=${BASH_REMATCH[2]}
+        L2_WHY="job record $L2_REASON at $L2_RECORD"
+    fi
+    # Every other line stays unknown with why 'identity unknown'.
+}
+
+# Issue 1143: the level record of the governed session, read after the selector has
+# accepted it. Sets L2_FS=1 when its first line is full-submit, and L2_BR to the branch on
+# its second line when that line is a usable branch name (the same characters, no "..",
+# no "//" as the L1 guard). The selector has just named this session governed, so a record
+# that is gone, not a plain file of ours or not readable now fails closed: L2_FS=1 with no
+# branch, and every push is refused.
+l2_level() {
+    local file rec first rest br
+    L2_FS=0
+    L2_BR=
+    [[ -n $L2_SID ]] || return 0
+    file=$L2_HOME/.claude/state/launch-level/sessions/$L2_SID
+    if [[ ! -f $file || -L $file || ! -O $file || ! -r $file ]]; then
+        L2_FS=1
+        return 0
+    fi
+    rec=
+    IFS= read -r -N 300 rec <"$file" 2>/dev/null
+    # A valid record is never empty: an empty read means the file went away or could not be
+    # opened between the checks above and this read, which fails closed too.
+    if [[ -z $rec ]]; then
+        L2_FS=1
+        return 0
+    fi
+    first=${rec%%$'\n'*}
+    [[ $first == full-submit ]] || return 0
+    L2_FS=1
+    case $rec in
+    *$'\n'*) rest=${rec#*$'\n'} ;;
+    *) rest= ;;
+    esac
+    br=${rest%$'\n'}
+    if [[ -n $br && $br != *$'\n'* && $br != *..* && $br != *//* && $br =~ $L2_RE_BR ]]; then
+        L2_BR=$br
+    fi
+    return 0
+}
+
+# FR-004: split one record from the right; field 1 keeps its spaces.
+l2_split() {
+    local rest=$1
+    [[ $rest == *' '*' '*' '* ]] || return 1
+    F4=${rest##* }
+    rest=${rest% *}
+    F3=${rest##* }
+    rest=${rest% *}
+    F2=${rest##* }
+    F1=${rest% *}
+    return 0
+}
+
+# FR-006: set L2_CHECK to the name of the first failed check, or leave it empty.
+# $1 is the record, $2 is 1 when the record contained a NUL byte.
+l2_check() {
+    local oid='^([0-9a-f]{40}|[0-9a-f]{64})$'
+    local ref='^refs/[^/]+/.'
+    L2_CHECK=
+    if [[ -z $1 && $2 != 1 ]]; then
+        L2_CHECK='blank line'
+    elif [[ $2 == 1 || $1 == *[$'\t\r']* ]]; then
+        L2_CHECK='tab, CR or NUL'
+    elif ! l2_split "$1"; then
+        L2_CHECK='fewer than three spaces'
+    elif [[ -z $F1 || -z $F2 || -z $F3 || -z $F4 ]]; then
+        L2_CHECK='empty field'
+    elif [[ ! $F2 =~ $oid || ! $F4 =~ $oid ]]; then
+        L2_CHECK='object id is not 40 or 64 lowercase hex'
+    elif (( ${#F2} != ${#F4} )); then
+        L2_CHECK='object ids differ in length'
+    elif [[ ! $F3 =~ $ref || $F3 =~ [[:space:][:cntrl:]] ]]; then
+        L2_CHECK='destination is not a refs/ name'
+    fi
+}
+
+L2_N=0
+L2_BAD_N=
+L2_BAD_CHECK=
+L2_HIT=
+
+# One record: count it, keep the first malformed one, else the first protected.
+l2_record() {
+    local p
+    L2_N=$((L2_N + 1))
+    [[ -z $L2_BAD_N ]] || return
+    l2_check "$1" "$2"
+    if [[ -n $L2_CHECK ]]; then
+        L2_BAD_N=$L2_N
+        L2_BAD_CHECK=$L2_CHECK
+        return
+    fi
+    for p in "${L2_PROTECTED[@]}"; do
+        if [[ -z $L2_HIT && $F3 == "$p" ]]; then
+            L2_HIT=$p
+            return
+        fi
+    done
+    # A full-submit session pushes only refs/heads/<its recorded branch>.
+    if [[ $L2_FS == 1 && -z $L2_OFF ]]; then
+        if [[ -z $L2_BR || $F3 != "refs/heads/$L2_BR" ]]; then
+            L2_OFF=$F3
+        fi
+    fi
+}
+
+# NFR-010: read stdin to EOF in 4096-byte chunks; read -d '' stops at a NUL, so
+# a short chunk with status 0 marks a NUL in the current record. Only the
+# unfinished record is kept between chunks.
+l2_read() {
+    local chunk rc pending= nul=0
+    while :; do
+        chunk=
+        IFS= read -r -d '' -n 4096 chunk
+        rc=$?
+        pending+=$chunk
+        while [[ $pending == *$'\n'* ]]; do
+            l2_record "${pending%%$'\n'*}" "$nul"
+            pending=${pending#*$'\n'}
+            nul=0
+        done
+        (( rc == 0 && ${#chunk} < 4096 )) && nul=1
+        if (( rc != 0 )); then
+            [[ -z $pending && $nul == 0 ]] || l2_record "$pending" "$nul"
+            return
+        fi
+    done
+}
+
+l2_actor
+[[ $L2_ACTOR != ordinary ]] || exit 0
+[[ $L2_ACTOR != governed ]] || l2_level
+l2_read
+
+L2_P='launch-level pre-push:'
+if [[ -n $L2_BAD_N ]]; then
+    printf '%s\n' "$L2_P L2-MALFORMED: git sent pre-push record $L2_BAD_N that this hook cannot read ($L2_BAD_CHECK); the whole push was refused." >&2
+    exit 2
+fi
+[[ -n $L2_HIT || -n $L2_OFF ]] || exit 0
+if [[ $L2_ACTOR == governed ]]; then
+    if [[ -n $L2_HIT ]]; then
+        printf '%s\n' "$L2_P L2-PROTECTED: a governed launch session may not push to $L2_HIT; the whole push was refused. A person releases the session as the claim's launch result describes." >&2
+    elif [[ -n $L2_BR ]]; then
+        printf '%s\n' "$L2_P L2-OFF-BRANCH: a governed full-submit launch session may push only to refs/heads/$L2_BR, not to $L2_OFF; the whole push was refused." >&2
+    else
+        printf '%s\n' "$L2_P L2-OFF-BRANCH: a governed full-submit launch session whose record names no usable branch may not push to $L2_OFF; the whole push was refused." >&2
+    fi
+    exit 1
+fi
+L2_ROUTE="$L2_P to push there, a person fixes the cause (check $L2_DATA and ~/.claude/hooks/launch-job-identity.sh) or releases the session by deleting its level record."
+if [[ $L2_REASON == stale ]]; then
+    L2_ROUTE+=" For this job record: no launch job owns this session any more; a person removes the record with: rm '$L2_RECORD'"
+elif [[ -n $L2_REASON ]]; then
+    L2_ROUTE+=" The job record is kept as evidence and must not be deleted while that launch job's processes run."
+fi
+printf '%s\n%s\n' "$L2_P L2-UNKNOWN: could not classify this push ($L2_WHY) and it targets $L2_HIT; the whole push was refused, and pushes to other refs are allowed." "$L2_ROUTE" >&2
+exit 1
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
