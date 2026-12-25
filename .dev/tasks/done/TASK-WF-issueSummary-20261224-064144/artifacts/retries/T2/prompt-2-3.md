a68827ca05ef70f2d929a4850fdfcaf9979fab45
Review one task for spec compliance.

Task brief: ## Task 2: Add the read-only worker proof

Depends on: Task 1

New module `src/superclaude/cli/asks/decide_worker.py`. One function takes a ledger row (`ask_id`, `worktree`, `asked_at`) and returns the proven Dispatch id, the worker's terminal handle, whether the terminal is released, the transcript path, whether a person typed, and a short reason when nothing is proven. It only reads.

Orca's live `worker-list` reply is the short one (`tests/sweep/fixtures/live-worker-list-concise.json`): a row holds `dispatchId`, `terminal`, `terminalState` and `workspace` (`<id>::<path>`), no `resource` and no `agentTerminalHandle`, and more pages are told by `result.nextCursor` with no `page` object. So the terminal handle is `terminal`, else `agentTerminalHandle`. `read_workers` (`src/superclaude/cli/coord_standing/owned.py:104`) follows `page.hasMore` only and stops after 100 rows: make it use `probes._more_pages` (`src/superclaude/cli/sweep/probes.py:2053`).

Every step is required; any error or missing piece means unproven:
- The session id is the second `:`-separated part of `ask_id` and looks like a UUID; exactly one regular file `~/.claude/projects/*/<session>.jsonl` exists.
- The assignment is the `--dispatch-id ctx_...` of the latest prompt in that transcript that also holds `Your task ID is:`. A prompt is a `user` record or a `queued_command` attachment that is not `isMeta`, not `isCompactSummary`, not a side chain and holds no tool result.
- The coordinator's Run is `probes.bind_run(probes.Budget())` (`src/superclaude/cli/sweep/probes.py:609`), with no fallback when none is bound. The Dispatch id is in exactly one row of that Run's worker list, read with `read_workers` and `owned_runner`. A released row (`terminalState` `released`) still proves who asked; it is reported as released, not as unproven.
- The row's checkout (`probes._list_row_path`) has the folder name the ledger row names, that name is not `Coordinator`, and `relay._project_key` of the path equals the transcript's folder name.
- A tab record (`read_tab_records`, `src/superclaude/cli/coord_standing/evidence.py:49`) holds this session id, that checkout folder and the row's terminal handle. This ties the asking session to the terminal Orca gave the worker; a session with no tab record is unproven.

The Dispatch id stored on the ledger row is never used.

Person typed (owner ruling): true when any person record has a timestamp at or after `asked_at` minus 900 seconds, or has no timestamp, or `asked_at` is missing. Person records are: a prompt as above with non-empty text, a `[Request interrupted` record, and the tool result of an `AskUserQuestion` call. Not a person's: a prompt holding a dispatch preamble, text starting (after `unwrap_paste` for `[coordinator`) with one of the prefixes of `MACHINE_PREFIXES` in `src/superclaude/cli/asks/decision_match.py:32` other than `<command-` and `[Request interrupted`, an Orca message notice (`NOTICE_HEADER`, line 43), a text holding one of `ANYWHERE_MARKERS`, or a peer message starting `Another Claude session sent a message`. A typed slash command and a bare `continue` count as a person's.

