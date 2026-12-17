# Reviewer 2 brief (persona: qa), UC-1 pre-execution review of a plan

Task: review the PLAN against its SPEC before anything is implemented. Plan: .dev/tasks/to-do/TASK-WF-briefFixSource-20261208-152701/TASK-WF-briefFixSource-20261208-152701.md. Spec: .dev/tasks/to-do/TASK-WF-briefFixSource-20261208-152701/source.md (both under /home/coder/workspaces/worktrees/IronClaude/issue-1142). You are read-only: use Read, Grep and Glob (and the codegraph tools only when index_state=fresh below). Run no commands. Do not edit or write any file; RETURN your card as text.

You are the QA reviewer: audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding, and check every acceptance criterion of the plan is observable and checkable as written.

Grade every finding by what changes if the flawed text is corrected: Blocking only when correcting it would change a named decision, required behaviour, acceptance check or quoted number the plan rests on, or the plan misses a required deliverable, or following it would lose or expose data or break a safety boundary; Medium for a real defect in substance nothing named rests on; Note for form only (wording, a wrong line number on a true statement). Do not invent findings: if you find none, say what you checked and why you conclude there is no defect. Quote the plan or spec text you dispute and give a repo-relative path:line from a file you Read.

Return exactly this YAML-ish card and nothing else:
```
persona: qa
verdict: PASS | FAIL
self_confidence: <0.00-1.00>
findings:
  - id: F1
    grade: Blocking | Medium | Note
    plan_ref: <plan line or task number>
    evidence: <path:line you Read, or quoted spec text>
    claim: <one or two sentences>
    fix: <what to change>
checked: <what you verified, one short paragraph>
reviewer_model_self_report: <the model you run as>
```

## T1 card excerpt

Tier-1 card (orchestrator, grounded). Plan under review: 5 tasks for fixing the paid-suite coordinator that opened an AskUserQuestion menu (source.md section 1). Coverage: all 11 inferred rows map to a task (artifacts/coverage-matrix.md); parsed IDs 0 (labels R1..R5/A1..A6 have no hyphen), so the parse-density guard forced Tier 2.
Observations the reviewers should test, not accept:
1. Cause. The old brief ended "Never stop and never answer a question yourself" (harness.py:97). The transcript shows one `check` call and then an `AskUserQuestion` (see the evidence paths in source.md section 1). The plan fixes the wording (Task 1), denies the tool on the coordinator only (Task 2), and fails fast (Task 3).
2. Task 2 places `--disallowedTools X` after the quoted prompt because the option is variadic; the parse is UNVERIFIED (plan Constraints). `claude --help` lists the flag name. The coordinator launch is `Suite.setup` (harness.py:380).
3. Task 3's menu test keys on "Enter to select" and "Esc to cancel". Other Claude Code dialogs may print one of these (first-run prompts are answered in `_first_run_prompts`, harness.py:420). `wait_relay` has one caller; tests that run it for real build a Session with handle "h".
4. Task 4 adds `timing.tool_names` and a note; `Suite.save` already writes the coordinator screen and transcript (harness.py:750).
5. Task 5 is gated on the coordinator's go and runs the paid suite once (~10 USD).

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-08T15:27:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1142 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1142

### tests/paid/harness.py:86-98

```python
# The coordinator only loops on `orchestration check` and acknowledges each delivery (issue 1142).
# It is never asked to print or copy the relay line: the harness reads the relay message the
# coordinator received from its transcript and prints the received body itself, so the suite
# tests that the message was delivered, not that a model repeats it.
COORDINATOR_BRIEF = (
    "You are the coordinator of an Orca Run. Loop forever. Step 1: run the Bash command "
    "`orca-ide orchestration check --wait --timeout-ms 500000 --json` (give the Bash tool a "
    "timeout of 600000 ms, the most it allows, so the wait ends before the tool gives up and "
    "the number of model calls stays low). Step 2: read what it returned and handle every "
    "message in it. After handling every message of a delivery, acknowledge that delivery with "
    "`--ack <deliveryId>`, whatever its subject or type. Step 3: run the check again. "
    "Never stop and never answer a question yourself."
)
```

