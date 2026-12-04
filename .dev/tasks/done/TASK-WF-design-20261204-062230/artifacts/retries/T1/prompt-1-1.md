9d99d79a2cd90b476b3651468ef19104c89a5e53
Review one task for spec compliance.

Task brief: ## Task 1: Create `issue_prepare.py` with argument validation, the closed word lists and the output writer

Create `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` (new, standard library only: `argparse`, `json`, `re`, `subprocess`, `sys`, `time`, `pathlib`; follow the sibling `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py`, whose `main(argv: list[str] | None = None) -> int` and `parse_args` are the pattern). Source section 4.1 and 4.2 step 1 and 9, decisions 1 and 5 of section 2.

Define in the file: the arguments `--repo`, `--issue`, `--out`, `--status`, `--level`, `--membership-reads` (1 to 3, default 1), `--membership-wait-s` (default 3), `--config-dir` (default `~/.config/superclaude`); the closed maps `STATUS_WORDS` (backlog to Backlog, research to Research, spec to Spec, plan to Plan, debug to Debug, ready to Ready) and `LEVEL_WORDS` (none to None, worktree to Worktree, full to Full, full-submit to Full Submit); the refused status words implement, in-progress, in-review and done; the repository pattern of `src/superclaude/cli/issue_pipeline/complete.py:131` and the issue-number range 1 to 999999999 of `src/superclaude/cli/issue_watch/launch.py:30`. `main(argv, runner=None, sleep=time.sleep)` takes an injectable runner `run(argv: list[str]) -> (returncode, stdout, stderr)`; the default runner uses `subprocess.run` with an argument list, no shell, a 60 second timeout, and a budget of 20 calls (a 21st call returns a failed result without running).

Also define the result collector and printer: one row per requested item (`assignee`, `label`, `Status`, `Pipeline`) with state `prepared`, `already` or `not set` and a detail; the line shapes `prepared: ...`, `already: ...`, `not set: ...`, `note: ...`, `fix: ...` and the final `prepare: complete|partial|failed`; `complete` when no `not set` row exists, `partial` when one does, `failed` when nothing could be read; the `--out` JSON with keys `repo`, `issue`, `project_id`, `items` (each `item`, `state`, `detail`) and `prepare`; the first line of a `gh` error cut to 200 characters with control characters removed; the scope-error rule (stderr naming `INSUFFICIENT_SCOPES` adds the line `fix: gh auth refresh -s project`); exit codes 0 (ran), 1 (the issue could not be read at all, nothing written), 2 (bad arguments, no `gh` call).