Acceptance criteria:
T2.AC1: A new `tests/asks/test_decision_decide_worker.py`, with a transcript and tab records on disk and a fake Orca runner that answers in the shape of the live short reply, proves a worker (one whose row is on the second page, and one whose terminal is released and reported so) and refuses each of: an owner session with no preamble; a session whose only preamble text sits in a tool result; a session with a preamble but no tab record for the worker's terminal; a Dispatch id not in the Run's list; another checkout folder name; a Coordinator checkout; no Run bound; a failing worker list; two transcripts for one session; an ask id without a session.
T2.AC2: The same file shows person typed true for a typed record after the question, inside the 15 minutes before it, as a `queued_command` attachment, as a slash command, as an interrupt and as an `AskUserQuestion` result; false for the preamble, an Orca notice, a `[coordinator]` line plain or pasted, a compaction summary, a peer message, a `<task-notification>` and another tool result.
T2.AC3: The only Orca calls are `orchestration run-current` and `orchestration worker-list`.
T2.AC4: `uv run pytest tests/asks/test_decision_decide_worker.py` passes.
Global constraints: - Owner ruling on questions 1 and 2 (chat, 2026-12-24 06:14Z, relayed by the coordinator): the owner's word was "yes." to "may Decide's answers be typed into a worker's terminal automatically, except when he has typed there recently".
- So nothing is sent automatically when the person typed in that session after the question appeared or in the 15 minutes before it, checked again just before typing.
- And a screen question's answer is one line, labelled as Decide's recommendation and starting with `[coordinator]`, typed only into an idle terminal with an empty prompt; otherwise nothing is typed and the question goes to a person; it counts as delivered only after it is read back from the transcript.
- Settled (Decide, high confidence, relayed by the coordinator): look the assignment up in Orca when routing, for both kinds of question, check it belongs to this coordinator's Run, never rely on the ledger's stored `dispatch` field. Anything unproven (unreadable transcript or Orca list, another Run, a Coordinator checkout) goes to a person.
- Rows of the owner's own sessions, of other projects and of unknown sessions never get an automatic answer. Reserved categories and actions, a missing pick and a low confidence still go to a person. Without `--live`, no route is ever `answer`.
- The coordinator never runs `orca terminal send` for an answer; only the command of Task 4 types, through an argument list with no shell. `tests/skills/test_coordinator_protocol.py` stays unchanged and passing.
- In `src/superclaude/cli/asks/decision_decide.py` change only `_rule`, `ROUTE_TOKENS`, the `route` docstring and one new function for the typed line: issue 1720 edits the pick and depth parts of that file at the same time.
- Never run a paid test with GLM 5.4 or give a large model two seats; never run `superclaude install` or copy files into `~/.claude`.
- Merge `origin/integration` into the branch again right before the pull request.
Start sha: a68827ca05ef70f2d929a4850fdfcaf9979fab45
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_standing/owned.py b/src/superclaude/cli/coord_standing/owned.py
index 9142f1a8d..28266201f 100644
--- a/src/superclaude/cli/coord_standing/owned.py
+++ b/src/superclaude/cli/coord_standing/owned.py
@@ -102,7 +102,7 @@ def _call(runner, args: list[str]) -> dict:
 
 
 def read_workers(runner, run_id: str) -> list[dict]:
-    """Every worker row of the Run, paging ``worker-list`` by ``result.page``."""
+    """Every worker row of the Run, paging ``worker-list`` as ``probes._more_pages`` reads it."""
     workers: list[dict] = []
     seen: set[str] = set()
     cursor: str | None = None
@@ -125,10 +125,9 @@ def read_workers(runner, run_id: str) -> list[dict]:
                 "`orca orchestration worker-list` returned no workers list"
             )
         workers += [r for r in rows if isinstance(r, dict)]
-        page = result.get("page")
-        if not (isinstance(page, dict) and page.get("hasMore") is True):
+        more, cursor = probes._more_pages(result)
+        if not more:
             return workers
