abea7ae87ddeab156185e85dbdf9dffb71a74e9f
Review one task for spec compliance.

Task brief: ## Task 2: Say where the scripts work and pin the duplicated helpers

Depends on: Task 1

C-0864: add to the headers of `common.sh`, `run-test.sh`, `live-session.sh` and `preflight.sh` under `src/superclaude/skills/sc-release-testing-protocol/scripts/` that they work only in this repository and site. Headers only; no behaviour changes. C-0865: add one test file under `tests/skills/` that runs the two origin reductions (`is_fork_url` of `release.sh`, `origin_repo` of `common.sh`) against one table of plain GitHub URLs, and compares how `prep_check` of `release.sh` and `prep_at` of `common.sh` create and remove the private checkout. Change code only where a copy gives a wrong answer for a plain GitHub URL. The table holds at least: the https URL with and without `.git`, `ssh://git@github.com/` and `git@github.com:` forms; the trailing-slash and user-part forms, where the two copies differ today, are listed in the test as known differences. Of the other copies the statement names, the lookup of another skill's script in `release.sh`, `promote.sh`, `file-tests.sh` and `record.sh` is inside this issue's folders and stays unpinned, a known note; the copies in the `pr-submit` scripts are outside them. That the repository-only limit of the four release-testing scripts is stated in headers only, not in their first refusal message, is a known note.

Acceptance criteria:
- T2.AC1: The new test file fails when either origin reduction stops accepting a URL of the table, or when the two prep copies differ in how they create and remove the checkout.
- T2.AC2: The release-testing tests and `tests/skills/test_release_testing_baselines.py` pass.
- T2.AC3: Start state: none, launch path unchanged: src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:66
- T2.AC4: `./artifacts/outcomes-part3.md` has a line for C-0864 and for C-0865, the latter saying what is pinned and what stays as a known note.
Global constraints: - One pull request against `integration` on `IronbellyOrg/IronClaude`; its body says `Refs IronbellyOrg/IronClaude#1782`.
- Each task records one line per statement it handles in `./artifacts/outcomes-part3.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). No follow-up issues are filed. These lines go into the pull request body, where each `fixed` line also names its commit id. A security statement left open is marked `SECURITY OPEN`.
- Read the real code first. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint`, `uv run ruff format --check src/ tests/` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.
Start sha: abea7ae87ddeab156185e85dbdf9dffb71a74e9f
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md b/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
index da5e253421..81d5ca9630 100644
--- a/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
+++ b/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
@@ -4,3 +4,5 @@
 - C-0836: fixed. The state, open and merge-back steps count only pull requests of this repository, and the merge-back step requires the head to be the release tip; same test file, with the pinned line updated in `test_worker_contract.py` and `test_decide_pipeline_suite.py`. Known note: in the merge step a forked pull request beside the real one still stops it with `not_exactly_one`, and a lone forked one now stops as `no_open_pr`.
 - C-0835 known notes: the time limit is checked between reads, so it can overrun by one pause and does not cut off a hanging call; the release pipeline skill starts a new wait, and so a new limit, each time it repeats the wait.
 - C-0836 known note: forks are removed after the list is cut to 20 (50 in the state step), so very many fork pull requests with the same branch name would hide the real one, and the step would stop.
+- C-0864: fixed for the headers. `release.sh` and the four release-testing scripts say they work only in this repository; `release.sh` says the same on standard error when it refuses the origin. Known note: the four release-testing scripts say it in their headers only, not in their first refusal message.
+- C-0865: the two origin reductions and the two private-checkout checks are pinned by `tests/skills/test_release_shared_helpers.py`. Known notes: the two origin reductions differ for a trailing slash and a user part (listed in the test); the lookup of another skill's script in four release scripts stays unpinned; the copies in the pr-submit scripts are outside this issue's folders.
diff --git a/docs/testing/release/a6-baseline.md b/docs/testing/release/a6-baseline.md
index 538fc2aa4d..e45147ee83 100644
--- a/docs/testing/release/a6-baseline.md
+++ b/docs/testing/release/a6-baseline.md
@@ -26,9 +26,9 @@ src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:121
 src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:693
 src/superclaude/skills/sc-issue-protocol/refs/prepare.md:51
 src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:72
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:290
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:294
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:300
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:291
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:295
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:301
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:130
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:211
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:297
@@ -36,7 +36,7 @@ src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:334
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:337
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:498
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:501
-src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh:41
+src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh:42
 src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:215
 src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:216
 src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:231
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
index 132a33952c..634fb7add3 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
@@ -17,6 +17,7 @@
 # Reuse: record.sh uses clip, make_work, catalogue_rows, find_candidates, read_subs,
 #   found_number and expand_rows (with the helpers and the state expand_rows needs) from here,
 #   and file-tests.sh and record.sh both use tests_mode and select_rows (the fast selection).
