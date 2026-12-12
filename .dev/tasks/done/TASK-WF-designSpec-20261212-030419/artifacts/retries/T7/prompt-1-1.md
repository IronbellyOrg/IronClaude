081912ae8fc2a83e0a916b20f04265da5f9cc95a
Review one task for spec compliance.

Task brief: ## Task 7: Extend the pin test to cover the date, the Relay limit, the freeze states and the mirrors

Covers: REQ-1078001

Depends on: Task 1, Task 2, Task 3, Task 4

File: `tests/skills/test_confirmation_channels.py` (read it fully before editing; constants and helpers: `CHANNELS` (line 22), `SCOPE`, `RELAY_QUOTES`, `NO_RELAY_GATE`, `NEVER_COUNTS`, `TIMING`, `RULING_REGEX`, `RELAY`, `NEGATORS`, `CLAUSE_C_DEFINITION`, `missing_from_contract(text)`, `_contract()`, `_ruling_paragraph(path)`; tests `test_the_checker_fails_when_a_required_piece_is_removed`, `test_no_rule_text_lets_a_coordinator_relay_count`, `test_ledger_ruling_regex_matches_the_chat_and_the_dashboard_example`). Make these changes, keeping every existing assertion and every existing negative case (a file, silence, a generic go-ahead and another agent's own opinion still fail the check):

- Add a tuple `RELAY_LIMIT` with these pieces: `the coordinator now bound to the Run the worker is bound to`, `only in the brief of a Task of that Run`, `a peer coordinator (WC-18)`, `never counts`, `A WC-17 plan approval keeps its reply route.`, `no mechanism authenticates the sender`. Add a tuple `FREEZE_RELAY` with: `"Ruling relayed"`, `first step of the resume Task`, `relay record refused:`, `never supplies it`, ``An `--unattended` run never writes a Ruling line itself.``. Make `missing_from_contract` report any piece of either tuple that the contract text lacks, and extend `test_the_checker_fails_when_a_required_piece_is_removed` with a removal case for each new piece (a throwaway copy of the contract text without the piece is reported as missing it).
- Add a constant `RELAY_RECORD = "the exact scope, the date and the relaying coordinator's name"` and a test that the contract (the Recording bullet), `ledger.md` and `qa.md` each contain it, with a removal case showing a copy without `the date` is reported.
- Add a test that the relay example in `ledger.md` (the line that starts `T2: Ruling:` and contains the word `relay`) matches `RULING_REGEX`, contains an ISO date matching `\d{4}-\d{2}-\d{2}`, and has `T2` inside the quoted words.
- Add a test that `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` and `.../qa.md` equal their sources under `src/superclaude/skills/sc-implement-protocol/refs/` in full (today only the Ruling paragraph of `qa.md` is compared).
- Keep the ban on the text `src/superclaude` in `qa.md` and add the same ban for `ledger.md`.
- Update the module docstring to mention the Relay limit and the date.

Acceptance criteria:
- T7.AC1: `uv run pytest tests/skills/test_confirmation_channels.py -q` passes against the edited contract, `ledger.md` and `qa.md`, and the new pieces are all pinned.
- T7.AC2: A throwaway copy of the contract text without any single new piece (for example without `relay record refused:`, or without `a peer coordinator (WC-18)`) is reported by `missing_from_contract`, so the test fails if the Relay limit, the date, the "Ruling relayed" state, the first-step recorder sentence, the refusal prefix or the unattended sentence is dropped.
- T7.AC3: The test still fails on text that counts a file, silence, a generic go-ahead or another agent's own opinion as the person's confirmation (the existing negative cases are kept and still pass).
- T7.AC4: `uv run pytest tests/skills/test_confirmation_channels.py tests/skills/test_worker_contract.py tests/skills/test_implement_severity_static.py -q` passes, and `make sync-dev` followed by `make verify-sync` passes with no change staged under `.claude/`.
Global constraints: ## Constraints

- Wording and test edits only. No hook, script, CLI or launch-guard change; WC-17 (the plan-approval line of the contract), the typed `--commit-tasks` flag and the "What never counts" bullet of WC-3 stay word for word.
- Edit only files under `src/superclaude/`, `docs/`, `tests/` and the three plugin mirror files named in the tasks; never edit or stage anything under `.claude/` (it is gitignored sync output) and never use `git add -f` there. After the edits `make sync-dev` and `make verify-sync` must pass.
- WC-3 in `src/superclaude/core/WORKER-CONTRACT.md` (lines 55 to 67) gets no new line: every WC-3 edit is made inside an existing line, so the more than thirty line citations of WC-3 in the architecture reference stay correct.
- The installed-path rule applies: no text added to `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` or `src/superclaude/skills/sc-implement-protocol/refs/qa.md` may name a `src/superclaude/` path; use `~/.claude/...` paths.
- No new text may contain the exact phrase "coordinator's relay" unless the same line also carries one of the words "never", "not acceptance", "is not" or "not count" (the existing test `test_no_rule_text_lets_a_coordinator_relay_count` scans for this).
- Scope: governed issue-pipeline work agents (no `Command:` brief) get no relay route; that is a follow-up, not part of this plan. No live run was observed.
Start sha: 081912ae8fc2a83e0a916b20f04265da5f9cc95a
Diff against the start snapshot: diff --git a/tests/skills/test_confirmation_channels.py b/tests/skills/test_confirmation_channels.py
index b255c7039..36ed1aa49 100644
--- a/tests/skills/test_confirmation_channels.py
+++ b/tests/skills/test_confirmation_channels.py
@@ -6,8 +6,13 @@ is (a) their own chat message, (b) a dashboard response or (c) a coordinator's r
 the person's own confirmation that quotes the person's words and names the exact scope,
 and nothing else. The definition lives once in the worker contract (WC-3); the
 implement skill's qa.md and ledger.md point to it. The dashboard clause applies only
-once the dashboard answer path is released; the relay clause has no release gate. These
-tests pin that wording, not the dashboard feature itself. CI-safe, no network.
+once the dashboard answer path is released; the relay clause has no release gate. A
+relay of a Ruling also carries the date and the Relay limit (only the coordinator now
+bound to the worker's Run, only in the brief of a Task of that Run); the freeze section
+has the "Ruling relayed" state and its refusal prefix, and the same recorded pieces
+(the exact scope, the date, the relaying coordinator's name) are pinned in the
+contract, ledger.md and qa.md. These tests pin that wording, not the dashboard feature
+itself. CI-safe, no network.
 """
 
 import re
@@ -18,6 +23,9 @@ _CONTRACT = _REPO / "src" / "superclaude" / "core" / "WORKER-CONTRACT.md"
 _IMPL = _REPO / "src" / "superclaude" / "skills" / "sc-implement-protocol" / "refs"
 _QA = _IMPL / "qa.md"
 _LEDGER = _IMPL / "ledger.md"
+_PLUGIN_IMPL = (
+    _REPO / "plugins" / "superclaude" / "skills" / "sc-implement-protocol" / "refs"
+)
 
 CHANNELS = (
     "(a) chat, the person's own chat message in the current conversation",
@@ -60,6 +68,32 @@ NEGATORS = ("never", "not acceptance", "is not", "not count")
 CLAUSE_C_DEFINITION = (
     "(c) relay, a coordinator's relay of the person's own confirmation"
 )
+# the Relay limit: pieces of the one "**Relay limit:**" sentence of the Scope bullet
+RELAY_LIMIT = (
+    "the coordinator now bound to the Run the worker is bound to",
+    "only in the brief of a Task of that Run",
+    "(a Ruling halt is never asked)",
+    "a peer coordinator (WC-18)",
+    "from a coordinator that no longer holds that Run, by any other route, or whose "
+    "ownership cannot be resolved never counts",
+    "never counts",
+    "a Ruling recorded earlier that was eligible stays valid",
+    "A WC-17 plan approval keeps its reply route.",
+    "no mechanism authenticates the sender",
+)
+UNATTENDED = "An `--unattended` run never writes a Ruling line itself."
+# the "Ruling relayed" freeze state; the first two are counted (they occur twice)
+FREEZE_RELAY = (
+    '"Ruling relayed"',
+    "first step of the resume Task",
+    "relay record refused:",
+    "never supplies it",
+    "a relay alone is never a reason to ask for a second confirmation",
+    UNATTENDED,
+)
+MIN_COUNT = {'"Ruling relayed"': 2, "relay record refused:": 2}
+RELAY_RECORD = "the exact scope, the date and the relaying coordinator's name"
+FREEZE_HEADING = "### After an `/sc:implement` stop"
 
 
 def _never_counts_line(text: str) -> str:
@@ -70,6 +104,41 @@ def _never_counts_line(text: str) -> str:
     return ""
 
 
+def _line_with(text: str, marker: str) -> str:
+    """The first line that holds the marker, or an empty string."""
+    return next((ln for ln in text.splitlines() if marker in ln), "")
+
+
+def _freeze_section(text: str) -> str:
+    """The freeze procedure, from its heading to the next level-3 heading."""
+    start = text.find(FREEZE_HEADING)
+    if start < 0:
+        return ""
+    end = text.find("\n### ", start + 1)
+    return text[start:] if end < 0 else text[start:end]
+
+
+def _scope_of(text: str, piece: str) -> str:
+    """The one line or section that has to hold a piece."""
+    if piece in RELAY_LIMIT:
+        return _line_with(text, "**Relay limit:**")
+    if piece in (UNATTENDED, RELAY_RECORD):
+        return _line_with(text, "**Recording:**")
+    return _freeze_section(text)
+
+
+def _without(text: str, piece: str) -> str:
+    """A throwaway copy with one occurrence of the piece removed from its own scope."""
+    scope = _scope_of(text, piece)
+    assert piece in scope, piece
+    return text.replace(scope, scope.replace(piece, "", 1), 1)
+
+
+def missing_relay_record(text: str) -> list:
+    """Return the relay record pin when a file does not name scope, date and coordinator."""
+    return [] if RELAY_RECORD in text else [RELAY_RECORD]
+
+
 def missing_from_contract(text: str) -> list:
     """Return what the contract text lacks of the single definition."""
     gaps = [c for c in CHANNELS if c not in text]
@@ -85,6 +154,11 @@ def missing_from_contract(text: str) -> list:
     for phrase in ('"executor-invented approval"', "another agent's message"):
         if phrase not in text:
             gaps.append(phrase)
+    # each piece must sit in its own line or section, not just somewhere in the file
+    for piece in RELAY_LIMIT + FREEZE_RELAY:
+        if _scope_of(text, piece).count(piece) < MIN_COUNT.get(piece, 1):
+            gaps.append(piece)
+    gaps += missing_relay_record(_scope_of(text, RELAY_RECORD))
     return gaps
 
 
@@ -170,6 +244,76 @@ def test_the_checker_fails_when_a_required_piece_is_removed():
         # remove the item from the list line only; the same words elsewhere stay
         gaps = missing_from_contract(text.replace(line, line.replace(item, "x")))
         assert item in gaps, item
+    # the date, the Relay limit, the "Ruling relayed" state, the recorder step, the
+    # refusal prefix and the unattended sentence: dropping one occurrence is reported
+    for piece in RELAY_LIMIT + FREEZE_RELAY + (RELAY_RECORD,):
+        assert piece in missing_from_contract(_without(text, piece)), piece
+    # a copy of the Recording line without the date is reported
+    no_date = RELAY_RECORD.replace(", the date", "")
+    assert no_date != RELAY_RECORD
+    assert RELAY_RECORD in missing_from_contract(text.replace(RELAY_RECORD, no_date))
+    # the pieces are read from their own line or section: the same words in a
+    # different place do not satisfy the pin
+    recording = _line_with(text, "**Recording:**")
+    moved = text.replace(recording, recording.replace(UNATTENDED, ""), 1) + UNATTENDED
+    assert UNATTENDED in missing_from_contract(moved)
+
+
+def test_the_relay_limit_the_freeze_states_and_the_recorded_pieces_are_pinned():
+    text = _contract()
+    assert missing_from_contract(text) == []
+    for piece in RELAY_LIMIT + FREEZE_RELAY + (RELAY_RECORD,):
+        scope = _scope_of(text, piece)
+        assert scope.count(piece) >= MIN_COUNT.get(piece, 1), piece
+    # the Relay limit sits in the Scope bullet, so WC-3 gains no line
+    assert "**Relay limit:**" in _line_with(
+        text, "**Scope (everywhere the person confirms):**"
+    )
+    # the freeze section has the relay state before the numbered check
+    freeze = _freeze_section(text)
+    assert freeze.index('"Ruling relayed"') < freeze.index(
+        "3. *Check before a resume Task"
+    )
+
+
+def test_the_relay_record_names_scope_date_and_coordinator_in_all_three_files():
+    contract_line = _line_with(_contract(), "**Recording:**")
+    texts = {
+        "contract Recording bullet": contract_line,
+        "ledger.md": _LEDGER.read_text(encoding="utf-8"),
+        "qa.md": _QA.read_text(encoding="utf-8"),
+    }
+    for name, text in texts.items():
+        assert missing_relay_record(text) == [], name
+        # a copy without the date is reported
+        assert missing_relay_record(
+            text.replace(RELAY_RECORD, RELAY_RECORD.replace(", the date", ""))
+        ) == [RELAY_RECORD], name
+
+
+def test_the_ledger_relay_example_names_the_task_and_carries_a_date():
+    ledger = _LEDGER.read_text(encoding="utf-8")
+    examples = [
+        x for x in ledger.splitlines() if x.startswith("T2: Ruling:") and "relay" in x
+    ]
+    assert len(examples) == 1, examples
+    line = examples[0]
+    assert RULING_REGEX.match(line)
+    assert re.search(r"\d{4}-\d{2}-\d{2}", line)
+    quoted = re.search(r'"([^"]+)"', line)
+    assert quoted and "T2" in quoted.group(1), line
+
+
+def test_the_plugin_copies_of_ledger_and_qa_equal_their_sources_in_full():
+    for name in ("ledger.md", "qa.md"):
+        source = (_IMPL / name).read_bytes()
+        assert source, name
+        assert (_PLUGIN_IMPL / name).read_bytes() == source, name
+
+
+def test_the_installed_primitives_never_name_a_checkout_path():
+    for path in (_QA, _LEDGER):
+        assert "src/superclaude" not in path.read_text(encoding="utf-8"), path.name
 
 
 def test_qa_points_to_the_definition_and_names_the_three_channels():

Codegraph context
index_state: fresh
checked_at: 2026-12-12T03:08:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1078
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1078
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: a repository-wide grep (outside .dev) for test_confirmation_channels, missing_from_contract and missing_relay_record finds only tests/skills/test_confirmation_channels.py, so the helpers have no outside dependents. Context only.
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