-        cursor = page.get("nextCursor")
         if not isinstance(cursor, str) or cursor in seen:
             raise OwnedFailure(
                 "`orca orchestration worker-list` repeated or lost its cursor"
diff --git a/src/superclaude/cli/asks/decide_worker.py b/src/superclaude/cli/asks/decide_worker.py
new file mode 100644
index 000000000..1e9fbee83
--- /dev/null
+++ b/src/superclaude/cli/asks/decide_worker.py
@@ -0,0 +1,244 @@
+"""Prove, read only, that the session behind an ask is a worker of this coordinator (issue 1685).
+
+``asks decide`` sends an answer without a person only to a proven worker. Every step is required,
+and any error or missing piece means unproven, which sends the question to a person:
+
+* the session's own saved conversation holds a dispatch preamble, which names the Dispatch;
+* that Dispatch is in the worker list of the Run bound to this terminal;
+* the worker's checkout is the one the ledger row names, and not the Coordinator checkout;
+* a ccsession tab record ties the session to the terminal Orca gave that worker.
+
+The Dispatch id stored on the ledger row is never used. The only Orca calls are ``orchestration
+run-current`` and ``orchestration worker-list``.
+"""
+
+from __future__ import annotations
+
+import json
+import re
+from collections.abc import Callable
+from dataclasses import dataclass
+from datetime import timedelta
+from pathlib import Path
+
+from superclaude.cli.coord_standing import evidence, owned
+from superclaude.cli.coord_standing.store import StandingStateError
+from superclaude.cli.engine.clock import parse_time
+from superclaude.cli.sweep import probes
+from superclaude.cli.sweep.asks import unwrap_paste
+
+from . import relay
+from .decision_match import ANYWHERE_MARKERS, MACHINE_PREFIXES, NOTICE_HEADER
+
+# The owner's ruling (issue 1685): no automatic answer when the person typed in the worker's session
+# after the question or in this long before it.
+PERSON_WINDOW = timedelta(seconds=900)
+COORDINATOR_DIR = "Coordinator"
+_SESSION = re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}")
+_PREAMBLE_MARK = "Your task ID is:"
+_DISPATCH = re.compile(r"--dispatch-id (ctx_[0-9a-f]+)")
+_INTERRUPT = "[Request interrupted"
+_PEER = "Another Claude session sent a message"
+# Automated text. A typed slash command and an interrupt are a person's, so their prefixes are out.
+_AUTOMATED = tuple(p for p in MACHINE_PREFIXES if p not in ("<command-", _INTERRUPT))
+
+
+@dataclass(frozen=True)
+class Proof:
+    """What is proven about one ask. ``dispatch`` is None when nothing is; ``why`` says why."""
+
+    dispatch: str | None = None
+    terminal: str | None = None
+    released: bool = False
+    person_typed: bool = False
+    transcript: Path | None = None
+    why: str = ""
+
+
+def session_of(ask_id: object) -> str | None:
+    """The session id of ``ask1:<session>:...``, None when the ask id holds none."""
+    parts = str(ask_id).split(":")
+    return parts[1] if len(parts) > 2 and _SESSION.fullmatch(parts[1]) else None
+
+
+def read_records(transcript: Path) -> list[dict]:
+    """Every line of a saved conversation. ValueError on a line that is not a JSON object: a line
+    that cannot be read may be the person's."""
+    with open(transcript, encoding="utf-8", errors="replace") as handle:
+        records = [json.loads(line) for line in handle if line.strip()]
+    if not all(isinstance(r, dict) for r in records):
+        raise ValueError("a line that is not a JSON object")
+    return records
+
+
+def _blocks(content: object) -> list[dict]:
+    if isinstance(content, str):
+        return [{"type": "text", "text": content}]
+    return (
+        [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
+    )
+
+
+def _content(record: dict) -> list[dict]:
+    """The content blocks of a ``user`` record or a ``queued_command`` attachment, else none."""
+    if record.get("type") == "user":
+        message = record.get("message")
+        return _blocks(message.get("content") if isinstance(message, dict) else None)
+    attachment = record.get("attachment")
+    if record.get("type") == "attachment" and isinstance(attachment, dict):
+        if attachment.get("type") == "queued_command":
+            return _blocks(attachment.get("prompt"))
+    return []
+
+
+def _text(blocks: list[dict]) -> str:
+    return "\n".join(
+        b["text"]
+        for b in blocks
+        if b.get("type") == "text" and isinstance(b.get("text"), str)
+    )
+
+
+def prompt_text(record: dict) -> str:
+    """The text put to the session by ``record``: empty for a tool result, a meta record, a
+    compaction summary or a side chain."""
+    # A queued message carries ``isMeta`` inside its attachment, a user record at the top.
+    attachment = record.get("attachment")
+    holders = (record, attachment if isinstance(attachment, dict) else {})
+    if any(
+        h.get(k) for h in holders for k in ("isMeta", "isCompactSummary", "isSidechain")
+    ):
+        return ""
+    blocks = _content(record)
+    if any(b.get("type") == "tool_result" for b in blocks):
+        return ""
+    return _text(blocks).strip()
+
+
+def _is_preamble(text: str) -> bool:
+    return _PREAMBLE_MARK in text and _DISPATCH.search(text) is not None
+
+
+def _persons(text: str) -> bool:
+    """True when prompt ``text`` is the person's: anything not known to be automated."""
+    return not (
+        not text
+        or _is_preamble(text)
+        or text.startswith(_AUTOMATED)
+        or text.startswith(_PEER)
+        or NOTICE_HEADER.match(text)
+        or any(marker in text for marker in ANYWHERE_MARKERS)
+        or unwrap_paste(text).startswith("[coordinator")
+    )
+
+
+def person_typed(records: list[dict], asked_at: object) -> bool:
+    """True when a person acted in the session since ``PERSON_WINDOW`` before ``asked_at``.
+
+    A prompt of the person, an interrupt and an answer picked in ``AskUserQuestion`` count. A
+    record with no time counts, and so does a question with no time.
+    """
+    asked = parse_time(asked_at)
+    if asked is None:
+        return True
+    since = asked - PERSON_WINDOW
+    pickers: set[object] = set()
+    for record in records:
+        message = record.get("message")
+        blocks = _blocks(message.get("content") if isinstance(message, dict) else None)
+        if record.get("type") == "assistant":
+            pickers |= {
+                b.get("id")
+                for b in blocks
+                if b.get("type") == "tool_use" and b.get("name") == "AskUserQuestion"
+            }
+        acted = (
+            _persons(prompt_text(record))
+            or any(
+                text.startswith(_INTERRUPT)
+                for text in (str(b.get("text")) for b in _content(record))
+            )
+            or any(
+                b.get("type") == "tool_result" and b.get("tool_use_id") in pickers
+                for b in blocks
+            )
+        )
+        if acted:
+            at = parse_time(record.get("timestamp"))
+            if at is None or at >= since:
+                return True
+    return False
+
+
+def _dispatch_of(records: list[dict]) -> str | None:
+    """The Dispatch id of the latest preamble put to the session."""
+    for record in reversed(records):
+        text = prompt_text(record)
+        if _is_preamble(text):
+            return _DISPATCH.search(text)[1]
+    return None
+
+
+def default_run() -> str:
+    return probes.bind_run(probes.Budget())
+
+
+def prove(
+    row: dict,
+    *,
+    resolve_run: Callable[[], str] | None = None,
+    runner: Callable | None = None,
+    projects: Path | None = None,
+    tab_dir: Path | None = None,
+) -> Proof:
+    """The proof for one ledger row (``ask_id``, ``worktree``, ``asked_at``). Only reads."""
+    session = session_of(row.get("ask_id"))
+    if session is None:
+        return Proof(why="no session in the ask id")
+    projects = projects or evidence.default_projects_dir()
+    try:
+        found = [
+            p
+            for p in projects.glob(f"*/{session}.jsonl")
+            if p.is_file() and not p.is_symlink() and not p.parent.is_symlink()
+        ]
+        if len(found) != 1:
+            return Proof(why="no single saved conversation")
+        records = read_records(found[0])
+        dispatch = _dispatch_of(records)
+        if dispatch is None:
+            return Proof(why="no dispatch preamble in the conversation")
+        run = (resolve_run or default_run)()
+        workers = owned.read_workers(runner or owned.owned_runner, run)
+        rows = [w for w in workers if w.get("dispatchId") == dispatch]
+        if len(rows) != 1 or rows[0].get("runId", run) != run:
+            return Proof(why="the Dispatch is not one worker of this Run")
+        worker = rows[0]
+        path = probes._list_row_path(worker)
+        if path is None:
+            return Proof(why="the worker row names no checkout")
+        name = Path(path).name
+        if name != row.get("worktree") or name == COORDINATOR_DIR:
+            return Proof(why="the worker is not in the checkout of the question")
+        if relay._project_key(path) != found[0].parent.name:
+            return Proof(why="the conversation belongs to another checkout")
+        # Orca's short reply names the terminal ``terminal``, its full one ``agentTerminalHandle``.
+        handle = worker.get("terminal") or worker.get("agentTerminalHandle")
+        tabs = evidence.read_tab_records(tab_dir)
+        if not handle or not any(
+            t.session_id == session and t.folder == path and t.handle == handle
+            for t in tabs
+        ):
+            return Proof(why="no tab record ties the session to the worker's terminal")
+    except probes.BindingError as exc:
+        # "no Run bound" or "Orca unavailable (...)"; the flag hint is not for this caller.
+        return Proof(why=str(exc).removesuffix(": pass --run <id>"))
+    except (owned.OwnedFailure, StandingStateError, OSError, ValueError) as exc:
+        return Proof(why=f"unreadable: {type(exc).__name__}")
+    return Proof(
+        dispatch=dispatch,
+        terminal=handle,
+        released=worker.get("terminalState") == "released",
+        person_typed=person_typed(records, row.get("asked_at")),
+        transcript=found[0],
+    )
diff --git a/tests/asks/test_decision_decide_worker.py b/tests/asks/test_decision_decide_worker.py
new file mode 100644
index 000000000..5bc058289
--- /dev/null
+++ b/tests/asks/test_decision_decide_worker.py
@@ -0,0 +1,302 @@
+"""The read-only proof that an asking session is a worker of this coordinator (issue 1685)."""
+
+from __future__ import annotations
+
+import json
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.asks import decide_worker as dw
+from superclaude.cli.asks import relay
+from superclaude.cli.sweep import probes
+
+RUN = "run_194a4f5c4a71"
+SESSION = "ef02e7d9-4562-4bd8-821e-4b0e741b95ac"
+DISPATCH = "ctx_a30f28c51a52"
+HANDLE = "term_21a6c802-fac2-4e38-bb22-7de2847ca2ec"
+CHECKOUT = "/home/u/worktrees/IronClaude/issue-1220"
+ASKED = "2026-12-24T10:00:00Z"
+ASK_ID = f"ask1:{SESSION}:rec:3bb10f7d-a74a-48d7-a113-31e27cf8cd0f#0"
+PREAMBLE = (
+    "You are working inside Orca.\nYour task ID is: task_1\n"
+    f"orca orchestration send --task-id task_1 --dispatch-id {DISPATCH}\n"
+)
+
+
+def user(text, at="2026-12-24T09:00:00Z", **extra):
+    return {
+        "type": "user",
+        "uuid": "u",
+        "timestamp": at,
+        "message": {"role": "user", "content": text},
+        **extra,
+    }
+
+
+def queued(text, at="2026-12-24T09:59:00Z"):
+    return {
+        "type": "attachment",
+        "timestamp": at,
+        "attachment": {
+            "type": "queued_command",
+            "prompt": text,
+            "origin": {"kind": "human"},
+        },
+    }
+
+
+def tool_use(name, tool_id="t1"):
+    return {
+        "type": "assistant",
+        "timestamp": "2026-12-24T09:58:00Z",
+        "message": {"content": [{"type": "tool_use", "id": tool_id, "name": name}]},
+    }
+
+
+def tool_result(text, tool_id="t1", at="2026-12-24T09:59:00Z"):
+    block = {"type": "tool_result", "tool_use_id": tool_id, "content": text}
+    return user([block, {"type": "text", "text": text}], at)
+
+
+def pasted(body):
+    return f'\n\n<pasted_content id="9618">\n{body}\n</pasted_content id="9618">\n'
+
+
+def worker(dispatch=DISPATCH, path=CHECKOUT, state="retained", handle=HANDLE):
+    """A row in the shape of the live short ``worker-list`` reply."""
+    return {
+        "dispatchId": dispatch,
+        "taskId": "task_1",
+        "state": "succeeded",
+        "terminal": handle,
+        "terminalState": state,
+        "workspace": f"de550e99-fa3c-42e2-abfe-1d092771c759::{path}",
+    }
+
+
+class Orca:
+    """A fake ``worker-list`` answering in the live short shape, one page per entry."""
+
+    def __init__(self, *pages, code=0):
+        self.pages = list(pages) or [[worker()]]
+        self.code = code
+        self.calls: list[list[str]] = []
+
+    def __call__(self, argv):
+        self.calls.append(argv)
+        index = len(self.calls) - 1
+        result = {"workers": self.pages[index]}
+        if index + 1 < len(self.pages):
+            result["nextCursor"] = f"page{index + 2}"
+        return self.code, json.dumps({"ok": True, "result": result})
+
+
+class World:
+    def __init__(self, root: Path):
+        self.projects = root / "projects"
+        self.tabs = root / "tabs"
+        self.tabs.mkdir()
+        self.transcript(user(PREAMBLE))
+        self.tab()
+
+    def transcript(self, *records, checkout=CHECKOUT):
+        folder = self.projects / relay._project_key(checkout)
+        folder.mkdir(parents=True, exist_ok=True)
+        path = folder / f"{SESSION}.jsonl"
+        path.write_text("".join(json.dumps(r) + "\n" for r in records))
+        return path
+
+    def tab(self, session=SESSION, folder=CHECKOUT, handle=HANDLE):
+        (self.tabs / "pane").write_text(f"{session}\n{folder}\n{handle}\n")
+
+    def prove(self, orca=None, resolve=lambda: RUN, **row):
+        return dw.prove(
+            {
+                "ask_id": ASK_ID,
+                "worktree": "issue-1220",
+                "asked_at": ASKED,
+                **row,
+            },
+            resolve_run=resolve,
+            runner=orca or Orca(),
+            projects=self.projects,
+            tab_dir=self.tabs,
+        )
+
+
+@pytest.fixture
+def world(tmp_path):
+    return World(tmp_path)
+
+
+def test_a_worker_is_proven_and_only_the_worker_list_is_read(world):
+    orca = Orca()
+    proof = world.prove(orca)
+    assert (proof.dispatch, proof.terminal) == (DISPATCH, HANDLE)
+    assert not proof.released and not proof.person_typed
+    assert [argv[:2] for argv in orca.calls] == [["orchestration", "worker-list"]]
+
+
+def test_the_default_run_lookup_asks_only_for_the_bound_run(monkeypatch):
+    seen = []
+    monkeypatch.setattr(probes, "bind_run", lambda budget: seen.append(1) or RUN)
+    assert dw.default_run() == RUN and seen == [1]
+
+
+def test_a_worker_on_the_second_page_is_proven(world):
+    orca = Orca([worker("ctx_000000000000")], [worker()])
+    assert world.prove(orca).dispatch == DISPATCH
+    assert orca.calls[1][-2:] == ["--cursor", "page2"]
+
+
+def test_a_released_worker_is_proven_and_reported_released(world):
+    proof = world.prove(Orca([worker(state="released")]))
+    assert proof.dispatch == DISPATCH and proof.released
+
+
+def test_a_preamble_that_arrived_while_the_session_was_busy_counts(world):
+    world.transcript(queued(PREAMBLE))
+    assert world.prove().dispatch == DISPATCH
+
+
+@pytest.mark.parametrize(
+    "records",
+    [
+        [user("please look at this")],
+        [user("read it"), tool_result(PREAMBLE)],
+        [user(PREAMBLE, isMeta=True)],
+        [user(PREAMBLE, isCompactSummary=True)],
+    ],
+    ids=["owner", "tool-result", "meta", "summary"],
+)
+def test_a_session_without_its_own_preamble_is_refused(world, records):
+    world.transcript(*records)
+    assert world.prove().dispatch is None
+
+
+@pytest.mark.parametrize(
+    "tab",
+    [{"handle": "term_other"}, {"session": "other"}, {"folder": "/elsewhere"}],
+)
+def test_a_session_with_no_tab_record_for_the_terminal_is_refused(world, tab):
+    world.tab(**tab)
+    assert world.prove().dispatch is None
+
+
+@pytest.mark.parametrize(
+    "rows",
+    [
+        [worker("ctx_000000000000")],
+        [worker(), worker()],
+        [worker(path="/home/u/worktrees/IronClaude/issue-9")],
+        [worker(path="/home/u/worktrees/Other/issue-1220")],
+    ],
+    ids=["not-in-run", "twice", "other-checkout", "other-project"],
+)
+def test_a_dispatch_the_run_does_not_tie_to_the_checkout_is_refused(world, rows):
+    assert world.prove(Orca(rows)).dispatch is None
+
+
+def test_the_coordinator_checkout_is_never_a_worker(world):
+    path = "/home/u/worktrees/IronClaude/Coordinator"
+    world.projects = world.projects.parent / "projects2"
+    world.transcript(user(PREAMBLE), checkout=path)
+    world.tab(folder=path)
+    proof = world.prove(Orca([worker(path=path)]), worktree="Coordinator")
+    assert proof.dispatch is None
+
+
+def test_no_run_bound_and_a_failing_worker_list_are_refused(world):
+    def unbound():
+        raise probes.BindingError("no Run bound: pass --run <id>")
+
+    assert world.prove(resolve=unbound).why == "no Run bound"
+    assert world.prove(Orca(code=1)).dispatch is None
+
+
+def test_an_unavailable_service_is_not_reported_as_no_run_bound(world):
+    def unavailable():
+        raise probes.BindingError(
+            "Orca unavailable (timeout); no Run binding could be established: pass --run <id>"
+        )
+
+    proof = world.prove(resolve=unavailable)
+    assert proof.dispatch is None
+    assert (
+        proof.why == "Orca unavailable (timeout); no Run binding could be established"
+    )
+
+
+@pytest.mark.parametrize(
+    "line", ['{"type": "user", "mess', "[1]"], ids=["cut-off", "not-an-object"]
+)
+def test_a_conversation_with_a_damaged_line_is_refused(world, line):
+    path = world.transcript(user(PREAMBLE))
+    path.write_text(path.read_text() + line + "\n")
+    assert world.prove().dispatch is None
+
+
+def test_two_conversations_or_no_session_are_refused(world):
+    world.transcript(user(PREAMBLE), checkout="/elsewhere")
+    assert world.prove().dispatch is None
+    assert world.prove(ask_id="ask1:nothing").dispatch is None
+
+
+@pytest.mark.parametrize(
+    "record",
+    [
+        user("yes do that", "2026-12-24T10:01:00Z"),
+        user("yes do that", "2026-12-24T09:46:00Z"),
+        user("continue", "2026-12-24T10:01:00Z"),
+        user("<command-name>/clear</command-name>", "2026-12-24T10:01:00Z"),
+        user("[Request interrupted by user]", "2026-12-24T10:01:00Z"),
+        user(pasted("my own long text"), "2026-12-24T10:01:00Z"),
+        user("half [coordinator] For your question q-ab12cd: yes", ASKED),
+        {k: v for k, v in user("hello").items() if k != "timestamp"},
+        queued("stop, use the other one"),
+    ],
+)
+def test_a_person_record_from_the_window_on_counts(world, record):
+    world.transcript(user(PREAMBLE), record)
+    assert world.prove().person_typed
+
+
+def test_a_queued_message_marked_meta_is_neither_the_persons_nor_an_assignment(world):
+    peer = queued('<agent-message from="a1">done</agent-message>')
+    quoted = queued(PREAMBLE.replace(DISPATCH, "ctx_000000000000"))
+    for record in (peer, quoted):
+        record["attachment"]["isMeta"] = True
+    world.transcript(user(PREAMBLE), peer, quoted)
+    proof = world.prove()
+    assert proof.dispatch == DISPATCH and not proof.person_typed
+
+
+def test_an_answer_picked_in_the_question_tool_counts(world):
+    world.transcript(
+        user(PREAMBLE), tool_use("AskUserQuestion"), tool_result("option two")
+    )
+    assert world.prove().person_typed
+
+
+@pytest.mark.parametrize(
+    "record",
+    [
+        user("yes do that", "2026-12-24T09:44:00Z"),
+        user(PREAMBLE, "2026-12-24T09:59:00Z"),
+        user("\nYou have 1 orchestration message. Run it.", ASKED),
+        user("[coordinator] go on", ASKED),
+        user(pasted("[coordinator] go on"), ASKED),
+        user("This session is being continued", ASKED, isCompactSummary=True),
+        user("Another Claude session sent a message: hi", ASKED),
+        user("<task-notification>done</task-notification>", ASKED),
+        tool_result("ok"),
+    ],
+)
+def test_automated_and_older_records_do_not_count(world, record):
+    world.transcript(user(PREAMBLE), tool_use("Bash"), record)
+    assert not world.prove().person_typed
+
+
+def test_a_question_with_no_time_counts_as_typed(world):
+    assert world.prove(asked_at=None).person_typed

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/asks/decide_worker.py b/src/superclaude/cli/asks/decide_worker.py
index e0020bfa3..1e9fbee83 100644
--- a/src/superclaude/cli/asks/decide_worker.py
+++ b/src/superclaude/cli/asks/decide_worker.py
@@ -230,8 +230,9 @@ def prove(
             for t in tabs
         ):
             return Proof(why="no tab record ties the session to the worker's terminal")
-    except probes.BindingError:
-        return Proof(why="no Run bound")
+    except probes.BindingError as exc:
+        # "no Run bound" or "Orca unavailable (...)"; the flag hint is not for this caller.
+        return Proof(why=str(exc).removesuffix(": pass --run <id>"))
     except (owned.OwnedFailure, StandingStateError, OSError, ValueError) as exc:
         return Proof(why=f"unreadable: {type(exc).__name__}")
     return Proof(
diff --git a/tests/asks/test_decision_decide_worker.py b/tests/asks/test_decision_decide_worker.py
index e1e11715e..5bc058289 100644
--- a/tests/asks/test_decision_decide_worker.py
+++ b/tests/asks/test_decision_decide_worker.py
@@ -215,6 +215,19 @@ def test_no_run_bound_and_a_failing_worker_list_are_refused(world):
     assert world.prove(Orca(code=1)).dispatch is None
 
 
+def test_an_unavailable_service_is_not_reported_as_no_run_bound(world):
+    def unavailable():
+        raise probes.BindingError(
+            "Orca unavailable (timeout); no Run binding could be established: pass --run <id>"
+        )
+
+    proof = world.prove(resolve=unavailable)
+    assert proof.dispatch is None
+    assert (
+        proof.why == "Orca unavailable (timeout); no Run binding could be established"
+    )
+
+
 @pytest.mark.parametrize(
     "line", ['{"type": "user", "mess', "[1]"], ids=["cut-off", "not-an-object"]
 )

Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/asks/decide_worker.py:105 anchor="A prompt is a `user` record or a `queued_command` attachment that is not `isMeta`" chk=n,n,n,y family=attachment-ismeta-ignored fix=in `prompt_text`, also return "" when `record["attachment"]` is a dict whose `isMeta` is true; add one test with a `queued_command` attachment carrying `"isMeta": true` inside `attachment`, showing it neither supplies the Dispatch id nor counts as person typed covers="a `queued_command` attachment that is not `isMeta`" first=A1 origin=late: `prompt_text` looks for `isMeta` only at the top level of the record, but Claude Code writes it inside the `attachment` object for queued commands. A message from the worker's own subagent therefore counts as a person's text and `person_typed` is wrongly true; and if such a message quotes a dispatch preamble, `_dispatch_of` takes it as the latest assignment.
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/asks/decide_worker.py:71 anchor="Every step is required; any error or missing piece means unproven" chk=n,n,n,y family=silent-skip-transcript-line fix=make read_records report an unparseable or non-object line and have prove return an unproven Proof for it; add one test with a cut-off line covers="any error or missing piece means unproven" first=A1 origin=new: `read_records` drops every line that fails to parse (:71-72) or is not an object (:73), and `prove` carries on as if the conversation were complete. If the dropped line is something the person typed (for example a last line still being written, or one cut off by a crash), `person_typed` returns False although the person did type in the window. If the dropped line is a newer preamble, the older Dispatch is used as "latest". Both errors lean towards an automatic answer, which the owner's ruling forbids when he typed recently. No test covers a damaged line.
F2.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/asks/decide_worker.py:234 anchor=src/superclaude/cli/sweep/probes.py:627 chk=n,y,n,n family=binding-error-reason-false fix=return the exception's own message, `Proof(why=str(exc))`; change the test at tests/asks/test_decision_decide_worker.py:214 to check that the reason starts with "no Run bound"; add a case where the resolver raises the "Orca unavailable" message covers="a short reason when nothing is proven" first=A1 origin=late: `prove` reports "no Run bound" for every `BindingError`. `bind_run` also raises that error when Orca timed out, is missing or gave an invalid reply, with the message "Orca unavailable (...); no Run binding could be established" (`src/superclaude/cli/sweep/probes.py:626-629`). In those cases the reason is false. The ask still comes back unproven, so this cannot cause an automatic answer; only the stated reason is wrong.
Saved-probe re-check hit locations (may be empty): src/superclaude/cli/asks/decide_worker.py:105, src/superclaude/cli/asks/decide_worker.py:109, src/superclaude/cli/asks/decide_worker.py:234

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