+# Site    : works only in a checkout of the IronbellyOrg/IronClaude repository and on its Coder site.
 
 # ---------------------------------------------------------------------------
 # State
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
index 7f460a048e..c9132cd162 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
@@ -17,6 +17,7 @@
 #           _FORWARD_BOUND and _POLL shorten them.
 # Site    : the installed commit is the git_sha= line of /etc/aidev02/ironclaude-provenance on
 #           the workspace, and the paired Orca server listens there on port 6768.
+# Site    : works only in a checkout of the IronbellyOrg/IronClaude repository and on its Coder site.
 
 set -f -u -o pipefail # -f: the ? names in TAKES must never match files
 
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh
index f33a202a00..301f416947 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh
@@ -14,6 +14,7 @@
 #           It writes only the remote-tracking refs that git fetch --no-tags origin brings, the
 #           temporary prep checkouts that prep_at removes again, and the private work folder,
 #           which stays for the session to use and to remove at the end.
+# Site    : works only in a checkout of the IronbellyOrg/IronClaude repository and on its Coder site.
 
 set -u -o pipefail
 
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh
index 28602af453..c31a62677b 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh
@@ -27,6 +27,7 @@
 # Output  : plan: the plan on stdout. run: one line, RAN <id> evidence=<file> outputs=<folder>.
 #           REFUSE <token>: <reason> exit 1 (not_a_runner_row bad_commit no_row no_steps need_baseline
 #           no_file out_exists clone_failed install_failed, and the tokens of common.sh); usage text exit 2.
+# Site    : works only in a checkout of the IronbellyOrg/IronClaude repository and on its Coder site.
 
 set -u -o pipefail
 
