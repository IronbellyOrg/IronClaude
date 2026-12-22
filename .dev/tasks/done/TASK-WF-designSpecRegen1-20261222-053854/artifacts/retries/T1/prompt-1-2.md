d3166e8faaf4175fd641ee305a3e3a31f5864035
Review one task for spec compliance.

Task brief: ## Task 1: Run the base gate and capture the base evidence and constants

Work on the untouched checkout (branch head equal to `origin/integration` at `7efa22639`), before any other task edits a file. Run `make sync-dev`, `make verify-sync` and `make lint`, then one full `make test` alone in the background. If the gate is red, first treat it as an environment fault: `make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as mode 755, then one new full run. A failure that remains must also fail identically on a clean copy of `origin/integration`; list it by test id and say it is not this change's result. Write `./artifacts/base-gate-summary.md` with only the summary and failure lines of each run.

Constants are captured only on a green base for the files that build them: `tests/review/test_review_verify_citations.py` and `tests/review/test_review_manifest.py` must both pass on the untouched tree (run each file and save its summary line in the gate summary). A remaining failure in any other test, shown identical on the clean copy and named, does not stop the capture. A failure inside either of those two files stops this task: write `./artifacts/base-gate-summary.md` with the failing test ids, capture no constant, run no later task, and report blocked.

Create `./artifacts/base-copy.md`: the exact commands that extract a clean copy of the branch head with `git archive HEAD` into a temporary directory outside the repository, then run a named test file against that copy with `PYTHONPATH` set to the copy's `src`, and the one-line check that `superclaude.cli.review.findings.__file__` resolves inside the copy. Later tasks reuse these commands to record that new tests fail on the untouched source.

Write a throwaway script `./artifacts/capture_base_constants.py` (not shipped in any source or test file) that rebuilds, on the untouched tree, the fixtures of `tests/review/test_review_verify_citations.py` and `tests/review/test_review_manifest.py` and prints the constants. Run it and record them in `./artifacts/base-constants.md`: the sha256 of `panel/precheck.json` and the exact console line of the default `review verify-citations` run of the `repo` fixture (cards `r1` and `r2`, output folder `out`); the same two values for the `--coverage` run of `test_a_coverage_linked_finding_is_checked_when_the_context_is_given` (card `r3` added, output folder `out2`); and `mf.sha256_json(fresh())` for the default manifest built by the `fresh()` helper of `tests/review/test_review_manifest.py` (lines 20-38). In the console lines only the `written` path depends on the test's own output folder.

Acceptance criteria:
- `./artifacts/base-gate-summary.md` holds the summary line of `make verify-sync`, `make lint` and the full `make test` on the untouched tree, the summary line of `uv run pytest tests/review/test_review_verify_citations.py -q` and of `uv run pytest tests/review/test_review_manifest.py -q` (both passing), and for any other failing test its id with the proof that it fails identically on the clean copy; it holds no verbose log.
- No constant is captured unless both of those two test files passed on the untouched tree; if either failed, `./artifacts/base-constants.md` does not exist and the task reports blocked.
- `./artifacts/base-constants.md` holds the four precheck and console values and the default-manifest digest, each with the command that produced it, and a second run of the script prints identical values.
- `./artifacts/base-copy.md` holds commands that were run, and the recorded check shows the module path inside the temporary copy.
- No file under `src/`, `tests/` or `docs/` changed in this task (`git status --short` lists only untracked evidence paths).
Global constraints: ## Constraints

- Source files that may change: `src/superclaude/cli/review/findings_v2.py` and `src/superclaude/cli/review/findings.py`. Test files that may change: `tests/review/test_review_findings_v2.py`, `tests/review/test_review_cluster.py`, `tests/review/test_review_verify_citations.py`, `tests/review/test_review_manifest.py`. Plan evidence goes under `./artifacts/` of this package. Nothing else is edited.
- Never edited: `src/superclaude/cli/review/verify_cmd.py`, `src/superclaude/cli/review/cluster.py`, `src/superclaude/cli/review/manifest.py`, the body of `check_citation_file` in `findings.py`, anything under `src/superclaude/cli/review/decide/`, anything under `.claude/` or `.dev/reflect/`, and no new module or fixture file is created.
- Advisory stays the default. `review verify-citations` gets no new option.
- File groups for later separate commits, so no task may edit a file outside its group: group A is `tests/review/test_review_manifest.py`; group B is `findings_v2.py`, `tests/review/test_review_findings_v2.py` and `tests/review/test_review_cluster.py`; group C is `findings.py` and `tests/review/test_review_verify_citations.py`. The default-output pin (Task 9) lives in group C because it shares a test file with the strict tests; the design put it in the first commit, and the pull request body records that move and offers the owner the choice.
- Base constants (digests and expected console bytes) are captured once, on the untouched tree, by Task 1 and only when its green-base condition holds. They are written into tests as literals and are never regenerated from changed code.
- New strict tests reach the exception class as `fnd.CitationCheckError` through the module object inside the test body and never by a module-level import, so a run on the untouched source fails inside each test and the other tests in the file still run.
- Evidence files keep only summary and failure lines of test runs, never a whole verbose log.
- The rebase onto `origin/integration`, the commits, the push and the pull request are outside these tasks: the run's submission steps do them after Task 10, using the file groups above. After the rebase those steps re-run the three pins G1, G2 and T9 on the rebased tip, and re-capture a constant only when a diff of its inputs (`manifest.py`, `verify_cmd.py`, the fixtures) between the capture base and the new base shows an upstream change, naming that commit.
- The allowed-files check of the submission steps runs on the staged set (`git diff --cached --name-only`, which must be non-empty) before each commit, and `git status --porcelain` lists untracked files; a list of unstaged changes alone is never accepted as that check.
Start sha: d3166e8faaf4175fd641ee305a3e3a31f5864035
Diff against the start snapshot: git status --short -- src tests docs (nothing listed means no file under src/, tests/ or docs/ changed):

=== new file: .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/base-gate-summary.md
# Base gate summary (untouched tree, branch head 7efa22639)

Summary and failure lines only. Environment commands run first: `make sync-dev`.

## 1. First run (before the environment fix)

- `make sync-dev`: completed (hooks 21 files, templates 52 files, output styles 2 files).
- `make verify-sync`: `✅ All components in sync.`
- `make lint`: `All checks passed!` (architecture policy: `✅ PASS — architecture policy compliant (5 warning(s))`)
- `make test` (full, alone, background): `= 5 failed, 44628 passed, 91 skipped, 8 xfailed, 9 warnings in 3276.14s (0:54:36) =`
  Failures:
  - `tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval`
  - `tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module`
  - `tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755`
  - `tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755`
  - `tests/skills/test_release_testing_build_template.py::test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n`

## 2. Environment fault and fix (as the owner's rule says)

- The three mode tests failed because scripts that git records as 755 were mode 700 in this worktree (`assert 448 == 493`). Fix: `chmod 755` on every tracked file git records as 100755.
- The two ruff tests failed with `No module named ruff` in the worktree venv. Fix: `uv sync --extra dev` (ruff 0.15.20 installed).
- No tracked file changed by these fixes (`git status` lists only untracked paths; modes are not tracked changes here).

## 3. Second full run (after the environment fix)

- `make test` (full, alone, background): `==== 44633 passed, 91 skipped, 8 xfailed, 9 warnings in 3250.39s (0:54:10) =====` and `rc=0`.
- No failure remains, so no failure needed the clean-copy comparison.

## 4. The two files that build the constants (both pass on the untouched tree)

- `uv run pytest tests/review/test_review_verify_citations.py -q`: `9 passed in 1.72s`
- `uv run pytest tests/review/test_review_manifest.py -q`: `60 passed in 2.01s`

=== new file: .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/base-constants.md
# Base constants (captured on the untouched tree, branch head 7efa22639, base gate green)

Captured by `./artifacts/capture_base_constants.py`, which rebuilds the fixtures of `tests/review/test_review_verify_citations.py` and `tests/review/test_review_manifest.py` step for step. Both files passed on this tree (see `./base-gate-summary.md`).

Command: `uv run python .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/capture_base_constants.py`

A second run printed byte-identical output (`cmp` equal).

| Constant | Value |
|---|---|
| sha256 of `panel/precheck.json`, default run of the `repo` fixture (cards `r1`, `r2`, output folder `out`) | `cbab71368aed3b9757496fcef9be4391a5d52cb3adf3ad6ff8973a886614a2a3` |
| console line of that run, with the output folder replaced by `<OUT>` | `{"checked": 6, "flagged": 5, "written": "<OUT>/panel/precheck.json"}` |
| sha256 of `panel/precheck.json`, `--coverage` run (card `r3` added, output folder `out2`) | `8f9a0c512e0371a516ad77ee0d14bb712cfc6375a7cb1d7043cde774045b4871` |
| console line of that run, with the output folder replaced by `<OUT>` | `{"checked": 7, "flagged": 6, "written": "<OUT>/panel/precheck.json"}` |
| `mf.sha256_json(fresh())` of the default manifest (`fresh()` of `tests/review/test_review_manifest.py`) | `a1722320b365f3adb1f84a45a59f562b542e96526ea1661b32d25610f7333398` |

Notes: the precheck digest does not depend on the temporary folder (two runs in different temporary folders gave the same digest). The console line is `json.dumps({...}, sort_keys=True)` plus a newline (`src/superclaude/cli/review/verify_cmd.py:139-144`).

=== new file: .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/base-copy.md
# Clean copy of the untouched branch head

The copy holds the content of the branch head (`7efa22639`) and none of this work's edits, so a new test run there shows how a new test behaves on the untouched source. It is built once, before any edit, and is never rebuilt while a test file is under review without checking `/tmp/sc-1041-base/.copy-of-head`.

## Why not `git archive HEAD`

The task text names `git archive HEAD`. This session's launch guard refuses it. Command run, refusal quoted from the guard's output: `git archive HEAD | tar -x -C /tmp/sc-1041-base` gave `Blocked: a git or gh command the guard does not recognise (an unknown subcommand ...)`. The known plumbing commands `git ls-tree` and `git cat-file` are accepted, so the copy is built from the objects of `HEAD` itself with them, which gives the same content as `git archive HEAD` (every tracked blob of `HEAD`, with modes 755 and symlinks kept; submodule entries skipped).

## Build (run once; the script is `./artifacts/mkbase_head.py`)

```
uv run --no-project python -I .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/mkbase_head.py
```

It runs `git ls-tree -r -z HEAD` and streams every blob through `git cat-file --batch`, writes them under `/tmp/sc-1041-base`, and writes `/tmp/sc-1041-base/.copy-of-head` with the head sha. Recorded output (run): `files=53160 head=7efa22639947ab18328a0e99720095d98a46bd1a`.

## Run a named test file against the copy (from the copy, never from the repository folder)

```
cd /tmp/sc-1041-base
PYTHONPATH=/tmp/sc-1041-base/src uv run --project /home/coder/workspaces/worktrees/IronClaude/issue-1041 --no-sync pytest <test file> -q -p no:cacheprovider
```

To test a new or edited test file on the copy, first copy only that one test file over the copy's file of the same name; source files in the copy stay untouched.

## Check that the module comes from the copy

```
PYTHONPATH=/tmp/sc-1041-base/src uv run --project /home/coder/workspaces/worktrees/IronClaude/issue-1041 --no-sync python -c "import superclaude.cli.review.findings as f; print(f.__file__)"
```

Recorded output (run): `/tmp/sc-1041-base/src/superclaude/cli/review/findings.py`

## Recorded run on the copy (run)

`tests/review/test_review_verify_citations.py` and `tests/review/test_review_manifest.py` on the copy: `69 passed in 1.51s`.

=== new file: .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/capture_base_constants.py
"""Throwaway: rebuild the fixtures of the verify-citations and manifest tests on the untouched tree and print the base constants.

Run with: uv run python .dev/tasks/to-do/<pkg>/artifacts/capture_base_constants.py
Nothing here is shipped in a source or test file.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

from click.testing import CliRunner

REPO = Path(__file__).resolve().parents[5]


def _load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, REPO / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


vc = _load("t_vc", "tests/review/test_review_verify_citations.py")
mt = _load("t_mf", "tests/review/test_review_manifest.py")


def build_repo(tmp_path: Path):
    """The `repo` fixture of test_review_verify_citations.py, copied step for step."""
    root = tmp_path / "repo"
    (root / "src").mkdir(parents=True)
    (root / "src/a.py").write_text(
        "alpha beta gamma delta\nsecond line here\nthird line\n"
    )
    outside = tmp_path / "secret.txt"
    outside.write_text("x\n")
    (root / "src/link.txt").symlink_to(outside)
    cards = tmp_path / "cards"
    cards.mkdir()
    (cards / "r1.md").write_text(
        vc._card(
            vc._line("OK", "src/a.py", 1, 2, "alpha beta gamma delta"),
            vc._line("NOFILE", "src/nope.py", 1, 1),
            vc._line("RANGE", "src/a.py", 2, 9),
            vc._line("QUOTE", "src/a.py", 1, 1, "words that are not in the file"),
            vc._line("OUTSIDE", "src/link.txt", 1, 1),
        )
    )
    (cards / "r2.md").write_text(vc._card(vc._line("UNLISTED", "src/other.py", 1, 1)))
    snap = tmp_path / "input-snapshot.yaml"
    snap.write_text(
        "file_list:\n  - path: src/a.py\n  - path: src/nope.py\n  - path: src/link.txt\n"
    )
    return tmp_path, root


def show(label: str, tmp: Path, res, out: str) -> None:
    assert res.exit_code == 0, res.output
    pre = (tmp / out / "panel/precheck.json").read_bytes()
    console = res.output.replace(str(tmp / out), "<OUT>")
    print(f"{label} precheck_sha256={hashlib.sha256(pre).hexdigest()}")
    print(f"{label} console={console.rstrip()}")


def main() -> None:
    with tempfile.TemporaryDirectory() as d:
        tmp, root = build_repo(Path(d))
        show("default(out)", tmp, vc._run(tmp, root), "out")
        row = json.loads(vc._line("COV", "src/nope.py", 1, 1))
        row["coverage_rows"] = ["R-1"]
        (tmp / "cards/r3.md").write_text(vc._card(json.dumps(row)))
        cover = tmp / "coverage.json"
        cover.write_text(
            json.dumps(
                {"r1": {}, "r2": {}, "r3": {"assigned": ["R-1"], "observed": ["R-1"]}}
            )
        )
        show("coverage(out2)", tmp, vc._run(tmp, root, "--coverage", str(cover), out="out2"), "out2")
    print(f"manifest sha256_json(fresh())={mt.mf.sha256_json(mt.fresh())}")


if __name__ == "__main__":
    main()

=== new file: .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/mkbase_head.py
"""Build /tmp/sc-1041-base from the content of HEAD itself (git ls-tree + git cat-file --batch), never from the working tree."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO = "/home/coder/workspaces/worktrees/IronClaude/issue-1041"
COPY = Path("/tmp/sc-1041-base")

if COPY.exists():
    shutil.rmtree(COPY)
COPY.mkdir()

tree = subprocess.run(
    ["git", "ls-tree", "-r", "-z", "HEAD"], cwd=REPO, check=True, capture_output=True
).stdout
entries = []
for rec in tree.split(b"\0"):
    if not rec:
        continue
    meta, path = rec.split(b"\t", 1)
    mode, kind, sha = meta.split()
    if kind != b"blob":
        continue  # submodule commits are skipped
    entries.append((mode.decode(), sha.decode(), path.decode()))

proc = subprocess.Popen(
    ["git", "cat-file", "--batch"],
    cwd=REPO,
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
)
n = 0
for mode, sha, path in entries:
    proc.stdin.write((sha + "\n").encode())
    proc.stdin.flush()
    header = proc.stdout.readline().split()
    size = int(header[2])
    data = proc.stdout.read(size)
    proc.stdout.read(1)  # the newline after each object
    target = COPY / path
    target.parent.mkdir(parents=True, exist_ok=True)
    if mode == "120000":
        os.symlink(data.decode(), target)
    else:
        target.write_bytes(data)
        if mode == "100755":
            target.chmod(0o755)
    n += 1
proc.stdin.close()
proc.wait()
head = subprocess.run(
    ["git", "rev-parse", "HEAD"], cwd=REPO, check=True, capture_output=True, text=True
).stdout.strip()
(COPY / ".copy-of-head").write_text(head + "\n")
print(f"files={n} head={head}")
sys.exit(0)

=== new file: .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/progress.md
# implement ledger — source: ./TASK-WF-designSpecRegen1-20261222-053854.md — created: 2026-12-22T05:53:47Z
PLAN: sha256=dd6ebda92accf1fd96e40cca285ce37a1050268e446b9928935c8aaae803cd23 source_sha256=2380f1bbf861d96060a3bc82938b2f473f1c66b0b31957c92571c18503ed27e1
T1: start sha=d3166e8faaf4175fd641ee305a3e3a31f5864035

Delta diff from the previous reviewed tree (empty on the first review): changed since the previous reviewed tree: .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/base-copy.md (rewritten) and new file .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/mkbase_head.py (contents are in the diff above)

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=artifacts/base-copy.md:3-11 anchor="extract a clean copy of the branch head with `git archive HEAD` into a temporary directory" chk=n,n,n,y family=base-copy-method fix=build the copy from the content of HEAD, record the guard refusal as evidence, say the copy is built once before any edit covers="extract a clean copy of the branch head with `git archive HEAD`" first=start origin=unknown: the recipe was `git ls-files -z | tar ...`, which copies working-tree files, not the content of HEAD; the claim that `git archive` was refused had no evidence row.

Saved-probe re-check hit locations (may be empty): 5:## Why not `git archive HEAD`
7:The task text names `git archive HEAD`. This session's launch guard refuses it. Command run, refusal quoted from the guard's output: `git archive HEAD | tar -x -C /tmp/sc-1041-base` gave `Blocked: a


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
