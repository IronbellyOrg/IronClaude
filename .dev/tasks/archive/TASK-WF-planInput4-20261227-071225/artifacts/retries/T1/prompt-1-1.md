c760c4c15f3b102fde3337205dfa0753b9cb82e6
Review one task for spec compliance.

Task brief: ## Task 1: Add the sender's command list and a per-call time limit to the shared runner

Covers: REQ-1264002, REQ-1264005

Create the package `src/superclaude/cli/unstick/` with `__init__.py` and `policy.py`. `policy.py` holds one `Policy` (the class in `src/superclaude/cli/engine/allowlist.py`, used the way `src/superclaude/cli/coord_watch/policy.py` uses it) with exactly these command forms and a `checked_runner` (from `src/superclaude/cli/asks/policy.py`) for each: the screen read `terminal read --terminal <handle> --screen --json`; one form that sends a bare Escape key to `<handle>`; the form or forms that type the fixed resume line and press Enter, where the text matches only the one fixed line (a literal, not a pattern that admits other text); the form that clears the input box (Task 2 fixes it); and the report send of Task 7. Task 2 may change the key forms; the list never holds a form that Task 2 did not observe.

The Escape form and the clearing form are copied from the help text of the installed Orca for its terminal subcommands. The launch guard refuses that read in a worker session: ask the coordinator for the help text and save it. If no form sends a bare Escape, the task ends blocked.

The fixed resume line, spelled once in `policy.py`: `[coordinator automatic recovery] Your model request got no answer and was interrupted by a fixed rule, not by a person. Continue the task you were doing from the first unfinished step; check any uncertain tool effect before repeating it.` Its `[coordinator` prefix is what tells a session, by `src/superclaude/core/WORKER-CONTRACT.md` line 207, that the words are not the person's.

Per-call time limit: the shared runner in `src/superclaude/cli/engine/orca.py` uses the fixed `ORCA_TIMEOUT_SECONDS = 30` (line 16, used at line 138). Add an optional `timeout` parameter to that runner whose default is `ORCA_TIMEOUT_SECONDS`, so every existing caller behaves as before. The sender's `checked_runner` passes `UNSTICK_CALL_TIMEOUT_S = 4`, a constant in `policy.py`. A call that exceeds it has an unknown result. Task 2 measures how long the terminal program's read and send calls really take; the constant stays at 4 only if that is at least twice the longest measured call.

Add `tests/engine/test_allowlist_unstick.py` in the style of `tests/engine/test_allowlist_watch.py`, and a test of the new parameter beside the existing tests of the runner under `tests/engine/`.

Acceptance criteria:
- `./artifacts/t1-escape-form.md` quotes the help text the Escape and clearing forms were copied from, says who ran the help command and when, and names the chosen forms; or it records that no Escape form exists and the task ended blocked.
- `tests/engine/test_allowlist_unstick.py` passes and shows: each listed form is accepted; a typed text other than the fixed resume line is rejected before a process starts; a handle that is not a terminal handle is rejected; no other command is accepted.
- A test shows the runner called without `timeout` still passes 30 to `subprocess.run`, and called with 4 passes 4; `tests/engine/`, `tests/asks/`, `tests/sweep/` and `tests/coord_watch/` pass.
- `src/superclaude/cli/sweep/` and `src/superclaude/cli/coord_watch/` are unchanged by this task (`git diff --stat` over both prints nothing).


AC ids, in order of the bullets: T1.AC1, T1.AC2, T1.AC3, T1.AC4
Global constraints: ## Constraints

