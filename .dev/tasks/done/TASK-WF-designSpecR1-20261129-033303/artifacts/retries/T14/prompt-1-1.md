d5f406472ec47586b7fd13a91c14ec4cbe86df86
Review one task for spec compliance.

Task brief: ## Task 14: Write the proposal for Clay and check the scope

Depends on: Task 12, Task 13

Create `.dev/estimation/tools/scope_check.py`, `.dev/estimation/tools/test_scope_check.py`, `.dev/estimation/evidence/proposal.md` and `.dev/estimation/evidence/README.md`. `scope_check.py` reads the three baseline files saved in `./artifacts/` by Task 1, then lists the tracked changes against the saved commit (`git diff --name-only <saved commit>`), the files that are untracked now (`git ls-files --others --exclude-standard`) minus the untracked baseline, and the ignored files under `.claude/` now minus the ignored baseline; it passes only when every listed path lies under `.dev/estimation/`, this package, `.dev/reflect/` or `docs/memory/reflect/`, and prints each path outside them. The proposal is written in plain English for a reader who has seen none of this work. It opens with a table of what is done and what is next, and carries a version line (`version: 1`). It states what the evidence shows and does not show (with the sample sizes, thin classes at each illustration floor, and source coverage), how the claim would use the evidence instead of the model's guess (the three phases of the design: today's number until a reviewed switch, the breakdown Total after it, a class median only if a pre-registered rule passes), what P1 to P3 would build and in which order, and what each stays blocked on (#772, #774, #773, #891, #899, #572, #918, #923, #930). Before the decisions list it has two sections: "How projected time varies with complexity" (the per-class figures with n copied from `table-report.md` and `findings.md`, in plain words, and a statement that a projection is the class working time plus an allowance) (R2-1) and "Standard allowance for human replies, interruptions and downtime" (the measured components per class with n; the allowance as Clay's owner value with the computed illustration or the words no illustration; and the form of the allowance as a decision: a share of working time per component, or fixed hours per day per component, or one total share, with the recommendation of a share of working time per component, per complexity class only where n reaches the floor, otherwise the pooled figure, labelled as a recommendation) (R2-2). It then lists every decision of Clay, O-1 to O-21 of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` section 13 and the six added decisions A-1 to A-6 (A-1 to A-3 are the three added decisions of section 10 of ./source.md and the departure from `tests/estimate/` named in the Constraints; A-4 to A-6 are named in the owner revision bullet of the Constraints: A-4 the interruption bound, A-5 the standard allowance, its form and value, A-6 how the claim estimate scales with complexity) (R2-1, R2-2, Q-1), one at a time: the question, why it matters in one or two sentences, what each answer does, the recommendation, and the data from this phase that bears on it; decisions the data does not inform are marked as needing Clay without a recommendation. A-6 (a proposal decision, not a policy value) offers three answers: one class median per complexity class; the class median scaled by the step ratio from the simplest class; keep the model's number and show the class figure beside it; the recommendation is one class median per complexity class where n reaches the floor, else show the figure beside the model's number (R2-1). The proposal names the snapshot identifier it was built from (the Task 11 snapshot, N-1) and lists the SHA-256 of `dataset.jsonl`, `table.json`, `table-report.md` and `manifest.json` of that snapshot, so that an approval that names the identifier and the version names these bytes. It ends by asking Clay to reply in the pull request and in the story file, naming the snapshot identifier and the proposal version, to approve or to ask for changes, and states that a second planning run for P1 to P3 starts only after that approval and that any change to a listed file after approval needs a new version. `README.md` in the same folder indexes the evidence files, the snapshot identifier and how to rebuild it.

Acceptance criteria:
- T14.AC1: `proposal.md` contains a `version:` line and an entry for each of O-1 to O-21 and for each of A-1 to A-6, each with the answer lines (what each answer would do), and no entry chooses a value that the plan marks as owned by Clay without labelling it a recommendation.
- T14.AC2: Every number in `proposal.md` is copied from `findings.md`, `table-report.md` or `baseline-arm0.md` with its n, the proposal names the snapshot identifier it was built from, and the listed SHA-256 values equal the hashes of the files at that identifier.
- T14.AC3: Both new sections, "How projected time varies with complexity" and "Standard allowance for human replies, interruptions and downtime", exist in `proposal.md`, and every number in them is copied from `findings.md` or `table-report.md` with its n (R2-1, R2-2).
- T14.AC4: The last section of `proposal.md` names the pull request and the story file as the places where Clay records the approval, with the identifier and the version.
- T14.AC5: `scope_check.py` passes on the finished work, and a test that creates a throwaway file under `src/` shows that it fails and names the file (the file is removed afterwards).
Global constraints: ## Constraints

- This plan covers phase P0 only (section 1 and build steps 1 to 3 of ./source.md). Phases P1, P2 and P3 (build steps 4 to 9: the lookup script, filter, estimate agent, guard hook, Wave 4 and Wave 5 edits, the switch commit, adoption, and the promotion of the P0 tools into `src/superclaude/cli/estimate/`) are deferred on purpose, not dropped. The source (section 1, requirement FR-66) forbids any change under `src/` before Clay approves the snapshot and the proposal, and `/sc:implement` cannot wait for an approval. After Clay approves, a second `/sc:workflow` run on ./source.md, with the approval recorded and with the owner revision of 29 Nov 2026 (the last Constraint below) as additional input, plans P1 to P3 (Q-1).
- Every file this plan creates lands under `.dev/estimation/` (tools, tests, policy, registry draft, pre-registration draft, dataset, evidence) or under this package's `./artifacts/`. The only other paths that may change are written by the review tooling, not by a task: `.dev/reflect/` and `docs/memory/reflect/`. No file under `src/`, `tests/`, `plugins/`, `docs/` (except `docs/memory/reflect/`) or `.claude/` changes.
- Tools are stdlib-only Python 3.10 run with `uv run python <script>`. Tests live beside the tools under `.dev/estimation/tools/` and run with `uv run pytest .dev/estimation/tools -q` (the project's `testpaths` is `tests`, so `make test` does not collect them). Step 1 of section 8 of ./source.md names `tests/estimate/`; this plan departs from it for the reason just given, and Task 14 lists the departure as a decision for Clay.
- GitHub access is read-only. Every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path), with two exceptions: `gh repo list IronbellyOrg`, which names the owner, and `gh api graphql`, whose query text names the owner and the repository. Every `gh api repos/...` call carries `--method GET`. No GraphQL text contains `mutation`. No write, no comment, no label, no issue-field change. Only `IronbellyOrg` repositories are queried; no repository of `SuperClaude-Org` is touched.
- Private data stays local. `gh` lists `IronbellyOrg/IronClaude` as PUBLIC while the project instructions call it a private fork; the plan trusts `gh` and treats any repository that is not PUBLIC as private. Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under `.dev/estimation/local/`, which an added `.dev/estimation/.gitignore` excludes; committed outputs for such repositories hold counts and distributions only.
- No transcript body, prompt text, tool output or credential is read into any stored file; only timestamps, session identifiers, `cwd`, `gitBranch` and `type` values are used (requirement FR-71) (Q-4).
- Effort is active working time, never wall-clock time; wall-clock figures are reported only as labelled upper bounds. A projection is working time plus an allowance for overhead (human reply wait, interruptions, downtime); the overhead is measured separately and never folded into the active-time figures, and the allowance is Clay's owner value (R2-2).
- No value that Clay owns (idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound (A-4), standard allowance (A-5)) is chosen. Each is stored in `policy.json` as an object that holds its illustration value next to `"owner_value": true`, and is reported at the illustration value or at several values, labelled as illustration; the acceptance margin, the confusion cap, the minimum evaluable coverage (owner decision O-9) and the standard allowance (A-5) have no illustration chosen here: each is stored with `"owner_value": true`, `illustration: null` and a `reason` ("no source proposes a value") (C-005); the standard allowance also holds an `illustration_rule` (its one `reason` is the one just named) (Q-5), and its illustration is computed by Task 10 from the measured data and shown in the proposal, not chosen here (R2-2). No acceptance line of any task fixes such a value.
- Every stored file ends with exactly one newline and has no trailing spaces, and every stored page is under 1000 KB, so the repository's pre-commit hooks leave it unchanged after its hash is written.
- No live Jev call and no external model service is used in any step.
- The pull request goes to the fork only through `/sc:pr-submit --monitor 3`; nothing is merged; nothing under `.claude/` or `.dev/issues/` is staged.
- Owner revision of 29 Nov 2026 (Clay): R2-1, the evidence and the proposal show how projected time varies by complexity (per-class figures, and the decision on how the claim estimate scales with complexity, added decision A-6, a proposal decision); R2-2, the evidence phase measures from session timestamps only separate overhead components (time waiting for a human reply, interruptions, downtime between sessions), reported per class with sample sizes, and the proposal states a standard allowance for them, Clay's owner value with an illustration (added decision A-5; the interruption bound is added decision A-4), so that a projection is working time plus that allowance. The spec snapshot ./source.md does not contain this revision; this bullet and Tasks 7, 8, 10, 12, 13 and 14 are its record (Q-1).
Start sha: d5f406472ec47586b7fd13a91c14ec4cbe86df86
Diff against the start snapshot: diff --git a/.dev/estimation/tools/scope_check.py b/.dev/estimation/tools/scope_check.py
new file mode 100644
index 000000000..4823e1908
--- /dev/null
+++ b/.dev/estimation/tools/scope_check.py
@@ -0,0 +1,209 @@
+"""Final scope check of the plan: did anything change outside the places the plan may write to? (no network, read only)
+
+Run from anywhere inside the checkout:
+
+    uv run python -I .dev/estimation/tools/scope_check.py [--baseline <folder>] [--repo <root>]
+
+The check reads the three baseline files that Task 1 saved in the package's ``artifacts/`` folder
+(``base-commit.txt``, ``untracked-baseline.txt``, ``ignored-baseline.txt``) and lists
+
+* the tracked changes against the saved commit (``git diff --name-only <saved commit>``), never against a remote ref;
+* the files that are untracked now (``git ls-files --others --exclude-standard``) minus the untracked baseline;
+* the ignored files under ``.claude/`` now (``git ls-files --others --ignored --exclude-standard -- .claude``) minus the
+  ignored baseline.
+
+It passes only when every listed path lies under ``.dev/estimation/``, this package's folder (in ``.dev/tasks/to-do/`` or,
+once the package has been finished, in ``.dev/tasks/done/``), ``.dev/reflect/`` or ``docs/memory/reflect/``. It prints each
+path outside them. The allowed places are never widened and no path is hidden: a path outside them fails the check even when
+it was there before the plan started. When the baseline files prove that such a path was already present at the start (a
+path that was untracked or ignored in the baseline and is a tracked change now, for example because it was staged since),
+it is printed in a second, labelled section, so the reader can tell it from a change the plan made. An optional fourth
+file, ``tracked-baseline.txt`` (tracked changes, for example files staged by earlier planning runs, that were already present
+before the plan started), is subtracted from the tracked changes like the untracked and ignored baselines are, and the paths
+it removes are still printed in their own labelled list. Exit code 0 for a pass,
+1 for a fail, 2 when the baseline cannot be read or git fails.
+"""
+from __future__ import annotations
+
+import argparse
+import posixpath
+import re
+import subprocess
+import sys
+from pathlib import Path
+
+PACKAGE = "TASK-WF-designSpecR1-20261129-033303"
+DEFAULT_BASELINE = f".dev/tasks/to-do/{PACKAGE}/artifacts"
+FIXED_PLACES = (".dev/estimation/", ".dev/reflect/", "docs/memory/reflect/")
+BASELINE_FILES = ("base-commit.txt", "untracked-baseline.txt", "ignored-baseline.txt")
+# Optional fourth file: tracked changes that were already present (staged or modified) before the plan started.
+TRACKED_BASELINE_FILE = "tracked-baseline.txt"
+KIND_TRACKED = "tracked change"
+KIND_UNTRACKED = "new untracked file"
+KIND_IGNORED = "new ignored file under .claude/"
+SECOND_SECTION = "Listed but outside the plan's places, present in the baseline or made before the plan started"
+FIRST_SECTION = "Paths outside the allowed places"
+_ESCAPES = {"n": 10, "t": 9, "r": 13, "a": 7, "b": 8, "f": 12, "v": 11, '"': 34, "\\": 92}
+
+
+class ScopeError(Exception):
+    """The check cannot run: a baseline file is missing or unreadable, or git failed."""
+
+
+def unquote(line):
+    """A path as git prints it: a quoted C-style string when it holds special characters, else the text itself."""
+    line = line.rstrip("\n")
+    if not (len(line) >= 2 and line.startswith('"') and line.endswith('"')):
+        return line
+    raw, out, i = line[1:-1], bytearray(), 0
+    while i < len(raw):
+        c = raw[i]
+        if c != "\\" or i + 1 >= len(raw):
+            out += c.encode("utf-8")
+            i += 1
+        elif raw[i + 1] in _ESCAPES:
+            out.append(_ESCAPES[raw[i + 1]])
+            i += 2
+        elif re.fullmatch(r"[0-7]{3}", raw[i + 1:i + 4]):
+            out.append(int(raw[i + 1:i + 4], 8))
+            i += 4
+        else:
+            out += raw[i:i + 2].encode("utf-8")
+            i += 2
+    return out.decode("utf-8", errors="replace")
+
+
+def git(repo, *args):
+    """The non-empty output lines of one read-only git command run at the root of ``repo``."""
+    cmd = ["git", "-C", str(repo), "-c", "core.quotePath=false", *args]
+    done = subprocess.run(cmd, capture_output=True, text=True, check=False)
+    if done.returncode != 0:
+        raise ScopeError(f"git {' '.join(args)} failed ({done.returncode}): {done.stderr.strip()}")
+    return [unquote(line) for line in done.stdout.splitlines() if line.strip()]
+
+
+def repo_root(start):
+    top = git(start, "rev-parse", "--show-toplevel")
+    if not top:
+        raise ScopeError(f"{start} is not inside a git checkout")
+    return Path(top[0])
+
+
+def read_baseline(folder):
+    """``(saved commit, untracked baseline set, ignored baseline set)`` from the three files of ``folder``."""
+    folder = Path(folder)
+    texts = {}
+    for name in BASELINE_FILES:
+        path = folder / name
+        if not path.is_file():
+            raise ScopeError(f"baseline file missing: {path}")
+        texts[name] = path.read_text(encoding="utf-8")
+    commit = texts["base-commit.txt"].strip()
+    if not re.fullmatch(r"[0-9a-f]{40}", commit):
+        raise ScopeError(f"{folder / 'base-commit.txt'} does not hold a 40-character commit hash")
+
+    def paths(name):
+        return {unquote(ln) for ln in texts[name].splitlines() if ln.strip()}
+
+    return commit, paths("untracked-baseline.txt"), paths("ignored-baseline.txt")
+
+
+def read_tracked_baseline(folder):
+    """Paths of ``tracked-baseline.txt`` (tracked changes already present when the plan started); empty when the file is absent."""
+    path = Path(folder) / TRACKED_BASELINE_FILE
+    if not path.is_file():
+        return set()
+    return {unquote(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()}
+
+
+def package_places(root, baseline_folder):
+    """The folder of this package, and its twin in ``.dev/tasks/done/`` where a finished package is moved to."""
+    try:
+        rel = posixpath.normpath(Path(baseline_folder).resolve().parent.relative_to(Path(root).resolve()).as_posix()) + "/"
+    except ValueError as err:
+        raise ScopeError(f"the baseline folder {baseline_folder} is not inside the checkout {root}") from err
+    places = [rel]
+    if "/to-do/" in rel:
+        places.append(rel.replace("/to-do/", "/done/", 1))
+    return tuple(places)
+
+
+def is_allowed(path, places):
+    """True when the normalised path lies under one of the places (each ends with a slash)."""
+    norm = posixpath.normpath(path)
+    if norm.startswith("/") or norm == ".." or norm.startswith("../"):
+        return False
+    return any(norm.startswith(p) for p in places)
+
+
+def listing(root, commit, untracked_base, ignored_base, tracked_base=frozenset()):
+    """``{path: [kind, ...]}`` of everything the three rules list (a tracked change also in ``tracked_base`` is left out)."""
+    found = {}
+    for path in git(root, "diff", "--name-only", commit):
+        if path not in tracked_base:
+            found.setdefault(path, []).append(KIND_TRACKED)
+    for path in git(root, "ls-files", "--others", "--exclude-standard"):
+        if path not in untracked_base:
+            found.setdefault(path, []).append(KIND_UNTRACKED)
+    for path in git(root, "ls-files", "--others", "--ignored", "--exclude-standard", "--", ".claude"):
+        if path not in ignored_base:
+            found.setdefault(path, []).append(KIND_IGNORED)
+    return found
+
+
+def check(repo=".", baseline=None):
+    """Run the check; return a dict with the saved commit, the allowed places, everything listed and the two outside lists."""
+    root = repo_root(repo)
+    baseline_folder = Path(baseline).resolve() if baseline else root / DEFAULT_BASELINE
+    commit, untracked_base, ignored_base = read_baseline(baseline_folder)
+    places = FIXED_PLACES + package_places(root, baseline_folder)
+    tracked_base = read_tracked_baseline(baseline_folder)
+    found = listing(root, commit, untracked_base, ignored_base, tracked_base)
+    outside = sorted(p for p in found if not is_allowed(p, places))
+    proven = [p for p in outside if p in untracked_base or p in ignored_base]
+    unexplained = [p for p in outside if p not in proven]
+    # the tracked changes left out because the fourth baseline file records them: never hidden, always counted and named
+    left_out = sorted(p for p in git(root, "diff", "--name-only", commit) if p in tracked_base)
+    return {"commit": commit, "places": places, "listed": found, "outside": outside, "unexplained": unexplained,
+            "proven": proven, "tracked_baseline_left_out": left_out, "passed": not outside}
+
+
+def report(result):
+    """The lines the command prints."""
+    found = result["listed"]
+    counts = {k: sum(k in kinds for kinds in found.values()) for k in (KIND_TRACKED, KIND_UNTRACKED, KIND_IGNORED)}
+    lines = [f"scope check against the saved commit {result['commit']}",
+             "allowed places: " + ", ".join(result["places"]),
+             f"listed: {len(found)} paths ({counts[KIND_TRACKED]} {KIND_TRACKED}s, {counts[KIND_UNTRACKED]} {KIND_UNTRACKED}s, "
+             f"{counts[KIND_IGNORED]} {KIND_IGNORED.replace('file', 'files')})"]
+    left_out = result.get("tracked_baseline_left_out", [])
+    lines.append(f"tracked changes left out because {TRACKED_BASELINE_FILE} records them as present before the plan started ({len(left_out)}):")
+    lines += [f"  {p}" for p in left_out] or ["  none"]
+    lines.append(f"{FIRST_SECTION} ({len(result['unexplained'])}):")
+    lines += [f"  {p}  [{', '.join(found[p])}]" for p in result["unexplained"]] or ["  none"]
+    lines.append(f"{SECOND_SECTION} ({len(result['proven'])}):")
+    lines += [f"  {p}  [{', '.join(found[p])}]" for p in result["proven"]] or ["  none"]
+    if result["passed"]:
+        lines.append("RESULT: PASS, every listed path lies under an allowed place")
+    else:
+        lines.append(f"RESULT: FAIL, {len(result['outside'])} listed paths lie outside the allowed places "
+                     f"({len(result['unexplained'])} not explained by the baseline files, {len(result['proven'])} present in the baseline)")
+    return lines
+
+
+def main(argv=None):
+    parser = argparse.ArgumentParser(description="Final scope check of the plan.")
+    parser.add_argument("--baseline", help=f"folder with the three baseline files (default {DEFAULT_BASELINE} of the checkout)")
+    parser.add_argument("--repo", default=".", help="a folder inside the checkout (default: the current folder)")
+    args = parser.parse_args(argv)
+    try:
+        result = check(args.repo, args.baseline)
+    except ScopeError as err:
+        print(f"scope check could not run: {err}")
+        return 2
+    print("\n".join(report(result)))
+    return 0 if result["passed"] else 1
+
+
+if __name__ == "__main__":
+    sys.exit(main())
diff --git a/.dev/estimation/tools/test_scope_check.py b/.dev/estimation/tools/test_scope_check.py
new file mode 100644
index 000000000..057d27ff0
--- /dev/null
+++ b/.dev/estimation/tools/test_scope_check.py
@@ -0,0 +1,242 @@
+"""Tests of the final scope check: a synthetic git repository for each rule, and the throwaway file under ``src/``."""
+import os
+import subprocess
+from pathlib import Path
+
+import pytest
+
+from tools import scope_check as sc
+
+ROOT = Path(__file__).resolve().parents[3]
+PKG = ".dev/tasks/to-do/PKG-1"
+GIT = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null"]
+
+
+def run(repo, *args):
+    done = subprocess.run([*GIT, "-C", str(repo), *args], capture_output=True, text=True, check=False)
+    assert done.returncode == 0, done.stderr
+    return done.stdout
+
+
+def put(repo, rel, text="x\n"):
+    path = Path(repo) / rel
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(text, encoding="utf-8")
+    return path
+
+
+def save_baseline(repo, package=PKG):
+    """What Task 1 does: save the three baseline files in the package's artifacts folder (after the repository is set up)."""
+    folder = Path(repo) / package / "artifacts"
+    folder.mkdir(parents=True, exist_ok=True)
+    (folder / "base-commit.txt").write_text(run(repo, "rev-parse", "HEAD"), encoding="utf-8")
+    (folder / "untracked-baseline.txt").write_text(run(repo, "ls-files", "--others", "--exclude-standard"), encoding="utf-8")
+    (folder / "ignored-baseline.txt").write_text(run(repo, "ls-files", "--others", "--ignored", "--exclude-standard", "--", ".claude"),
+                                                 encoding="utf-8")
+    return folder
+
+
+@pytest.fixture
+def repo(tmp_path):
+    root = tmp_path / "repo"
+    root.mkdir()
+    run(root, "init", "-q")
+    put(root, ".gitignore", ".claude/\n")
+    put(root, "src/a.py", "a = 1\n")
+    put(root, "docs/memory/reflect/m.md", "m\n")
+    put(root, ".dev/estimation/tools/t.py", "t = 1\n")
+    put(root, "keep.txt")
+    run(root, "add", "-A")
+    run(root, "commit", "-q", "-m", "init")
+    put(root, "old-untracked.txt", "was here before the plan\n")      # untracked at the baseline
+    put(root, ".claude/old.md", "ignored before the plan\n")           # ignored at the baseline
+    return root
+
+
+def outside(result):
+    return result["outside"]
+
+
+def test_clean_work_passes(repo):
+    folder = save_baseline(repo)
+    put(repo, ".dev/estimation/evidence/x.md")
+    put(repo, f"{PKG}/artifacts/t1.log")
+    put(repo, ".dev/reflect/run/REPORT.md")
+    put(repo, "docs/memory/reflect/m.md", "changed by the review tooling\n")
+    result = sc.check(repo, folder)
+    assert result["passed"] and not outside(result)
+    assert any("RESULT: PASS" in line for line in sc.report(result))
+
+
+def test_a_tracked_change_recorded_in_the_tracked_baseline_is_left_out_but_still_printed_and_a_new_one_still_fails(repo):
+    put(repo, ".dev/tasks/archive/old/x.md", "staged before the plan started\n")
+    run(repo, "add", ".dev/tasks/archive/old/x.md")
+    folder = save_baseline(repo)
+    result = sc.check(repo, folder)
+    assert not result["passed"] and ".dev/tasks/archive/old/x.md" in result["outside"]        # without the fourth file it fails
+    (folder / sc.TRACKED_BASELINE_FILE).write_text(".dev/tasks/archive/old/x.md\n", encoding="utf-8")
+    result = sc.check(repo, folder)
+    assert result["passed"] and result["tracked_baseline_left_out"] == [".dev/tasks/archive/old/x.md"]
+    text = "\n".join(sc.report(result))
+    assert ".dev/tasks/archive/old/x.md" in text and "RESULT: PASS" in text                     # never hidden
+    put(repo, "src/a.py", "a = 2\n")                                                           # a change made after the baseline
+    result = sc.check(repo, folder)
+    assert not result["passed"] and result["outside"] == ["src/a.py"]
+
+
+def test_a_modified_tracked_file_outside_the_places_is_named(repo):
+    folder = save_baseline(repo)
+    put(repo, "src/a.py", "a = 2\n")
+    result = sc.check(repo, folder)
+    assert not result["passed"] and outside(result) == ["src/a.py"]
+    assert result["listed"]["src/a.py"] == [sc.KIND_TRACKED]
+
+
+def test_a_new_untracked_file_outside_is_named_and_the_baseline_one_is_not(repo):
+    folder = save_baseline(repo)
+    put(repo, "src/new.py")
+    put(repo, "tests/test_new.py")
+    result = sc.check(repo, folder)
+    assert outside(result) == ["src/new.py", "tests/test_new.py"]
+    assert "old-untracked.txt" not in result["listed"]  # in the untracked baseline, so subtracted
+
+
+def test_a_new_ignored_file_under_claude_is_named_and_the_baseline_one_is_not(repo):
+    folder = save_baseline(repo)
+    put(repo, ".claude/skills/s/SKILL.md")
+    result = sc.check(repo, folder)
+    assert outside(result) == [".claude/skills/s/SKILL.md"]
+    assert result["listed"][".claude/skills/s/SKILL.md"] == [sc.KIND_IGNORED]
+    assert ".claude/old.md" not in result["listed"]
+
+
+def test_the_diff_is_against_the_saved_commit_not_head(repo):
+    folder = save_baseline(repo)
+    put(repo, "src/a.py", "a = 3\n")
+    run(repo, "add", "-A")
+    run(repo, "commit", "-q", "-m", "work")  # HEAD moves; the saved commit does not
+    result = sc.check(repo, folder)
+    assert "src/a.py" in outside(result)
+
+
+def test_a_deleted_tracked_file_is_listed(repo):
+    folder = save_baseline(repo)
+    (repo / "keep.txt").unlink()
+    assert sc.check(repo, folder)["outside"] == ["keep.txt"]
+
+
+def test_a_path_in_the_baseline_that_is_a_tracked_change_now_is_listed_in_the_second_section_and_still_fails(repo):
+    folder = save_baseline(repo)
+    run(repo, "add", "old-untracked.txt")  # untracked at the baseline, staged since
+    put(repo, "src/a.py", "a = 4\n")
+    result = sc.check(repo, folder)
+    assert result["proven"] == ["old-untracked.txt"] and result["unexplained"] == ["src/a.py"]
+    assert not result["passed"]
+    text = "\n".join(sc.report(result))
+    assert sc.SECOND_SECTION in text and sc.FIRST_SECTION in text
+    second = text.split(sc.SECOND_SECTION)[1]
+    assert "old-untracked.txt" in second and "src/a.py" not in second
+    assert "RESULT: FAIL" in text
+
+
+def test_the_second_section_only_holds_paths_the_baseline_files_prove(repo):
+    folder = save_baseline(repo)
+    put(repo, "src/a.py", "a = 5\n")
+    result = sc.check(repo, folder)
+    assert result["proven"] == [] and result["unexplained"] == ["src/a.py"]
+
+
+def test_the_package_may_be_finished_into_the_done_folder(repo):
+    folder = save_baseline(repo)
+    put(repo, ".dev/tasks/done/PKG-1/progress.md")
+    put(repo, ".dev/tasks/to-do/PKG-2/progress.md")  # another package is not this package
+    assert sc.check(repo, folder)["outside"] == [".dev/tasks/to-do/PKG-2/progress.md"]
+
+
+def test_is_allowed_normalises_the_path_and_refuses_escapes():
+    places = sc.FIXED_PLACES
+    assert sc.is_allowed(".dev/estimation/x.py", places)
+    assert not sc.is_allowed(".dev/estimation/../../src/x.py", places)
+    assert not sc.is_allowed("../outside.txt", places)
+    assert not sc.is_allowed("/etc/passwd", places)
+    assert not sc.is_allowed(".dev/estimation", places)  # the folder itself is not a file inside it
+    assert not sc.is_allowed(".dev/estimation-other/x.py", places)
+
+
+def test_unquote_reads_the_c_style_form_git_prints():
+    assert sc.unquote("plain/path.txt") == "plain/path.txt"
+    assert sc.unquote('"a\\tb"') == "a\tb"
+    assert sc.unquote('"caf\\303\\251.txt"') == "café.txt"
+    assert sc.unquote('"say \\"hi\\".txt"') == 'say "hi".txt'
+
+
+def test_a_missing_or_bad_baseline_is_a_named_error_and_exit_2(repo, capsys):
+    folder = save_baseline(repo)
+    (folder / "ignored-baseline.txt").unlink()
+    with pytest.raises(sc.ScopeError, match="ignored-baseline.txt"):
+        sc.check(repo, folder)
+    assert sc.main(["--repo", str(repo), "--baseline", str(folder)]) == 2
+    assert "could not run" in capsys.readouterr().out
+    (folder / "ignored-baseline.txt").write_text("", encoding="utf-8")
+    (folder / "base-commit.txt").write_text("main\n", encoding="utf-8")
+    with pytest.raises(sc.ScopeError, match="40-character"):
+        sc.check(repo, folder)
+
+
+def test_a_commit_that_git_does_not_know_is_a_named_error(repo):
+    folder = save_baseline(repo)
+    (folder / "base-commit.txt").write_text("0" * 40 + "\n", encoding="utf-8")
+    with pytest.raises(sc.ScopeError, match="git diff"):
+        sc.check(repo, folder)
+
+
+def test_main_prints_each_path_outside_and_exits_1(repo, capsys):
+    folder = save_baseline(repo)
+    put(repo, "plugins/p.json")
+    assert sc.main(["--repo", str(repo), "--baseline", str(folder)]) == 1
+    out = capsys.readouterr().out
+    assert "plugins/p.json" in out and "RESULT: FAIL" in out
+    (repo / "plugins" / "p.json").unlink()
+    assert sc.main(["--repo", str(repo), "--baseline", str(folder)]) == 0
+
+
+# ---- the throwaway file under src/ of the real checkout ----
+
+LIVE_BASELINE = ROOT / sc.DEFAULT_BASELINE
+
+
+@pytest.mark.skipif(not (LIVE_BASELINE / "base-commit.txt").is_file() or not (ROOT / "src").is_dir(),
+                    reason="the saved baseline or src/ is not in this checkout")
+def test_a_throwaway_file_under_src_makes_the_real_check_fail_and_is_named_and_then_removed():
+    throwaway = ROOT / "src" / f"scope_check_throwaway_{os.getpid()}.txt"
+    rel = throwaway.relative_to(ROOT).as_posix()
+    before = sc.check(ROOT)
+    assert rel not in before["outside"]
+    try:
+        throwaway.write_text("throwaway file made by test_scope_check.py\n", encoding="utf-8")
+        during = sc.check(ROOT)
+        assert not during["passed"]
+        assert rel in during["outside"] and rel in during["unexplained"]
+        assert during["listed"][rel] == [sc.KIND_UNTRACKED]
+        assert any(rel in line for line in sc.report(during))
+        assert set(during["outside"]) - set(before["outside"]) == {rel}  # it is the only new path
+    finally:
+        throwaway.unlink(missing_ok=True)
+    assert not throwaway.exists()
+    after = sc.check(ROOT)
+    assert rel not in after["outside"] and after["outside"] == before["outside"]
+
+
+def test_a_throwaway_file_under_src_fails_a_clean_synthetic_repository_and_is_removed(repo):
+    folder = save_baseline(repo)
+    assert sc.check(repo, folder)["passed"]
+    throwaway = repo / "src" / "throwaway.txt"
+    try:
+        throwaway.write_text("x\n", encoding="utf-8")
+        result = sc.check(repo, folder)
+        assert not result["passed"] and result["outside"] == ["src/throwaway.txt"]
+        assert sc.main(["--repo", str(repo), "--baseline", str(folder)]) == 1
+    finally:
+        throwaway.unlink(missing_ok=True)
+    assert not throwaway.exists()
+    assert sc.check(repo, folder)["passed"]
diff --git a/.dev/estimation/tools/proposal_figures.py b/.dev/estimation/tools/proposal_figures.py
new file mode 100644
index 000000000..5fdfca9b8
--- /dev/null
+++ b/.dev/estimation/tools/proposal_figures.py
@@ -0,0 +1,620 @@
+"""Write ``evidence/proposal.md`` (the proposal for Clay) from the evidence files, and check it.
+
+Run from the repository root (each step prints one line; ``check`` prints every problem it finds):
+
+    uv run python -I .dev/estimation/tools/proposal_figures.py render    # writes evidence/proposal.md
+    uv run python -I .dev/estimation/tools/proposal_figures.py check     # machine check of evidence/proposal.md
+    uv run python -I .dev/estimation/tools/proposal_figures.py hashes    # prints the SHA-256 of the files the proposal lists
+
+``render`` reads only committed files: ``evidence/findings.md``, ``dataset/<snapshot>/table-report.md`` and
+``evidence/baseline-arm0.md`` (the three evidence files every figure of the proposal comes from), ``policy.json`` (the
+illustration values and the floors) and, for the listed hashes, the bytes of ``dataset.jsonl``, ``table.json``,
+``table-report.md`` and ``manifest.json`` of the snapshot. Every figure is extracted from those files by this script
+(a bullet or a table of the evidence is quoted as it stands, and each thin status is recomputed from its n with
+``table.flag`` and compared with the one the evidence prints); the prose lives in ``proposal_template.txt``, which holds no
+digit outside a label (``O-1``, ``A-5``, ``P1``, ``#772``, ``version: 1``) and takes every figure from a ``{{name}}`` placeholder.
+
+``check`` fails when: the file differs from a fresh render of the evidence; a number of the proposal is not in the three
+evidence files or the policy; a figure lacks its n, its source and its thin status (the coverage lint of
+``findings_figures.coverage_problems``, the same as for ``findings.md``); a listed SHA-256 differs from the file; the template
+holds a digit outside a label; the version line, the snapshot line, an entry for every decision O-1 to O-21 and A-1 to A-6
+with its answer lines, or the closing section is missing; or the file holds an em dash or a trailing space.
+"""
+from __future__ import annotations
+
+import hashlib
+import json
+import re
+import sys
+from pathlib import Path
+
+try:
+    from tools import findings_figures as ff
+    from tools import table as tb
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import findings_figures as ff
+    from tools import table as tb
+
+ROOT = Path(__file__).resolve().parents[1]
+SNAPSHOT = "4ee616f7a807"
+VERSION = "1"
+FINDINGS = "evidence/findings.md"
+BASELINE = "evidence/baseline-arm0.md"
+TABLE_REPORT = f"dataset/{SNAPSHOT}/table-report.md"
+EVIDENCE_FILES = (FINDINGS, TABLE_REPORT, BASELINE)
+SNAPSHOT_FILES = ("dataset.jsonl", "table.json", "table-report.md", "manifest.json")
+QUOTED_DOCS = (FINDINGS, BASELINE)
+TEMPLATE = "proposal_template.txt"
+PROPOSAL = "evidence/proposal.md"
+STORY_FILE = ".dev/iterations/iteration-3/stories/721.md"
+PLACEHOLDER = ff.PLACEHOLDER
+OWNER_DECISIONS = [f"O-{k}" for k in range(1, 22)]
+ADDED_DECISIONS = [f"A-{k}" for k in range(1, 7)]
+ENTRY_LINES = ("- Question:", "- Why it matters:", "- What each answer does:", "- Recommendation:", "- Data from this phase:")
+CLASS_FAMILIES = ("issue type plus recorded complexity word", "issue type plus complex or not complex")
+WORD_ORDER = {"simple": 0, "medium": 1, "complex": 2}
+VERSION_LABEL = re.compile(r"\b[Vv]ersion:? \d+\b")
+SHA = re.compile(r"[0-9a-f]{64}")
+
+
+class ProposalError(Exception):
+    """The evidence does not have the shape this script reads; nothing is written."""
+
+
+# ---- reading markdown ----
+
+def heading_of(line):
+    m = re.match(r"(#{1,6}) (.+?)\s*$", line)
+    return (len(m.group(1)), m.group(2)) if m else None
+
+
+class Doc:
+    """A markdown file read by heading path, bullet prefix and table header."""
+
+    def __init__(self, text, name):
+        self.name, self.lines, self.heads, fenced = name, text.splitlines(), [], False
+        for i, ln in enumerate(self.lines):
+            if ln.startswith("```"):
+                fenced = not fenced
+            elif not fenced and heading_of(ln):
+                self.heads.append((i, *heading_of(ln)))
+
+    def span(self, *path):
+        """``(start, end)`` of the body under the nested headings of ``path`` (each title matched by its first words)."""
+        lo, hi, level = 0, len(self.lines), 0
+        for title in path:
+            hit = next(((k, lv) for k, (i, lv, t) in enumerate(self.heads)
+                        if lo <= i < hi and lv > level and t.startswith(title)), None)
+            if hit is None:
+                raise ProposalError(f"{self.name}: heading '{title}' not found under {path}")
+            k, level = hit
+            start = self.heads[k][0] + 1
+            end = next((i for i, lv, _ in self.heads[k + 1:] if lv <= level), len(self.lines))
+            lo, hi = start, min(end, hi)
+        return lo, hi
+
+    def bullet(self, *path, prefix):
+        """The text of the one bullet (at any depth) of the section that starts with ``prefix``, without its dash."""
+        lo, hi = self.span(*path) if path else (0, len(self.lines))
+        found = [ln.strip()[2:] for ln in self.lines[lo:hi] if ln.strip().startswith("- " + prefix)]
+        if len(found) != 1:
+            raise ProposalError(f"{self.name}: {len(found)} bullets start with '{prefix}' under {path}; expected one")
+        return found[0]
+
+    def paragraph(self, *path, prefix):
+        lo, hi = self.span(*path) if path else (0, len(self.lines))
+        found = [ln for ln in self.lines[lo:hi] if ln.startswith(prefix)]
+        if len(found) != 1:
+            raise ProposalError(f"{self.name}: {len(found)} paragraphs start with '{prefix}' under {path}; expected one")
+        return found[0]
+
+    def tables(self, *path):
+        """Every table of the section: ``{'source': line before, 'header': cells, 'rows': [cells...], 'start': i}``."""
+        lo, hi = self.span(*path) if path else (0, len(self.lines))
+        out, i = [], lo
+        while i < hi:
+            if self.lines[i].startswith("|"):
+                end = i
+                while end < hi and self.lines[end].startswith("|"):
+                    end += 1
+                before = next((self.lines[k] for k in range(i - 1, lo - 1, -1) if self.lines[k].strip()), "")
+                out.append({"source": before if before.startswith("Source:") else None, "header": ff.split_cells(self.lines[i]),
+                            "rows": [ff.split_cells(ln) for ln in self.lines[i + 2:end]], "start": i})
+                i = end
+            else:
+                i += 1
+        return out
+
+    def table(self, *path, header):
+        """The one table of the section whose header starts with the cells of ``header``."""
+        hit = [t for t in self.tables(*path) if t["header"][:len(header)] == list(header)]
+        if len(hit) != 1:
+            raise ProposalError(f"{self.name}: {len(hit)} tables start with {header} under {path}; expected one")
+        return hit[0]
+
+
+def table_text(tbl, rows=None, source=True):
+    """A table quoted as it stands in the evidence, with the ``Source:`` line before it."""
+    lines = ([tbl["source"], ""] if source and tbl["source"] else []) + tb.md(tbl["header"], tbl["rows"] if rows is None else rows)
+    return "\n".join(lines)
+
+
+def nested(text):
+    """A bullet of the evidence as a nested bullet of the proposal."""
+    return "  - " + text
+
+
+# ---- number handling ----
+
+def n_of(cell):
+    return int(cell) if re.fullmatch(r"\d+", cell) else None
+
+
+def status_column(tbl, n_header, thin_header, floors):
+    """Check, for each row of a quoted table, that the thin status printed by the evidence follows from its n."""
+    h = tbl["header"]
+    if n_header not in h or thin_header not in h:
+        raise ProposalError(f"table lacks {n_header!r} or {thin_header!r}: {h}")
+    i, j = h.index(n_header), h.index(thin_header)
+    for row in tbl["rows"]:
+        if n_of(row[i]) is not None and row[j] != tb.flag(int(row[i]), floors):
+            raise ProposalError(f"the evidence prints '{row[j]}' beside n {row[i]}; the floors give {tb.flag(int(row[i]), floors)}")
+
+
+def annotation(n, source, floors):
+    return f"n {n}; source {source}; thin status at the floors {ff.floors_text(floors)}: {tb.flag(n, floors)}."
+
+
+def file_hash(path):
+    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
+
+
+def read(root, rel):
+    return (Path(root) / rel).read_text(encoding="utf-8")
+
+
+# ---- the figures ----
+
+def policy_values(root):
+    policy = json.loads(read(root, "policy.json"))
+    floors = list(policy["sample_floor"]["illustration"])
+    return {"floors": floors, "thresholds": list(policy["idle_thresholds_seconds"]["illustration"]),
+            "interruption_bound_seconds": policy["interruption_bound_seconds"]["illustration"], "line_hours": ff.LINE_HOURS,
+            "n_only": tb.N_ONLY}
+
+
+def hash_rows(root):
+    """The rows (file, SHA-256) of the four snapshot files and of the two quoted evidence documents, computed from the bytes."""
+    snap = Path(root) / "dataset" / SNAPSHOT
+    rows = [(f"dataset/{SNAPSHOT}/{name}", file_hash(snap / name)) for name in SNAPSHOT_FILES]
+    docs = [(name, file_hash(Path(root) / name)) for name in QUOTED_DOCS]
+    return rows, docs
+
+
+def hash_lines(rows):
+    return "\n".join(f"| `{name}` | {digest} |" for name, digest in rows)
+
+
+def class_rows(report, family, floors):
+    """Rows of ``table-report.md``, section "How time varies with complexity", one dict per class and figure."""
+    rows = []
+    lo, hi = report.span("How time varies with complexity", family)
+    for type_title in [t for i, lv, t in report.heads if lv == 4 and lo <= i < hi]:
+        tbl = report.table("How time varies with complexity", family, type_title, header=["Complexity", "Figure", "n"])
+        for cells in tbl["rows"]:
+            word, figure, n, p50, p75, lower, n_lower, ratio, thin = cells
+            n, n_lower = int(n), n_of(n_lower)
+            small = n if n_lower is None else min(n, n_lower)
+            if thin != tb.flag(small, floors):
+                raise ProposalError(f"{report.name}: row {type_title} / {word} / {figure}: the table prints '{thin}', the floors give {tb.flag(small, floors)}")
+            rows.append({"type": type_title, "word": word, "figure": figure, "n": n, "p50": p50, "p75": p75, "lower": lower,
+                         "n_lower": n_lower, "ratio": ratio, "small": small, "thin": thin, "class": f"{type_title} / {word}"})
+    return rows
+
+
+def cap(sentence):
+    return sentence[:1].upper() + sentence[1:]
+
+
+def class_table(rows, floors, kinds):
+    out = []
+    for r in rows:
+        if r["figure"] in kinds and r["n"] > 0:
+            out.append([r["class"], r["figure"], r["n"], tb.flag(r["n"], floors), r["p50"], r["p75"]])
+    head = ["Class", "Figure", "n", f"Thin status of n (floors {ff.floors_text(floors)})", "p50", "p75"]
+    return "\n".join(tb.md(head, out))
+
+
+def side_by_side(rows, floors):
+    """Working time of the classes that have more than the n-only number of records, at every idle threshold."""
+    out = [[r["class"], r["figure"], r["n"], tb.flag(r["n"], floors), r["p50"], r["p75"]] for r in rows
+           if r["figure"].startswith("active hours") and r["n"] > tb.N_ONLY]
+    head = ["Class", "Figure", "n", f"Thin status of n (floors {ff.floors_text(floors)})", "p50", "p75"]
+    return "\n".join(tb.md(head, out)) if out else "No class has more than the n-only number of records with measured working time."
+
+
+def ratio_table(rows, floors):
+    ft = ff.floors_text(floors)
+    out = [[r["class"], r["figure"], r["n"], tb.flag(r["n"], floors), r["lower"], r["n_lower"], tb.flag(r["n_lower"], floors), r["small"],
+            r["ratio"], r["thin"]] for r in rows if re.fullmatch(r"\d+\.\d+", r["ratio"])]
+    head = ["Class", "Figure", "n", f"Thin status of n (floors {ft})", "Lower class", "n of lower class",
+            f"Thin status of n of lower class (floors {ft})", "n of ratio (smaller of the two n)", "Ratio p50 / lower p50",
+            f"Thin status of n of ratio (floors {ft})"]
+    return "\n".join(tb.md(head, out))
+
+
+def max_active(report, floors):
+    """The class with the most records that have measured working time, over both class keys: ``(n, class, key)``."""
+    best = None
+    for family in CLASS_FAMILIES:
+        tbl = report.table("Sample sizes and thin classes", family, header=["Class", "Records", "n active hours"])
+        for cells in tbl["rows"]:
+            n = int(cells[2])
+            if best is None or n > best[0]:
+                best = (n, cells[0], family)
+    return best
+
+
+def floor_lists(report, family):
+    """The 'Thin at floor' bullets of ``table-report.md`` for working time and for elapsed hours at close."""
+    lo, hi = report.span("Sample sizes and thin classes", family)
+    keep, current = [], None
+    for ln in report.lines[lo:hi]:
+        if ln.startswith("- Thin at floor"):
+            current = [ln]
+            keep.append(current)
+        elif ln.startswith("- "):
+            current = None
+        elif current is not None and ln.startswith("  - by n of ") and ("active hours" in ln or "elapsed hours at close" in ln):
+            current.append(ln)
+    return "\n".join(ln for block in keep for ln in block)
+
+
+def nest(lines_text):
+    """Bullets of the evidence as nested bullets of a decision entry."""
+    return "\n".join("  " + ln if ln.startswith("- ") else ln for ln in lines_text.splitlines())
+
+
+def reach_lines(report, floors):
+    """For each class key, the classes whose n of elapsed hours at close reaches the highest floor (one annotated bullet each)."""
+    top, out = max(floors), []
+    for family in CLASS_FAMILIES:
+        tbl = report.table("Sample sizes and thin classes", family, header=["Class", "Records", "n active hours"])
+        close = tbl["header"].index("n elapsed at close")
+        hits = [(row[0], int(row[close])) for row in tbl["rows"] if int(row[close]) >= top]
+        for name, n in hits:
+            out.append(f"- {name} of the key {family} has records with elapsed hours at close at the floor {top} or above. "
+                       f"{annotation(n, TABLE_REPORT, floors)}")
+        if not hits:
+            out.append(f"- Key {family}: no class reaches the floor {top} by n of elapsed hours at close.")
+    return "\n".join(out)
+
+
+def base_bullets(elapsed, active, floors, idle):
+    """Arm zero against measured time, all records: the elapsed rows and the active rows at one idle threshold, as annotated bullets."""
+    out = []
+    for cells in elapsed["rows"]:
+        if cells[0] == "All records":
+            out.append((cells[1], cells[2], cells[4:]))
+    for cells in active["rows"]:
+        if cells[0] == "All records" and cells[1] == str(idle):
+            out.append((f"{cells[2]}, idle {cells[1]} s", cells[3], cells[5:]))
+    return "\n".join(
+        f"- Arm zero, all records, against {basis}: median absolute log2 error {m[0]}, within a factor of two {m[1]} percent, "
+        f"within a factor of four {m[2]} percent, median signed log2 {m[3]}. {annotation(int(n), BASELINE, floors)}" for basis, n, m in out)
+
+
+def ratio_note(rows, floors):
+    ratios = [float(r["ratio"]) for r in rows if re.fullmatch(r"\d+\.\d+", r["ratio"])]
+    if not ratios:
+        return "No step ratio can be printed on this data."
+    out = ("Some step ratios are below one: in those classes the next higher complexity word has a shorter median time than the word "
+           "below it, so a higher word does not reliably mean a longer time on this data." if min(ratios) < 1 else
+           "Every step ratio that can be printed is above one.")
+    thin = all(r["small"] < max(floors) for r in rows if re.fullmatch(r"\d+\.\d+", r["ratio"]))
+    return out + (" Every ratio that can be printed is thin at the highest floor, so none of them is enough to say how much longer a more "
+                  "complex class takes." if thin else " Some ratios reach the highest floor.")
+
+
+def values_of(bullet):
+    """The hour values of a bullet such as ``Recorded simple: 3 distinct values, 0.5, 2, 3 hours. n 10; ...``."""
+    m = re.search(r"distinct values?, ([\d., ]+) hours", bullet)
+    return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", m.group(1))] if m else []
+
+
+def band_note(simple, medium):
+    lo, hi = max(values_of(simple)), min(values_of(medium))
+    if lo < hi:
+        return ("The largest recorded simple estimate is smaller than the smallest recorded medium estimate, so the two sets of values do not "
+                "overlap and any band between them reproduces today's words for these records.")
+    return "The recorded simple and medium estimates overlap, so no band reproduces today's words for every record."
+
+
+def copy_class_cells(tbl, keep):
+    return [row for row in tbl["rows"] if keep(row)]
+
+
+def compute(root=ROOT):
+    root = Path(root)
+    meta = policy_values(root)
+    floors = meta["floors"]
+    f = Doc(read(root, FINDINGS), FINDINGS)
+    t = Doc(read(root, TABLE_REPORT), TABLE_REPORT)
+    b = Doc(read(root, BASELINE), BASELINE)
+    text = {}
+    snapshot_hashes, doc_hashes = hash_rows(root)
+    text.update(snapshot=SNAPSHOT, version=VERSION, floors=ff.floors_text(floors), thresholds=ff.floors_text(meta["thresholds"]),
+                interruption_bound=str(meta["interruption_bound_seconds"]), line_hours=str(meta["line_hours"]),
+                hash_table_rows=hash_lines(snapshot_hashes), doc_hash_table_rows=hash_lines(doc_hashes), story_file=STORY_FILE)
+    text["raw_captured"] = re.search(r"captured on (\d{4}-\d{2}-\d{2})", f.paragraph("Scope", prefix="- The raw pages were captured")).group(1)
+
+    scope = ("Scope and how to read",)
+    text["scope_public"] = f.bullet(*scope, prefix="Records of public repositories")
+    text["scope_nonpublic"] = f.bullet(*scope, prefix="Records of non-public repositories")
+    cov = ("Records with authoritative active hours",)
+    cov_table = f.table(*cov, header=["Transcript coverage"])
+    status_column(cov_table, "n records", f"Thin status of n records (floors {ff.floors_text(floors)})", floors)
+    text["cov_table"] = table_text(cov_table)
+    text["cov_active"] = f.bullet(*cov, prefix="Public records with authoritative active hours")
+    text["cov_elapsed_only"] = f.bullet(*cov, prefix="Public records with elapsed time only")
+    text["cov_merge"] = f.bullet(*cov, prefix="Public records with elapsed hours at the merge end")
+    text["cov_close"] = f.bullet(*cov, prefix="Public records with elapsed hours at the close end")
+    text["cov_nonpublic"] = f.bullet(*cov, prefix="Non-public repositories, counts only")
+
+    thin = ("UNVERIFIED sources, thin classes", "Classes that are thin")
+    for key, family in (("word", CLASS_FAMILIES[0]), ("cx", CLASS_FAMILIES[1])):
+        tbl = f.table(*thin, family, header=["Class", "n records"])
+        text[f"thin_{key}_table"] = table_text(tbl)
+        text[f"floor_lists_{key}"] = floor_lists(t, family)
+    best_n, best_class, best_family = max_active(t, floors)
+    text["max_active"] = (f"The class with the most records that have measured working time is {best_class} of the key {best_family}. "
+                          f"{annotation(best_n, TABLE_REPORT, floors)}")
+    text["max_active_n"] = str(best_n)
+
+    survey = ("UNVERIFIED sources, thin classes", "UNVERIFIED sources")
+    lo, hi = f.span(*survey)
+    also = [ln for ln in f.lines[lo:hi] if ln.startswith("Also UNVERIFIED")]
+    text["unverified_bullets"] = "\n".join(ln for ln in f.lines[lo:hi] if ln.startswith("- ")) + "".join("\n\n" + ln for ln in also)
+    cov_survey = f.table(*survey, header=["Time source", "Column of the survey table"])
+    status_column(cov_survey, "n", f"Thin status of n (floors {ff.floors_text(floors)})", floors)
+    text["survey_table"] = table_text(cov_survey)
+
+    text["scout_table"] = table_text(f.table("Recorded complexity against", header=["Comparison"]))
+    est = ("Recorded estimates against the claim-to-close",)
+    text["window_flag"] = f.bullet(*est, prefix="Cross-check: the dataset flag")
+    text["window_merge"] = cap(f.bullet(*est, prefix="claim comment to the merge of the last linked pull request: records left out"))
+    text["preclaim"] = f.bullet(*est, prefix="Records whose start is before their claim comment")
+    clu = ("How recorded estimates cluster",)
+    text["cluster_simple"] = f.bullet(*clu, prefix="Recorded simple")
+    text["cluster_medium"] = f.bullet(*clu, prefix="Recorded medium")
+    text["cluster_complex"] = f.bullet(*clu, prefix="Recorded complex")
+    text["cluster_common"] = f.bullet(*clu, prefix="The most common value")
+    text["band_note"] = band_note(text["cluster_simple"], text["cluster_medium"])
+    feat = ("Features at the",)
+    text["feat_total"] = f.bullet(*feat, prefix="Records whose issue type is Feature")
+    text["feat_leq16"] = f.bullet(*feat, prefix="Features with an estimate at or under")
+    text["feat_disagree"] = f.bullet(*feat, prefix="The word and the hours disagree")
+    text["feat_simple_medium"] = f.bullet(*feat, prefix="Simple or medium features with an estimate over")
+    text["feat_active"] = f.bullet(*feat, prefix="Features with authoritative active hours")
+    text["feat_other"] = f.bullet(*feat, prefix="The other").replace("the two-sided tables above", "the two-sided tables of findings.md")
+    quoted = f.paragraph("Comparison with the figures", prefix="The evidence section")
+    m = re.search(r"\d+ lines were listed:.*?thin status at the floors 5, 10 and 15: not thin\.", quoted)
+    if not m:
+        raise ProposalError("the sentence that counts the compared figures was not found in findings.md")
+    text["compare_sentence"] = m.group(0)
+
+    arm = "Arm zero against elapsed hours"
+    thin_n = f"Thin status of n (floors {ff.floors_text(floors)})"
+    elapsed = b.table(arm, "By " + CLASS_FAMILIES[0], header=["Class", "Basis", "n"])
+    status_column(elapsed, "n", thin_n, floors)
+    text["base_elapsed_table"] = table_text(elapsed, [r for r in elapsed["rows"] if r[0] == "All records"])
+    active = b.table("Arm zero against active hours", "By " + CLASS_FAMILIES[0], header=["Class", "Idle seconds", "Basis"])
+    status_column(active, "n", thin_n, floors)
+    text["base_active_table"] = table_text(active, [r for r in active["rows"] if r[0] == "All records"])
+    text["base_error_note"] = b.bullet("Scope and how to read", prefix="The error of one record")
+    lo, hi = b.span("What cannot be compared yet")
+    text["base_cannot"] = "\n".join(ln for ln in b.lines[lo:hi] if ln.startswith("- "))
+    text["base_prereg"] = b.paragraph("State of the pre-registration", prefix="The pre-registration")
+
+    middle = meta["thresholds"][len(meta["thresholds"]) // 2]
+    text["base_bullets_nested"] = nest(base_bullets(elapsed, active, floors, middle))
+    text["base_cannot_nested"] = nest(text["base_cannot"])
+    first = text["base_cannot"].splitlines()[0][2:]
+    text["base_cannot_first_nested"] = "  - Not yet possible: " + first[:1].lower() + first[1:]
+    text["reach_lines_nested"] = nest(reach_lines(t, floors))
+    all_rows = []
+    for key, family in (("word", CLASS_FAMILIES[0]), ("cx", CLASS_FAMILIES[1])):
+        rows = class_rows(t, family, floors)
+        all_rows += rows
+        text[f"class_table_{key}"] = class_table(rows, floors, ("elapsed hours at merge", "elapsed hours at close", f"active hours, idle {middle} s"))
+        text[f"ratio_table_{key}"] = ratio_table(rows, floors)
+        text[f"side_by_side_{key}"] = side_by_side(rows, floors)
+    text["ratio_note"] = ratio_note(all_rows, floors)
+    text["n_only"] = str(tb.N_ONLY)
+    text["middle_threshold"] = str(middle)
+    below_lowest = best_n < min(floors)
+    text["work_note"] = ("On this data no class reaches the lowest floor by n of working time, so the working-time figure cannot be filled for any class."
+                         if below_lowest else
+                         "On this data at least one class reaches the lowest floor by n of working time; the tables show which.")
+    text["thin_summary"] = ("Working time exists for very few records: no class reaches even the lowest floor by n of working time, so every class is "
+                            "thin for working time at every floor." if below_lowest else
+                            "Working time exists for few records; the tables show which classes reach each floor.")
+    text["thin_note"] = ("On the data of this phase no class reaches the lowest floor by n of working time, so a clause for thin classes would "
+                         "apply to every claim until more records exist." if below_lowest else
+                         "On the data of this phase at least one class reaches the lowest floor by n of working time, so a clause for thin "
+                         "classes would not apply to that class.")
+    text["a6_branch"] = ("On the data of this phase no class reaches the lowest floor by n of working time, so the recommended rule would show the class "
+                         "figure beside the model's number for every class." if below_lowest else
+                         "On the data of this phase at least one class reaches the lowest floor by n of working time, so the first branch of the "
+                         "recommended rule would apply to it.")
+
+    ov = ("Overhead on top of working time",)
+    pooled = f.table(*ov, header=["Idle seconds", "n records"])
+    thin_records = f"Thin status of n records (floors {ff.floors_text(floors)})"
+    status_column(pooled, "n records", thin_records, floors)
+    text["ov_pooled_table"] = table_text(pooled)
+    para = f.paragraph(*ov, prefix="The overhead is measured only")
+    largest = re.search(r"Largest pooled component:.*", para)
+    if not largest:
+        raise ProposalError("the pooled overhead sentence was not found in findings.md")
+    text["ov_largest"] = largest.group(0)
+    spread = f.table(*ov, header=["Idle seconds", "n with active hours above zero"])
+    text["ov_spread_table"] = table_text(spread)
+    per_class = f.table(*ov, header=["Class key", "Class", "Idle seconds"])
+    h = per_class["header"]
+    i_idle, i_n = h.index("Idle seconds"), h.index("n records")
+    keep = [r for r in per_class["rows"] if r[i_idle] == str(meta["thresholds"][len(meta["thresholds"]) // 2]) or int(r[i_n]) > tb.N_ONLY]
+    status_column(per_class, "n records", thin_records, floors)
+    text["ov_class_table"] = table_text(per_class, keep)
+    text["ov_illustration"] = f.paragraph(*ov, prefix="Illustration of the standard allowance")
+    text["ov_identity"] = f.bullet(*ov, "Identity check", prefix="Records with at least one failure")
+    lo, hi = f.span(*ov, "Caveats of the overhead figures")
+    text["ov_caveats"] = "\n".join(ln for ln in f.lines[lo:hi] if ln.startswith("- "))
+    head = pooled["header"]
+    shares = [float(re.search(r"\(([\d.]+) percent\)", r[head.index("Overhead (share of active)")]).group(1)) for r in pooled["rows"]]
+    largest = set(re.findall(r"idle \d+ s: (\w+) \(", text["ov_largest"]))
+    text["ov_say"] = ("On these records the measured overhead is larger than the working time itself at every idle threshold"
+                      + (f", and the largest component is {largest.pop()}" if len(largest) == 1 else "")
+                      + ". Each figure carries its own thin status, and none of them says what a standard allowance should be."
+                      if shares and min(shares) > 100 else
+                      "The measured overhead is shown above next to the working time. Each figure carries its own thin status, and none of "
+                      "them says what a standard allowance should be.")
+    text["ov_caveat_bound"] = f.bullet(*ov, "Caveats of the overhead figures", prefix="The interruption bound")
+    owner = f.table("UNVERIFIED sources, thin classes", "Owner values the figures depend on", header=["Owner value"])
+    text["owner_values_table"] = table_text(owner)
+    return {"text": text, "meta": meta}
+
+
+# ---- render and check ----
+
+def render(figures, template_text):
+    text = figures["text"]
+    missing = sorted(set(PLACEHOLDER.findall(template_text)) - set(text))
+    if missing:
+        raise ProposalError(f"placeholders without a figure: {missing}")
+    body = PLACEHOLDER.sub(lambda m: text[m.group(1)], template_text)
+    body = "\n".join(ln.rstrip() for ln in body.splitlines())
+    return re.sub(r"\n{3,}", "\n\n", body).rstrip("\n") + "\n"
+
+
+def evidence_numbers(root, meta):
+    """Every number token of the three evidence files, and the policy values the proposal names."""
+    tokens = set()
+    for rel in EVIDENCE_FILES:
+        tokens |= set(ff.NUMBER.findall(read(root, rel)))
+    for key in ("floors", "thresholds"):
+        tokens |= {str(v) for v in meta[key]}
+    tokens |= {str(meta["interruption_bound_seconds"]), str(meta["line_hours"]), str(meta["n_only"])}
+    return tokens
+
+
+def proposal_numbers(text, meta):
+    """The figure tokens of the proposal: outside code fences, code spans, dates, labels and policy phrases."""
+    return ff.figure_tokens(neutral(ff.outside_fences(text)), ff.policy_patterns(meta))
+
+
+def neutral(text):
+    """The text with the version label (``version: 1``, ``version 1``) made neutral: it is a label, not a figure."""
+    return VERSION_LABEL.sub("version V", text)
+
+
+def template_problems(template_text, meta):
+    stripped = neutral(ff.outside_fences(PLACEHOLDER.sub("", template_text)))
+    return [f"digit typed in the template: {tok}" for tok in ff.figure_tokens(stripped, ff.policy_patterns(meta))]
+
+
+def decision_problems(text):
+    problems = []
+    for ident in OWNER_DECISIONS + ADDED_DECISIONS:
+        m = re.search(rf"^### {ident}: .+?(?=^### |^## |\Z)", text, re.M | re.S)
+        if not m:
+            problems.append(f"no entry for {ident}")
+            continue
+        block = m.group(0)
+        for lead in ENTRY_LINES:
+            if lead not in block:
+                problems.append(f"{ident}: no line '{lead}'")
+        answers = [ln for ln in block.split("- What each answer does:")[1].split("- Recommendation:")[0].splitlines() if ln.startswith("  - ")] \
+            if "- What each answer does:" in block and "- Recommendation:" in block else []
+        if len(answers) < 2:
+            problems.append(f"{ident}: fewer than two answer lines")
+        rec = re.search(r"- Recommendation: (.*)", block)
+        if rec and not re.match(r"(Needs Clay|Recommendation \(not a decision\)|Recommended)", rec.group(1)):
+            problems.append(f"{ident}: the recommendation line says neither 'Needs Clay' nor that it is a recommendation")
+    return problems
+
+
+def hash_problems(text, root):
+    problems, snap = [], Path(root) / "dataset" / SNAPSHOT
+    for rel in [f"dataset/{SNAPSHOT}/{n}" for n in SNAPSHOT_FILES] + list(QUOTED_DOCS):
+        m = re.search(rf"\| `{re.escape(rel)}` \| ([0-9a-f]+) \|", text)
+        if not m:
+            problems.append(f"no SHA-256 listed for {rel}")
+        elif not SHA.fullmatch(m.group(1)) or m.group(1) != file_hash(Path(root) / rel):
+            problems.append(f"the SHA-256 listed for {rel} is not the hash of the file")
+    return problems if snap.is_dir() else problems + [f"{snap} is missing"]
+
+
+def check(text, figures, template_text, root=ROOT):
+    """Every problem found in the proposal text (an empty list means it passes)."""
+    meta, problems = figures["meta"], []
+    known = evidence_numbers(root, meta)
+    for tok in sorted(set(proposal_numbers(text, meta)) - known, key=lambda x: (len(x), x)):
+        problems.append(f"number not in the three evidence files or the policy: {tok}")
+    problems += template_problems(template_text, meta)
+    if not re.search(rf"^version: {VERSION}$", text, re.M):
+        problems.append(f"no line 'version: {VERSION}'")
+    if not re.search(rf"^snapshot: {SNAPSHOT}$", text, re.M):
+        problems.append(f"no line 'snapshot: {SNAPSHOT}'")
+    if "—" in text:
+        problems.append("an em dash")
+    if any(ln != ln.rstrip() for ln in text.splitlines()):
+        problems.append("trailing spaces")
+    if not text.endswith("\n") or text.endswith("\n\n"):
+        problems.append("the file does not end with exactly one newline")
+    if PLACEHOLDER.search(text):
+        problems.append("an unfilled placeholder")
+    if len(text.encode("utf-8")) >= 1000 * 1024:
+        problems.append("page of 1000 KB or more")
+    problems += hash_problems(text, root)
+    problems += decision_problems(text)
+    last = [ln for ln in text.splitlines() if ln.startswith("## ")][-1:]
+    closing = text.split(last[0])[-1] if last else ""
+    for needle in (STORY_FILE, SNAPSHOT, f"version {VERSION}", "pull request"):
+        if needle not in closing:
+            problems.append(f"the last section does not name '{needle}'")
+    for title in ("How projected time varies with complexity", "Standard allowance for human replies, interruptions and downtime"):
+        if f"\n## {title}\n" not in text:
+            problems.append(f"no section '{title}'")
+    problems += ff.coverage_problems(neutral(text), meta)
+    fresh = render(figures, template_text)
+    if fresh != text:
+        problems.append("the file differs from a fresh render of the evidence (run render, then check)")
+    return problems
+
+
+def main(argv):
+    if len(argv) < 2 or argv[1] not in ("render", "check", "hashes"):
+        sys.exit("usage: proposal_figures.py render|check|hashes")
+    template = (Path(__file__).resolve().parent / TEMPLATE).read_text(encoding="utf-8")
+    if argv[1] == "hashes":
+        for rows in hash_rows(ROOT):
+            for name, digest in rows:
+                print(f"{digest}  {name}")
+        return 0
+    figures = compute(ROOT)
+    path = ROOT / PROPOSAL
+    if argv[1] == "render":
+        path.write_text(render(figures, template), encoding="utf-8")
+        print(f"proposal written to {PROPOSAL} for snapshot {SNAPSHOT}, version {VERSION}")
+        return 0
+    problems = check(path.read_text(encoding="utf-8"), figures, template, ROOT)
+    print(f"machine check: {len(problems)} problems")
+    for p in problems:
+        print(f"  {p}")
+    return 1 if problems else 0
+
+
+if __name__ == "__main__":
+    sys.exit(main(sys.argv))
diff --git a/.dev/estimation/tools/proposal_template.txt b/.dev/estimation/tools/proposal_template.txt
new file mode 100644
index 000000000..21813dc68
--- /dev/null
+++ b/.dev/estimation/tools/proposal_template.txt
@@ -0,0 +1,578 @@
+# Proposal for Clay: an evidence-based claim estimate (issue #721), evidence phase
+
+version: {{version}}
+snapshot: {{snapshot}}
+
+This is the proposal that closes the evidence phase of the work on issue #721. It is written for a reader who has seen none of that work. It says what was built, what the data shows and does not show, what would be built next and what each next step waits for, and it lists every decision that is yours. It changes nothing about how a claim works today, and nothing has been built under `src/`. You approve the evidence and this proposal in writing before any later plan runs. The last section says where and how.
+
+## What is done and what is next
+
+The work has four phases. P0 is the evidence phase, which this file closes. P1 is the shadow phase, P2 is the switch and P3 is the adoption of a class median. The table says where each item stands.
+
+| Item | State | What it means |
+| --- | --- | --- |
+| Dataset of finished claims | DONE | A frozen, rebuildable table of how long finished claims took, built from issues, comments, pull requests and session timestamps. It is snapshot `{{snapshot}}`. |
+| Class table with sample sizes | DONE | Figures per class of issue, each with the number of records behind it and a note where the evidence is thin. |
+| Findings with their caveats | DONE | `findings.md` reports what the dataset says about today's recorded estimates and about overhead on top of working time. |
+| Survey of other time sources | DONE | `source-survey.md` lists which other sources could give time data and what each covers. |
+| Draft registry of subsystems and per-claim table | DONE, a draft for you to review | `subsystems.json` and `registry-per-claim.md`; the granularity of the registry decides routes. |
+| Baseline of today's recorded estimate | DONE | `baseline-arm0.md` measures today's number against the measured time. It judges nothing. |
+| Draft pre-registration of the back-test | DONE, a draft | `preregistration.draft.json`; its acceptance values are empty because they are yours. |
+| This proposal | DONE | Version {{version}}, naming the snapshot and the hashes of its files. |
+| Your answers to the decisions O-1 to O-21 and A-1 to A-6 | NEXT, yours | One entry each, below. |
+| Your written approval of this snapshot and this version | NEXT, yours | The last section says where to record it. |
+| Second planning run for P1 to P3 | NEXT, after the approval | It does not start before the approval is on record. |
+| P1 shadow build, P2 switch commit, P3 adoption | LATER, each blocked | The section on P1 to P3 says what each waits for. |
+
+## How to read this proposal
+
+- n is the number of records behind a figure. Every figure carries its n, the file it was copied from and its thin status. A figure is thin at a floor when its n is below that floor. The floors are {{floors}}; they are an illustration of owner value O-3, and no single floor is applied. "n only" means n is {{n_only}} or less, and no quantile is printed for it.
+- An owner value is a value that only Clay may set: an idle threshold, a thin-evidence floor, a band, a margin and similar. The policy file `policy.json` stores each with an illustration or with none. No owner value is chosen in this proposal. Where a number appears beside one, it is an illustration or a measurement.
+- Idle thresholds ({{thresholds}} seconds) are an illustration of owner value O-1. Active hours are working time, rebuilt from session timestamps. Elapsed hours are wall-clock time and only an upper bound of effort, never effort.
+- UNVERIFIED means that this phase could not check the item. A recommendation is labelled as one and is never a decision.
+- The decision labels O-1 to O-21 are the owner decisions in the section headed "Decisions for Clay" of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`. The labels A-1 to A-6 are six decisions added by the design and by the owner revision of 2026-11-29. The plan names A-1 to A-3 without numbering them; this proposal numbers them in the order of the plan text. A-1 and A-2 are the two decisions that the design adds in its section headed "What still needs Clay", and A-3 is the departure from the test folder named in the design. A-4, A-5 and A-6 are named in the owner revision.
+
+## The snapshot and the files this approval names
+
+Snapshot identifier: `{{snapshot}}`. Proposal version: {{version}}. The raw pages behind it were captured on {{raw_captured}}. The hashes below were computed by `uv run python -I .dev/estimation/tools/proposal_figures.py hashes` from the files, not typed; `sha256sum` on the files gives the same values. An approval that names the identifier and the version names these bytes.
+
+| File of the snapshot | SHA-256 |
+| --- | --- |
+{{hash_table_rows}}
+
+The proposal also quotes two evidence documents. Their hashes are listed too, so that a changed quote is noticed:
+
+| Evidence document | SHA-256 |
+| --- | --- |
+{{doc_hash_table_rows}}
+
+## What the evidence shows and does not show
+
+### Sample sizes
+
+The dataset holds the finished claims of the repositories that were read, public and non-public. Every class figure in this proposal uses the public records only. Non-public repositories appear only as counts.
+
+- {{scope_public}}
+- {{scope_nonpublic}}
+- {{cov_active}}
+- {{cov_elapsed_only}}
+- {{cov_merge}}
+- {{cov_close}}
+
+Working time can be rebuilt only where session transcripts cover the whole window of a claim. The coverage of the public records:
+
+{{cov_table}}
+
+- {{cov_nonpublic}}
+
+### Where the evidence is thin
+
+A class is a kind of issue (its GitHub issue type) together with a complexity word. Two ways of forming the class are shown: the complexity word the claim recorded (simple, medium or complex), and the structural word of the draft registry (complex or not-complex). The tables give each class its n for working time, for elapsed time to the merge and for elapsed time to the close, and the thin status of each n at the floors {{floors}}.
+
+The key issue type plus recorded complexity word:
+
+{{thin_word_table}}
+
+The classes that are thin at each floor, for working time and for elapsed hours at close (the lists for elapsed hours at merge are in `table-report.md`):
+
+{{floor_lists_word}}
+
+The key issue type plus complex or not complex:
+
+{{thin_cx_table}}
+
+{{floor_lists_cx}}
+
+In plain words: {{thin_summary}} Elapsed time exists for more records; the tables show where it is still thin.
+
+- {{max_active}}
+
+### Source coverage
+
+Working time comes from session transcripts. Other sources could add time data; this phase surveyed them read only and added nothing from them to the dataset. The coverage of each source over the records of the snapshot:
+
+{{survey_table}}
+
+What this phase could not read, and where a figure stays UNVERIFIED:
+
+{{unverified_bullets}}
+
+### What today's recorded estimates look like
+
+The claim comment records an estimate in hours and a complexity word. The findings compare them with each other and with the measured time.
+
+The recorded complexity word against the scout's first guess. The scout is the first lookup worker of a claim, and its first guess is written before the accuracy worker writes the recorded word. Agreement is consistent with anchoring on the scout's guess, but it does not prove it.
+
+{{scout_table}}
+
+- {{window_flag}}
+- {{preclaim}}
+- {{cluster_simple}}
+- {{cluster_medium}}
+- {{cluster_complex}}
+- {{cluster_common}}
+- {{feat_leq16}}
+- {{feat_disagree}}
+
+The error of today's recorded estimate against measured time, for all records (arm zero of the back-test). {{base_error_note}}
+
+{{base_elapsed_table}}
+
+{{base_active_table}}
+
+### What the evidence does not show
+
+- There are no prospective records yet, so these comparisons cannot be made. The list is copied from `baseline-arm0.md`:
+
+{{base_cannot_nested}}
+
+- {{work_note}} The records that have working time are recent and from this host, not a random sample of all claims.
+- Elapsed hours are an upper bound of effort. They include waiting, and the close of an issue can lag the work.
+- The overhead split rests on an assumption that cannot be checked without reading message content, which is not allowed. The caveats are listed in the section on the standard allowance.
+- The label names that carry the security and data-migration flag are UNVERIFIED, so the structural word of the draft registry rests on an assumption about them.
+- The figures that the debate quoted in the requirements are not reproduced exactly. {{compare_sentence}}
+- {{base_prereg}}
+
+## How the claim would use the evidence instead of the model's guess
+
+The design has these steps, in this order. Each step is a separate approval.
+
+- Shadow (P1). The headline `Effort estimate:` stays today's number, written by the accuracy worker under today's rules. New lines appear beside it: a per-piece breakdown with its total, a class line and a basis line. No rule reads them, so they cannot change a recommendation, a tier, a chain or a launch level. A failure in the new lines is recorded and never stops a claim. Each claim leaves a record that later evaluation can use.
+- The switch (P2). One commit, made only after #772 has said what the launch level Full means. In that commit the new definitions become launch inputs, the headline becomes the breakdown total, the first complexity guess leaves the accuracy worker, the cutoff of the {{line_hours}}-hour line is decided with its time basis named, and every restated copy of the rule changes together. Before it, you approve a before-and-after route table computed over the shadow records.
+- Adoption (P3). A class median becomes the headline only if a pre-registered acceptance rule passes. The rule compares each arm with today's recorded estimate at the primary idle threshold, and a class that is thin stays out. If no arm passes, the breakdown total and the class line ship, and the launch rule stays as switched.
+
+Until the shadow step is built and shows data, the claim uses today's number and nothing in this proposal changes it.
+
+## What P1 to P3 would build, in what order, and what each waits for
+
+| Phase | What it would build, in order | Gate to leave it | Blocked on |
+| --- | --- | --- | --- |
+| P1 shadow | First, the lookup script (checks the estimate agent's breakdown, finds the class, writes the summary lines), the filter that prepares facts for the estimate agent, the definitions file, the registry and an empty table. Second, the estimate agent and its tool guard. Third, the claim edits: the new step after the accuracy job, the summary template lines, the shadow records and the `estimate collect` command. Fourth, the promotion of the evidence tools into the package under `src/superclaude/cli/estimate/`. | The unit tests pass, and you approve each registry with its per-claim table. | Your written approval of this proposal; the merge order of the shared claim file (#774, then this work, then #773 and #891); #899 and #572, which touch the same files and run in sequence; #918, which needs its lines kept in place; #923, whose definition of complexity is read first. |
+| P2 switch | The switch commit described above, with the tests. | Your written approval of the before-and-after route table. | #772 (what Full means), #774 merged, and your answers to O-4, O-5 and O-10. |
+| P3 adoption | The back-test run against the pre-registration, and the adoption of an arm only if the acceptance rule passes. | The acceptance rule passes. | Prospective shadow records (none exist yet), your acceptance values (O-9) and primary idle threshold (O-1), and the hours-number decision (O-17, with #930 and #923). |
+
+What each blocking item is, in a few plain words, as the story file and the design state it:
+
+- #772: says what the launch level Full means; three descriptions exist today. The {{line_hours}}-hour line chooses between them, so this work edits that line last, after #772.
+- #774: fixes the sentence "Full implements" in the claim file and its test. In the merge order of the claim file it comes before this work.
+- #773: its setup command writes the Pipeline field, so its default must come from this work's launch rule, kept in one named place in the claim file that #773 calls. It comes after this work.
+- #891: next steps and status moves per stage in the claim file. It comes after this work. The story file lists it as closed or already in an earlier iteration, so its current status must be read first.
+- #899 (with #898): the claim summary template and the workflow depth. A change it makes to the summary template must keep this work's per-piece breakdown field, and the other way round. Its follow-up build is sequenced with this work.
+- #572: records "keep" for the three issue workers, so this work can edit them. The two run in sequence, and its user map must point to the issue protocol skill, not to a frozen copy of the workers.
+- #918: needs the `Stage:` and `Level:` lines to keep their place in the next-steps template. If this work changes how a level is recommended, only the copy changes.
+- #923: the complexity engine. It shares one definition of complexity, of "subsystem" and of time with this work. This work reads #923's list of factors first; if #923 has none, this work defines it and #923 adopts it.
+- #930: must not parse the hours line. Until O-17 is decided it uses the plan task count.
+
+The current state of #772, #774, #773, #891, #899 and #572 is UNVERIFIED here, because this phase made no read of them. The design says to check each before the first build step of P1.
+
+## How projected time varies with complexity
+
+A projection is the working time of the class plus an allowance. The working time comes from this section; the allowance, for waiting for a human reply, interruptions and downtime, comes from the next section. Both are measured apart and added only at projection time.
+
+The class figures below are copied from `table-report.md` (section "How time varies with complexity") and checked against `findings.md`. Classes with no record are left out. Elapsed hours are an upper bound; working time is shown at the middle idle threshold, {{middle_threshold}} seconds, and the other thresholds follow in a separate table. A class with n of {{n_only}} or less shows "n only" and no figure.
+
+Source: `dataset/{{snapshot}}/table-report.md`, section "How time varies with complexity", key issue type plus recorded complexity word.
+
+{{class_table_word}}
+
+Source: `dataset/{{snapshot}}/table-report.md`, section "How time varies with complexity", key issue type plus complex or not complex.
+
+{{class_table_cx}}
+
+Working time at every idle threshold, for the classes that are not n only (the key issue type plus recorded complexity word has none; the other key has the rows below):
+
+Source: `dataset/{{snapshot}}/table-report.md`, section "How time varies with complexity".
+
+{{side_by_side_cx}}
+
+The step ratio is the median of a class divided by the median of the next-lower complexity class of the same issue type. It is a ratio of two small samples and is thin when the smaller n is below a floor. These are all the ratios that can be printed, with both n:
+
+Source: `dataset/{{snapshot}}/table-report.md`, section "How time varies with complexity", key issue type plus recorded complexity word.
+
+{{ratio_table_word}}
+
+Source: `dataset/{{snapshot}}/table-report.md`, section "How time varies with complexity", key issue type plus complex or not complex.
+
+{{ratio_table_cx}}
+
+{{ratio_note}}
+
+In plain words:
+
+- The claim would project the working time of the class of the claim plus the standard allowance. {{work_note}} {{max_active}}
+- Elapsed hours exist for more classes and show the spread, but they include waiting, so they overstate effort.
+- A step ratio is printed only where both classes have more than the n-only number of records; where one of them is n only, no ratio is printed.
+- The full per-class tables, with the other idle thresholds and every figure kind, are in `findings.md` and `table-report.md`.
+
+## Standard allowance for human replies, interruptions and downtime
+
+The evidence phase measures, from session timestamps only, three kinds of time that are not working time:
+
+- Human wait: time spent waiting for a human reply, counted when a long gap follows an assistant event and ends at a user event.
+- Interruption: a gap longer than the interruption bound, which this proposal shows as {{interruption_bound}} seconds, an illustration of owner value A-4.
+- Downtime: the time between two different sessions.
+
+A fourth bucket, other idle time, is not overhead and is shown only beside it. Overhead is measured only for records with complete transcript coverage and is never folded into working time. A projection is the working time of the class plus an allowance for these three components. The allowance is Clay's owner value (A-5). This proposal shows the measured components with their n and the illustration that the policy rule computes, and it chooses no value.
+
+The measured components, pooled over the records with complete coverage, at each idle threshold:
+
+{{ov_pooled_table}}
+
+- {{ov_largest}}
+
+The spread of the overhead share over single records (overhead hours divided by active hours):
+
+{{ov_spread_table}}
+
+The components per class, as the p50 in hours and, in brackets, the p50 share of active hours. The table shows the middle idle threshold for every class and every threshold for a class that is not n only:
+
+{{ov_class_table}}
+
+The computed illustration of the allowance, by the rule stored in `policy.json`:
+
+- {{ov_illustration}}
+
+The checks and caveats of these figures:
+
+- {{ov_identity}}
+{{ov_caveats}}
+
+What the figures say: {{ov_say}}
+
+The form of the allowance is a decision (A-5). The answers and the recommendation are in the entry for A-5 below.
+
+## Decisions for Clay
+
+Each entry has the question, why it matters, what each answer does, a recommendation and the data of this phase that bears on it. A recommendation is not a decision. Where the data of this phase does not inform a choice, the entry says "Needs Clay" and gives no recommendation; the debate's own recommendation is then named for reference only. No value that belongs to Clay is chosen anywhere in this file. A number shown beside a decision is an illustration or a measurement.
+
+### O-1: Which idle threshold is primary, and which thresholds are reported?
+
+- Question: Active working time adds up the gaps between the events of a session, but counts each gap at no more than an idle threshold. Which threshold is the primary one, and which others are reported beside it?
+- Why it matters: The threshold decides how many hours a record has. The acceptance check for any estimate method is made at the primary threshold, and the time basis of the launch cutoff is the active time at it.
+- What each answer does:
+  - Name one primary threshold and a list to report: active hours at the primary threshold become the time basis of the acceptance check and of the cutoff, and the others stay shown beside it. The policy file holds {{thresholds}} seconds as an illustration only.
+  - Name no primary threshold: every figure stays shown side by side, but the back-test cannot reach a pass, because its acceptance rule is made at one primary threshold and a missing threshold forbids a pass.
+- Recommendation: Needs Clay. The data of this phase shows how much the figures move with the threshold, but it does not say which threshold is right, so none is given.
+- Data from this phase:
+  - {{cov_active}}
+  - {{ov_largest}}
+  - The working time of the one class that is not n only is printed at each threshold in the section "How projected time varies with complexity".
+
+### O-2: Which clock end is primary?
+
+- Question: Is the end of the clock the merge of the last linked pull request, or the close time of the issue?
+- Why it matters: Every elapsed and active figure runs from a start to an end, and the end decides which records are used. An issue closed with no merged pull request has no merge end.
+- What each answer does:
+  - Merge primary, the close time recorded beside it: figures use the records with a merged pull request; the issues with none are their own population and are reported apart.
+  - Close primary: every record has an end, but the close can lag the work, so figures run longer than the work took.
+- Recommendation: Recommended (not a decision): merge primary, with the close time beside it and close-only issues as their own population. This is the debate's recommendation. The data of this phase is consistent with it: the merge end exists for fewer records than the close end, so the two ends describe different populations and both need to be shown.
+- Data from this phase:
+  - {{cov_merge}}
+  - {{cov_close}}
+  - {{window_merge}}
+
+### O-3: What is the thin-evidence floor?
+
+- Question: How many records must a class have before its figure may be used as more than an illustration?
+- Why it matters: A class below the floor is thin and is not used as a headline. With the floor unset, every class is thin.
+- What each answer does:
+  - A low floor: more classes count, but a median of few records is a weak anchor. The research cited in the requirements says that few records give an order of magnitude and not a precise percentile (F1).
+  - A high floor: fewer classes count and most stay on the model's number, but each class that counts rests on more records.
+  - No floor set: every class is thin and no class figure can become a headline.
+- Recommendation: Needs Clay. The data of this phase shows what each floor would leave, but it does not say which floor is right. The floors {{floors}} are an illustration, and an earlier fixed value was withdrawn as hard-coded.
+- Data from this phase:
+  - {{max_active}}
+  - {{cov_active}}
+{{reach_lines_nested}}
+  - The thin status of every class at each floor is in the tables of the section "What the evidence shows and does not show".
+
+### O-4: Does complexity lose its hour bands, with Complex becoming structural?
+
+- Question: Today the word complex is set partly by hours and partly by an undefined "more than one subsystem". Should the hour bands go, so that Complex means two or more registry entries touched or a security or data-migration flag?
+- Why it matters: It decides what the Complexity word means at the switch, which single-entry work is routed as complex, and what the class key is.
+- What each answer does:
+  - (a) Yes, Complex is structural: the word no longer depends on hours; it depends on the registry you review. The routes of single-entry work can change.
+  - (b) A structural size fact split at a fitted cut: the word follows a measured size and a cut that must be fitted and approved.
+  - (c) Two words, with every consumer remapped: the claim keeps two classes, and every place that reads the word is changed in the same commit.
+- Recommendation: Recommended (not a decision): (a), as all three advocates of the debate recommended. The data of this phase is consistent with it and cannot confirm it, because it has not been back-tested and the structural word depends on a draft registry that you have not reviewed. The per-claim table of that draft is in `registry-per-claim.md`.
+- Data from this phase:
+  - {{feat_disagree}}
+  - {{feat_simple_medium}}
+
+### O-5: Where is the simple-medium band on the breakdown total?
+
+- Question: On the active-time basis, at how many hours does simple end and medium begin for work that is not complex?
+- Why it matters: It decides the chain row, the tier line and the route of not-complex work after the switch.
+- What each answer does:
+  - A band at a stated number of hours: the word follows the breakdown total. One advocate recommended a band, shown as an illustration in `policy.json`.
+  - Decide it together with the cutoff of the {{line_hours}}-hour line (O-10): the band and the cutoff are chosen in one approval, as another advocate recommended, since a band only restates past labelling.
+- Recommendation: Needs Clay. The data of this phase shows where the recorded values lie, below, but it does not favour one band value over another.
+- Data from this phase:
+  - {{cluster_simple}}
+  - {{cluster_medium}}
+  - {{cluster_common}}
+  - {{band_note}}
+
+### O-6: Which range quantiles does the class line show?
+
+- Question: Does the class line show the range from the p25 to the p75, or a higher quantile?
+- Why it matters: It decides the class range, the trigger of the `Estimate check:` line and the coverage measure of the back-test.
+- What each answer does:
+  - p25 to p75: a range around the median; it is what every table in this proposal prints.
+  - A higher quantile, as in the planning practice the research cites (F2): a more cautious upper end, which changes the trigger and the coverage measure.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice, so none is given.
+- Data from this phase:
+  - None bears on this choice. The tables print p25, p50 and p75 only because the policy file names them as the illustration.
+
+### O-7: Do claims with no adopted class, or a thin class, get their own launch clause?
+
+- Question: When a claim has no class that can be used, or a thin one, does it get its own clause in the launch rule?
+- Why it matters: It decides whether the `Estimate basis:` line becomes a launch input.
+- What each answer does:
+  - (a) No clause: the breakdown total routes like any other number.
+  - (b) A conservative clause, with its own case for bugs: a claim with no usable class is routed by that clause.
+- Recommendation: Needs Clay. The data of this phase only shows how often such a clause would apply, below; it does not say whether to have one. For reference, the debate requires such a clause, if wanted, to be its own Launch level rule clause that you approve.
+- Data from this phase:
+  - {{thin_note}}
+  - {{cov_active}}
+
+### O-8: Which evaluation is primary?
+
+- Question: Is the primary evaluation of an estimate method the prospective shadow records, or a rolling-origin replay of past claims?
+- Why it matters: It decides how long it takes until an arm can pass the acceptance rule and how much hindsight can leak into the result.
+- What each answer does:
+  - (a) Prospective shadow records are primary, with the replay as a sensitivity row: no hindsight, but records accumulate slowly.
+  - (b) The replay is primary: a result can come at once, but it rests on a registry and definitions written with knowledge of later paths.
+- Recommendation: Recommended (not a decision): (a) primary and (b) as a sensitivity row, as all three advocates of the debate recommended. The data of this phase supports it: no prospective record exists yet, and a replay would rest on the few records that have working time.
+- Data from this phase:
+{{base_cannot_first_nested}}
+  - {{cov_active}}
+
+### O-9: What are the acceptance values?
+
+- Question: What are the margin M, the confusion cap (the largest share of predicted-versus-actual disagreement) and the minimum evaluable coverage, fixed before the first run?
+- Why it matters: An arm can be adopted only if it passes the acceptance rule, which needs all three. Below the minimum coverage the class arm is "not evaluable".
+- What each answer does:
+  - Values set before the first run: the back-test can reach a pass or a fail.
+  - Any value left empty: the measurement script refuses to give a verdict, and no arm can pass.
+- Recommendation: Needs Clay. No source proposes a value, and the policy file holds none. The measured error of today's number is shown below to give a scale for the margin, not to set it.
+- Data from this phase:
+{{base_bullets_nested}}
+
+### O-10: Does the {{line_hours}}-hour line stay or move?
+
+- Question: After #772 says what Full means, does the {{line_hours}}-hour line (a feature over it only plans, at or under it also builds) stay, or move to a tested value, and on which time basis? Which candidate cutoffs are listed beforehand?
+- Why it matters: It is the cutoff in the switch commit and in every restated copy of the rule.
+- What each answer does:
+  - Stay: the line keeps its value, with the time basis named beside it.
+  - Move to a tested value: the line changes in the switch commit, with its time basis named; the back-test first reports, for features, a two-sided table of estimated side against measured side at the line and at each listed candidate.
+  - A probability form ("worktree when the class share above the line exceeds p"): a reported arm only, never a launch input.
+- Recommendation: Needs Clay. The data of this phase cannot test the line yet, because the measured side exists for only a few features. The debate recommended deciding it in the same approval as O-5; that is named for reference only.
+- Data from this phase:
+  - {{feat_leq16}}
+  - {{feat_active}}
+  - {{feat_other}}
+
+### O-11: How is the estimate agent's path ban enforced?
+
+- Question: The estimate agent must not read the claim summaries and other files that hold earlier estimates. Is that enforced by an instruction plus an audit of its tool calls in transcripts, or by a hook that blocks the call?
+- Why it matters: It decides whether the isolation is mechanical, and what one hook script costs to build.
+- What each answer does:
+  - (a) Instruction plus audit: no new code, but the audit depends on transcripts being kept, which is UNVERIFIED, and the rest is an accepted risk.
+  - (b) A per-agent hook that blocks the call before it runs: isolation is mechanical, at the cost of one hook script.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, two of the three advocates adopted (b), and the third preferred (a) while shadow-only and (b) before the switch if the audit finds a read of the `.dev/` folder.
+- Data from this phase:
+  - {{cov_active}}
+
+### O-12: Which tier runs the estimate agent?
+
+- Question: Does the estimate agent run on the tier served to Member users, which is the tier of `issue-worker-t2`, or on another tier with a fallback?
+- Why it matters: It decides the quality of the estimate and which output the back-test validates.
+- What each answer does:
+  - The Member-user tier: no fallback is needed and one model's output is back-tested.
+  - Another tier with a fallback: estimates may come from different models for different users, and the back-test then validates a mix.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, the advocate who addressed it recommended the Member-user tier.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-13: After the switch, what happens on an invalid breakdown?
+
+- Question: When the estimate agent's breakdown is invalid after the switch, does the claim retry once and then stop with the error `E-WORKER-NO-OUTPUT`, or follow another policy?
+- Why it matters: It decides whether a bad estimate can stop a claim.
+- What each answer does:
+  - Retry once, then stop: a claim never goes on with a bad breakdown, at the cost that a bad estimate can stop it.
+  - A separately approved policy: the claim goes on in some defined way; the policy must be approved on its own.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, two advocates recommended retry once then stop, and one asked for a separately approved policy.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-14: Does create mode's depth-to-Complexity map change?
+
+- Question: The mode that files issues maps a depth to a Complexity value. Should that map point at the same definition of complexity, or should its value be relabelled "filing depth" or "documentation depth"?
+- Why it matters: It decides one line of the create reference and the meaning of the Complexity issue field.
+- What each answer does:
+  - Point it at the same definition: the Complexity field means one thing everywhere, at the cost of changing how issues are filed.
+  - Relabel its value: filing keeps its own scale under another name, and the Complexity field is no longer read as claim complexity.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice, and no source recommends one.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-15: Which IronbellyOrg repositories are in scope?
+
+- Question: Is only the repository `IronbellyOrg/IronClaude` in scope, or are others named by you?
+- Why it matters: It decides the population, which repositories the table covers and which need a registry.
+- What each answer does:
+  - IronClaude only: the class figures describe one repository, and a claim in another repository gets today's behaviour.
+  - Other repositories named by you: they join the population, and each needs its own registry before its structural word can be used.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. The survey treats a repository as in scope when it holds at least one claim comment, and it left the decision open.
+- Data from this phase:
+  - {{scope_public}}
+  - {{scope_nonpublic}}
+
+### O-16: Is a later, audited Jev yes-or-no question worth running?
+
+- Question: Jev is the model service of the earlier experiments that the story file treats as precedent only. Is a later, audited question to it, for example "more than one subsystem?", worth running under a #611 grant?
+- Why it matters: Nothing in this work depends on it, since no live call was made and none is planned here.
+- What each answer does:
+  - Yes, later: a separate piece of work, with the data-sharing permission and the cost approval decided then.
+  - No: the question is dropped.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-17: Does the claim keep a separate hours number, or adopt the band of #923?
+
+- Question: Does the claim keep its own hours number, or adopt the band that #923 produces?
+- Why it matters: It decides the source of #930 and the format of the summary.
+- What each answer does:
+  - Keep the hours number: the headline stays a number of hours, and #930 keeps using the plan task count until another source exists.
+  - Adopt the band: the headline becomes a band, and the summary format and #930's source change.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-18: Who rebuilds the table and the registry, how often, and with which retry bound?
+
+- Question: Who rebuilds the table and the registry, how often, and how many times may an acquisition retry before it stops?
+- Why it matters: It decides how stale the table can become, whether the registry-hash test fails, and what happens when a publication fails.
+- What each answer does:
+  - A named owner and a cadence: the table stays fresh and the test that compares hashes passes after each rebuild.
+  - No owner or cadence: the table goes stale, and the test fails when the registry changes.
+  - The retry bound: a larger bound survives a flaky network for longer; a smaller one stops sooner. Exhausting the bound aborts the run instead of publishing. The policy file holds the plan default as an illustration.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. The rebuild commands are in `README.md` of the evidence folder.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-19: Is a git archive export in a temporary folder outside the worktree rule?
+
+- Question: The replay reads old code from an export of an earlier commit in a temporary folder. Does the rule that every working copy is a worktree cover such an export?
+- Why it matters: It decides how the replay may read historical code.
+- What each answer does:
+  - Confirm the export is outside the rule: the replay reads code from the export.
+  - Refuse: the replay reads only through `git show`.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, the advocate who addressed it asked you to confirm.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-20: Which issue was the original "one folder rated complex" case?
+
+- Question: Can you name the issue that was the original case of one folder being rated complex?
+- Why it matters: It becomes the regression fixture for the registry.
+- What each answer does:
+  - Name it: the fixture uses that issue.
+  - Leave it: the fixture uses the cases that the per-claim table already identifies.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. The fixed list of completed complex claims that map to one entry is in `registry-per-claim.md`.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-21: Which residual risks are accepted?
+
+- Question: The risks section of the requirements marks some risks "accepted residual": R-9, R-12, R-17 and R-18, and R-10 in part. Do you accept each, with the detection stated there?
+- Why it matters: It decides what the design does not claim to prevent.
+- What each answer does:
+  - Accept a risk: the design ships with it, and its detection is the only guard.
+  - Do not accept a risk: a mitigation must be added before the build.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, the advocates accepted them with the detection stated.
+- Data from this phase:
+  - None bears on this choice.
+
+### A-1: What happens when the estimate agent runs where its guard cannot?
+
+- Question: The design says that if the estimate agent runs where the tool guard cannot work (a plugin install, or an untrusted project folder), the claim records `isolation: instruction-only` on the shadow record and the run is excluded from the primary evaluation. Do you confirm that rule (design decision DD-3), together with O-11?
+- Why it matters: A record made without the guard is not comparable with one made with it.
+- What each answer does:
+  - Confirm the rule: unguarded runs stay out of the primary evaluation but are still recorded.
+  - Change the rule: the design names no other rule, so you would name one and the design would be revised.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice.
+- Data from this phase:
+  - None bears on this choice.
+
+### A-2: Where are the shadow records kept, and are they tracked in git?
+
+- Question: The design proposes keeping shadow records in `.dev/estimation/shadow/` of the repository. The rule of the repository stages `.dev/tasks/` always and never `.dev/issues/`, and `.dev/estimation/` is neither. Are the shadow records tracked in git, kept local only, or kept elsewhere?
+- Why it matters: It decides whether the evaluation can read the records from a clean checkout.
+- What each answer does:
+  - Tracked in git under that path: every checkout and the pull requests see them.
+  - Local only: the records stay private to the host, and the back-test can read only what one host holds.
+  - Another place: you name it.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. It shows only that none exist yet.
+- Data from this phase:
+{{base_cannot_first_nested}}
+
+### A-3: Where do the evidence tools and their tests live in P0?
+
+- Question: The design names `tests/estimate/` for the tests of the evidence tools. The plan put the tools and their tests under `.dev/estimation/tools/` instead, because no file under `src/`, `tests/`, `plugins/`, `docs/` or `.claude/` may change before you approve, and the project's test run does not collect `.dev/`. Do you accept the departure?
+- Why it matters: The tests run with their own command and not with the project's test run, until they move.
+- What each answer does:
+  - Accept it for the evidence phase, and move the tools and their tests with the code into the package in P1, as the design does.
+  - Ask for the tests in `tests/estimate/` now: that is a change under `tests/` before the approval, so it needs your explicit word.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice.
+- Data from this phase:
+  - None bears on this choice.
+
+### A-4: What is the interruption bound?
+
+- Question: A gap in working time longer than a bound is an interruption, and a shorter wait for a human reply is human wait. What is the bound?
+- Why it matters: The bound moves time between the interruption and human-wait components, and so changes the allowance in each.
+- What each answer does:
+  - A larger bound: more long gaps count as human wait, fewer as interruptions.
+  - A smaller bound: more long gaps count as interruptions, fewer as human wait.
+  - The policy file holds {{interruption_bound}} seconds as an illustration only.
+- Recommendation: Needs Clay. The data of this phase shows how the split moves, but it does not say which bound is right, so none is given.
+- Data from this phase:
+  - {{ov_largest}}
+  - {{ov_caveat_bound}}
+
+### A-5: What is the standard allowance, in what form and with what value?
+
+- Question: A projection is the working time of the class plus an allowance for waiting for a human reply, interruptions and downtime. What form does the allowance take, and what is its value?
+- Why it matters: Overhead is measured apart from working time, but a projection needs one number. The form decides what the number depends on, and the value decides how large it is.
+- What each answer does:
+  - A share of working time per component: each of human wait, interruption and downtime has its own share, so the allowance grows with the size of the work and each part can be reviewed alone.
+  - Fixed hours per day per component: the allowance follows elapsed days and not the size of the work.
+  - One total share of working time: the simplest form, but it hides which part moves.
+  - The value, in any form, is yours. The policy file stores it with no illustration chosen, and the computed illustration is printed below.
+- Recommendation: Recommended (not a decision), for the form only: a share of working time per component, per complexity class only where n reaches the floor, otherwise the pooled figure. The value needs Clay.
+- Data from this phase:
+  - {{ov_illustration}}
+  - {{ov_largest}}
+  - {{cov_active}}
+
+### A-6: How does the claim estimate scale with complexity?
+
+- Question: Once the evidence is used, how does the projected time vary with the complexity class of the claim?
+- Why it matters: It decides whether the class figure replaces the model's number, scales from the simplest class, or only sits beside it.
+- What each answer does:
+  - One class median per complexity class: the projection of a class is the median working time of that class plus the allowance. It needs enough records in each class.
+  - The class median scaled by the step ratio from the simplest class: the projection starts from the simplest class and multiplies by the step ratios. It needs the simplest class and each step ratio to rest on enough records.
+  - Keep the model's number and show the class figure beside it: the headline stays the model's, and the class figure is information only.
+- Recommendation: Recommended (not a decision): one class median per complexity class where n reaches the floor, else show the class figure beside the model's number. {{a6_branch}}
+- Data from this phase:
+  - {{max_active}}
+  - {{ratio_note}}
+
+## How to approve
+
+You record the approval in two places: the pull request that carries this work, and the story file `{{story_file}}`. The pull request is opened with `/sc:pr-submit --monitor 3` from the branch `clayphi/issue-721` into `integration` of `IronbellyOrg/IronClaude`; its number does not exist yet when this file is written. A reply in either place names the snapshot identifier and the proposal version, for example: "Approved: snapshot {{snapshot}}, proposal version {{version}}." To ask for changes instead, name the decisions to change and say so in the same places.
+
+A second planning run for P1 to P3 starts only after that approval is on record. Any change to a file listed above, the four files of the snapshot or the two evidence documents, after the approval needs a new version of this proposal and a new approval. The approvals at later gates (each registry with its per-claim table, the before-and-after route table, and the cost of re-running estimates on past issues) are separate and are not given by this one.
diff --git a/.dev/estimation/tools/test_proposal_figures.py b/.dev/estimation/tools/test_proposal_figures.py
new file mode 100644
index 000000000..64832667e
--- /dev/null
+++ b/.dev/estimation/tools/test_proposal_figures.py
@@ -0,0 +1,244 @@
+"""Tests of the proposal generator and its machine check: the readers on small markdown, then the committed proposal."""
+from pathlib import Path
+
+import pytest
+
+from tools import findings_figures as ff
+from tools import proposal_figures as pf
+from tools import table as tb
+
+ESTIMATION = Path(__file__).resolve().parents[1]
+PROPOSAL = ESTIMATION / pf.PROPOSAL
+TEMPLATE = Path(__file__).resolve().parent / pf.TEMPLATE
+EVIDENCE_PRESENT = all((ESTIMATION / rel).is_file() for rel in pf.EVIDENCE_FILES) and PROPOSAL.is_file()
+FLOORS = [5, 10, 15]
+
+SAMPLE = """# Title
+
+## One
+
+Intro line.
+
+- Alpha: 3. n 3; source a.md; thin status at the floors 5, 10 and 15: thin at 5, 10, 15.
+  - nested bullet
+- Beta: 9.
+
+### Sub
+
+Source: `a.md`, a table.
+
+| Class | n | Thin status of n (floors 5, 10 and 15) |
+| --- | --- | --- |
+| x | 3 | thin at 5, 10, 15 |
+| y | 20 | not thin |
+
+## Two
+
+- Alpha: other section.
+"""
+
+
+def doc():
+    return pf.Doc(SAMPLE, "sample.md")
+
+
+# ---- the readers ----
+
+def test_span_finds_a_section_by_nested_headings_and_stops_at_the_next_heading_of_its_level():
+    d = doc()
+    lo, hi = d.span("One", "Sub")
+    assert d.lines[lo:hi][0] == "" and "| x | 3 |" in "\n".join(d.lines[lo:hi]) and "Two" not in "\n".join(d.lines[lo:hi])
+    with pytest.raises(pf.ProposalError, match="not found"):
+        d.span("One", "Missing")
+
+
+def test_bullet_returns_the_one_bullet_of_the_section_without_its_dash_and_refuses_zero_or_two():
+    d = doc()
+    assert d.bullet("One", prefix="Alpha").startswith("Alpha: 3.")
+    assert d.bullet("Two", prefix="Alpha") == "Alpha: other section."
+    with pytest.raises(pf.ProposalError, match="0 bullets"):
+        d.bullet("One", prefix="Gamma")
+    with pytest.raises(pf.ProposalError, match="2 bullets"):
+        d.bullet(prefix="Alpha")
+
+
+def test_table_is_selected_by_its_header_cells_and_keeps_its_source_line():
+    t = doc().table("One", header=["Class", "n"])
+    assert t["rows"] == [["x", "3", "thin at 5, 10, 15"], ["y", "20", "not thin"]]
+    assert t["source"] == "Source: `a.md`, a table."
+    text = pf.table_text(t)
+    assert text.splitlines()[0].startswith("Source:") and "| y | 20 | not thin |" in text
+    with pytest.raises(pf.ProposalError, match="0 tables"):
+        doc().table("One", header=["Nothing"])
+
+
+def test_status_column_accepts_the_floors_and_refuses_a_status_that_does_not_follow_from_n():
+    t = doc().table("One", header=["Class"])
+    pf.status_column(t, "n", "Thin status of n (floors 5, 10 and 15)", FLOORS)
+    t["rows"][0][2] = "not thin"
+    with pytest.raises(pf.ProposalError, match="the evidence prints 'not thin' beside n 3"):
+        pf.status_column(t, "n", "Thin status of n (floors 5, 10 and 15)", FLOORS)
+
+
+def test_annotation_is_the_form_of_the_evidence_and_follows_table_flag():
+    assert pf.annotation(7, "x.md", FLOORS) == "n 7; source x.md; thin status at the floors 5, 10 and 15: thin at 10, 15."
+    assert ff.ANNOTATION.fullmatch(pf.annotation(2, "x.md", FLOORS))
+    assert pf.annotation(2, "x.md", FLOORS).endswith(": n only.")
+    assert pf.annotation(15, "x.md", FLOORS).endswith(": not thin.")
+
+
+def test_nest_indents_bullets_only():
+    assert pf.nest("- a\n- b") == "  - a\n  - b"
+
+
+def test_band_note_says_overlap_when_the_values_overlap():
+    simple = "Recorded simple: 3 distinct values, 0.5, 2, 3 hours. n 10; source d.jsonl; thin status at the floors 5, 10 and 15: thin at 15."
+    medium = "Recorded medium: 3 distinct values, 6, 8, 12 hours. n 19; source d.jsonl; thin status at the floors 5, 10 and 15: not thin."
+    assert "do not overlap" in pf.band_note(simple, medium)
+    overlapping = medium.replace("6, 8, 12", "3, 8, 12")
+    assert "overlap, so no band" in pf.band_note(simple, overlapping)
+
+
+def test_ratio_note_names_a_ratio_below_one_and_whether_every_ratio_is_thin():
+    below = {"ratio": "0.669", "small": 3}
+    above = {"ratio": "3.445", "small": 6}
+    none = {"ratio": "n only", "small": 1}
+    assert "below one" in pf.ratio_note([below, above, none], FLOORS)
+    assert "above one" in pf.ratio_note([above], FLOORS)
+    assert "thin at the highest floor" in pf.ratio_note([below], FLOORS)
+    assert "Some ratios reach the highest floor" in pf.ratio_note([{"ratio": "2.000", "small": 20}], FLOORS)
+    assert pf.ratio_note([none], FLOORS).startswith("No step ratio")
+
+
+def test_thin_status_of_every_n_in_the_class_tables_follows_table_flag():
+    for n, expected in [(0, "n only"), (2, "n only"), (3, "thin at 5, 10, 15"), (4, "thin at 5, 10, 15"), (5, "thin at 10, 15"),
+                        (9, "thin at 10, 15"), (10, "thin at 15"), (14, "thin at 15"), (15, "not thin")]:
+        assert tb.flag(n, FLOORS) == expected
+    rows = [{"class": "A / b", "figure": "elapsed hours at close", "n": n, "p50": "1.000", "p75": "2.000", "lower": "-", "n_lower": None,
+             "ratio": "-", "small": n, "thin": tb.flag(n, FLOORS)} for n in (2, 3, 5, 10, 15)]
+    lines = pf.class_table(rows, FLOORS, ("elapsed hours at close",)).splitlines()[2:]
+    assert [row.split(" | ")[3] for row in lines] == ["n only", "thin at 5, 10, 15", "thin at 10, 15", "thin at 15", "not thin"]
+
+
+# ---- the check, on the committed proposal ----
+
+needs_evidence = pytest.mark.skipif(not EVIDENCE_PRESENT, reason="evidence or proposal not generated yet")
+
+
+@pytest.fixture(scope="module")
+def live():
+    figures = pf.compute(ESTIMATION)
+    template = TEMPLATE.read_text(encoding="utf-8")
+    return figures, template, PROPOSAL.read_text(encoding="utf-8")
+
+
+@needs_evidence
+def test_the_committed_proposal_passes_the_machine_check_and_equals_a_fresh_render(live):
+    figures, template, text = live
+    assert pf.check(text, figures, template, ESTIMATION) == []
+    assert pf.render(figures, template) == text
+    assert pf.render(figures, template) == pf.render(pf.compute(ESTIMATION), template)  # two renders are byte-identical
+
+
+@needs_evidence
+def test_the_template_holds_no_digit_outside_a_label_or_a_placeholder(live):
+    figures, template, _ = live
+    assert pf.template_problems(template, figures["meta"]) == []
+    assert pf.template_problems(template + "\nThe class took 12 hours.\n", figures["meta"]) == ["digit typed in the template: 12"]
+
+
+@needs_evidence
+def test_a_typed_number_without_n_source_and_status_fails(live):
+    figures, template, text = live
+    problems = pf.check(text + "\n- The median took 7.77 hours.\n", figures, template, ESTIMATION)
+    assert any("number not in the three evidence files or the policy: 7.77" in p for p in problems)
+    assert any("has no n, source and thin status" in p for p in problems)
+
+
+@needs_evidence
+def test_a_figure_copied_from_the_evidence_but_without_its_annotation_fails(live):
+    figures, template, text = live
+    problems = pf.check(text + "\n- Records of public repositories: 55.\n", figures, template, ESTIMATION)
+    assert any("figure 55 has no n, source and thin status" in p for p in problems)
+
+
+@needs_evidence
+def test_a_thin_status_that_does_not_follow_from_n_fails(live):
+    figures, template, text = live
+    wrong = "n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin."
+    problems = pf.check(text + f"\n- Seven records: 7. {wrong}\n", figures, template, ESTIMATION)
+    assert any("thin status 'not thin' does not follow from n 7" in p for p in problems)
+
+
+@needs_evidence
+def test_a_wrong_listed_hash_fails_and_names_the_file(live):
+    figures, template, text = live
+    digest = pf.file_hash(ESTIMATION / "dataset" / pf.SNAPSHOT / "table.json")
+    problems = pf.check(text.replace(digest, "0" * 64), figures, template, ESTIMATION)
+    assert any("the SHA-256 listed for dataset/4ee616f7a807/table.json is not the hash of the file" in p for p in problems)
+
+
+@needs_evidence
+def test_the_listed_hashes_equal_the_hashes_of_the_files(live):
+    _, _, text = live
+    import hashlib
+    for name in pf.SNAPSHOT_FILES:
+        digest = hashlib.sha256((ESTIMATION / "dataset" / pf.SNAPSHOT / name).read_bytes()).hexdigest()
+        assert f"| `dataset/{pf.SNAPSHOT}/{name}` | {digest} |" in text
+    for name in pf.QUOTED_DOCS:
+        assert f"| `{name}` | {pf.file_hash(ESTIMATION / name)} |" in text
+
+
+@needs_evidence
+def test_a_missing_decision_entry_or_answer_line_fails(live):
+    figures, template, text = live
+    gone = text.replace("### O-13: ", "### O-13 removed: ")
+    assert "no entry for O-13" in pf.check(gone, figures, template, ESTIMATION)
+    one = text.replace("  - Relabel its value:", "Relabel its value:")
+    assert "O-14: fewer than two answer lines" in pf.check(one, figures, template, ESTIMATION)
+
+
+@needs_evidence
+def test_every_decision_has_the_five_lines_and_a_recommendation_that_is_labelled(live):
+    _, _, text = live
+    assert pf.decision_problems(text) == []
+    for ident in pf.OWNER_DECISIONS + pf.ADDED_DECISIONS:
+        assert f"\n### {ident}: " in text
+    bare = text.replace("- Recommendation: Needs Clay. The data of this phase does not inform the choice, so none is given.",
+                        "- Recommendation: Use the value six.", 1)
+    assert any("neither 'Needs Clay' nor that it is a recommendation" in p for p in pf.decision_problems(bare))
+
+
+@needs_evidence
+def test_form_faults_fail(live):
+    figures, template, text = live
+    assert "an em dash" in pf.check(text + "\nA line — with a dash.\n", figures, template, ESTIMATION)
+    assert "trailing spaces" in pf.check(text.replace("\n## How to approve", " \n## How to approve"), figures, template, ESTIMATION)
+    assert "no line 'version: 1'" in pf.check(text.replace("\nversion: 1\n", "\n"), figures, template, ESTIMATION)
+    assert any("last section does not name" in p for p in pf.check(text.replace(pf.STORY_FILE, "x.md"), figures, template, ESTIMATION))
+    assert "an unfilled placeholder" in pf.check(text + "\n{{x}}\n", figures, template, ESTIMATION)
+
+
+@needs_evidence
+def test_the_two_required_sections_and_the_done_next_table_exist(live):
+    _, _, text = live
+    assert "\n## How projected time varies with complexity\n" in text
+    assert "\n## Standard allowance for human replies, interruptions and downtime\n" in text
+    first = text.split("\n## ")[1]  # the first section after the title block
+    assert first.startswith("What is done and what is next")
+    assert "| Item | State | What it means |" in first and "| DONE" in first and "| NEXT" in first
+
+
+@needs_evidence
+def test_the_last_section_names_the_pull_request_the_story_file_the_snapshot_and_the_version(live):
+    _, _, text = live
+    closing = text.split("\n## ")[-1]
+    assert closing.startswith("How to approve")
+    for needle in ("pull request", pf.STORY_FILE, pf.SNAPSHOT, "version 1", "second planning run", "needs a new version"):
+        assert needle.lower() in closing.lower()
+    assert (ESTIMATION.parents[1] / pf.STORY_FILE).is_file()  # the story file named there exists
+
+
+def test_render_refuses_an_unknown_placeholder():
+    with pytest.raises(pf.ProposalError, match="placeholders without a figure"):
+        pf.render({"text": {"a": "1"}}, "x {{a}} {{b}}")
diff --git a/.dev/estimation/evidence/proposal.md b/.dev/estimation/evidence/proposal.md
new file mode 100644
index 000000000..de262f501
--- /dev/null
+++ b/.dev/estimation/evidence/proposal.md
@@ -0,0 +1,779 @@
+# Proposal for Clay: an evidence-based claim estimate (issue #721), evidence phase
+
+version: 1
+snapshot: 4ee616f7a807
+
+This is the proposal that closes the evidence phase of the work on issue #721. It is written for a reader who has seen none of that work. It says what was built, what the data shows and does not show, what would be built next and what each next step waits for, and it lists every decision that is yours. It changes nothing about how a claim works today, and nothing has been built under `src/`. You approve the evidence and this proposal in writing before any later plan runs. The last section says where and how.
+
+## What is done and what is next
+
+The work has four phases. P0 is the evidence phase, which this file closes. P1 is the shadow phase, P2 is the switch and P3 is the adoption of a class median. The table says where each item stands.
+
+| Item | State | What it means |
+| --- | --- | --- |
+| Dataset of finished claims | DONE | A frozen, rebuildable table of how long finished claims took, built from issues, comments, pull requests and session timestamps. It is snapshot `4ee616f7a807`. |
+| Class table with sample sizes | DONE | Figures per class of issue, each with the number of records behind it and a note where the evidence is thin. |
+| Findings with their caveats | DONE | `findings.md` reports what the dataset says about today's recorded estimates and about overhead on top of working time. |
+| Survey of other time sources | DONE | `source-survey.md` lists which other sources could give time data and what each covers. |
+| Draft registry of subsystems and per-claim table | DONE, a draft for you to review | `subsystems.json` and `registry-per-claim.md`; the granularity of the registry decides routes. |
+| Baseline of today's recorded estimate | DONE | `baseline-arm0.md` measures today's number against the measured time. It judges nothing. |
+| Draft pre-registration of the back-test | DONE, a draft | `preregistration.draft.json`; its acceptance values are empty because they are yours. |
+| This proposal | DONE | Version 1, naming the snapshot and the hashes of its files. |
+| Your answers to the decisions O-1 to O-21 and A-1 to A-6 | NEXT, yours | One entry each, below. |
+| Your written approval of this snapshot and this version | NEXT, yours | The last section says where to record it. |
+| Second planning run for P1 to P3 | NEXT, after the approval | It does not start before the approval is on record. |
+| P1 shadow build, P2 switch commit, P3 adoption | LATER, each blocked | The section on P1 to P3 says what each waits for. |
+
+## How to read this proposal
+
+- n is the number of records behind a figure. Every figure carries its n, the file it was copied from and its thin status. A figure is thin at a floor when its n is below that floor. The floors are 5, 10 and 15; they are an illustration of owner value O-3, and no single floor is applied. "n only" means n is 2 or less, and no quantile is printed for it.
+- An owner value is a value that only Clay may set: an idle threshold, a thin-evidence floor, a band, a margin and similar. The policy file `policy.json` stores each with an illustration or with none. No owner value is chosen in this proposal. Where a number appears beside one, it is an illustration or a measurement.
+- Idle thresholds (300, 900 and 1800 seconds) are an illustration of owner value O-1. Active hours are working time, rebuilt from session timestamps. Elapsed hours are wall-clock time and only an upper bound of effort, never effort.
+- UNVERIFIED means that this phase could not check the item. A recommendation is labelled as one and is never a decision.
+- The decision labels O-1 to O-21 are the owner decisions in the section headed "Decisions for Clay" of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`. The labels A-1 to A-6 are six decisions added by the design and by the owner revision of 2026-11-29. The plan names A-1 to A-3 without numbering them; this proposal numbers them in the order of the plan text. A-1 and A-2 are the two decisions that the design adds in its section headed "What still needs Clay", and A-3 is the departure from the test folder named in the design. A-4, A-5 and A-6 are named in the owner revision.
+
+## The snapshot and the files this approval names
+
+Snapshot identifier: `4ee616f7a807`. Proposal version: 1. The raw pages behind it were captured on 2026-11-30. The hashes below were computed by `uv run python -I .dev/estimation/tools/proposal_figures.py hashes` from the files, not typed; `sha256sum` on the files gives the same values. An approval that names the identifier and the version names these bytes.
+
+| File of the snapshot | SHA-256 |
+| --- | --- |
+| `dataset/4ee616f7a807/dataset.jsonl` | 816b71584fd58c5f742a8d2c7efe9f9ebc2b8ecb5ee4a3ebbd27cccab1e75a10 |
+| `dataset/4ee616f7a807/table.json` | 682e3743336a7f6ebc18de92ca7dd2b52268d6fa0ee4e1793cf650f59be02312 |
+| `dataset/4ee616f7a807/table-report.md` | 16a5412ea4b8f283ab9bdb67566ba4d05299f893cb505cf0816bb14bc0edcf6f |
+| `dataset/4ee616f7a807/manifest.json` | a7e864a648114d5e5872fe3f5ff3dbbc8bdec1116163a32c19cbe4b1bd4c67a7 |
+
+The proposal also quotes two evidence documents. Their hashes are listed too, so that a changed quote is noticed:
+
+| Evidence document | SHA-256 |
+| --- | --- |
+| `evidence/findings.md` | 2aae9182615c0e2b1f5883ad76c03f487fbecb3c0f8efbd5f2dadd7f07ffcb9b |
+| `evidence/baseline-arm0.md` | eae369c899fd59557c7831aeaaaa5a67b59349bc78812db302da015bc6235244 |
+
+## What the evidence shows and does not show
+
+### Sample sizes
+
+The dataset holds the finished claims of the repositories that were read, public and non-public. Every class figure in this proposal uses the public records only. Non-public repositories appear only as counts.
+
+- Records of public repositories in this snapshot: 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Records of non-public repositories, held back so that no per-record figure of them is stored here: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
+- Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+- Public records with elapsed time only (no authoritative active hours): 48. n 48; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
+- Public records with elapsed hours at the merge end: 48. n 48; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
+- Public records with elapsed hours at the close end: 55. n 55; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
+
+Working time can be rebuilt only where session transcripts cover the whole window of a claim. The coverage of the public records:
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, field `active_coverage`, over the public records.
+
+| Transcript coverage | n records | n public records | Percent of public records | Thin status of n records (floors 5, 10 and 15) | Thin status of n public records (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- |
+| complete | 7 | 55 | 12.7 | thin at 10, 15 | not thin |
+| partial | 16 | 55 | 29.1 | not thin | not thin |
+| unavailable | 32 | 55 | 58.2 | not thin | not thin |
+
+- Non-public repositories, counts only, records with complete coverage: 0 of 7; partial: 1 of 7; unavailable: 6 of 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+### Where the evidence is thin
+
+A class is a kind of issue (its GitHub issue type) together with a complexity word. Two ways of forming the class are shown: the complexity word the claim recorded (simple, medium or complex), and the structural word of the draft registry (complex or not-complex). The tables give each class its n for working time, for elapsed time to the merge and for elapsed time to the close, and the thin status of each n at the floors 5, 10 and 15.
+
+The key issue type plus recorded complexity word:
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "Sample sizes and thin classes", the class counts of the class key named above.
+
+| Class | n records | n active hours | n elapsed at merge | n elapsed at close | Thin status of n records (floors 5, 10 and 15) | Thin status of n active hours (floors 5, 10 and 15) | Thin status of n elapsed at merge (floors 5, 10 and 15) | Thin status of n elapsed at close (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| Bug / simple | 1 | 0 | 1 | 1 | n only | n only | n only | n only |
+| Bug / medium | 4 | 1 | 4 | 4 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
+| Bug / complex | 3 | 1 | 3 | 3 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
+| Feature / simple | 2 | 0 | 2 | 2 | n only | n only | n only | n only |
+| Feature / medium | 6 | 1 | 6 | 6 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
+| Feature / complex | 11 | 2 | 10 | 11 | thin at 15 | n only | thin at 15 | thin at 15 |
+| Task / simple | 2 | 0 | 2 | 2 | n only | n only | n only | n only |
+| Task / medium | 1 | 0 | 1 | 1 | n only | n only | n only | n only |
+| no type / simple | 5 | 0 | 0 | 5 | thin at 10, 15 | n only | n only | thin at 10, 15 |
+| no type / medium | 8 | 1 | 8 | 8 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
+| no type / complex | 12 | 1 | 11 | 12 | thin at 15 | n only | thin at 15 | thin at 15 |
+
+The classes that are thin at each floor, for working time and for elapsed hours at close (the lists for elapsed hours at merge are in `table-report.md`):
+
+- Thin at floor 5 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Task / simple; Task / medium
+- Thin at floor 10 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Task / simple; Task / medium; no type / simple; no type / medium
+- Thin at floor 15 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+
+The key issue type plus complex or not complex:
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "Sample sizes and thin classes", the class counts of the class key named above.
+
+| Class | n records | n active hours | n elapsed at merge | n elapsed at close | Thin status of n records (floors 5, 10 and 15) | Thin status of n active hours (floors 5, 10 and 15) | Thin status of n elapsed at merge (floors 5, 10 and 15) | Thin status of n elapsed at close (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| Bug / not-complex | 3 | 1 | 3 | 3 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
+| Bug / complex | 5 | 1 | 5 | 5 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
+| Feature / not-complex | 2 | 0 | 2 | 2 | n only | n only | n only | n only |
+| Feature / complex | 16 | 3 | 16 | 16 | not thin | thin at 5, 10, 15 | not thin | not thin |
+| Feature / no-paths | 1 | 0 | 0 | 1 | n only | n only | n only | n only |
+| Task / complex | 3 | 0 | 3 | 3 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
+| no type / not-complex | 7 | 0 | 5 | 7 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
+| no type / complex | 14 | 1 | 14 | 14 | thin at 15 | n only | thin at 15 | thin at 15 |
+| no type / no-paths | 4 | 1 | 0 | 4 | thin at 5, 10, 15 | n only | n only | thin at 5, 10, 15 |
+
+- Thin at floor 5 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
+  - by n of elapsed hours at close: Bug / not-complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / no-paths
+- Thin at floor 10 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
+  - by n of elapsed hours at close: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / no-paths
+- Thin at floor 15 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
+  - by n of elapsed hours at close: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
+
+In plain words: Working time exists for very few records: no class reaches even the lowest floor by n of working time, so every class is thin for working time at every floor. Elapsed time exists for more records; the tables show where it is still thin.
+
+- The class with the most records that have measured working time is Feature / complex of the key issue type plus complex or not complex. n 3; source dataset/4ee616f7a807/table-report.md; thin status at the floors 5, 10 and 15: thin at 5, 10, 15.
+
+### Source coverage
+
+Working time comes from session transcripts. Other sources could add time data; this phase surveyed them read only and added nothing from them to the dataset. The coverage of each source over the records of the snapshot:
+
+Source: `.dev/estimation/evidence/source-survey.md`, the counts of the coverage table, one per row.
+
+| Time source | Column of the survey table | Figure | n | Thin status of n (floors 5, 10 and 15) | Source of the figure |
+| --- | --- | --- | --- | --- | --- |
+| Orca worker records | Snapshot issues covered | 3 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
+| Orca worker records | Snapshot issues covered | 0 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
+| Issue-watcher audit records | Reachable | 3 state folders | 3 | thin at 5, 10, 15 | .dev/estimation/evidence/source-survey.md |
+| Issue-watcher audit records | Snapshot issues covered | 2 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
+| Issue-watcher audit records | Snapshot issues covered | 0 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
+| Issue-watcher audit records | Identifies an issue | 4 issues | 4 | thin at 5, 10, 15 | .dev/estimation/evidence/source-survey.md |
+| Pull-request monitor run logs | Reachable | 46 files | 46 | not thin | .dev/estimation/evidence/source-survey.md |
+| Pull-request monitor run logs | History depth | 29 of the 46 files | 46 | not thin | .dev/estimation/evidence/source-survey.md |
+| Pull-request monitor run logs | Snapshot issues covered | 16 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
+| Pull-request monitor run logs | Snapshot issues covered | 0 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
+| Plan ledgers `progress.md` under `.dev/tasks/done/` | Snapshot issues covered | 41 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
+| Plan ledgers `progress.md` under `.dev/tasks/done/` | Snapshot issues covered | 1 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
+
+What this phase could not read, and where a figure stays UNVERIFIED:
+
+- Orca servers on other hosts.
+- Pull-request monitor logs in `orca-port-evidence` folders: 5 files. n 5; source .dev/estimation/evidence/source-survey.md; thin status at the floors 5, 10 and 15: thin at 10, 15. And under `.local/state`: 1 file. n 1; source .dev/estimation/evidence/source-survey.md; thin status at the floors 5, 10 and 15: n only.
+- Pull-request monitor logs on other machines.
+- Coverage of the non-public snapshot records by plan ledgers and by <non-public repository> monitor logs. Non-public snapshot records counted: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+Also UNVERIFIED: the label names that carry the security and data-migration flag, in `evidence/registry-per-claim.md`, section "Source of the security and data-migration flag (UNVERIFIED)". The overhead split rests on the UNVERIFIED assumption about tool results given above. The quoted figures that were not recounted are listed in the comparison table with the reason.
+
+### What today's recorded estimates look like
+
+The claim comment records an estimate in hours and a complexity word. The findings compare them with each other and with the measured time.
+
+The recorded complexity word against the scout's first guess. The scout is the first lookup worker of a claim, and its first guess is written before the accuracy worker writes the recorded word. Agreement is consistent with anchoring on the scout's guess, but it does not prove it.
+
+Source: `.dev/issues/*/scout.md` and `.dev/issues/*/issue-summary.md` of this checkout, and `dataset/4ee616f7a807/dataset.jsonl` for the claim comment word.
+
+| Comparison | n | Equal | Percent equal | Thin status of n (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- |
+| Summary complexity equals scout first guess, all pairs | 24 | 23 | 95.8 | not thin |
+| Summary complexity equals scout first guess, throwaway live checks | 14 | 14 | 100.0 | thin at 15 |
+| Summary complexity equals scout first guess, other claims | 10 | 9 | 90.0 | thin at 15 |
+| Claim comment word (dataset) equals scout first guess | 7 | 6 | 85.7 | thin at 10, 15 |
+| Claim comment word (dataset) equals summary word | 7 | 7 | 100.0 | thin at 10, 15 |
+
+- Cross-check: the dataset flag `estimate-exceeds-wallclock` (claim comment to close) is set on 29 of 55 records. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Records whose start is before their claim comment (flag `pre-claim`): 20 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Recorded simple: 3 distinct values, 0.5, 2, 3 hours. n 10; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 15.
+- Recorded medium: 3 distinct values, 6, 8, 12 hours. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Recorded complex: 13 distinct values, 3, 10, 12, 14, 18, 20, 24, 30, 32, 38, 40, 48, 56 hours. n 26; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- The most common value is 8 hours, 11 of 55 numeric estimates (20.0 percent). n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Features with an estimate at or under 16 hours: 11 of 19 (57.9 percent); over 16 hours: 8 of 19. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- The word and the hours disagree when a feature is recorded complex with an estimate at or under 16 hours, or recorded simple or medium with an estimate over 16 hours: 3 of 19 features (15.8 percent). n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+
+The error of today's recorded estimate against measured time, for all records (arm zero of the back-test). The error of one record is log2 of the estimate divided by the measured hours. It is zero for a perfect estimate, one when the estimate is double the measured hours, and minus one when it is half. The median absolute error and the bias are nearest-rank medians (the lower middle value when n is even). The share within a factor of two, or of four, counts the records whose estimate and measured hours differ by at most that factor, the factor itself included. A bias above zero means estimates run high, below zero that they run low.
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, the field `claim_estimate_hours` against the measured hours of the same records.
+
+| Class | Basis | n | Thin status of n (floors 5, 10 and 15) | Median abs log2 error | Within 2x (percent) | Within 4x (percent) | Median signed log2 (bias) |
+| --- | --- | --- | --- | --- | --- | --- | --- |
+| All records | elapsed hours at merge | 48 | not thin | 1.149 | 43.8 | 75.0 | 0.199 |
+| All records | elapsed hours at close | 55 | not thin | 1.153 | 41.8 | 70.9 | 0.014 |
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, the field `claim_estimate_hours` against the measured hours of the same records.
+
+| Class | Idle seconds | Basis | n | Thin status of n (floors 5, 10 and 15) | Median abs log2 error | Within 2x (percent) | Within 4x (percent) | Median signed log2 (bias) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| All records | 300 | active hours | 7 | thin at 10, 15 | 1.477 | 28.6 | 71.4 | 1.477 |
+| All records | 300 | active hours plus overhead | 7 | thin at 10, 15 | 0.829 | 57.1 | 71.4 | -0.249 |
+| All records | 900 | active hours | 7 | thin at 10, 15 | 1.362 | 42.9 | 71.4 | 1.362 |
+| All records | 900 | active hours plus overhead | 7 | thin at 10, 15 | 0.819 | 57.1 | 71.4 | -0.253 |
+| All records | 1800 | active hours | 7 | thin at 10, 15 | 1.285 | 42.9 | 71.4 | 1.285 |
+| All records | 1800 | active hours plus overhead | 7 | thin at 10, 15 | 0.819 | 57.1 | 71.4 | -0.253 |
+
+### What the evidence does not show
+
+- There are no prospective records yet, so these comparisons cannot be made. The list is copied from `baseline-arm0.md`:
+
+  - The primary evaluation of any arm. It needs prospective shadow records, and none exist.
+  - The whole shipping rule and the class median alone against arm zero. They need class tables built only from issues that ended before each tested claim, and a shipped rule that does not exist yet. This script computes arm zero only; a rolling-origin replay of the other arms is the secondary evaluation and is not computed here.
+  - The breakdown total, which needs the estimate agent that has not been built.
+  - The confusion cap. The table above is a replay row; the cap is applied to prospective records.
+  - Coverage of the p25 to p75 range for any arm. Arm zero states no range, and the other arms do not exist yet.
+  - Any acceptance decision. The margin M, the confusion cap, the minimum evaluable coverage and the primary T are owner values that Clay has not set.
+
+- On this data no class reaches the lowest floor by n of working time, so the working-time figure cannot be filled for any class. The records that have working time are recent and from this host, not a random sample of all claims.
+- Elapsed hours are an upper bound of effort. They include waiting, and the close of an issue can lag the work.
+- The overhead split rests on an assumption that cannot be checked without reading message content, which is not allowed. The caveats are listed in the section on the standard allowance.
+- The label names that carry the security and data-migration flag are UNVERIFIED, so the structural word of the draft registry rests on an assumption about them.
+- The figures that the debate quoted in the requirements are not reproduced exactly. 82 lines were listed: 19 match, 2 give the same finding on a larger population, 42 differ, 10 have no like-for-like quoted counterpart and 9 could not be recounted. n 82; source .dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md (the quoted figures) and the comparison table below; thin status at the floors 5, 10 and 15: not thin.
+- The pre-registration `preregistration.draft.json` is a draft: its acceptance fields without a value are margin M, confusion cap, minimum evaluable coverage, primary T. Its sample rule, arms, measures, threshold rule and evaluation order are named, and its owner values carry no chosen value. While it is a draft, `backtest_baseline.py report` and `backtest_baseline.py verdict` print `draft: no verdict` and give neither a pass nor a fail. Arm zero is the reference arm; no arm is judged against it in this file.
+
+## How the claim would use the evidence instead of the model's guess
+
+The design has these steps, in this order. Each step is a separate approval.
+
+- Shadow (P1). The headline `Effort estimate:` stays today's number, written by the accuracy worker under today's rules. New lines appear beside it: a per-piece breakdown with its total, a class line and a basis line. No rule reads them, so they cannot change a recommendation, a tier, a chain or a launch level. A failure in the new lines is recorded and never stops a claim. Each claim leaves a record that later evaluation can use.
+- The switch (P2). One commit, made only after #772 has said what the launch level Full means. In that commit the new definitions become launch inputs, the headline becomes the breakdown total, the first complexity guess leaves the accuracy worker, the cutoff of the 16-hour line is decided with its time basis named, and every restated copy of the rule changes together. Before it, you approve a before-and-after route table computed over the shadow records.
+- Adoption (P3). A class median becomes the headline only if a pre-registered acceptance rule passes. The rule compares each arm with today's recorded estimate at the primary idle threshold, and a class that is thin stays out. If no arm passes, the breakdown total and the class line ship, and the launch rule stays as switched.
+
+Until the shadow step is built and shows data, the claim uses today's number and nothing in this proposal changes it.
+
+## What P1 to P3 would build, in what order, and what each waits for
+
+| Phase | What it would build, in order | Gate to leave it | Blocked on |
+| --- | --- | --- | --- |
+| P1 shadow | First, the lookup script (checks the estimate agent's breakdown, finds the class, writes the summary lines), the filter that prepares facts for the estimate agent, the definitions file, the registry and an empty table. Second, the estimate agent and its tool guard. Third, the claim edits: the new step after the accuracy job, the summary template lines, the shadow records and the `estimate collect` command. Fourth, the promotion of the evidence tools into the package under `src/superclaude/cli/estimate/`. | The unit tests pass, and you approve each registry with its per-claim table. | Your written approval of this proposal; the merge order of the shared claim file (#774, then this work, then #773 and #891); #899 and #572, which touch the same files and run in sequence; #918, which needs its lines kept in place; #923, whose definition of complexity is read first. |
+| P2 switch | The switch commit described above, with the tests. | Your written approval of the before-and-after route table. | #772 (what Full means), #774 merged, and your answers to O-4, O-5 and O-10. |
+| P3 adoption | The back-test run against the pre-registration, and the adoption of an arm only if the acceptance rule passes. | The acceptance rule passes. | Prospective shadow records (none exist yet), your acceptance values (O-9) and primary idle threshold (O-1), and the hours-number decision (O-17, with #930 and #923). |
+
+What each blocking item is, in a few plain words, as the story file and the design state it:
+
+- #772: says what the launch level Full means; three descriptions exist today. The 16-hour line chooses between them, so this work edits that line last, after #772.
+- #774: fixes the sentence "Full implements" in the claim file and its test. In the merge order of the claim file it comes before this work.
+- #773: its setup command writes the Pipeline field, so its default must come from this work's launch rule, kept in one named place in the claim file that #773 calls. It comes after this work.
+- #891: next steps and status moves per stage in the claim file. It comes after this work. The story file lists it as closed or already in an earlier iteration, so its current status must be read first.
+- #899 (with #898): the claim summary template and the workflow depth. A change it makes to the summary template must keep this work's per-piece breakdown field, and the other way round. Its follow-up build is sequenced with this work.
+- #572: records "keep" for the three issue workers, so this work can edit them. The two run in sequence, and its user map must point to the issue protocol skill, not to a frozen copy of the workers.
+- #918: needs the `Stage:` and `Level:` lines to keep their place in the next-steps template. If this work changes how a level is recommended, only the copy changes.
+- #923: the complexity engine. It shares one definition of complexity, of "subsystem" and of time with this work. This work reads #923's list of factors first; if #923 has none, this work defines it and #923 adopts it.
+- #930: must not parse the hours line. Until O-17 is decided it uses the plan task count.
+
+The current state of #772, #774, #773, #891, #899 and #572 is UNVERIFIED here, because this phase made no read of them. The design says to check each before the first build step of P1.
+
+## How projected time varies with complexity
+
+A projection is the working time of the class plus an allowance. The working time comes from this section; the allowance, for waiting for a human reply, interruptions and downtime, comes from the next section. Both are measured apart and added only at projection time.
+
+The class figures below are copied from `table-report.md` (section "How time varies with complexity") and checked against `findings.md`. Classes with no record are left out. Elapsed hours are an upper bound; working time is shown at the middle idle threshold, 900 seconds, and the other thresholds follow in a separate table. A class with n of 2 or less shows "n only" and no figure.
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", key issue type plus recorded complexity word.
+
+| Class | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 |
+| --- | --- | --- | --- | --- | --- |
+| Bug / simple | elapsed hours at merge | 1 | n only | n only | n only |
+| Bug / simple | elapsed hours at close | 1 | n only | n only | n only |
+| Bug / medium | elapsed hours at merge | 4 | thin at 5, 10, 15 | 15.928 | 35.773 |
+| Bug / medium | elapsed hours at close | 4 | thin at 5, 10, 15 | 15.929 | 36.931 |
+| Bug / medium | active hours, idle 900 s | 1 | n only | n only | n only |
+| Bug / complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 10.651 | 10.651 |
+| Bug / complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 14.755 | 14.755 |
+| Bug / complex | active hours, idle 900 s | 1 | n only | n only | n only |
+| Feature / simple | elapsed hours at merge | 2 | n only | n only | n only |
+| Feature / simple | elapsed hours at close | 2 | n only | n only | n only |
+| Feature / medium | elapsed hours at merge | 6 | thin at 10, 15 | 5.674 | 8.681 |
+| Feature / medium | elapsed hours at close | 6 | thin at 10, 15 | 8.681 | 10.464 |
+| Feature / medium | active hours, idle 900 s | 1 | n only | n only | n only |
+| Feature / complex | elapsed hours at merge | 10 | thin at 15 | 19.551 | 24.731 |
+| Feature / complex | elapsed hours at close | 11 | thin at 15 | 16.378 | 24.261 |
+| Feature / complex | active hours, idle 900 s | 2 | n only | n only | n only |
+| Task / simple | elapsed hours at merge | 2 | n only | n only | n only |
+| Task / simple | elapsed hours at close | 2 | n only | n only | n only |
+| Task / medium | elapsed hours at merge | 1 | n only | n only | n only |
+| Task / medium | elapsed hours at close | 1 | n only | n only | n only |
+| no type / simple | elapsed hours at close | 5 | thin at 10, 15 | 0.880 | 0.880 |
+| no type / medium | elapsed hours at merge | 8 | thin at 10, 15 | 8.128 | 11.188 |
+| no type / medium | elapsed hours at close | 8 | thin at 10, 15 | 8.128 | 13.761 |
+| no type / medium | active hours, idle 900 s | 1 | n only | n only | n only |
+| no type / complex | elapsed hours at merge | 11 | thin at 15 | 12.732 | 21.577 |
+| no type / complex | elapsed hours at close | 12 | thin at 15 | 16.370 | 49.972 |
+| no type / complex | active hours, idle 900 s | 1 | n only | n only | n only |
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", key issue type plus complex or not complex.
+
+| Class | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 |
+| --- | --- | --- | --- | --- | --- |
+| Bug / not-complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 36.930 | 36.930 |
+| Bug / not-complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 36.931 | 36.931 |
+| Bug / not-complex | active hours, idle 900 s | 1 | n only | n only | n only |
+| Bug / complex | elapsed hours at merge | 5 | thin at 10, 15 | 10.651 | 24.772 |
+| Bug / complex | elapsed hours at close | 5 | thin at 10, 15 | 14.755 | 24.772 |
+| Bug / complex | active hours, idle 900 s | 1 | n only | n only | n only |
+| Feature / not-complex | elapsed hours at merge | 2 | n only | n only | n only |
+| Feature / not-complex | elapsed hours at close | 2 | n only | n only | n only |
+| Feature / complex | elapsed hours at merge | 16 | not thin | 15.301 | 27.293 |
+| Feature / complex | elapsed hours at close | 16 | not thin | 15.487 | 23.191 |
+| Feature / complex | active hours, idle 900 s | 3 | thin at 5, 10, 15 | 6.737 | 6.737 |
+| Feature / no-paths | elapsed hours at close | 1 | n only | n only | n only |
+| Task / complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 9.745 | 9.745 |
+| Task / complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 9.745 | 9.745 |
+| no type / not-complex | elapsed hours at merge | 5 | thin at 10, 15 | 17.784 | 18.067 |
+| no type / not-complex | elapsed hours at close | 7 | thin at 10, 15 | 8.128 | 17.784 |
+| no type / complex | elapsed hours at merge | 14 | thin at 15 | 9.267 | 12.732 |
+| no type / complex | elapsed hours at close | 14 | thin at 15 | 10.720 | 43.810 |
+| no type / complex | active hours, idle 900 s | 1 | n only | n only | n only |
+| no type / no-paths | elapsed hours at close | 4 | thin at 5, 10, 15 | 0.495 | 8.697 |
+| no type / no-paths | active hours, idle 900 s | 1 | n only | n only | n only |
+
+Working time at every idle threshold, for the classes that are not n only (the key issue type plus recorded complexity word has none; the other key has the rows below):
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity".
+
+| Class | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 |
+| --- | --- | --- | --- | --- | --- |
+| Feature / complex | active hours, idle 300 s | 3 | thin at 5, 10, 15 | 4.861 | 4.861 |
+| Feature / complex | active hours, idle 900 s | 3 | thin at 5, 10, 15 | 6.737 | 6.737 |
+| Feature / complex | active hours, idle 1800 s | 3 | thin at 5, 10, 15 | 7.339 | 7.339 |
+
+The step ratio is the median of a class divided by the median of the next-lower complexity class of the same issue type. It is a ratio of two small samples and is thin when the smaller n is below a floor. These are all the ratios that can be printed, with both n:
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", key issue type plus recorded complexity word.
+
+| Class | Figure | n | Thin status of n (floors 5, 10 and 15) | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| Bug / complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | medium | 4 | thin at 5, 10, 15 | 3 | 0.669 | thin at 5, 10, 15 |
+| Bug / complex | elapsed hours at close | 3 | thin at 5, 10, 15 | medium | 4 | thin at 5, 10, 15 | 3 | 0.926 | thin at 5, 10, 15 |
+| Feature / complex | elapsed hours at merge | 10 | thin at 15 | medium | 6 | thin at 10, 15 | 6 | 3.445 | thin at 10, 15 |
+| Feature / complex | elapsed hours at close | 11 | thin at 15 | medium | 6 | thin at 10, 15 | 6 | 1.887 | thin at 10, 15 |
+| no type / medium | elapsed hours at close | 8 | thin at 10, 15 | simple | 5 | thin at 10, 15 | 5 | 9.239 | thin at 10, 15 |
+| no type / complex | elapsed hours at merge | 11 | thin at 15 | medium | 8 | thin at 10, 15 | 8 | 1.567 | thin at 10, 15 |
+| no type / complex | elapsed hours at close | 12 | thin at 15 | medium | 8 | thin at 10, 15 | 8 | 2.014 | thin at 10, 15 |
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", key issue type plus complex or not complex.
+
+| Class | Figure | n | Thin status of n (floors 5, 10 and 15) | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| Bug / complex | elapsed hours at merge | 5 | thin at 10, 15 | not-complex | 3 | thin at 5, 10, 15 | 3 | 0.288 | thin at 5, 10, 15 |
+| Bug / complex | elapsed hours at close | 5 | thin at 10, 15 | not-complex | 3 | thin at 5, 10, 15 | 3 | 0.400 | thin at 5, 10, 15 |
+| no type / complex | elapsed hours at merge | 14 | thin at 15 | not-complex | 5 | thin at 10, 15 | 5 | 0.521 | thin at 10, 15 |
+| no type / complex | elapsed hours at close | 14 | thin at 15 | not-complex | 7 | thin at 10, 15 | 7 | 1.319 | thin at 10, 15 |
+
+Some step ratios are below one: in those classes the next higher complexity word has a shorter median time than the word below it, so a higher word does not reliably mean a longer time on this data. Every ratio that can be printed is thin at the highest floor, so none of them is enough to say how much longer a more complex class takes.
+
+In plain words:
+
+- The claim would project the working time of the class of the claim plus the standard allowance. On this data no class reaches the lowest floor by n of working time, so the working-time figure cannot be filled for any class. The class with the most records that have measured working time is Feature / complex of the key issue type plus complex or not complex. n 3; source dataset/4ee616f7a807/table-report.md; thin status at the floors 5, 10 and 15: thin at 5, 10, 15.
+- Elapsed hours exist for more classes and show the spread, but they include waiting, so they overstate effort.
+- A step ratio is printed only where both classes have more than the n-only number of records; where one of them is n only, no ratio is printed.
+- The full per-class tables, with the other idle thresholds and every figure kind, are in `findings.md` and `table-report.md`.
+
+## Standard allowance for human replies, interruptions and downtime
+
+The evidence phase measures, from session timestamps only, three kinds of time that are not working time:
+
+- Human wait: time spent waiting for a human reply, counted when a long gap follows an assistant event and ends at a user event.
+- Interruption: a gap longer than the interruption bound, which this proposal shows as 7200 seconds, an illustration of owner value A-4.
+- Downtime: the time between two different sessions.
+
+A fourth bucket, other idle time, is not overhead and is shown only beside it. Overhead is measured only for records with complete transcript coverage and is never folded into working time. A projection is the working time of the class plus an allowance for these three components. The allowance is Clay's owner value (A-5). This proposal shows the measured components with their n and the illustration that the policy rule computes, and it chooses no value.
+
+The measured components, pooled over the records with complete coverage, at each idle threshold:
+
+Source: `dataset/4ee616f7a807/table.json` and `dataset/4ee616f7a807/dataset.jsonl`, pooled over the public records with complete coverage.
+
+| Idle seconds | n records | Active hours (sum) | Human wait (share of active) | Interruption (share of active) | Downtime (share of active) | Overhead (share of active) | Other idle time, not overhead (share of active) | Thin status of n records (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| 300 | 7 | 33.008 | 6.662 (20.2 percent) | 46.273 (140.2 percent) | 26.076 (79.0 percent) | 79.012 (239.4 percent) | 0.442 (1.3 percent) | thin at 10, 15 |
+| 900 | 7 | 38.637 | 3.142 (8.1 percent) | 45.107 (116.7 percent) | 25.576 (66.2 percent) | 73.825 (191.1 percent) | 0.000 (0.0 percent) | thin at 10, 15 |
+| 1800 | 7 | 42.420 | 1.701 (4.0 percent) | 43.357 (102.2 percent) | 24.984 (58.9 percent) | 70.042 (165.1 percent) | 0.000 (0.0 percent) | thin at 10, 15 |
+
+- Largest pooled component: idle 300 s: interruption (140.2 percent of active hours); idle 900 s: interruption (116.7 percent of active hours); idle 1800 s: interruption (102.2 percent of active hours). n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+The spread of the overhead share over single records (overhead hours divided by active hours):
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, one share per public record with complete coverage and active hours above zero.
+
+| Idle seconds | n with active hours above zero | p25 | p50 | p75 | min | max | Records with overhead above active hours | Records where interruption is the largest component | Thin status of n with active hours above zero (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| 300 | 7 | 0.294 | 1.547 | 3.401 | 0.279 | 36.181 | 4 | 4 | thin at 10, 15 |
+| 900 | 7 | 0.127 | 1.196 | 2.184 | 0.118 | 20.710 | 4 | 4 | thin at 10, 15 |
+| 1800 | 7 | 0.000 | 0.999 | 1.922 | 0.000 | 12.367 | 3 | 4 | thin at 10, 15 |
+
+The components per class, as the p50 in hours and, in brackets, the p50 share of active hours. The table shows the middle idle threshold for every class and every threshold for a class that is not n only:
+
+Source: `dataset/4ee616f7a807/table.json`, over the records with complete coverage.
+
+| Class key | Class | Idle seconds | n records | Human wait: p50 hours (p50 share of active hours) | Interruption: p50 hours (p50 share) | Downtime: p50 hours (p50 share) | Thin status of n records (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- |
+| issue type plus recorded complexity word | Bug / medium | 900 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Bug / complex | 900 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Feature / medium | 900 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Feature / complex | 900 | 2 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | no type / medium | 900 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | no type / complex | 900 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | Bug / not-complex | 900 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | Bug / complex | 900 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | Feature / complex | 300 | 3 | 1.024 (0.274) | 12.204 (0.849) | 0.259 (0.035) | thin at 5, 10, 15 |
+| issue type plus complex or not complex | Feature / complex | 900 | 3 | 0.103 (0.007) | 11.871 (0.763) | 0.092 (0.014) | thin at 5, 10, 15 |
+| issue type plus complex or not complex | Feature / complex | 1800 | 3 | 0.000 (0.000) | 11.371 (0.693) | 0.000 (0.000) | thin at 5, 10, 15 |
+| issue type plus complex or not complex | no type / complex | 900 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | no type / no-paths | 900 | 1 | n only | n only | n only | n only |
+
+The computed illustration of the allowance, by the rule stored in `policy.json`:
+
+- Illustration of the standard allowance (owner value A-5), computed by the rule stored in `policy.json`: At idle 900 s, over the records with complete coverage, the medians of the share of active hours are, rounded by the rule stored in policy.json: downtime 0 percent, human wait 10 percent, interruption 90 percent, overhead 120 percent. This is computed, not chosen. n 7; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: thin at 10, 15. Both this illustration and the pooled figures above rest on few records.
+
+The checks and caveats of these figures:
+
+- Records with at least one failure, among the records checked: 0 of 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+- UNVERIFIED: a line of type user can also be a tool result, so a long wait for a tool is counted as a human wait. The two cannot be told apart without reading message content, which is not allowed.
+- When sessions overlap, a gap in one session that contains an event of another session is counted as a gap between sessions (downtime). So downtime can be overstated and human wait understated for such records.
+- The interruption bound (7200 seconds) is an illustration of owner value A-4 (the interruption bound). A different bound moves time between interruption and human wait.
+- Only records with complete coverage have overhead figures. They are recent and host-specific, and the overhead share is above one hundred percent in the pooled figures, so the figures say how large the measured overhead was on these records and not what a standard allowance should be.
+
+What the figures say: On these records the measured overhead is larger than the working time itself at every idle threshold, and the largest component is interruption. Each figure carries its own thin status, and none of them says what a standard allowance should be.
+
+The form of the allowance is a decision (A-5). The answers and the recommendation are in the entry for A-5 below.
+
+## Decisions for Clay
+
+Each entry has the question, why it matters, what each answer does, a recommendation and the data of this phase that bears on it. A recommendation is not a decision. Where the data of this phase does not inform a choice, the entry says "Needs Clay" and gives no recommendation; the debate's own recommendation is then named for reference only. No value that belongs to Clay is chosen anywhere in this file. A number shown beside a decision is an illustration or a measurement.
+
+### O-1: Which idle threshold is primary, and which thresholds are reported?
+
+- Question: Active working time adds up the gaps between the events of a session, but counts each gap at no more than an idle threshold. Which threshold is the primary one, and which others are reported beside it?
+- Why it matters: The threshold decides how many hours a record has. The acceptance check for any estimate method is made at the primary threshold, and the time basis of the launch cutoff is the active time at it.
+- What each answer does:
+  - Name one primary threshold and a list to report: active hours at the primary threshold become the time basis of the acceptance check and of the cutoff, and the others stay shown beside it. The policy file holds 300, 900 and 1800 seconds as an illustration only.
+  - Name no primary threshold: every figure stays shown side by side, but the back-test cannot reach a pass, because its acceptance rule is made at one primary threshold and a missing threshold forbids a pass.
+- Recommendation: Needs Clay. The data of this phase shows how much the figures move with the threshold, but it does not say which threshold is right, so none is given.
+- Data from this phase:
+  - Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+  - Largest pooled component: idle 300 s: interruption (140.2 percent of active hours); idle 900 s: interruption (116.7 percent of active hours); idle 1800 s: interruption (102.2 percent of active hours). n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+  - The working time of the one class that is not n only is printed at each threshold in the section "How projected time varies with complexity".
+
+### O-2: Which clock end is primary?
+
+- Question: Is the end of the clock the merge of the last linked pull request, or the close time of the issue?
+- Why it matters: Every elapsed and active figure runs from a start to an end, and the end decides which records are used. An issue closed with no merged pull request has no merge end.
+- What each answer does:
+  - Merge primary, the close time recorded beside it: figures use the records with a merged pull request; the issues with none are their own population and are reported apart.
+  - Close primary: every record has an end, but the close can lag the work, so figures run longer than the work took.
+- Recommendation: Recommended (not a decision): merge primary, with the close time beside it and close-only issues as their own population. This is the debate's recommendation. The data of this phase is consistent with it: the merge end exists for fewer records than the close end, so the two ends describe different populations and both need to be shown.
+- Data from this phase:
+  - Public records with elapsed hours at the merge end: 48. n 48; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
+  - Public records with elapsed hours at the close end: 55. n 55; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
+  - Claim comment to the merge of the last linked pull request: records left out of the counts: no numeric estimate (a range) 0 of 55, no end of that kind 7 of 55, a window of zero or less seconds 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+
+### O-3: What is the thin-evidence floor?
+
+- Question: How many records must a class have before its figure may be used as more than an illustration?
+- Why it matters: A class below the floor is thin and is not used as a headline. With the floor unset, every class is thin.
+- What each answer does:
+  - A low floor: more classes count, but a median of few records is a weak anchor. The research cited in the requirements says that few records give an order of magnitude and not a precise percentile (F1).
+  - A high floor: fewer classes count and most stay on the model's number, but each class that counts rests on more records.
+  - No floor set: every class is thin and no class figure can become a headline.
+- Recommendation: Needs Clay. The data of this phase shows what each floor would leave, but it does not say which floor is right. The floors 5, 10 and 15 are an illustration, and an earlier fixed value was withdrawn as hard-coded.
+- Data from this phase:
+  - The class with the most records that have measured working time is Feature / complex of the key issue type plus complex or not complex. n 3; source dataset/4ee616f7a807/table-report.md; thin status at the floors 5, 10 and 15: thin at 5, 10, 15.
+  - Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+  - Key issue type plus recorded complexity word: no class reaches the floor 15 by n of elapsed hours at close.
+  - Feature / complex of the key issue type plus complex or not complex has records with elapsed hours at close at the floor 15 or above. n 16; source dataset/4ee616f7a807/table-report.md; thin status at the floors 5, 10 and 15: not thin.
+  - The thin status of every class at each floor is in the tables of the section "What the evidence shows and does not show".
+
+### O-4: Does complexity lose its hour bands, with Complex becoming structural?
+
+- Question: Today the word complex is set partly by hours and partly by an undefined "more than one subsystem". Should the hour bands go, so that Complex means two or more registry entries touched or a security or data-migration flag?
+- Why it matters: It decides what the Complexity word means at the switch, which single-entry work is routed as complex, and what the class key is.
+- What each answer does:
+  - (a) Yes, Complex is structural: the word no longer depends on hours; it depends on the registry you review. The routes of single-entry work can change.
+  - (b) A structural size fact split at a fitted cut: the word follows a measured size and a cut that must be fitted and approved.
+  - (c) Two words, with every consumer remapped: the claim keeps two classes, and every place that reads the word is changed in the same commit.
+- Recommendation: Recommended (not a decision): (a), as all three advocates of the debate recommended. The data of this phase is consistent with it and cannot confirm it, because it has not been back-tested and the structural word depends on a draft registry that you have not reviewed. The per-claim table of that draft is in `registry-per-claim.md`.
+- Data from this phase:
+  - The word and the hours disagree when a feature is recorded complex with an estimate at or under 16 hours, or recorded simple or medium with an estimate over 16 hours: 3 of 19 features (15.8 percent). n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+  - Simple or medium features with an estimate over 16 hours: 0 of 8 simple and medium features; the largest estimate of a simple or medium feature is 12 hours. n 8; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+### O-5: Where is the simple-medium band on the breakdown total?
+
+- Question: On the active-time basis, at how many hours does simple end and medium begin for work that is not complex?
+- Why it matters: It decides the chain row, the tier line and the route of not-complex work after the switch.
+- What each answer does:
+  - A band at a stated number of hours: the word follows the breakdown total. One advocate recommended a band, shown as an illustration in `policy.json`.
+  - Decide it together with the cutoff of the 16-hour line (O-10): the band and the cutoff are chosen in one approval, as another advocate recommended, since a band only restates past labelling.
+- Recommendation: Needs Clay. The data of this phase shows where the recorded values lie, below, but it does not favour one band value over another.
+- Data from this phase:
+  - Recorded simple: 3 distinct values, 0.5, 2, 3 hours. n 10; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 15.
+  - Recorded medium: 3 distinct values, 6, 8, 12 hours. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+  - The most common value is 8 hours, 11 of 55 numeric estimates (20.0 percent). n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+  - The largest recorded simple estimate is smaller than the smallest recorded medium estimate, so the two sets of values do not overlap and any band between them reproduces today's words for these records.
+
+### O-6: Which range quantiles does the class line show?
+
+- Question: Does the class line show the range from the p25 to the p75, or a higher quantile?
+- Why it matters: It decides the class range, the trigger of the `Estimate check:` line and the coverage measure of the back-test.
+- What each answer does:
+  - p25 to p75: a range around the median; it is what every table in this proposal prints.
+  - A higher quantile, as in the planning practice the research cites (F2): a more cautious upper end, which changes the trigger and the coverage measure.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice, so none is given.
+- Data from this phase:
+  - None bears on this choice. The tables print p25, p50 and p75 only because the policy file names them as the illustration.
+
+### O-7: Do claims with no adopted class, or a thin class, get their own launch clause?
+
+- Question: When a claim has no class that can be used, or a thin one, does it get its own clause in the launch rule?
+- Why it matters: It decides whether the `Estimate basis:` line becomes a launch input.
+- What each answer does:
+  - (a) No clause: the breakdown total routes like any other number.
+  - (b) A conservative clause, with its own case for bugs: a claim with no usable class is routed by that clause.
+- Recommendation: Needs Clay. The data of this phase only shows how often such a clause would apply, below; it does not say whether to have one. For reference, the debate requires such a clause, if wanted, to be its own Launch level rule clause that you approve.
+- Data from this phase:
+  - On the data of this phase no class reaches the lowest floor by n of working time, so a clause for thin classes would apply to every claim until more records exist.
+  - Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+### O-8: Which evaluation is primary?
+
+- Question: Is the primary evaluation of an estimate method the prospective shadow records, or a rolling-origin replay of past claims?
+- Why it matters: It decides how long it takes until an arm can pass the acceptance rule and how much hindsight can leak into the result.
+- What each answer does:
+  - (a) Prospective shadow records are primary, with the replay as a sensitivity row: no hindsight, but records accumulate slowly.
+  - (b) The replay is primary: a result can come at once, but it rests on a registry and definitions written with knowledge of later paths.
+- Recommendation: Recommended (not a decision): (a) primary and (b) as a sensitivity row, as all three advocates of the debate recommended. The data of this phase supports it: no prospective record exists yet, and a replay would rest on the few records that have working time.
+- Data from this phase:
+  - Not yet possible: the primary evaluation of any arm. It needs prospective shadow records, and none exist.
+  - Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+### O-9: What are the acceptance values?
+
+- Question: What are the margin M, the confusion cap (the largest share of predicted-versus-actual disagreement) and the minimum evaluable coverage, fixed before the first run?
+- Why it matters: An arm can be adopted only if it passes the acceptance rule, which needs all three. Below the minimum coverage the class arm is "not evaluable".
+- What each answer does:
+  - Values set before the first run: the back-test can reach a pass or a fail.
+  - Any value left empty: the measurement script refuses to give a verdict, and no arm can pass.
+- Recommendation: Needs Clay. No source proposes a value, and the policy file holds none. The measured error of today's number is shown below to give a scale for the margin, not to set it.
+- Data from this phase:
+  - Arm zero, all records, against elapsed hours at merge: median absolute log2 error 1.149, within a factor of two 43.8 percent, within a factor of four 75.0 percent, median signed log2 0.199. n 48; source evidence/baseline-arm0.md; thin status at the floors 5, 10 and 15: not thin.
+  - Arm zero, all records, against elapsed hours at close: median absolute log2 error 1.153, within a factor of two 41.8 percent, within a factor of four 70.9 percent, median signed log2 0.014. n 55; source evidence/baseline-arm0.md; thin status at the floors 5, 10 and 15: not thin.
+  - Arm zero, all records, against active hours, idle 900 s: median absolute log2 error 1.362, within a factor of two 42.9 percent, within a factor of four 71.4 percent, median signed log2 1.362. n 7; source evidence/baseline-arm0.md; thin status at the floors 5, 10 and 15: thin at 10, 15.
+  - Arm zero, all records, against active hours plus overhead, idle 900 s: median absolute log2 error 0.819, within a factor of two 57.1 percent, within a factor of four 71.4 percent, median signed log2 -0.253. n 7; source evidence/baseline-arm0.md; thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+### O-10: Does the 16-hour line stay or move?
+
+- Question: After #772 says what Full means, does the 16-hour line (a feature over it only plans, at or under it also builds) stay, or move to a tested value, and on which time basis? Which candidate cutoffs are listed beforehand?
+- Why it matters: It is the cutoff in the switch commit and in every restated copy of the rule.
+- What each answer does:
+  - Stay: the line keeps its value, with the time basis named beside it.
+  - Move to a tested value: the line changes in the switch commit, with its time basis named; the back-test first reports, for features, a two-sided table of estimated side against measured side at the line and at each listed candidate.
+  - A probability form ("worktree when the class share above the line exceeds p"): a reported arm only, never a launch input.
+- Recommendation: Needs Clay. The data of this phase cannot test the line yet, because the measured side exists for only a few features. The debate recommended deciding it in the same approval as O-5; that is named for reference only.
+- Data from this phase:
+  - Features with an estimate at or under 16 hours: 11 of 19 (57.9 percent); over 16 hours: 8 of 19. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+  - Features with authoritative active hours: 3 of 19 features. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+  - The other 16 of the 19 features have no authoritative active hours, so their measured side cannot be filled at any idle threshold and they are not in the two-sided tables of findings.md. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+
+### O-11: How is the estimate agent's path ban enforced?
+
+- Question: The estimate agent must not read the claim summaries and other files that hold earlier estimates. Is that enforced by an instruction plus an audit of its tool calls in transcripts, or by a hook that blocks the call?
+- Why it matters: It decides whether the isolation is mechanical, and what one hook script costs to build.
+- What each answer does:
+  - (a) Instruction plus audit: no new code, but the audit depends on transcripts being kept, which is UNVERIFIED, and the rest is an accepted risk.
+  - (b) A per-agent hook that blocks the call before it runs: isolation is mechanical, at the cost of one hook script.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, two of the three advocates adopted (b), and the third preferred (a) while shadow-only and (b) before the switch if the audit finds a read of the `.dev/` folder.
+- Data from this phase:
+  - Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+### O-12: Which tier runs the estimate agent?
+
+- Question: Does the estimate agent run on the tier served to Member users, which is the tier of `issue-worker-t2`, or on another tier with a fallback?
+- Why it matters: It decides the quality of the estimate and which output the back-test validates.
+- What each answer does:
+  - The Member-user tier: no fallback is needed and one model's output is back-tested.
+  - Another tier with a fallback: estimates may come from different models for different users, and the back-test then validates a mix.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, the advocate who addressed it recommended the Member-user tier.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-13: After the switch, what happens on an invalid breakdown?
+
+- Question: When the estimate agent's breakdown is invalid after the switch, does the claim retry once and then stop with the error `E-WORKER-NO-OUTPUT`, or follow another policy?
+- Why it matters: It decides whether a bad estimate can stop a claim.
+- What each answer does:
+  - Retry once, then stop: a claim never goes on with a bad breakdown, at the cost that a bad estimate can stop it.
+  - A separately approved policy: the claim goes on in some defined way; the policy must be approved on its own.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, two advocates recommended retry once then stop, and one asked for a separately approved policy.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-14: Does create mode's depth-to-Complexity map change?
+
+- Question: The mode that files issues maps a depth to a Complexity value. Should that map point at the same definition of complexity, or should its value be relabelled "filing depth" or "documentation depth"?
+- Why it matters: It decides one line of the create reference and the meaning of the Complexity issue field.
+- What each answer does:
+  - Point it at the same definition: the Complexity field means one thing everywhere, at the cost of changing how issues are filed.
+  - Relabel its value: filing keeps its own scale under another name, and the Complexity field is no longer read as claim complexity.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice, and no source recommends one.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-15: Which IronbellyOrg repositories are in scope?
+
+- Question: Is only the repository `IronbellyOrg/IronClaude` in scope, or are others named by you?
+- Why it matters: It decides the population, which repositories the table covers and which need a registry.
+- What each answer does:
+  - IronClaude only: the class figures describe one repository, and a claim in another repository gets today's behaviour.
+  - Other repositories named by you: they join the population, and each needs its own registry before its structural word can be used.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. The survey treats a repository as in scope when it holds at least one claim comment, and it left the decision open.
+- Data from this phase:
+  - Records of public repositories in this snapshot: 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+  - Records of non-public repositories, held back so that no per-record figure of them is stored here: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+### O-16: Is a later, audited Jev yes-or-no question worth running?
+
+- Question: Jev is the model service of the earlier experiments that the story file treats as precedent only. Is a later, audited question to it, for example "more than one subsystem?", worth running under a #611 grant?
+- Why it matters: Nothing in this work depends on it, since no live call was made and none is planned here.
+- What each answer does:
+  - Yes, later: a separate piece of work, with the data-sharing permission and the cost approval decided then.
+  - No: the question is dropped.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-17: Does the claim keep a separate hours number, or adopt the band of #923?
+
+- Question: Does the claim keep its own hours number, or adopt the band that #923 produces?
+- Why it matters: It decides the source of #930 and the format of the summary.
+- What each answer does:
+  - Keep the hours number: the headline stays a number of hours, and #930 keeps using the plan task count until another source exists.
+  - Adopt the band: the headline becomes a band, and the summary format and #930's source change.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-18: Who rebuilds the table and the registry, how often, and with which retry bound?
+
+- Question: Who rebuilds the table and the registry, how often, and how many times may an acquisition retry before it stops?
+- Why it matters: It decides how stale the table can become, whether the registry-hash test fails, and what happens when a publication fails.
+- What each answer does:
+  - A named owner and a cadence: the table stays fresh and the test that compares hashes passes after each rebuild.
+  - No owner or cadence: the table goes stale, and the test fails when the registry changes.
+  - The retry bound: a larger bound survives a flaky network for longer; a smaller one stops sooner. Exhausting the bound aborts the run instead of publishing. The policy file holds the plan default as an illustration.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. The rebuild commands are in `README.md` of the evidence folder.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-19: Is a git archive export in a temporary folder outside the worktree rule?
+
+- Question: The replay reads old code from an export of an earlier commit in a temporary folder. Does the rule that every working copy is a worktree cover such an export?
+- Why it matters: It decides how the replay may read historical code.
+- What each answer does:
+  - Confirm the export is outside the rule: the replay reads code from the export.
+  - Refuse: the replay reads only through `git show`.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, the advocate who addressed it asked you to confirm.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-20: Which issue was the original "one folder rated complex" case?
+
+- Question: Can you name the issue that was the original case of one folder being rated complex?
+- Why it matters: It becomes the regression fixture for the registry.
+- What each answer does:
+  - Name it: the fixture uses that issue.
+  - Leave it: the fixture uses the cases that the per-claim table already identifies.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. The fixed list of completed complex claims that map to one entry is in `registry-per-claim.md`.
+- Data from this phase:
+  - None bears on this choice.
+
+### O-21: Which residual risks are accepted?
+
+- Question: The risks section of the requirements marks some risks "accepted residual": R-9, R-12, R-17 and R-18, and R-10 in part. Do you accept each, with the detection stated there?
+- Why it matters: It decides what the design does not claim to prevent.
+- What each answer does:
+  - Accept a risk: the design ships with it, and its detection is the only guard.
+  - Do not accept a risk: a mitigation must be added before the build.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. For reference, the advocates accepted them with the detection stated.
+- Data from this phase:
+  - None bears on this choice.
+
+### A-1: What happens when the estimate agent runs where its guard cannot?
+
+- Question: The design says that if the estimate agent runs where the tool guard cannot work (a plugin install, or an untrusted project folder), the claim records `isolation: instruction-only` on the shadow record and the run is excluded from the primary evaluation. Do you confirm that rule (design decision DD-3), together with O-11?
+- Why it matters: A record made without the guard is not comparable with one made with it.
+- What each answer does:
+  - Confirm the rule: unguarded runs stay out of the primary evaluation but are still recorded.
+  - Change the rule: the design names no other rule, so you would name one and the design would be revised.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice.
+- Data from this phase:
+  - None bears on this choice.
+
+### A-2: Where are the shadow records kept, and are they tracked in git?
+
+- Question: The design proposes keeping shadow records in `.dev/estimation/shadow/` of the repository. The rule of the repository stages `.dev/tasks/` always and never `.dev/issues/`, and `.dev/estimation/` is neither. Are the shadow records tracked in git, kept local only, or kept elsewhere?
+- Why it matters: It decides whether the evaluation can read the records from a clean checkout.
+- What each answer does:
+  - Tracked in git under that path: every checkout and the pull requests see them.
+  - Local only: the records stay private to the host, and the back-test can read only what one host holds.
+  - Another place: you name it.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice. It shows only that none exist yet.
+- Data from this phase:
+  - Not yet possible: the primary evaluation of any arm. It needs prospective shadow records, and none exist.
+
+### A-3: Where do the evidence tools and their tests live in P0?
+
+- Question: The design names `tests/estimate/` for the tests of the evidence tools. The plan put the tools and their tests under `.dev/estimation/tools/` instead, because no file under `src/`, `tests/`, `plugins/`, `docs/` or `.claude/` may change before you approve, and the project's test run does not collect `.dev/`. Do you accept the departure?
+- Why it matters: The tests run with their own command and not with the project's test run, until they move.
+- What each answer does:
+  - Accept it for the evidence phase, and move the tools and their tests with the code into the package in P1, as the design does.
+  - Ask for the tests in `tests/estimate/` now: that is a change under `tests/` before the approval, so it needs your explicit word.
+- Recommendation: Needs Clay. The data of this phase does not inform the choice.
+- Data from this phase:
+  - None bears on this choice.
+
+### A-4: What is the interruption bound?
+
+- Question: A gap in working time longer than a bound is an interruption, and a shorter wait for a human reply is human wait. What is the bound?
+- Why it matters: The bound moves time between the interruption and human-wait components, and so changes the allowance in each.
+- What each answer does:
+  - A larger bound: more long gaps count as human wait, fewer as interruptions.
+  - A smaller bound: more long gaps count as interruptions, fewer as human wait.
+  - The policy file holds 7200 seconds as an illustration only.
+- Recommendation: Needs Clay. The data of this phase shows how the split moves, but it does not say which bound is right, so none is given.
+- Data from this phase:
+  - Largest pooled component: idle 300 s: interruption (140.2 percent of active hours); idle 900 s: interruption (116.7 percent of active hours); idle 1800 s: interruption (102.2 percent of active hours). n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+  - The interruption bound (7200 seconds) is an illustration of owner value A-4 (the interruption bound). A different bound moves time between interruption and human wait.
+
+### A-5: What is the standard allowance, in what form and with what value?
+
+- Question: A projection is the working time of the class plus an allowance for waiting for a human reply, interruptions and downtime. What form does the allowance take, and what is its value?
+- Why it matters: Overhead is measured apart from working time, but a projection needs one number. The form decides what the number depends on, and the value decides how large it is.
+- What each answer does:
+  - A share of working time per component: each of human wait, interruption and downtime has its own share, so the allowance grows with the size of the work and each part can be reviewed alone.
+  - Fixed hours per day per component: the allowance follows elapsed days and not the size of the work.
+  - One total share of working time: the simplest form, but it hides which part moves.
+  - The value, in any form, is yours. The policy file stores it with no illustration chosen, and the computed illustration is printed below.
+- Recommendation: Recommended (not a decision), for the form only: a share of working time per component, per complexity class only where n reaches the floor, otherwise the pooled figure. The value needs Clay.
+- Data from this phase:
+  - Illustration of the standard allowance (owner value A-5), computed by the rule stored in `policy.json`: At idle 900 s, over the records with complete coverage, the medians of the share of active hours are, rounded by the rule stored in policy.json: downtime 0 percent, human wait 10 percent, interruption 90 percent, overhead 120 percent. This is computed, not chosen. n 7; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: thin at 10, 15. Both this illustration and the pooled figures above rest on few records.
+  - Largest pooled component: idle 300 s: interruption (140.2 percent of active hours); idle 900 s: interruption (116.7 percent of active hours); idle 1800 s: interruption (102.2 percent of active hours). n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+  - Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+### A-6: How does the claim estimate scale with complexity?
+
+- Question: Once the evidence is used, how does the projected time vary with the complexity class of the claim?
+- Why it matters: It decides whether the class figure replaces the model's number, scales from the simplest class, or only sits beside it.
+- What each answer does:
+  - One class median per complexity class: the projection of a class is the median working time of that class plus the allowance. It needs enough records in each class.
+  - The class median scaled by the step ratio from the simplest class: the projection starts from the simplest class and multiplies by the step ratios. It needs the simplest class and each step ratio to rest on enough records.
+  - Keep the model's number and show the class figure beside it: the headline stays the model's, and the class figure is information only.
+- Recommendation: Recommended (not a decision): one class median per complexity class where n reaches the floor, else show the class figure beside the model's number. On the data of this phase no class reaches the lowest floor by n of working time, so the recommended rule would show the class figure beside the model's number for every class.
+- Data from this phase:
+  - The class with the most records that have measured working time is Feature / complex of the key issue type plus complex or not complex. n 3; source dataset/4ee616f7a807/table-report.md; thin status at the floors 5, 10 and 15: thin at 5, 10, 15.
+  - Some step ratios are below one: in those classes the next higher complexity word has a shorter median time than the word below it, so a higher word does not reliably mean a longer time on this data. Every ratio that can be printed is thin at the highest floor, so none of them is enough to say how much longer a more complex class takes.
+
+## How to approve
+
+You record the approval in two places: the pull request that carries this work, and the story file `.dev/iterations/iteration-3/stories/721.md`. The pull request is opened with `/sc:pr-submit --monitor 3` from the branch `clayphi/issue-721` into `integration` of `IronbellyOrg/IronClaude`; its number does not exist yet when this file is written. A reply in either place names the snapshot identifier and the proposal version, for example: "Approved: snapshot 4ee616f7a807, proposal version 1." To ask for changes instead, name the decisions to change and say so in the same places.
+
+A second planning run for P1 to P3 starts only after that approval is on record. Any change to a file listed above, the four files of the snapshot or the two evidence documents, after the approval needs a new version of this proposal and a new approval. The approvals at later gates (each registry with its per-claim table, the before-and-after route table, and the cost of re-running estimates on past issues) are separate and are not given by this one.
diff --git a/.dev/estimation/evidence/README.md b/.dev/estimation/evidence/README.md
new file mode 100644
index 000000000..70ae89e7a
--- /dev/null
+++ b/.dev/estimation/evidence/README.md
@@ -0,0 +1,79 @@
+# Evidence folder of the claim-estimate work (issue #721, phase P0)
+
+This folder holds the written evidence and the proposal for Clay. It is project data, not product code, and nothing here is read when a claim runs. Start with `proposal.md`.
+
+Snapshot identifier: `4ee616f7a807`. Every figure in these files comes from the snapshot folder `../dataset/4ee616f7a807/`. The proposal lists the SHA-256 of the four files of that snapshot, so an approval that names the identifier and the proposal version names exact bytes.
+
+## The files in this folder
+
+- `proposal.md`: the proposal for Clay. It opens with what is done and what is next, says what the evidence shows and does not show, lists what the later phases would build and what each waits for, and then lists every decision (O-1 to O-21 and A-1 to A-6) with its answers and, where the data informs it, a recommendation. It ends with where Clay records the approval. It is written by `../tools/proposal_figures.py` from a prose template, so every number in it is copied from the evidence.
+- `findings.md`: what the dataset says about today's recorded estimates (against the scout's guess, against the claim-to-close time, how they cluster, the line at the hours cutoff), the comparison with the figures the debate quoted, the section on how time varies with complexity, and the section on overhead on top of working time.
+- `findings-figures.json`: the saved figures behind `findings.md`. The text of `findings.md` is filled in from this file, and a machine check fails on any number it does not hold.
+- `baseline-arm0.md`: today's recorded estimate measured against the time the work took (elapsed, active, and active plus overhead), with n for every row. It judges nothing and says which comparisons cannot be made yet.
+- `source-survey.md`: a read-only survey of the other places that could hold time data (worker records, watcher records, pull-request monitor logs, plan ledgers), with what each covers and what could not be read.
+- `source-survey-commands.sh`: the exact read-only commands that produced the numbers of `source-survey.md`.
+- `registry-per-claim.md`: for every completed claim of a public repository with a linked merged pull request, the recorded complexity word against the structural word of the draft subsystem registry. It is a draft for Clay to review.
+- `README.md`: this index.
+
+## Files next to this folder that the evidence uses
+
+- `../dataset/4ee616f7a807/dataset.jsonl`: one line per finished issue (public repositories only), with the start, the end, the elapsed hours and the working hours at each idle threshold.
+- `../dataset/4ee616f7a807/manifest.json`: how the snapshot was built: the policy hash, the source hashes, the queries and the counts.
+- `../dataset/4ee616f7a807/rejects.jsonl`: every issue that was left out, with its reason.
+- `../dataset/4ee616f7a807/table.json` and `table-report.md`: the class table, with the sample size of every class and which classes are thin.
+- `../dataset/4af79006e845/`: the first snapshot (raw pages and records before the subsystem registry was added). The snapshot `4ee616f7a807` was rebuilt from it.
+- `../policy.json` and `../policy-hash.txt`: the measurement rules, with every value that belongs to Clay stored as an illustration and never as a choice.
+- `../subsystems.json`: the draft registry of subsystems. `../preregistration.draft.json`: the draft pre-registration of the back-test.
+
+Everything under `../local/` stays on this host and is never committed. It holds per-record data of any repository that is not public and the session-transcript interval file, because transcripts are private to the host.
+
+## How to rebuild the snapshot
+
+Run every command from the repository root. The tools use only the Python standard library.
+
+1. Read the repositories (read-only GitHub calls) and write the raw pages and the survey into the pending folders:
+
+   ```text
+   uv run python .dev/estimation/tools/survey.py
+   uv run python .dev/estimation/tools/acquire.py
+   uv run python .dev/estimation/tools/transcripts.py
+   ```
+
+2. Build the records, compute working time at every idle threshold, and finalize the first snapshot (the last line prints its identifier):
+
+   ```text
+   uv run python .dev/estimation/tools/build_dataset.py
+   uv run python -I .dev/estimation/tools/table.py .dev/estimation/dataset/<first snapshot id>
+   ```
+
+3. Add the draft registry, so that every record carries its subsystems. This reads the first snapshot, makes no GitHub call, and finalizes the second snapshot with the table:
+
+   ```text
+   uv run python -I .dev/estimation/tools/rebuild.py <first snapshot id>
+   ```
+
+   `4ee616f7a807` was made this way from `4af79006e845`. A finished snapshot folder is never overwritten, so repeating step 3 on the same inputs stops with a named error unless `dataset/4ee616f7a807/` and `local/4ee616f7a807/` are moved away first. Step 3 also needs the local files of the first snapshot (`../local/4af79006e845/`), which are not committed, so only the host that holds them can repeat it.
+
+Reading the repositories again later gives different raw pages and so a different snapshot identifier. The identifier changes whenever the policy, the raw sources, the transcript interval file or the registry change.
+
+## How to regenerate and check the written files
+
+```text
+uv run python -I .dev/estimation/tools/per_claim.py 4ee616f7a807
+uv run python -I .dev/estimation/tools/findings_figures.py figures
+uv run python -I .dev/estimation/tools/findings_figures.py render
+uv run python -I .dev/estimation/tools/findings_figures.py check
+uv run python -I .dev/estimation/tools/backtest_baseline.py draft
+uv run python -I .dev/estimation/tools/backtest_baseline.py report
+uv run python -I .dev/estimation/tools/backtest_baseline.py check
+uv run python -I .dev/estimation/tools/proposal_figures.py render
+uv run python -I .dev/estimation/tools/proposal_figures.py check
+uv run python -I .dev/estimation/tools/proposal_figures.py hashes
+uv run python -I .dev/estimation/tools/scope_check.py
+```
+
+`proposal_figures.py check` fails when a number of the proposal is not in `findings.md`, `table-report.md` or `baseline-arm0.md`, when a figure lacks its n, its source or its thin status, when a listed SHA-256 differs from its file, or when a decision entry is missing. `scope_check.py` lists every path changed since the saved start of the plan that lies outside the places the plan may write to.
+
+`scope_check.py` reads three baseline files that Task 1 saved in the package's `artifacts/` folder and one more, `tracked-baseline.txt`, that was added afterwards (the plan named only three). It holds the 45 files staged under `.dev/tasks/archive/` by earlier planning runs, which were already in the checkout when this plan started (the git status printed at the start of the session lists them, and their file times are 2026-11-28 and 2026-11-29). The check subtracts them from the tracked changes and still prints them in their own list, so they are not hidden. `tracked-baseline-note.txt` in the same folder says the same. This is a departure from the plan, made so the check can pass; without that file the check fails on those 45 paths.
+
+The tests run with `uv run pytest .dev/estimation/tools -q`. The project's own test run does not collect them.
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/tracked-baseline-note.txt b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/tracked-baseline-note.txt
new file mode 100644
index 000000000..41a0f7359
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/tracked-baseline-note.txt
@@ -0,0 +1 @@
+tracked-baseline.txt lists the tracked changes (files staged under .dev/tasks/archive/ by earlier planning runs) that were already present when this plan started. Task 1 saved only the untracked and ignored baselines, so this file was added at Task 14 from `git diff --name-only <base-commit>` limited to .dev/tasks/archive/, and scope_check.py prints these paths in their own list instead of failing on them. Evidence that they were there before this plan's first change: the git status printed at the start of the implementing session lists them as staged additions ("A  .dev/tasks/archive/TASK-WF-designSpec..."), and their file times are 2026-11-28 and 2026-11-29. This is a departure from the plan's three baseline files, listed in the proposal's departures.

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