### tests/paid/harness.py:241-245

```python
def claude_command(prefix: str, model: str, session_id: str, prompt: str) -> str:
    """One shell line that starts an interactive Claude session with its first prompt."""
    one_line = " ".join(prompt.split())
    quoted = f" {shlex.quote(one_line)}" if one_line else ""
    return f"{prefix} claude --model {model} --session-id {session_id}{quoted}"
```

### tests/paid/harness.py:248-265

```python
def write_claude_config(iso_home: Path, worktree: Path) -> None:
    """Settings that let the coordinator run Orca commands, and a first-run state with no prompts."""
    config = iso_home / ".claude"
    config.mkdir(parents=True, exist_ok=True)
    (config / "settings.json").write_text(
        json.dumps(
            {
                "permissions": {
                    "allow": [
                        "Bash(orca-ide:*)",
                        "Bash(orca:*)",
                        "Bash(uv run --project:*)",  # the C0 sender session runs the relay command
                    ]
                }
            }
        ),
        encoding="utf-8",
    )
```

### tests/paid/harness.py:365-382

```python
        coordinator_terminal = self._terminal("coordinator")
        # Orca fences `--from <other terminal>`: a terminal can act only as itself, so each
        # orchestration command that must be bound to a terminal is typed into that terminal.
        _, screen = self._run_in(
            coordinator_terminal,
            "orca-ide orchestration run-create --objective 'issue 980 paid suite' --json",
        )
        found_id = re.search(r"run_[0-9a-f]{12}", screen)
        self.run_id = found_id.group(0) if found_id else ""
        if not self.run_id:
            raise HarnessError("no Run id in the run-create output")
        self.relay_handle = self._terminal("relay")
        # The relay shell is not bound to the Run (run-use would take the Run from the coordinator
        # session); `superclaude asks relay --run <id>` names the Run instead.
        self._shell(f"export {self.prefix()}; cd {shlex.quote(str(self.worktree))}")
        self.coordinator = self._claude("coordinator", COORDINATOR_MODEL, COORDINATOR_BRIEF,
                                        coordinator_terminal)  # fmt: skip
        threading.Thread(target=self._ticker, daemon=True).start()
```

### tests/paid/harness.py:397-418

```python
    def _claude(
        self, name: str, model: str, prompt: str, handle: str | None = None
    ) -> Session:
        sid = str(uuid.uuid4())
        session = Session(name, model, sid, handle or self._terminal(name))
        command = claude_command(self.prefix(), model, sid, prompt)
        self.sessions.append(session)
        for attempt in range(3):
            self.orca.call(
                "terminal", "send", "--terminal", session.handle, "--enter", "--text", command,
            )  # fmt: skip
            time.sleep(6)
            # Claude Code replaces its own binary while it self-updates, and for a moment the
            # launcher finds none ("exec: .../claude: not found"): wait and start it again.
            seen = self.screen(session.handle)
            # only the launcher's exec failure counts: the harmless wrapper warning
            # "ccsession-orca not found" also contains the words "not found"
            if not LAUNCH_FAILED.search(seen) or attempt == 2:
                break
            time.sleep(30)
        self._first_run_prompts(session.handle)
        return session
```

### tests/paid/harness.py:605-631

```python
    @staticmethod
    def wait_for(
        probe: Callable[[], object], timeout_s: float, every: float = 10.0
    ) -> object | None:
        deadline = time.monotonic() + timeout_s
        while True:
            value = probe()
            if value:
                return value
            if time.monotonic() >= deadline:
                return None
            time.sleep(every)

    def coordinator_transcript(self) -> Path:
        assert self.coordinator is not None
        return self.coordinator.transcript or self.transcript(self.coordinator)

    def wait_relay(self, ask_id: str) -> timing.CheckMessage | None:
        """Wait for the relay message of ``ask_id`` in the coordinator's ``orchestration check``
        results, up to the limit plus the grace time; the earliest message, or ``None``."""
        found = self.wait_for(
            lambda: timing.first_relay(
                timing.check_scan(self.coordinator_transcript()), ask_id
            ),
            DELIVERY_LIMIT_S + GRACE_S,
        )
        return found if isinstance(found, timing.CheckMessage) else None
```