- Proof rule. A session is proven hung only when every clause holds. A clause that is false, unknown, unreadable or missing means the session is not touched and nothing is typed.
- (P1) Mark. The sweep row's retry state is `hung` (the session's own log). A `helper_hung` row is never touched; it is reported only.
- (P2) Age. The run's first request is at least 1800 s old and its newest request at most 420 s old and not dated after the scan.
- (P3) Confirmed. The same incident (same session id and same first request time of the run) was marked on the previous scan too, and the session's own log was read completely on both scans. "Read completely" means: read without an error, and the part read either starts at the first byte or holds an `assistant` or `user` record before the run's first request.
- (P4) Fresh log. Read again immediately before every key, the session log holds no `assistant` or `user` record after the run's first request, and the run is still the current one. A message still queued (a `queue-operation` record `enqueue` that no later `dequeue` or `remove` record answers, one for one) means not proven (M-07). After the sender's own Escape one record is excepted: the client's interrupt notice as Task 2 recorded it, written after that Escape; the run is then not asked to be current (M-08).
- (P5) Fresh screen and same conversation. Read again immediately before the first key: exactly one terminal record names the session and it is the record the scan saw; no other session log in the same log folder was written after the run's first request (stricter than the check `session_moved` of `src/superclaude/cli/asks/decide_worker.py` line 191, which only asks whether another log is the newest); the screen positively shows the client's busy status line; and the terminal read reports no unsent text in the input box.
- (P6) Protected states. The row does not wait on a person or a permission prompt, has no open ask, is not a settled or replaced attempt, and has no declared wait or sleep. Task 3 names the source of each state for each kind of row; a state without a source for a kind of row makes rows of that kind report-only.
- (P7) Helpers. No helper log of the session was written after the run's first request. At check A the helper logs are listed again, and no helper log last written less than `HELPER_OPEN_CALL_MAX_AGE_S` = 7200 s before the check may end in a tool call without a result, because a helper running one long command writes nothing; an older one does not block (F5 of coord-review2); a failed listing or an unreadable log means not proven (M-13).
- (P8) Limits. No step is recorded for this incident, and no attempt is recorded for this session that is not followed in its log by a real reply: an `assistant` record whose model is not `<synthetic>` (M-03).
- (P9) Uncertain delivery or evidence never counts as proof.
- Only a session with exactly one recorded terminal can be acted on. The sweep calls a session "started by a person" only when it finds no terminal record (`src/superclaude/cli/sweep/classify.py` lines 1140 to 1145), so such a session is reported and never typed into. This is the widest reading of the owner's "For all sessions" (owner, in chat, 2026-12-26 22:03 UTC, as relayed by the coordinator) that the terminal records allow.
- The job sends only from the project's main checkout and only with its switch on. The sender is off by default; this plan never switches it on and makes no supervised live run. Both need the owner's go in chat.
- No key is sent to any real session while this plan is executed. The only session that receives keys is the throwaway session the hang test program (`tests/skills/api_retry_hang_harness.py`) starts itself against its scripted stand-in gateway.
- The resume line is fixed text that starts with `[coordinator`. No text read from a log or a screen is ever typed, and the line is typed only into an input box shown to be empty.
- The sweep (`src/superclaude/cli/sweep/`) and the change watcher (`src/superclaude/cli/coord_watch/`) gain no send or key command. The mark thresholds in `src/superclaude/cli/sweep/models.py`, `retry_of` and the watcher's wake rule do not change. The tick budget (`TICK_BUDGET_S`) and the kill time (`TERM_AFTER_S`) go from 240 s to 300 s in Task 6; no job limit changes (F1; `.dev/issues/1264/worker-plan/plan-input-6.md`, "Revision: the job time budget", which supersedes fact 4 and correction 8 of `./source.md` on 240 s, and "Revision 2: the budget is 300 seconds", which replaces its numbers, F3).
- The S12 rule of `src/superclaude/core/WORKER-CONTRACT.md` for a session idle at a prompt after an API error keeps its wording and its cap.
- Edit rules and skills under `src/superclaude/`, then run `make sync-dev`; nothing under `.claude/` is staged. `.dev/tasks/` is staged.
- No `superclaude install` on this machine. Affected tests while building; the full test run once before the commit. Never merge, never force push, never rebase.
- The work branch must contain origin/integration before Task 1 starts (the checkout was 230 commits behind on 2026-12-26). The worker asks the coordinator to bring it up to date and does not rebase. Line numbers in this plan are those of commit 1724d02ba; after the update each task finds its place by the quoted name, not by the number.
- The two adviser calls of the `/sc:implement` retry ladder use the sonnet alias (owner, 2026-12-26, verbatim: "A6 -recomment sonnet"); line 1 of each advice file records the model.
- The launch guard of a worker session refuses commands that name the Orca program (the program that runs the terminals) outside its mail commands, and commands that start Claude Code. Where a task needs such a command's output, the worker asks the coordinator to run it and records who ran it; it never works around the guard.
- A task that ends blocked writes its artifact, reports blocked to the coordinator and builds nothing further. Blocked is a valid end of this plan.