Acceptance criteria:
T1.AC1: The module imports through `importlib.util.spec_from_file_location` with no network call and no output at import time.
T1.AC2: `main` returns 2 and the injected runner is never called for each of: a bad `--repo`, `--issue 0`, `--issue 1000000000`, an unknown `--status` or `--level` word, `--status implement`, `--status in-progress`, `--status in-review`, `--status done`, `--status ready --level none`, `--membership-reads 0` and `--membership-reads 4`.
T1.AC3: The printer emits exactly the line shapes of source section 3.3 for assignee, label, Status and Pipeline, in that order, then `prepare: complete`, `prepare: partial` or `prepare: failed`.
T1.AC4: The default runner refuses the 21st call and a call that exceeds 60 seconds returns a failed result, not an exception.
T1.AC5: `grep -n -e "gh api" -e "gh pr" src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` prints nothing.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: 9d99d79a2cd90b476b3651468ef19104c89a5e53
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
new file mode 100644
index 000000000..acd4d3821
--- /dev/null
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
@@ -0,0 +1,298 @@
+#!/usr/bin/env python3
+"""Set up one GitHub issue for the issue watcher (issue 773, ``/sc:issue --prepare``).
+
+Standard library only. Called by the sc-issue-protocol skill after the issue
+exists, as::
+
+    issue_prepare.py --repo <owner/repo> --issue <N> --out <dir>/prepare.json
+                     [--status <word>] [--level <word>] [--membership-reads <1..3>]
+
+It makes at most four setup writes, each only when the value is not already
+there: assign the running login, apply the watcher's trigger label, set the
+Project Status, set the Project Pipeline. It reads each value back and prints
+one line per requested item (``prepared:``, ``already:`` or ``not set:``). It
+never writes the approval field, a grant row, a label, a Project item, a Project
+field or a field option, and it never prints an issue title, body or comment.
+
+Output: the item lines, then ``note:`` and ``fix:`` lines, then
+``prepare: complete|partial|failed``. ``--out`` receives the same facts as JSON.
+Exit codes: 0 the helper ran, 1 the issue could not be read (nothing written),
+2 bad arguments (no ``gh`` call was made).
+"""
+
+from __future__ import annotations
+
+import argparse
+import json
+import re
+import subprocess
+import sys
+import time
+from collections.abc import Callable
+from pathlib import Path
+from typing import NamedTuple
+
+STATUS_WORDS = {
+    "backlog": "Backlog",
+    "research": "Research",
+    "spec": "Spec",
+    "plan": "Plan",
+    "debug": "Debug",
+    "ready": "Ready",
+}
+"""Status words the person may type, mapped to the Project option names."""
+
+REFUSED_STATUS_WORDS = ("implement", "in-progress", "in-review", "done")
+"""Status words that belong to the watcher and the coordinator, never set here."""
+
+LEVEL_WORDS = {
+    "none": "None",
+    "worktree": "Worktree",
+    "full": "Full",
+    "full-submit": "Full Submit",
+}
+"""Level words the person may type, mapped to the Project Pipeline option names."""
+
+ITEM_ORDER = ("assignee", "label", "Status", "Pipeline")
+"""The four setup items, in the order their lines are printed."""
+
+# The repository pattern of cli/issue_pipeline/complete.py and the issue-number
+# range of cli/issue_watch/launch.py (MAX_ISSUE_NUMBER).
+_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
+MAX_ISSUE_NUMBER = 999_999_999
+MAX_CALLS = 20
+CALL_TIMEOUT_S = 60
+ERROR_LINE_MAX = 200
+MAX_WAIT_S = 30
+_CONTROL = re.compile(r"[\x00-\x1f\x7f]")
+
+Runner = Callable[[list[str]], "tuple[int, str, str]"]
+"""One ``gh`` call: argument list in, ``(returncode, stdout, stderr)`` out."""
+
+
+def make_runner(
+    run: Callable[..., subprocess.CompletedProcess] = subprocess.run,
+    max_calls: int = MAX_CALLS,
+    timeout: int = CALL_TIMEOUT_S,
+) -> Runner:
+    """Return the default runner: no shell, a timeout per call, a budget of calls.
+
+    A call over the budget, a call that times out and a command that cannot start
+    each return a failed result; none raises.
+    """
+    calls = 0
+
+    def runner(argv: list[str]) -> tuple[int, str, str]:
+        nonlocal calls
+        if calls >= max_calls:
+            return 1, "", "call budget exhausted"
+        calls += 1
+        try:
+            done = run(
+                argv,
+                capture_output=True,
+                text=True,
+                encoding="utf-8",
+                errors="replace",
+                timeout=timeout,
+                shell=False,
+                check=False,
+            )
+        except subprocess.TimeoutExpired:
+            return 124, "", "timeout"
+        except OSError as exc:
+            return 127, "", type(exc).__name__
+        return done.returncode, done.stdout or "", done.stderr or ""
+
+    return runner
+
+
+def first_error_line(text: str) -> str:
+    """The first non-empty line of a ``gh`` error, control characters removed, cut to 200."""
+    for line in (text or "").splitlines():
+        cleaned = _CONTROL.sub("", line).strip()
+        if cleaned:
+            return cleaned[:ERROR_LINE_MAX]
+    return ""
+
+
+def scope_fix(stderr: str) -> str | None:
+    """The ``fix:`` line for a token that lacks the Project scope, else None."""
+    if "INSUFFICIENT_SCOPES" in (stderr or "").upper():
+        return "fix: gh auth refresh -s project"
+    return None
+
+
+class Row(NamedTuple):
+    """One requested item: ``detail`` is the text printed after ``<state>: ``."""
+
+    item: str
+    state: str  # prepared | already | not set
+    detail: str
+
+
+class Report:
+    """What the run found and did, in the order it is printed."""
+
+    def __init__(self) -> None:
+        self.rows: dict[str, Row] = {}
+        self.notes: list[str] = []
+        self.fixes: list[str] = []
+        self.project_id: str | None = None
+        self.issue_read = False
+
+    def prepared(self, item: str, subject: str) -> None:
+        self.rows[item] = Row(item, "prepared", subject)
+
+    def already(self, item: str, subject: str) -> None:
+        self.rows[item] = Row(item, "already", subject)
+
+    def not_set(self, item: str, subject: str, reason: str) -> None:
+        self.rows[item] = Row(item, "not set", f"{subject}: {reason}")
+
+    def note(self, text: str) -> None:
+        line = f"note: {text}"
+        if line not in self.notes:
+            self.notes.append(line)
+
+    def fix(self, line: str | None) -> None:
+        if line and line not in self.fixes:
+            self.fixes.append(line)
+
+    def state(self) -> str:
+        """``failed`` when the issue was never read, else ``partial`` if any item is not set."""
+        if not self.issue_read:
+            return "failed"
+        if any(row.state == "not set" for row in self.rows.values()):
+            return "partial"
+        return "complete"
+
+    def lines(self) -> list[str]:
+        out = [
+            f"{self.rows[i].state}: {self.rows[i].detail}"
+            for i in ITEM_ORDER
+            if i in self.rows
+        ]
+        out += self.notes
+        out += self.fixes
+        out.append(f"prepare: {self.state()}")
+        return out
+
+    def as_json(self, repo: str, issue: int) -> dict:
+        return {
+            "repo": repo,
+            "issue": issue,
+            "project_id": self.project_id,
+            "items": [
+                {"item": r.item, "state": r.state, "detail": r.detail}
+                for i in ITEM_ORDER
+                if (r := self.rows.get(i))
+            ],
+            "prepare": self.state(),
+        }
+
+
+class Context(NamedTuple):
+    """The validated request and the injected collaborators."""
+
+    repo: str
+    issue: int
+    status: str | None  # Project option name, None when not requested
+    level: str | None
+    membership_reads: int
+    membership_wait_s: float
+    config_dir: Path
+    run: Runner
+    sleep: Callable[[float], None]
+
+
+def parse_args(argv: list[str] | None) -> argparse.Namespace:
+    parser = argparse.ArgumentParser(
+        prog="issue_prepare.py", description=__doc__.splitlines()[0]
+    )
+    parser.add_argument("--repo", required=True)
+    parser.add_argument("--issue", required=True, type=int)
+    parser.add_argument("--out", default=None)
+    parser.add_argument("--status", default=None)
+    parser.add_argument("--level", default=None)
+    parser.add_argument("--membership-reads", type=int, default=1)
+    parser.add_argument("--membership-wait-s", type=float, default=3)
+    parser.add_argument("--config-dir", default="~/.config/superclaude")
+    return parser.parse_args(argv)
+
+
+def validate(args: argparse.Namespace) -> str | None:
+    """Return the first problem with the arguments, or None. No ``gh`` call is made."""
+    if not _REPO.fullmatch(args.repo):
+        return "--repo must be <owner>/<name>"
+    if not 1 <= args.issue <= MAX_ISSUE_NUMBER:
+        return f"--issue must be an integer from 1 to {MAX_ISSUE_NUMBER}"
+    if args.status is not None and args.status not in STATUS_WORDS:
+        if args.status in REFUSED_STATUS_WORDS:
+            return (
+                "setup sets only Backlog, Research, Spec, Plan, Debug or Ready; "
+                "the watcher and the coordinator move the others"
+            )
+        return f"--status must be one of {', '.join(STATUS_WORDS)}"
+    if args.level is not None and args.level not in LEVEL_WORDS:
+        return f"--level must be one of {', '.join(LEVEL_WORDS)}"
+    if args.status == "ready" and args.level == "none":
+        return "a Ready issue with no Pipeline never starts"
+    if not 1 <= args.membership_reads <= 3:
+        return "--membership-reads must be 1, 2 or 3"
+    if not 0 <= args.membership_wait_s <= MAX_WAIT_S:
+        return f"--membership-wait-s must be from 0 to {MAX_WAIT_S}"
+    return None
+
+
+def prepare(ctx: Context, report: Report) -> None:
+    """Run the setup steps of the design (read, assign, label, Project) in order.
+
+    Added by the following tasks of the plan; until a step reads the issue the
+    report stays ``failed`` and nothing has been written.
+    """
+
+
+def write_out(path: str, report: Report, repo: str, issue: int) -> None:
+    target = Path(path)
+    target.parent.mkdir(parents=True, exist_ok=True)
+    target.write_text(
+        json.dumps(report.as_json(repo, issue), indent=2) + "\n", encoding="utf-8"
+    )
+
+
+def main(
+    argv: list[str] | None = None,
+    runner: Runner | None = None,
+    sleep: Callable[[float], None] = time.sleep,
+) -> int:
+    try:
+        args = parse_args(argv)
+    except SystemExit as exc:
+        return exc.code if isinstance(exc.code, int) else 2
+    problem = validate(args)
+    if problem:
+        print(f"error: {problem}", file=sys.stderr)
+        return 2
+    ctx = Context(
+        repo=args.repo,
+        issue=args.issue,
+        status=STATUS_WORDS[args.status] if args.status else None,
+        level=LEVEL_WORDS[args.level] if args.level else None,
+        membership_reads=args.membership_reads,
+        membership_wait_s=args.membership_wait_s,
+        config_dir=Path(args.config_dir).expanduser(),
+        run=runner or make_runner(),
+        sleep=sleep,
+    )
+    report = Report()
+    prepare(ctx, report)
+    for line in report.lines():
+        print(line)
+    if args.out:
+        write_out(args.out, report, args.repo, args.issue)
+    return 0 if report.issue_read else 1
+
+
+if __name__ == "__main__":
+    sys.exit(main())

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