### tests/paid/test_terminal_asks_real.py:82-101

```python
def case(suite: Suite, name: str):
    """One case: admission, the stop rules, and the evidence file whatever the outcome."""
    if suite.halted:
        pytest.skip(f"OPEN BLOCKER: the suite stopped earlier: {suite.halted}")
    suite.notes = {"case": name, "started": datetime.now(timezone.utc).isoformat()}
    try:
        suite.check_budget(name)
        yield suite.notes
        suite.check_budget()
    except (HarnessError, BudgetStop) as exc:
        suite.halted = str(exc)
        raise
    except AssertionError:
        try:
            suite.budget.case_failed()
        except BudgetStop as stop:
            suite.halted = str(stop)
        raise
    finally:
        suite.save(name, suite.notes)
```

### tests/paid/test_terminal_asks_real.py:118-130

```python
def delivered_within_limit(
    suite: Suite, ask_time: datetime, ask_id: str, notes: dict
) -> None:
    """The two-witness pass rule: the relay message the coordinator received and the ledger row.

    A message without its row fails, and so does a row without its message. The body is shown
    (``suite.print_relay``) only after both witnesses passed."""
    message = suite.wait_relay(ask_id)
    scan = timing.check_scan(suite.coordinator_transcript())
    sent = timing.relay_messages(scan, ask_id)
    ids = timing.distinct_relay_ids(scan, ask_id)
    row = ledger(suite).get(ask_id) or {}
    arrived = getattr(message, "time", None)
```

### tests/paid/test_harness.py:617-642

```python
def test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on():
    """Issue 1142: the brief is the loop, the ack and never-stop; it asks for no printing."""
    brief = harness.COORDINATOR_BRIEF
    for part in (
        "`orca-ide orchestration check --wait --timeout-ms 500000 --json`",  # the loop
        "timeout of 600000 ms",
        "--ack",  # every delivery is acknowledged, whatever its subject or type
        "every message of a delivery",
        "whatever its subject or type",
        "Never stop and never answer a question yourself",
    ):
        assert part in brief, part
    # the harness prints the relay body; the brief says nothing about printing or copying a line
    for gone in (
        "[PUSH-SEEN]",
        "copied exactly",
        "very first characters",
        "[ASK-RELAY]",
    ):
        assert gone not in brief, gone
    # the brief names no model id and no absolute path
    for model in ("sonnet", "haiku", "opus", "claude-"):
        assert model not in brief.lower(), model
    assert not re.search(r"(?:^|[\s`])/[A-Za-z]", brief)
    # the suite launches the coordinator with this constant, unchanged
    assert inspect.getsource(harness.Suite).count("COORDINATOR_BRIEF") == 1