Start sha: c760c4c15f3b102fde3337205dfa0753b9cb82e6
Diff against the start snapshot: diff --git a/src/superclaude/cli/engine/orca.py b/src/superclaude/cli/engine/orca.py
index 9fa4d97249..9fa1a2826d 100644
--- a/src/superclaude/cli/engine/orca.py
+++ b/src/superclaude/cli/engine/orca.py
@@ -120,8 +120,12 @@ def orca_runner(
     *,
     cwd: str | None = None,
     env: Mapping[str, str] | None = None,
+    timeout: float | None = None,
 ) -> tuple[int, str]:
-    """Run the Orca CLI with a fixed argv, no shell and a 30 s timeout.
+    """Run the Orca CLI with a fixed argv, no shell and a timeout.
+
+    ``timeout`` None means ``ORCA_TIMEOUT_SECONDS`` (30 s), read at call time so a test that
+    patches the constant still lands (issue 1264).
 
     The executable comes from ``orca_binary_path`` (an absolute path only). ``find_orca`` of
     ``cli/issue_watch/launch.py`` is not reused: it needs that package's Runner object and
@@ -135,7 +139,7 @@ def orca_runner(
         [binary, *args],
         capture_output=True,
         text=True,
-        timeout=ORCA_TIMEOUT_SECONDS,
+        timeout=ORCA_TIMEOUT_SECONDS if timeout is None else timeout,
         check=False,
         cwd=cwd,
         env=None if env is None else dict(env),

--- new file src/superclaude/cli/unstick/__init__.py ---
"""The sender for sessions proven hung in a model request (issue 1264). Off by default."""

--- new file src/superclaude/cli/unstick/policy.py ---
"""The argv the sender may run (issue 1264): one screen read, three sends and the report.

The Escape and clearing forms are written from the terminal program's help (a send without
``--enter`` passes control bytes through). The typed text is one literal line, never a pattern.
"""

from __future__ import annotations

import functools

from superclaude.cli.asks.policy import TERMINAL_HANDLE_RE, Runner, checked_runner
from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import Policy
from superclaude.cli.sweep.ledger import RUN_ID_RE

UNSTICK_CALL_TIMEOUT_S = 4
UNSTICK_FROM = "unstick"
ESCAPE = "\x1b"
CLEAR_LINE = "\x15"  # Ctrl+U
RESUME_LINE = (
    "[coordinator automatic recovery] Your model request got no answer and was interrupted by a "
    "fixed rule, not by a person. Continue the task you were doing from the first unfinished step; "
    "check any uncertain tool effect before repeating it."
)

_HANDLE = {"<handle>": TERMINAL_HANDLE_RE}
_SEND = ("terminal", "send", "--terminal", "<handle>", "--text")

UNSTICK_READ_SCREEN = Policy(
    (("terminal", "read", "--terminal", "<handle>", "--screen", "--json"),), _HANDLE
)
UNSTICK_ESCAPE = Policy(((*_SEND, ESCAPE, "--json"),), _HANDLE)
UNSTICK_CLEAR = Policy(((*_SEND, CLEAR_LINE, "--json"),), _HANDLE)
UNSTICK_RESUME = Policy(((*_SEND, RESUME_LINE, "--enter", "--json"),), _HANDLE)
UNSTICK_REPORT = Policy(
    (
        (
            *("orchestration", "send", "--to", "<to>", "--type", "status"),
            *("--subject", "<subject>", "--body", "<body>", "--payload", "<payload>"),
            *("--from", UNSTICK_FROM, "--json"),
        ),
    ),
    {
        "<to>": f"run:{RUN_ID_RE}",
        "<subject>": r".*",
        "<body>": r".*",
        "<payload>": r".*",
    },
)

_PARTS = (
    UNSTICK_READ_SCREEN,
    UNSTICK_ESCAPE,
    UNSTICK_CLEAR,
    UNSTICK_RESUME,
    UNSTICK_REPORT,
)
# The whole allowlist of the job; each runner below checks against its own, narrower policy.
UNSTICK_ORCA = Policy(
    tuple(t for p in _PARTS for t in p.templates),
    {k: v for p in _PARTS for k, v in p.placeholders.items()},
)


def _runner() -> Runner:
    # looked up at call time, so a test that patches ``orca.orca_runner`` lands
    return functools.partial(orca.orca_runner, timeout=UNSTICK_CALL_TIMEOUT_S)


read_screen_runner = checked_runner(UNSTICK_READ_SCREEN, _runner)
escape_runner = checked_runner(UNSTICK_ESCAPE, _runner)
clear_runner = checked_runner(UNSTICK_CLEAR, _runner)
resume_runner = checked_runner(UNSTICK_RESUME, _runner)
report_runner = checked_runner(UNSTICK_REPORT, _runner)

--- new file tests/engine/test_allowlist_unstick.py ---
"""The sender's argv (issue 1264): a screen read, Escape, clearing, the one resume line, the report.

Also the optional ``timeout`` of the shared runner the sender's short calls use.
"""

from __future__ import annotations

import subprocess

import pytest

from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import ArgvRejected, check
from superclaude.cli.unstick import policy

HANDLE = "term_01234567-89ab-cdef-0123-456789abcdef"
RUN = "run_0123456789ab"
SEND = ["terminal", "send", "--terminal", HANDLE, "--text"]
READ = ["terminal", "read", "--terminal", HANDLE, "--screen", "--json"]
ESCAPE = [*SEND, "\x1b", "--json"]
CLEAR = [*SEND, "\x15", "--json"]
RESUME = [*SEND, policy.RESUME_LINE, "--enter", "--json"]
REPORT = [
    *("orchestration", "send", "--to", f"run:{RUN}", "--type", "status"),
    *("--subject", "s", "--body", "b", "--payload", "{}", "--from", "unstick"),
    "--json",
]
FORMS = [
    (policy.read_screen_runner, READ),
    (policy.escape_runner, ESCAPE),
    (policy.clear_runner, CLEAR),
    (policy.resume_runner, RESUME),
    (policy.report_runner, REPORT),
]


@pytest.fixture
def started(monkeypatch):
    calls: list[tuple[list[str], float]] = []

    def fake(args, *, timeout=None):
        calls.append((args, timeout))
        return 0, "{}"

    monkeypatch.setattr(orca, "orca_runner", fake)
    return calls


@pytest.mark.parametrize(("runner", "argv"), FORMS)
def test_each_listed_form_runs_with_the_short_limit(started, runner, argv):
    check(policy.UNSTICK_ORCA, argv)
    runner(argv)
    assert started == [(argv, 4)]


@pytest.mark.parametrize(
    "text",
    [
        "hello",
        policy.RESUME_LINE + " and delete it",
        policy.RESUME_LINE[:-1],
        "[coordinator automatic recovery] do something else",
        "\x1b\x1b",
        "\r",
    ],
)
def test_no_other_text_is_typed(started, text):
    for runner, argv in (
        (policy.resume_runner, [*SEND, text, "--enter", "--json"]),
        (policy.escape_runner, [*SEND, text, "--json"]),
    ):
        with pytest.raises(ArgvRejected):
            check(policy.UNSTICK_ORCA, argv)
        with pytest.raises(ArgvRejected):
            runner(argv)
    assert started == []


@pytest.mark.parametrize("handle", ["", "term_1", "all", "--terminal", HANDLE + "x"])
def test_a_handle_that_is_no_terminal_handle_is_rejected(started, handle):
    for runner, argv in FORMS[:4]:
        with pytest.raises(ArgvRejected):
            runner([handle if a == HANDLE else a for a in argv])
    assert started == []


@pytest.mark.parametrize(
    "argv",
    [
        [*SEND, "\x1b", "--enter", "--json"],
        [*SEND, policy.RESUME_LINE, "--json"],
        [*SEND, "\x1b", "--interrupt", "--json"],
        ["terminal", "close", "--terminal", HANDLE, "--json"],
        ["terminal", "read", "--terminal", HANDLE, "--json"],
        ["orchestration", "run-current"],
        [],
    ],
)
def test_no_other_command_is_accepted(argv):
    with pytest.raises(ArgvRejected):
        check(policy.UNSTICK_ORCA, argv)


def test_each_runner_takes_only_its_own_form(started):
    for runner, own in FORMS:
        for _, other in FORMS:
            if other != own:
                with pytest.raises(ArgvRejected):
                    runner(other)
    assert started == []


@pytest.mark.parametrize(("given", "used"), [({}, 30), ({"timeout": 4}, 4)])
def test_the_shared_runner_passes_its_time_limit(monkeypatch, given, used):
    seen = {}

    def fake_run(argv, **kwargs):
        seen.update(kwargs)
        return subprocess.CompletedProcess(argv, 0, stdout="")

    monkeypatch.setattr(orca, "orca_binary_path", lambda env=None: "/bin/true")
    monkeypatch.setattr(orca.subprocess, "run", fake_run)
    orca.orca_runner(["x"], **given)
    assert seen["timeout"] == used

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