diff --git a/tests/skills/test_release_shared_helpers.py b/tests/skills/test_release_shared_helpers.py
new file mode 100644
index 0000000000..8f1d0bc366
--- /dev/null
+++ b/tests/skills/test_release_shared_helpers.py
@@ -0,0 +1,139 @@
+"""The helpers written out twice (issue 1782, C-0865) stay alike.
+
+``release.sh`` of sc-release-protocol and ``common.sh`` of sc-release-testing-protocol each
+reduce the origin URL and each run ``release_prep.py`` in a private checkout of a commit.
+"""
+
+from __future__ import annotations
+
+import re
+import shutil
+import subprocess
+from pathlib import Path
+
+import pytest
+
+SKILLS = Path(__file__).resolve().parents[2] / "src" / "superclaude" / "skills"
+RELEASE_SH = SKILLS / "sc-release-protocol" / "scripts" / "release.sh"
+COMMON_SH = SKILLS / "sc-release-testing-protocol" / "scripts" / "common.sh"
+BASH = shutil.which("bash")
+
+pytestmark = pytest.mark.skipif(BASH is None, reason="bash is needed")
+
+
+def function(script: Path, name: str) -> str:
+    """The text of one shell function, from ``name() {`` to its closing brace."""
+    found = re.search(
+        rf"^{name}\(\) \{{.*?^\}}$", script.read_text(), re.MULTILINE | re.DOTALL
+    )
+    assert found, f"{script.name} has no function {name}"
+    return found[0]
+
+
+FORK = "ironbellyorg/ironclaude"
+RELEASE_ACCEPTS = (
+    f'{function(RELEASE_SH, "is_fork_url")}\nFORK_LC={FORK}\nis_fork_url "$1"'
+)
+# `git` is replaced, so origin_repo reads the URL of the table and nothing else.
+TESTING_ACCEPTS = (
+    f"{function(COMMON_SH, 'origin_repo')}\n"
+    'git() { printf "%s\\n" "$URL"; }\nrefuse() { exit 1; }\n'
+    "UPSTREAM=superclaude-org/superclaude_framework\nURL=$1\norigin_repo\n"
+    f'[ "${{R,,}}" = {FORK} ]'
+)
+
+
+def accepts(body: str, url: str) -> bool:
+    return subprocess.run([BASH, "-c", body, "_", url], timeout=30).returncode == 0
+
+
+@pytest.mark.parametrize(
+    "url",
+    [
+        "https://github.com/IronbellyOrg/IronClaude",
+        "https://github.com/IronbellyOrg/IronClaude.git",
+        "ssh://git@github.com/IronbellyOrg/IronClaude",
+        "ssh://git@github.com/IronbellyOrg/IronClaude.git",
+        "git@github.com:IronbellyOrg/IronClaude",
+        "git@github.com:IronbellyOrg/IronClaude.git",
+    ],
+)
+def test_both_origin_reductions_accept_every_plain_url_of_the_fork(url: str) -> None:
+    assert accepts(RELEASE_ACCEPTS, url)
+    assert accepts(TESTING_ACCEPTS, url)
+
+
+@pytest.mark.parametrize(
+    "url",
+    [
+        "https://github.com/IronbellyOrg/IronClaude/",
+        "https://someone@github.com/IronbellyOrg/IronClaude",
+    ],
+)
+def test_known_difference_only_the_release_script_takes_these_forms(url: str) -> None:
+    assert accepts(RELEASE_ACCEPTS, url)
+    assert not accepts(TESTING_ACCEPTS, url)
+
+
+def checkout_steps(text: str) -> list[str]:
+    """The lines that make, use and remove the private checkout, without their results."""
+    steps = []
+    for pattern in (
+        r'mktemp -d "\$\{TMPDIR:-/tmp\}/[^"]*"',
+        r'worktree add --detach "\$tmp/checkout"',
+        r'cd "\$tmp/checkout"',
+        r"env -u GH_TOKEN -u GITHUB_TOKEN",
+        r"uv run --no-project python scripts/release_prep\.py",
+        r"tail -n 1",
+        r'worktree remove "\$tmp/checkout"',
+        r'rmdir "\$tmp"',
+    ):
+        found = re.search(pattern, text)
+        assert found, pattern
+        steps.append(found[0])
+    assert "--force" not in text
+    return steps
+
+
+def checkout_block(text: str) -> list[str]:
+    """Every line from ``mktemp`` to ``rmdir``, with the intended differences removed:
+    redirections, the commit variable, what a failed ``mktemp`` does, and the one line
+    that runs the script (its environment and arguments are checked above)."""
+    lines = [x.strip() for x in text.splitlines() if not x.lstrip().startswith("#")]
+    first = next(i for i, x in enumerate(lines) if "mktemp" in x)
+    last = max(i for i, x in enumerate(lines) if "rmdir" in x)
+    block = []
+    for line in lines[first : last + 1]:
+        line = re.sub(r"\s*(</dev/null|2>/dev/null|>/dev/null|2>&1|>&2)", "", line)
+        line = re.sub(r'"\$(RC_COMMIT|commit)"', '"$C"', line)
+        if "mktemp" in line:
+            line = re.sub(r"\) \|\| .*", ")", line)
+        if "release_prep.py" in line:
+            line = "RUN " + line.split("&&")[0]
+        block.append(line)
+    return block
+
+
+def test_both_prep_checks_make_and_remove_the_checkout_alike() -> None:
+    release = function(RELEASE_SH, "prep_check")
+    testing = function(COMMON_SH, "prep_at")
+    assert checkout_steps(release) == checkout_steps(testing)
+    assert checkout_block(release) == checkout_block(testing)
+
+
+@pytest.mark.parametrize(
+    "old,new",
+    [
+        ('rmdir "$tmp"', 'rm -rf "$tmp"; rmdir "$tmp"'),
+        ('git worktree remove "$tmp/checkout"', '[ -z "$line" ] || git worktree remove "$tmp/checkout"'),
+        ("\n    fi\n", '\n        mkdir "$tmp/x"\n    fi\n'),
+        ("\n    fi\n", '\n        git -C . worktree prune\n    fi\n'),
+        ("\n    fi\n    rmdir", "\n    rmdir"),
+    ],
+    ids=["extra-remove", "guarded-remove", "extra-mkdir", "extra-prune", "moved-rmdir"],
+)  # fmt: skip
+def test_the_comparison_sees_a_change_to_one_copy(old: str, new: str) -> None:
+    testing = function(COMMON_SH, "prep_at")
+    assert old in testing
+    changed = testing.replace(old, new, 1)
+    assert checkout_block(changed) != checkout_block(testing)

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