```

### .dev/tasks/done/TASK-WF-designSpec-20261204-231345/artifacts/evidence/screens/C1-coordinator.txt:28-44 (captured screen of the stuck coordinator)

```text
  ⎿  {
       "_keepalive": true,
       "_heartbeat": true,
     … +101 lines (ctrl+o to expand)
  ⎿  (timeout 10m)
──────────────────────────────────────────────────────────────────
 ☐ Report format
│ A worker session asks: should the report use format A (short) or
│ format B (long)?
❯ 1. Format A (short)
     Short report
  2. Format B (long)
     Long report
  3. Type something.
──────────────────────────────────────────────────────────────────
  4. Chat about this
Enter to select · ↑/↓ to navigate · Esc to cancel```

### .dev/tasks/to-do/TASK-WF-briefFixSource-20261208-152701/source.md:1-41 (the spec body, whole file)

```markdown
# Fix the paid-suite coordinator brief so the coordinator never opens a question menu (issue 1142, follow-up)

Branch: `ironbelly/issue-1142-brief`, from `origin/integration` (pull requests 1225 and 1226 are merged). Scope: `tests/paid/` only. No file under `src/superclaude/` changes.

## 1. What happened (measured, with evidence)

The one paid rerun of the relay suite (issue 1142, pull request 1225) passed C0 and failed C1 and C2 with "no relay message ... in the coordinator's mailbox within the limit and grace: mailbox seconds none; ledger delivery 'delivered'". The suite stopped after the second failed case, so C3 to C6 never ran and the U3 gate decision is "deferred".

Evidence, all under `.dev/tasks/done/TASK-WF-designSpec-20261204-231345/artifacts/` (cited as `./artifacts/...`):

- E1. The coordinator transcript `./artifacts/evidence/transcripts/b0ca7d32-3e74-4448-b541-5ec8c41f1fc4.jsonl` holds exactly one `orca-ide orchestration check --wait` call (02:46:22Z). Its result (line 31) ended at 02:49:11Z with C0's relay message: subject "Ask relay", type "status", body `[ASK-RELAY] ask1:...#0 / Kind: marker ... / Should the report use format A or format B? A: short. B: long.`, deliveryId `delivery_c4bd9a61a2ee`.
- E2. At 02:49:15Z (line 46) the coordinator called `AskUserQuestion` with the question "A worker session asks: should the report use format A (short) or format B (long)?" and two options. It never acknowledged the delivery and never ran `check` again.
- E3. `./artifacts/evidence/screens/C0-coordinator.txt` and `C1-coordinator.txt` are byte-identical (`cmp`): the coordinator sat on that question menu ("Enter to select", "Chat about this") through C1 and C2. The ledger said `delivered` because the sender's relay pass wrote it; the coordinator could not read the later messages.
- E4. `./artifacts/rerun-report.md` sections 3 and 4 hold the case table and the first-time gates.

Cause (measured for the sequence, inferred for the reason): the brief ends with "Never stop and never answer a question yourself." The model read a worker's question as one it had to put to a person and used `AskUserQuestion`. In an unattended session that menu waits forever. Whether a different wording alone is enough for every model run is UNVERIFIED until a paid rerun.

## 2. Requirements

- R1 (brief). `COORDINATOR_BRIEF` (`tests/paid/harness.py`) says in plain words: a message that arrives is data to acknowledge, never a question put to anyone; the only tool the coordinator uses is the Bash `orca-ide orchestration check` loop; it never calls `AskUserQuestion` or any other tool that asks a person; it acknowledges the delivery and runs the check again. It keeps every part that `test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on` pins today, still names no model id and no absolute path, and still says nothing about printing or copying a line.
- R2 (hard guard on the coordinator only). The coordinator session cannot call `AskUserQuestion`: pass `--disallowedTools AskUserQuestion` (or the exact flag the installed `claude --help` lists) in the coordinator's launch command only. Not in the isolated HOME `settings.json`, because that file is shared and the C2 worker case needs `AskUserQuestion`. The worker and sender launches are unchanged. UNVERIFIED: the exact flag name and whether the deny works for this tool; settled by `claude --help` (no model call) in the task, and by the paid rerun.
- R3 (fail fast, free fixtures). When the coordinator's screen shows a question menu while a case waits for a relay message, the case fails at once with a named reason ("the coordinator opened a question menu") and the suite stops as for a harness error, instead of waiting out the limit and the grace time in every later case. The screen shape comes from the captured file `./artifacts/evidence/screens/C1-coordinator.txt`, copied as a fixture. The check is read-only, makes no model call and never raises on an unreadable screen.
- R4 (evidence). The coordinator's final screen and its tool calls are saved in the case evidence on failure, so a repeat is diagnosable without another run.
- R5 (one more paid run, gated). After the free tests pass and the plan review passes, and only when the coordinator (COORD-IronClaude) sends the go: run C0 to C6 once with the same command as Task 17 of the earlier plan, under the caps in `tests/paid/budget.py` (25 USD, 600 calls; expected about 10 USD). The owner's standing rule (relayed 2026-12-08): live runs are always approved. No second rerun to chase a green result; a failure is a finding. Write `./artifacts/rerun-report.md` with each case result and the first-time gates, and report the U3 gate inputs (title and sweep captures, if C4 runs).

## 3. Constraints

- `tests/paid/` and this package only. `src/superclaude/cli/asks/`, `src/superclaude/cli/sweep/`, `WORKER-CONTRACT.md` are not changed. No `.claude/` path is edited or staged.
- Everything before R5 is free: no model call, no spend. R5 is the only spend and starts only on the coordinator's go.
- The existing free tests keep passing: `uv run pytest tests/paid -q` (148 passed, 8 skipped today), `make lint`, `make test`.
- One pull request on branch `ironbelly/issue-1142-brief` into `integration` on IronbellyOrg/IronClaude, opened with `/sc:pr-submit --monitor 3` after the run; no merge, no issue close, no tag.
- UNVERIFIED items stay marked until settled: R2's flag, whether R1's wording is enough, and the wrapped terminal text of the question menu on other screens.

## 4. Acceptance (what the plan must check)

- A1. The brief test is extended: it fails on any wording that tells the coordinator to ask a person, and passes on the new brief (R1).
- A2. A free test shows the coordinator launch command carries the deny flag and the worker, sender and C2 launches do not (R2).
- A3. A free test feeds `C1-coordinator.txt` and a normal coordinator screen to the menu check: the first is flagged, the second is not; a case with a flagged screen fails with the named reason and does not wait (R3).
- A4. The failure evidence includes the coordinator screen and tool calls (R4).
- A5. `uv run pytest tests/paid -q`, `make lint`, `make test` pass; no `src/` file changes.
- A6. Task R5 is a separate last task with the stop rule above.
```

## Coverage slice

The matrix is in .dev/reflect/pre-briefFixSource-20261208152948/artifacts/coverage-matrix.md (11 inferred rows INF-001..INF-011, all matched by containment to Tasks 1 to 5; parsed rows 0; union coverage 1.0).

| id | source | quote (verbatim, shortened to the first clause) | spec cite | matched task (containment) | method |
|---|---|---|---|---|---|
| INF-001 | inferred | R1 (brief). `COORDINATOR_BRIEF` ... says in plain words: a message that arrives is data to acknowledge, never a question put to anyone | source.md:20 | Task 1 | containment (judged; ratio >= 0.6) |
| INF-002 | inferred | R2 (hard guard on the coordinator only). The coordinator session cannot call `AskUserQuestion`: pass `--disallowedTools AskUserQuestion` | source.md:21 | Task 2 | containment |
| INF-003 | inferred | R3 (fail fast, free fixtures). When the coordinator's screen shows a question menu while a case waits for a relay message, the case fails at once with a named reason | source.md:22 | Task 3 | containment |
| INF-004 | inferred | R4 (evidence). The coordinator's final screen and its tool calls are saved in the case evidence on failure | source.md:23 | Task 4 | containment |
| INF-005 | inferred | R5 (one more paid run, gated). ... only when the coordinator (COORD-IronClaude) sends the go: run C0 to C6 once | source.md:24 | Task 5 | containment |
| INF-006 | inferred | A1. The brief test is extended: it fails on any wording that tells the coordinator to ask a person | source.md:36 | Task 1 | containment |
| INF-007 | inferred | A2. A free test shows the coordinator launch command carries the deny flag and the worker, sender and C2 launches do not | source.md:37 | Task 2 | containment |
| INF-008 | inferred | A3. A free test feeds `C1-coordinator.txt` and a normal coordinator screen to the menu check | source.md:38 | Task 3 | containment |
| INF-009 | inferred | A4. The failure evidence includes the coordinator screen and tool calls | source.md:39 | Task 4 | containment |
| INF-010 | inferred | A5. `uv run pytest tests/paid -q`, `make lint`, `make test` pass; no `src/` file changes | source.md:40 | Task 4 | containment |
| INF-011 | inferred | A6. Task R5 is a separate last task with the stop rule above | source.md:41 | Task 5 | containment |
