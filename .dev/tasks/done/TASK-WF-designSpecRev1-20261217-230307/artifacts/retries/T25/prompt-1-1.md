a4be4afb44f5caa7e91a5df0c931006c75934fdd
Review one task for spec compliance.

Task brief: ## Task 25: Prepare the held worker-contract patch without applying it

Depends on: Task 19

Write `./artifacts/worker-contract-patch.md` in this package: the exact replacement text and the five edits of requirements section 8.6 for `src/superclaude/core/WORKER-CONTRACT.md` (replace the sentence "A pending ask is re-reported every 15 minutes." near line 157 with "A pending ask is shown again only when the outstanding list changes or the person asks."; add `superclaude asks outstanding --if-changed` to the moments that run `superclaude asks net-status` near line 165; add the `[COORD-TYPED]` rule for text typed into a worker terminal; add the narrow shared-writer exception; write the closing table and binding rules under S14), each with the file, the line found by reading the live file, the old text and the new text, plus the test text that would pin it. Re-read the contract lines before writing (the line numbers come from the requirements and are not verified here). Do not edit `src/superclaude/core/WORKER-CONTRACT.md`: these edits change an owner-set rule and wait for the owner's go (open item O-3). State at the top of the artifact that FR-028 stays open.

Covers: REQ-989005

Acceptance criteria:
- `./artifacts/worker-contract-patch.md` exists, lists the five edits with live line numbers and the old and new text of each, and says in its first lines that nothing was applied and that the owner's go is required.
- `git diff --stat -- src/superclaude/core/WORKER-CONTRACT.md` shows no change.
- The patch text keeps the automatic check shown only on change or request and names no empty-decision notice.
- Package gate (package 6, Tasks 22 to 25): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).

