36b6ddff66ac8042debb86e0c138a3f19508a4b6
Review one task for spec compliance.

Task brief: ## Task 2: Add the watcher settings reader and the issue-side steps (issue read, approval read, assignee, label)

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` add `load_watcher_settings(config_dir, repo)` and the first steps of `prepare()`. Source section 2 decisions 3 (items 2 and 4), 5, 8, 9, section 4.2 steps 2 to 5, section 6.

Settings reader (read only, never raises, a bad or unreadable file is ignored and the built-in values are used): the defaults file `issue-watch-defaults.json` in the config directory (a regular file of at most 64 KiB holding a JSON object; read only `trigger_label`, validated like `src/superclaude/cli/issue_watch/defaults.py:66-76` (at most 50 characters, no comma, no control character, no leading dash), and `projects`, whose values must match `PVT_[A-Za-z0-9_-]{1,64}`); the per-repository configs `issue-watch.d/*.json` in the config directory (at most 50 files of at most 64 KiB each; keep those whose `repo` key equals the repository; read `project_id` and `labels.trigger`). It returns the trigger label (per-repo `labels.trigger`, else the defaults `trigger_label`, else `issue-watch:trigger`), the defaults project id for the repository, the watcher config project id (or none) and whether any watcher config was found (when none, the note line `note: watcher config: not found`).

Issue-side steps: read the issue with `gh issue view <N> --repo <R> --json state,assignees,labels` and the running login with the user read `gh api user --jq .login` (argument lists); a closed issue gives every requested item `not set: ... issue is closed` and no write. Only when `--status` or `--level` was given, read the approval with the call `gh api --method GET repos/<R>/issues/<N> --jq <projection>` whose projection is `{approved: ([.issue_field_values[]? | select(.issue_field_name == "Approved" and .single_select_option.name == "Yes")] | length > 0)}` (the watcher's own match, `src/superclaude/cli/issue_watch/github.py:82-87` and `argv_reread` at `:429-439`); a failed or unparseable read is the state `approval unreadable`. Assignee: running login already assigned is `already`, else `gh issue edit <N> --repo <R> --add-assignee @me`, then read the assignees back. Label: list the repository labels with `gh label list --repo <R> --json name --limit 500` (500 rows or more is `lookup failed`, as `src/superclaude/cli/issue_watch/repo_init.py:100-103`); the trigger label already on the issue is `already`; absent from the repository is `not set: label <name>: label missing in repo` and no create call; otherwise `gh issue edit <N> --repo <R> --add-label "<name>"` (name must match `[A-Za-z0-9 :._/-]{1,50}`), then read the labels back. A refused write is `write denied (<first stderr line>)`; a read-back that differs is `not applied after write`.

Acceptance criteria:
T2.AC1: With a fake runner, a first run on an unassigned, unlabeled, open issue makes exactly one assignee write and one label write and prints `prepared: assignee @<login>` and `prepared: label <name>`; a second run makes zero writes and prints `already:` for both.
T2.AC2: A trigger label missing from the repository prints `not set: label <name>: label missing in repo` and the runner never sees `label create`.
T2.AC3: A repository label list of 500 rows prints `not set: label <name>: lookup failed`.
T2.AC4: A closed issue makes no write and every requested item reads `issue is closed`.
T2.AC5: `--status` or `--level` absent: the runner sees no approval read and no Project read.
T2.AC6: A watcher config naming the repository with `labels.trigger` set makes the helper use that label; an unreadable, oversized or non-object settings file is ignored without an exception.
T2.AC7: Every `gh` argument list the fake sees names only the `--repo` value or `repos/<R>/` for that repository and never contains `{owner}`.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: 36b6ddff66ac8042debb86e0c138a3f19508a4b6
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
deleted file mode 100644
index acd4d3821..000000000
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
+++ /dev/null
@@ -1,298 +0,0 @@
-#!/usr/bin/env python3
-"""Set up one GitHub issue for the issue watcher (issue 773, ``/sc:issue --prepare``).
-
-Standard library only. Called by the sc-issue-protocol skill after the issue
-exists, as::
-
-    issue_prepare.py --repo <owner/repo> --issue <N> --out <dir>/prepare.json
-                     [--status <word>] [--level <word>] [--membership-reads <1..3>]
-
-It makes at most four setup writes, each only when the value is not already
-there: assign the running login, apply the watcher's trigger label, set the
-Project Status, set the Project Pipeline. It reads each value back and prints
-one line per requested item (``prepared:``, ``already:`` or ``not set:``). It
-never writes the approval field, a grant row, a label, a Project item, a Project
-field or a field option, and it never prints an issue title, body or comment.
-
-Output: the item lines, then ``note:`` and ``fix:`` lines, then
-``prepare: complete|partial|failed``. ``--out`` receives the same facts as JSON.
-Exit codes: 0 the helper ran, 1 the issue could not be read (nothing written),
-2 bad arguments (no ``gh`` call was made).
-"""
-
-from __future__ import annotations
-
-import argparse
-import json
-import re
-import subprocess
-import sys
-import time
-from collections.abc import Callable
-from pathlib import Path
-from typing import NamedTuple
-
-STATUS_WORDS = {
-    "backlog": "Backlog",
-    "research": "Research",
-    "spec": "Spec",
-    "plan": "Plan",
-    "debug": "Debug",
-    "ready": "Ready",
-}
-"""Status words the person may type, mapped to the Project option names."""
-
-REFUSED_STATUS_WORDS = ("implement", "in-progress", "in-review", "done")
-"""Status words that belong to the watcher and the coordinator, never set here."""
-
-LEVEL_WORDS = {
-    "none": "None",
-    "worktree": "Worktree",
-    "full": "Full",
-    "full-submit": "Full Submit",
-}
-"""Level words the person may type, mapped to the Project Pipeline option names."""
-
-ITEM_ORDER = ("assignee", "label", "Status", "Pipeline")
-"""The four setup items, in the order their lines are printed."""
-
-# The repository pattern of cli/issue_pipeline/complete.py and the issue-number
-# range of cli/issue_watch/launch.py (MAX_ISSUE_NUMBER).
-_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
-MAX_ISSUE_NUMBER = 999_999_999
-MAX_CALLS = 20
-CALL_TIMEOUT_S = 60
-ERROR_LINE_MAX = 200
-MAX_WAIT_S = 30
-_CONTROL = re.compile(r"[\x00-\x1f\x7f]")
-
-Runner = Callable[[list[str]], "tuple[int, str, str]"]
-"""One ``gh`` call: argument list in, ``(returncode, stdout, stderr)`` out."""
-
-
-def make_runner(
-    run: Callable[..., subprocess.CompletedProcess] = subprocess.run,
-    max_calls: int = MAX_CALLS,
-    timeout: int = CALL_TIMEOUT_S,
-) -> Runner:
-    """Return the default runner: no shell, a timeout per call, a budget of calls.
-
-    A call over the budget, a call that times out and a command that cannot start
-    each return a failed result; none raises.
-    """
-    calls = 0
-
-    def runner(argv: list[str]) -> tuple[int, str, str]:
-        nonlocal calls
-        if calls >= max_calls:
-            return 1, "", "call budget exhausted"
-        calls += 1
-        try:
-            done = run(
-                argv,
-                capture_output=True,
-                text=True,
-                encoding="utf-8",
-                errors="replace",
-                timeout=timeout,
-                shell=False,
-                check=False,
-            )
-        except subprocess.TimeoutExpired:
-            return 124, "", "timeout"
-        except OSError as exc:
-            return 127, "", type(exc).__name__
-        return done.returncode, done.stdout or "", done.stderr or ""
-
-    return runner
-
-
-def first_error_line(text: str) -> str:
-    """The first non-empty line of a ``gh`` error, control characters removed, cut to 200."""
-    for line in (text or "").splitlines():
-        cleaned = _CONTROL.sub("", line).strip()
-        if cleaned:
-            return cleaned[:ERROR_LINE_MAX]
-    return ""
-
-
-def scope_fix(stderr: str) -> str | None:
-    """The ``fix:`` line for a token that lacks the Project scope, else None."""
-    if "INSUFFICIENT_SCOPES" in (stderr or "").upper():
-        return "fix: gh auth refresh -s project"
-    return None
-
-
-class Row(NamedTuple):
-    """One requested item: ``detail`` is the text printed after ``<state>: ``."""
-
-    item: str
-    state: str  # prepared | already | not set
-    detail: str
-
-
-class Report:
-    """What the run found and did, in the order it is printed."""
-
-    def __init__(self) -> None:
-        self.rows: dict[str, Row] = {}
-        self.notes: list[str] = []
-        self.fixes: list[str] = []
-        self.project_id: str | None = None
-        self.issue_read = False
-
-    def prepared(self, item: str, subject: str) -> None:
-        self.rows[item] = Row(item, "prepared", subject)
-
-    def already(self, item: str, subject: str) -> None:
-        self.rows[item] = Row(item, "already", subject)
-
-    def not_set(self, item: str, subject: str, reason: str) -> None:
-        self.rows[item] = Row(item, "not set", f"{subject}: {reason}")
-
-    def note(self, text: str) -> None:
-        line = f"note: {text}"
-        if line not in self.notes:
-            self.notes.append(line)
-
-    def fix(self, line: str | None) -> None:
-        if line and line not in self.fixes:
-            self.fixes.append(line)
-
-    def state(self) -> str:
-        """``failed`` when the issue was never read, else ``partial`` if any item is not set."""
-        if not self.issue_read:
-            return "failed"
-        if any(row.state == "not set" for row in self.rows.values()):
-            return "partial"
-        return "complete"
-
-    def lines(self) -> list[str]:
-        out = [
-            f"{self.rows[i].state}: {self.rows[i].detail}"
-            for i in ITEM_ORDER
-            if i in self.rows
-        ]
-        out += self.notes
-        out += self.fixes
-        out.append(f"prepare: {self.state()}")
-        return out
-
-    def as_json(self, repo: str, issue: int) -> dict:
-        return {
-            "repo": repo,
-            "issue": issue,
-            "project_id": self.project_id,
-            "items": [
-                {"item": r.item, "state": r.state, "detail": r.detail}
-                for i in ITEM_ORDER
-                if (r := self.rows.get(i))
-            ],
-            "prepare": self.state(),
-        }
-
-
-class Context(NamedTuple):
-    """The validated request and the injected collaborators."""
-
-    repo: str
-    issue: int
-    status: str | None  # Project option name, None when not requested
-    level: str | None
-    membership_reads: int
-    membership_wait_s: float
-    config_dir: Path
-    run: Runner
-    sleep: Callable[[float], None]
-
-
-def parse_args(argv: list[str] | None) -> argparse.Namespace:
-    parser = argparse.ArgumentParser(
-        prog="issue_prepare.py", description=__doc__.splitlines()[0]
-    )
-    parser.add_argument("--repo", required=True)
-    parser.add_argument("--issue", required=True, type=int)
-    parser.add_argument("--out", default=None)
-    parser.add_argument("--status", default=None)
-    parser.add_argument("--level", default=None)
-    parser.add_argument("--membership-reads", type=int, default=1)
-    parser.add_argument("--membership-wait-s", type=float, default=3)
-    parser.add_argument("--config-dir", default="~/.config/superclaude")
-    return parser.parse_args(argv)
-
-
-def validate(args: argparse.Namespace) -> str | None:
-    """Return the first problem with the arguments, or None. No ``gh`` call is made."""
-    if not _REPO.fullmatch(args.repo):
-        return "--repo must be <owner>/<name>"
-    if not 1 <= args.issue <= MAX_ISSUE_NUMBER:
-        return f"--issue must be an integer from 1 to {MAX_ISSUE_NUMBER}"
-    if args.status is not None and args.status not in STATUS_WORDS:
-        if args.status in REFUSED_STATUS_WORDS:
-            return (
-                "setup sets only Backlog, Research, Spec, Plan, Debug or Ready; "
-                "the watcher and the coordinator move the others"
-            )
-        return f"--status must be one of {', '.join(STATUS_WORDS)}"
-    if args.level is not None and args.level not in LEVEL_WORDS:
-        return f"--level must be one of {', '.join(LEVEL_WORDS)}"
-    if args.status == "ready" and args.level == "none":
-        return "a Ready issue with no Pipeline never starts"
-    if not 1 <= args.membership_reads <= 3:
-        return "--membership-reads must be 1, 2 or 3"
-    if not 0 <= args.membership_wait_s <= MAX_WAIT_S:
-        return f"--membership-wait-s must be from 0 to {MAX_WAIT_S}"
-    return None
-
-
-def prepare(ctx: Context, report: Report) -> None:
-    """Run the setup steps of the design (read, assign, label, Project) in order.
-
-    Added by the following tasks of the plan; until a step reads the issue the
-    report stays ``failed`` and nothing has been written.
-    """
-
-
-def write_out(path: str, report: Report, repo: str, issue: int) -> None:
-    target = Path(path)
-    target.parent.mkdir(parents=True, exist_ok=True)
-    target.write_text(
-        json.dumps(report.as_json(repo, issue), indent=2) + "\n", encoding="utf-8"
-    )
-
-
-def main(
-    argv: list[str] | None = None,
-    runner: Runner | None = None,
-    sleep: Callable[[float], None] = time.sleep,
-) -> int:
-    try:
-        args = parse_args(argv)
-    except SystemExit as exc:
-        return exc.code if isinstance(exc.code, int) else 2
-    problem = validate(args)
-    if problem:
-        print(f"error: {problem}", file=sys.stderr)
-        return 2
-    ctx = Context(
-        repo=args.repo,
-        issue=args.issue,
-        status=STATUS_WORDS[args.status] if args.status else None,
-        level=LEVEL_WORDS[args.level] if args.level else None,
-        membership_reads=args.membership_reads,
-        membership_wait_s=args.membership_wait_s,
-        config_dir=Path(args.config_dir).expanduser(),
-        run=runner or make_runner(),
-        sleep=sleep,
-    )
-    report = Report()
-    prepare(ctx, report)
-    for line in report.lines():
-        print(line)
-    if args.out:
-        write_out(args.out, report, args.repo, args.issue)
-    return 0 if report.issue_read else 1
-
-
-if __name__ == "__main__":
-    sys.exit(main())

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