AC ids (source order): T25.AC1; T25.AC2; T25.AC3; T25.AC4
T25.AC1 = `./artifacts/worker-contract-patch.md` exists, lists the five edits with live line numbers and the old and new text of each, and says in its first lines that nothing was applied and that the owner's go is required.
T25.AC2 = `git diff --stat -- src/superclaude/core/WORKER-CONTRACT.md` shows no change.
T25.AC3 = The patch text keeps the automatic check shown only on change or request and names no empty-decision notice.
T25.AC4 = Package gate (package 6, Tasks 22 to 25): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: a4be4afb44f5caa7e91a5df0c931006c75934fdd
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/worker-contract-patch.md b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/worker-contract-patch.md
new file mode 100644
index 000000000..e09566805
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/worker-contract-patch.md
@@ -0,0 +1,405 @@
+# Held patch for `src/superclaude/core/WORKER-CONTRACT.md` (issue 989, Task 25)
+
+NOTHING in this file was applied to `src/superclaude/core/WORKER-CONTRACT.md`. The contract, its installed copy `~/.claude/WORKER-CONTRACT.md`, every test and every other file are exactly as they were. This is a prepared patch only.
+
+The owner's go is required before any of it is applied (open item O-3 of the requirements: these edits change an owner-set rule, including the owner's 15-minute re-report rule from issue 980). FR-028 (requirements, "After the owner's go, `WORKER-CONTRACT.md` no longer contains ... and contains the replacement sentence and the other edits of section 8.6") stays OPEN until that go is given and the edits are applied and checked.
+
+## How to read this file
+
+- Live line numbers were read on 2026-12-18 by reading the whole of `src/superclaude/core/WORKER-CONTRACT.md` (560 lines) with the Read tool. The contract has no uncommitted change (`git diff --stat -- src/superclaude/core/WORKER-CONTRACT.md` prints nothing). The line numbers that requirements section 8.6 gives (157, 165, 175, 213) match the live file.
+- Each `OLD` or `NEIGHBOUR` block is quoted byte for byte from the live file. For an insertion, the `NEIGHBOUR` block is the line the new text follows or joins.
+- Wording source: `REQ-8.6` marks words that requirements section 8.6 gives verbatim. `PROPOSED` marks wording this file proposes because 8.6 names the edit but gives no exact text; it is never the requirement's own wording and the owner may change it.
+- The test text is for `tests/skills/test_worker_contract.py` (it uses that file's own helpers `_contract`, `_check_rule`, `_patched_copy` and the `RULE_PHRASES` table). It is not added anywhere now.
+- The automatic check stays shown only on change or on request. No text below makes the automatic check print a notice when the list is empty.
+
+## Edit 1. Replace the 15-minute re-report sentence
+
+File: `src/superclaude/core/WORKER-CONTRACT.md`. Live line 157 (the bullet `- **What counts as answered.**` of "Terminal asks (S14)"). Read 2026-12-18.
+
+**OLD (inside live line 157, between "...a bare `continue` settle nothing." and "An ask closed as `coverage_excluded`..."):**
+
+```text
+A pending ask is re-reported every 15 minutes.
+```
+
+**NEW (REQ-8.6, exact):**
+
+```text
+A pending ask is shown again only when the outstanding list changes or the person asks.
+```
+
+Unchanged, as 8.6 says: the two other places that say "re-reported every 15 minutes" are about person prompts, not asks: live line 175 (row `S4 blocked on a person prompt`, "L5 at 5 minutes plus Orca's own delay, re-reported every 15 minutes") and live line 213 (ladder row `L5 report to the person`, "S4 is re-reported every 15 minutes"). One more place about asks says the same thing as the old sentence: live line 183. It is not one of the five edits; see Edit 7 below.
+
+**Pin that must change:** none. A Grep of `tests/` and `src/` for `every 15 minutes` and `re-report` finds no test that pins live lines 157, 175, 183 or 213 (the other matches are the contract itself and two unrelated tests). So no existing pin breaks.
+
+**TEST text that would pin it** (new, in `tests/skills/test_worker_contract.py`):
+
+```python
+_OLD_RE_REPORT = "A pending ask is re-reported every 15 minutes."
+_NEW_RE_REPORT = "A pending ask is shown again only when the outstanding list changes or the person asks."
+
+
+def test_a_pending_ask_is_shown_again_only_on_change_or_request(tmp_path, monkeypatch):
+    """Issue 989 (FR-028): the 15-minute re-report of a pending ask is gone."""
+    text = _contract()
+    assert _OLD_RE_REPORT not in text
+    assert text.count(_NEW_RE_REPORT) == 1
+    # the person-prompt rows (S4 and L5) keep their own 15-minute re-report: they are not asks
+    assert text.count("re-reported every 15 minutes") == 2
+    # the check is real: a copy that brings the old sentence back fails it
+    _patched_copy(tmp_path, monkeypatch, text.replace(_NEW_RE_REPORT, _OLD_RE_REPORT))
+    assert _OLD_RE_REPORT in _contract()
+```
+
+## Edit 2. Add `superclaude asks outstanding --if-changed` to the status-check moments
+
+File: `src/superclaude/core/WORKER-CONTRACT.md`. Live line 165 (the bullet `- **A lapse shows.**` of "Ask safety net (issue 980, decision 4)"). Read 2026-12-18.
+
+Requirements 8.6 gives the content only: add the command to the moments where the coordinator runs `superclaude asks net-status`: every start, wake and wait timeout. It gives no sentence, so the NEW text is PROPOSED. It keeps the old sentence as an exact prefix (without its final period) so the existing pins on it stay true.
+
+**OLD (inside live line 165, one sentence):**
+
+```text
+Every coordinator start, wake and wait timeout runs `superclaude asks net-status` and `superclaude engine status`.
+```
+
+**NEW (PROPOSED):**
+
+```text
+Every coordinator start, wake and wait timeout runs `superclaude asks net-status` and `superclaude engine status`, and then runs `superclaude asks outstanding --if-changed`, which prints the list of outstanding decisions only when it changed since it was last shown and otherwise prints one short line; a person's request for the list runs `superclaude asks outstanding` without the flag.
+```
+
+The text after it in live line 165 (`` `superclaude asks net-status` prints one JSON object ... ``) is unchanged. The change-watcher paragraph (live line 167: "Its health is shown by `superclaude engine status`, which the coordinator reads beside `superclaude asks net-status` on every start, wake and wait timeout") is unchanged: it speaks of health reads only.
+
+**Pins that this touches (none breaks):** `tests/skills/test_worker_contract.py:372` (rule `ask-safety-net`, phrase "Every coordinator start, wake and wait timeout runs `superclaude asks net-status` and `superclaude engine status`", no final period) and lines 379-383 (rule `net-status-reads`: "Every coordinator start,", "start, wake and wait timeout runs", "wake and wait timeout runs", "`superclaude asks net-status`", "`superclaude engine status`") all stay substrings of the NEW sentence. `tests/skills/test_worker_contract.py:2293` (the old sentence "Every coordinator start and wake runs `superclaude asks net-status`" must stay absent) is unaffected. `docs/designs/peer-coordinator-checks.md:105` quotes that older sentence in a table of old claims; it is not a contract copy.
+
+**TEST text that would pin it:** extend the existing `RULE_PHRASES["net-status-reads"]` list (lines 376-392) with two phrases, and add one test that the command and flag the sentence names exist:
+
+```python
+    # in RULE_PHRASES["net-status-reads"], after the "`superclaude engine status`" phrase:
+            # issue 989 (FR-028): the decision list is checked at the same moments, on change or request only
+            "and then runs `superclaude asks outstanding --if-changed`",
+            "a person's request for the list runs `superclaude asks outstanding` without the flag",
+```
+
+```python
+def test_the_outstanding_check_the_contract_names_is_a_real_flag_of_the_command():
+    from click.testing import CliRunner
+
+    from superclaude.cli.asks.commands import asks_group
+
+    result = CliRunner().invoke(asks_group, ["outstanding", "--help"])
+    assert result.exit_code == 0 and "--if-changed" in result.output
+    assert "`superclaude asks outstanding --if-changed`" in _contract()
+```
+
+(`asks_group` is the click group at `src/superclaude/cli/asks/commands.py:78-79`; `outstanding_command` is added to it at line 179.)
+
+## Edit 3. The `[COORD-TYPED]` rule for text typed into a worker terminal
+
+File: `src/superclaude/core/WORKER-CONTRACT.md`. An insertion in "Terminal asks (S14)" / "Answers and acks", between live line 197 (the blank line) and live line 198 (`The typed copy is one line:`), so the rule comes before the three typed templates it covers (the typed copy at line 201, the nudge at line 222, the API-error recovery message at line 236; the L3 ask is typed from the ladder table at line 211). Read 2026-12-18.
+
+**NEIGHBOUR (live line 196, the last bullet before the insertion):**
+
+```text
+- A duplicate ack is a no-op. An ack does not prove the answer was right: the outcome is still read from the contract after `worker_done`. At settlement, a pending ack closes as `unacked-at-settlement`.
+```
+
+**NEIGHBOUR (live line 198, the line the new paragraph comes before):**
+
+```text
+The typed copy is one line:
+```
+
+Wording source: 8.6 gives the rule in two sentences: "every text the coordinator types into a worker terminal with `orca terminal send` starts with `[COORD-TYPED]`. This is a member of the machine-marker constant (section 7.3), not proof of origin." The NEW paragraph uses those words (REQ-8.6) and adds the clause about the templates (PROPOSED), so that the three template code blocks need no change.
+
+**NEW (new paragraph, with a blank line before and after it):**
+
+```text
+**Typed-text marker (issue 989).** Every text the coordinator types into a worker terminal with `orca terminal send` starts with `[COORD-TYPED]`, followed by one space and the text of the template that applies (the typed copy below, the nudge, the L3 ask or the API-error recovery message); the templates themselves stay as they are. This is a member of the machine-marker constant of the decision ledger, not proof of origin: it lets the ledger refuse such a text as a person's answer, and it never shows who typed it.
+```
+
+**Pin that must change:** none. The three template code blocks stay byte-identical, so `tests/skills/test_worker_contract.py:546` (the API-error text) and `tests/skills/api_error_coordinator_sim.py:62` (the regex that extracts that block from the contract) keep passing. Not checked: whether the coordinator simulation `tests/skills/api_error_coordinator_sim.py` should also type the `[COORD-TYPED]` prefix; that is a decision for the owner with the go.
+
+**TEST text that would pin it** (new rule entry, new tests):
+
+```python
+    # in RULE_PHRASES (issue 989, FR-028)
+    "coord-typed-marker": (
+        None,
+        [
+            "**Typed-text marker (issue 989).** Every text the coordinator types into a worker terminal with `orca terminal send` starts with `[COORD-TYPED]`",
+            "followed by one space and the text of the template that applies",
+            "the templates themselves stay as they are",
+            "This is a member of the machine-marker constant of the decision ledger, not proof of origin",
+        ],
+    ),
+```
+
+```python
+def test_the_typed_text_marker_sits_before_the_typed_templates_and_is_a_ledger_marker():
+    from superclaude.cli.asks import decision_match
+
+    text = _contract()
+    marker_at = text.index("**Typed-text marker (issue 989).**")
+    assert text.count("**Typed-text marker (issue 989).**") == 1
+    assert marker_at < text.index("The typed copy is one line:")
+    assert "[COORD-TYPED]" in decision_match.MACHINE_PREFIXES  # the code's marker constant holds it
+
+
+def test_the_typed_text_check_fails_when_the_marker_sentence_is_removed(tmp_path, monkeypatch):
+    text = _contract()
+    _check_rule(text, "coord-typed-marker")
+    _patched_copy(tmp_path, monkeypatch, text.replace("starts with `[COORD-TYPED]`", "starts with a bracket"))
+    with pytest.raises(AssertionError):
+        _check_rule(_contract(), "coord-typed-marker")
+```
+
+## Edit 4. The narrow shared-writer exception
+
+File: `src/superclaude/core/WORKER-CONTRACT.md`. Live line 49 (rule `WC-11. Parallel-safe writes.`, in section 2 "Command-side rules"). Read 2026-12-18.
+
+The existing rule the exception excepts: requirements 8.6 marks it UNVERIFIED. It is now verified by reading the whole live contract: the only rule that bars two sessions from writing the same file is WC-11, whose first sentence is "Two workers in one worktree must never write the same file." (A Grep of the contract for `shared writer`, `shared-writer`, `single-owner`, `never write the same` finds only live line 49.) WC-11 also says workers share the feature worktree "only when they write nothing but their own report directory, which goes under `.dev/`"; a `.dev/decisions/` source is under `.dev/` but is not a worker's own report directory, so the exception is needed.
+
+**NEIGHBOUR (the last sentence of live line 49; the new sentence follows it on the same line, after one space):**
+
+```text
+The coordinator's liveness `stat` reads only the worker's own contract path and report directory.
+```
+
+Wording source: 8.6 gives the exception in one sentence: "several sessions may append to one `.dev/decisions/` source only through the locked ledger writer of section 6.3". The NEW sentence uses those words (REQ-8.6) and adds the description of the writer taken from requirements 6.3 steps 1 and 4 (PROPOSED); the contract does not cite requirement section numbers.
+
+**NEW (one sentence appended to live line 49):**
+
+```text
+One narrow exception: several sessions may append to one `.dev/decisions/` source only through the locked ledger writer, which takes `decisions.lock` beside the source and appends whole lines; no session edits such a file by any other route.
+```
+
+**Pin that must change:** none. `tests/skills/test_worker_contract.py:222` (`"WC-11": ("WC-11", ["Two workers in one worktree must never write the same file"])`) and the pin at line 687 (the liveness `stat` sentence) both stay true, because the new sentence is appended after them.
+
+**TEST text that would pin it:**
+
+```python
+    # in RULE_PHRASES (issue 989, FR-028)
+    "wc11-ledger-writer-exception": (
+        "WC-11",
+        [
+            "Two workers in one worktree must never write the same file",
+            "One narrow exception: several sessions may append to one `.dev/decisions/` source only through the locked ledger writer",
+            "which takes `decisions.lock` beside the source and appends whole lines",
+            "no session edits such a file by any other route",
+        ],
+    ),
+```
+
+```python
+def test_the_shared_writer_exception_names_the_lock_the_ledger_writer_takes():
+    from superclaude.cli.asks import decision_store
+
+    assert "decisions.lock" in Path(decision_store.__file__).read_text(encoding="utf-8")
+    text = _contract()
+    wc11 = [ln for ln in text.splitlines() if ln.startswith("- **WC-11.")]
+    assert len(wc11) == 1 and "decisions.lock" in wc11[0]  # the exception sits inside WC-11 itself
+```
+
+## Edit 5. The closing table and the binding rules under S14
+
+File: `src/superclaude/core/WORKER-CONTRACT.md`. An insertion at the end of "Terminal asks (S14)", after live line 158 (the bullet `- **Never an ask:**`) and before live line 160 (`**Ask safety net (issue 980, decision 4).**`). Read 2026-12-18.
+
+**NEIGHBOUR (live line 158, the last bullet of "Terminal asks (S14)"; the new text follows it):**
+
+```text
+- **Never an ask:** a grey suggestion, the startup placeholder, text typed into the prompt, and the marker words inside a quote, a code fence or a tool result. They show on a screen read as plain `❯ <text>`, so a screen read never opens or settles an ask; it may only add context to one the transcript opened.
+```
+
+Wording source: 8.6 gives only the instruction: "Write the closing table (section 7.1) and the binding rules (section 7.5) into the contract under S14 before code lands." It gives no contract sentence. The NEW text below is PROPOSED, built from requirements section 7.1 (the table: its `Channel`, `WC-3 clause`, `Writer (by)`, `Evidence` and `v1 status` columns, cell wording kept where it fits; the `Check in code` column is dropped because it cites requirement sections and code lines), section 7.5 (the binding rules, in its order), and two short additions from sections 7.3 and 7.6 that the table's rows depend on (the last two binding bullets, marked in the note after the block). Exit tokens and flag names are the ones the code already uses (`tests/asks/test_decision_authority.py` and `src/superclaude/cli/asks/decision_match.py`).
+
+**NEW (a bullet, then its table, then a second bullet with sub-bullets; blank lines as shown):**
+
+```text
+- **Closing authority for the decision ledger (issue 989).** The decision ledger (`.dev/decisions/*.jsonl`, shown by `superclaude asks outstanding`) records each open ask and the one line that closes it. It never changes who settles an ask: a ledger answer, withdrawal or correction changes ledger status only, never an execution permission, and it never satisfies a Ruling, a grant row, a pass record or a plan approval by itself (WC-3 and WC-17 apply unchanged). Only the channels below may close an entry. An `answered`, `withdrawn` or `corrected` line whose channel and writer pair is not a row below, or whose row is not released, is ignored for status and shown with the flag `invalid_close`. `withdrawn` and `corrected` use the `chat` channel only, with the person's own words naming the question (and, for `corrected`, the `event_id` being corrected).
+
+| Channel | WC-3 clause | Writer | Evidence | Version 1 |
+|---|---|---|---|---|
+| `selection` | (a) the person's own choice in that session | `engine:asks` (the `asks` tick module) | the `tool_result` for the ask's own tool use id, with no true `is_error`, each question's chosen label readable and one of that question's listed options | closes |
+| `worker_session` (free text, coded or not) | (a) | `engine:asks` | a user record after the ask in the same session | does not close: it writes `flagged unverified_source` with the words and the candidate asks; closable only after a live check shows that the host records human input differently from text typed with `orca terminal send`, and then only by releasing it in code |
+| `chat` | (a) the person's message in the coordinator's own conversation | `superclaude asks answer`, run by the coordinator (`coordinator:<name>`) | the person's record in the coordinator's own transcript, read by the command itself (the answer text is never an argument) and not a machine record, with a bound code equal to the code or ask id given, or, when the record names no code, the named entry being the only open entry (`named_by_cli`), and a `payload_hash` equal to the `asked` value | closes |
+| `relay` | (c) a coordinator relay quoting the person's words | none | owner-source receipt, owning Run, coordinator identity, date and exact scope | deferred: `superclaude asks answer --channel relay` exits 2 `relay_deferred`; the coordinator that holds the person's words records them as `chat` |
+| `dashboard` | (b) an answer row under the person's authenticated login | none | `ledger-answer/1` from the released, authenticated answer adapter | deferred: `superclaude asks answer --channel dashboard` exits 2 `dashboard_not_released` |
+
+- **Binding a closing record to its ask (issue 989).** Each `asked` line carries a short code: `q-` and the first 6 hex digits of the SHA-256 of the ask id (8 digits when the 6-digit code is already held by another open ask); the relay body shows it on its second line.
+  - A code closes its ask only when it is bound: it starts a line or is followed by `:`, `=` or ` -`, and its answer is the text from there to the next bound code or the end of the record. An unbound code, or any code inside a quoted (`>`) line or a code fence, is a mention and changes nothing.
+  - A code that matches two open asks closes nothing and is refused as `ambiguous_code`. Codes listed together before one shared span each close with that span and carry `shared_span: true`.
+  - A span that is empty, is a nudge or ends with `?` writes `flagged context_request` and closes nothing: a request for context is never an answer, even from the person.
+  - For the chat closer the code or ask id given must equal the record's bound code, else it exits 2 `pointer_mismatch`. When the record names no bound code, the command closes the named entry only if it is the only open entry in the whole ledger (`named_by_cli`), else it exits 2 `ambiguous` and writes nothing, and the coordinator asks the person which question.
+  - Every closing checks the saved `payload_hash` and the project identity. On a mismatch no closing line is written, the writer appends `flagged hash_mismatch` holding the person's words and the evidence, and the command exits 2 `hash_mismatch`.
+  - A record whose text starts with a machine marker (`[ASK-RELAY]`, `[SWEEP-CHANGE]`, `[COORD-TYPED]`, the injected prefixes of the ask detector or the Orca notice header), or that contains `[ASK-RELAY]` or `[SWEEP-CHANGE]` anywhere, is refused as `machine_record`.
+  - In a worker session no free-text record closes anything in version 1, even with one open ask and even when it names a bound code. The person closes it with one chat message naming the question's code, and the coordinator records it with `superclaude asks answer`; the earlier worker-session words stay in the flag as context and never as the closing evidence.
+```
+
+Note on the NEW text: the first five sub-bullets are requirements section 7.5, restated; the sixth is section 7.3 (the machine-marker constant) and the seventh is section 7.6 (worker-session free text), added because the table's `worker_session` and `chat` rows point at them. If the owner wants only 7.1 and 7.5 in the contract, the owner drops the last two sub-bullets and nothing else changes.
+
+**Pins that must change:** none. The S14 pins at `tests/skills/test_worker_contract.py:343-355` (rule `ask-marker-coordinator`) and line 2058 stay true; the S14 table-row test at lines 2139-2145 reads only the `| S14 terminal ask |` row and the S12 and S13 rows, which this insertion does not touch.
+
+**TEST text that would pin it** (new rule entries and tests):
+
+```python
+    # in RULE_PHRASES (issue 989, FR-028)
+    "s14-ledger-closing-table": (
+        None,
+        [
+            "- **Closing authority for the decision ledger (issue 989).**",
+            "changes ledger status only, never an execution permission",
+            "is ignored for status and shown with the flag `invalid_close`",
+            "| `selection` | (a) the person's own choice in that session |",
+            "| `worker_session` (free text, coded or not) | (a) |",
+            "| `chat` | (a) the person's message in the coordinator's own conversation |",
+            "| `relay` | (c) a coordinator relay quoting the person's words |",
+            "| `dashboard` | (b) an answer row under the person's authenticated login |",
+            "exits 2 `relay_deferred`",
+            "exits 2 `dashboard_not_released`",
+        ],
+    ),
+    "s14-ledger-binding-rules": (
+        None,
+        [
+            "- **Binding a closing record to its ask (issue 989).**",
+            "`q-` and the first 6 hex digits of the SHA-256 of the ask id (8 digits when the 6-digit code is already held by another open ask)",
+            "A code closes its ask only when it is bound: it starts a line or is followed by `:`, `=` or ` -`",
+            "is refused as `ambiguous_code`",
+            "carry `shared_span: true`",
+            "writes `flagged context_request` and closes nothing",
+            "else it exits 2 `pointer_mismatch`",
+            "(`named_by_cli`)",
+            "writes `flagged hash_mismatch`",
+            "is refused as `machine_record`",
+            "In a worker session no free-text record closes anything in version 1",
+        ],
+    ),
+```
+
+```python
+def test_the_closing_table_matches_the_ledger_constants_and_sits_inside_s14():
+    from superclaude.cli.asks import decision_match, decision_record
+
+    text = _contract()
+    for channel in decision_record.CHANNELS:  # selection, chat, worker_session, relay, dashboard
+        assert text.count(f"| `{channel}`") == 1, channel
+    # the two deferred rows are deferred because the code constants are False
+    assert decision_record.DASHBOARD_ANSWERS_RELEASED is False
+    assert decision_record.WORKER_SESSION_CLOSURE_RELEASED is False
+    assert "does not close: it writes `flagged unverified_source`" in text
+    for marker in ("[ASK-RELAY]", "[SWEEP-CHANGE]", "[COORD-TYPED]"):
+        assert marker in decision_match.MACHINE_PREFIXES and marker in text
+    # placement: inside "Terminal asks (S14)", before the ask safety net paragraph
+    start = text.index("**Terminal asks (S14).**")
+    table = text.index("- **Closing authority for the decision ledger (issue 989).**")
+    binding = text.index("- **Binding a closing record to its ask (issue 989).**")
+    assert start < table < binding < text.index("**Ask safety net (issue 980, decision 4).**")
+
+
+def test_the_closing_table_check_fails_when_a_row_is_removed(tmp_path, monkeypatch):
+    text = _contract()
+    _check_rule(text, "s14-ledger-closing-table")
+    row = next(ln for ln in text.splitlines() if ln.startswith("| `relay` |"))
+    _patched_copy(tmp_path, monkeypatch, text.replace(row + "\n", ""))
+    with pytest.raises(AssertionError):
+        _check_rule(_contract(), "s14-ledger-closing-table")
+```
+
+## Edit 6 (SIXTH item, found while reading the live file; not one of the five). The watcher no longer wakes for a decision
+
+The owner decides whether to take this item. Task 23 muted the decision kinds of the change watcher (`src/superclaude/cli/coord_watch/changes.py` no longer emits `new_decision` or the decision bootstrap; requirements section 8.7, FR-027). Two live sentences of the contract still say the watcher wakes when "a decision first became outstanding", which is no longer true once Task 23's code is released. Both are in the contract; the second one is also pinned by a test and copied word for word into a design document.
+
+### 6a. Live line 167 (paragraph `**Change watcher (issue 1347).**`)
+
+**OLD (inside live line 167, one sentence):**
+
+```text
+sends one `status` wake whose first body line is `[SWEEP-CHANGE] <event id>` when a row changed, appeared or is gone from the sweep, or a decision first became outstanding.
+```
+
+**NEW (PROPOSED):**
+
+```text
+sends one `status` wake whose first body line is `[SWEEP-CHANGE] <event id>` when a row changed, appeared or is gone from the sweep; it sends no wake for a decision, which `superclaude asks outstanding --if-changed` shows.
+```
+
+Pin that must change: none. The `change-watcher` rule (`tests/skills/test_worker_contract.py:393-403`) pins only "sends one `status` wake whose first body line is `[SWEEP-CHANGE] <event id>`", which stays a prefix of the NEW sentence.
+
+### 6b. Live line 390 (rule `### WC-16. Coordinator loop`, one sentence)
+
+**OLD (inside live line 390):**
+
+```text
+Neither job runs "The sweep." or updates heartbeat records: the ask safety net relays open asks (S14), and the change watcher, the `coord_watch` module of `superclaude engine tick`, reads in process the sweep report that the sweep module of the same tick publishes, compares it with the last state it delivered and sends one `[SWEEP-CHANGE]` wake only when something changed or a decision first became outstanding.
+```
+
+**NEW (PROPOSED):**
+
+```text
+Neither job runs "The sweep." or updates heartbeat records: the ask safety net relays open asks (S14), and the change watcher, the `coord_watch` module of `superclaude engine tick`, reads in process the sweep report that the sweep module of the same tick publishes, compares it with the last state it delivered and sends one `[SWEEP-CHANGE]` wake only when something changed; it sends no wake for a decision, which `superclaude asks outstanding --if-changed` shows.
+```
+
+**Pin that must change:** `tests/skills/test_worker_contract.py:2222`, the fourth entry of `_WC16_SENTENCES` (index 3). It is checked by `_check_wc16_parity` against the contract AND against `docs/designs/orchestrator-mode.md` (`_DESIGN_ORCH`, the same sentence at line 686 of that file), and `test_the_wc16_scheduling_sentences_are_word_for_word_in_both_files` plus the parametrized removal tests run over the tuple. So the same change must be made in three places in one go: the contract line 390, `docs/designs/orchestrator-mode.md:686` and the tuple entry, or the parity test fails.
+
+**TEST text that would pin it:** replace the tuple entry at line 2222 with the NEW sentence (single-quoted Python string, as the old one is):
+
+```python
+    'Neither job runs "The sweep." or updates heartbeat records: the ask safety net relays open asks (S14), and the change watcher, the `coord_watch` module of `superclaude engine tick`, reads in process the sweep report that the sweep module of the same tick publishes, compares it with the last state it delivered and sends one `[SWEEP-CHANGE]` wake only when something changed; it sends no wake for a decision, which `superclaude asks outstanding --if-changed` shows.',
+```
+
+and add:
+
+```python
+def test_neither_the_contract_nor_the_design_says_the_watcher_wakes_for_a_decision():
+    for text in (_contract(), _DESIGN_ORCH.read_text(encoding="utf-8")):
+        assert "a decision first became outstanding" not in text
+        assert "it sends no wake for a decision, which `superclaude asks outstanding --if-changed` shows" in text
+```
+
+Not part of the contract, noticed on the way: `docs/user-guide/cli-groups.md:176` (the `coord_watch` row) also says "When something changed, or a decision first became outstanding, it sends one `[SWEEP-CHANGE]` wake". Task 23 changed that file but left this sentence. It is a doc, not the contract, so it is outside this held patch; it is listed here so the owner's go can include it.
+
+## Edit 7 (SEVENTH item, found while reading the live file; not one of the five). The S14 table row repeats the 15-minute re-report
+
+The owner decides whether to take this item. Live line 183 (the `| S14 terminal ask |` row of the state table) says an open terminal ask is re-reported every 15 minutes, which is the rule Edit 1 removes. After Edit 1 the contract would contradict itself, so Edit 1 is not complete without this item.
+
+**OLD (inside live line 183, the Response cell):**
+
+```text
+re-report every 15 minutes while open; one relay per ask id, shared with the Dispatch channel.
+```
+
+**NEW (PROPOSED):**
+
+```text
+show it again only when the outstanding list changes or the person asks; one relay per ask id, shared with the Dispatch channel.
+```
+
+The new text has no `|` character, so the row keeps its three cells (`tests/skills/test_worker_contract.py:2139-2145` requires `lines[s14].count("|") == 4`).
+
+**Pin that must change:** none; no test pins that fragment (the S14 row pins at lines 343-355 name other parts of the row).
+
+**TEST text that would pin it:**
+
+```python
+def test_the_s14_row_no_longer_re_reports_every_15_minutes():
+    text = _contract()
+    row = next(ln for ln in text.splitlines() if ln.startswith("| S14 terminal ask |"))
+    assert "re-report every 15 minutes" not in text
+    assert "show it again only when the outstanding list changes or the person asks" in row
+    assert row.count("|") == 4
+```
+
+## Co-edits and order if the owner gives the go
+
+1. Edit `src/superclaude/core/WORKER-CONTRACT.md` (Edits 1 to 5, and 6a, 6b and 7 if taken). Then `make sync-dev` and `make verify-sync` (the installed copy `~/.claude/WORKER-CONTRACT.md` comes from `superclaude install`, not from this patch).
+2. `tests/skills/test_worker_contract.py`: the new `RULE_PHRASES` entries, the two phrases added to `net-status-reads`, the new tests above, and the changed `_WC16_SENTENCES[3]` (only with 6b).
+3. `docs/designs/orchestrator-mode.md:686` (only with 6b; it must carry the same sentence as the contract) and, optionally, `docs/user-guide/cli-groups.md:176` (only with 6a/6b).
+4. Run `uv run pytest tests/skills/test_worker_contract.py -q` and the package gate; FR-028 is then checked by the pins above and closes.
+
+## Checks made on this file (2026-12-18)
+
+- Every `OLD` and `NEIGHBOUR` quote above was checked against the live contract by a script that reads this file and the contract and requires each quoted block to occur exactly once in `src/superclaude/core/WORKER-CONTRACT.md`. The result is in `artifacts/t25-test.log`.
+- A search of this file for the three words the acceptance criteria forbid as something the automatic check prints (an empty-list notice, in its hyphenated, spaced and sentence forms) finds none. The automatic check in every NEW text above prints only on change or on request.
+- `git diff --stat -- src/superclaude/core/WORKER-CONTRACT.md` shows no change.

(the task's deliverable is the new file above, which the diff excludes under .dev/tasks; git diff --stat -- src/superclaude/core/WORKER-CONTRACT.md printed nothing, so the contract has no change)


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- The deliverable of this task is ONE new file, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/worker-contract-patch.md (405 lines). The usual diff excludes .dev/tasks, so the patch above is that file shown as a new-file diff. No repository source or test was changed. src/superclaude/core/WORKER-CONTRACT.md must be unchanged (the parent checked: `git diff --stat -- src/superclaude/core/WORKER-CONTRACT.md` prints nothing).
- Requirements contract: merged-requirements.md section 8.6 ("Check moments and worker-contract changes"), 7.3, FR-028 and open item O-3; the plan text of Task 25 is the acceptance contract. Read the live src/superclaude/core/WORKER-CONTRACT.md and check every line number and every OLD quote of the artifact against it (the implementer says it read the whole contract on 2026-12-18 and verified all 9 quotes occur once at the stated lines: edit 1 at line 157, edit 2 at 165, edit 3 between 197 and 198, edit 4 at 49 (rule WC-11), edit 5 after 158; extra item 6: lines 167 and 390 ("a decision first became outstanding"; line 390 is pinned at tests/skills/test_worker_contract.py:2222 `_WC16_SENTENCES[3]` and copied into docs/designs/orchestrator-mode.md:686); extra item 7: the S14 row at line 183 "re-report every 15 minutes while open", which contradicts edit 1).
- Implementer's statement to judge: requirements 8.6 gives exact wording only for edit 1, one sentence for edit 3 and the idea of edit 4; the rest of the new text is marked PROPOSED in the artifact. Check that no invented wording is presented as the requirement's, that the five edits are all present with file, live line, old text, new text and pin-test text, that the first lines say nothing was applied, the owner's go is required and FR-028 stays open, and that the patch text keeps the automatic check shown only on change or request and names no empty-decision notice (acceptance 3). Edits 6 and 7 are extras marked as the owner's call; they must not be presented as part of the five.
- Not checked by the implementer: docs/user-guide/cli-groups.md:176 still carries the old watcher wording (listed, not touched); tests/skills/api_error_coordinator_sim.py and the [COORD-TYPED] prefix; the proposed tests were not run (they exist as text only).
- Evidence: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t25-test.log (the quote checks at lines 2-18; tests/skills/test_worker_contract.py 1542 passed; tests/asks plus tests/engine 1405 passed; git diff --stat output empty). The package 6 gate (make test, lint, sync-dev, verify-sync) was started by the parent just before this review; its log will be .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t25-gate.log. Do not run make targets.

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
