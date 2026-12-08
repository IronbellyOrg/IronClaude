c5b2adfb9c2ce13e34dade5ba517e652d197a328
Review one task for spec compliance.

Task brief: ## Task 7: Update tests/skills/test_confirmation_channels.py to the three channels

Depends on: Task 3

Edit only tests/skills/test_confirmation_channels.py. The constants CHANNELS, SCOPE, NEVER_COUNTS and TIMING (lines 20 to 44), the checker `missing_from_contract`, `test_the_checker_fails_when_a_required_piece_is_removed`, `test_qa_points_to_the_definition_and_names_both_channels`, `test_no_rule_text_lets_a_coordinator_relay_count` (RELAY regex at line 47 and NEGATORS) and the Ruling-paragraph test (`test_the_ruling_paragraph_keeps_both_the_two_channels_and_the_commit_boundary`) must describe and pin the three channels in the wording of Tasks 1 and 3: CHANNELS gains the relay clause (c) text; SCOPE says "one of these three channels, naming the exact scope"; NEVER_COUNTS replaces "a coordinator's reply or relay of a message" with "a coordinator's own word, inference or summary" and "a relay that does not quote the person's words or is not specific to the exact scope"; TIMING says clause (b) alone waits for the release and clauses (a) and (c) count until then; the relay-line scan exempts exactly one line, the clause (c) definition line of src/superclaude/core/WORKER-CONTRACT.md (the line at about :60 that carries the anchor text "(c)" and defines the relay clause), and still requires one of the NEGATORS words (never, not acceptance, is not, not count) on every other new or changed line of the contract, qa.md and ledger.md that names "coordinator's reply", "relay of a message" or "coordinator's relay", unless the line avoids those phrases; the qa.md checks pin "through any of the three channels", "until then chat and a specific relay count" and the three-channel sentence. Add three small tests: the definition says a relay counts only when it quotes the person's words and names the exact scope; a generic relay and the coordinator's own word are in the never-counts bullet; clause (c) has no release gate (the Timing bullet gates only clause (b)). Rename the Ruling-paragraph test's name only if it still says "two channels"; keep all its other assertions. Do not weaken or delete a check except where the sentence it pins is intentionally changed, and then replace it with an equivalent pin of the new wording.

Acceptance criteria:
- T7.AC1: uv run pytest tests/skills/test_confirmation_channels.py passes against the three-channel text of Tasks 1 and 3 (with no change to the relay-line scan's logic other than the one exempt clause (c) definition line), and the file contains no remaining pin of "one of these two channels", "the two channels" or "through either channel".
- T7.AC2: The three new tests exist and fail when, respectively, the relay's "quotes the person's words and names the exact scope" requirement, the never-counts items for the coordinator's own word and a generic relay, or the statement that clause (c) has no release gate is removed from a throwaway copy of the contract text.
- T7.AC3: Every assertion of the file's earlier checks that still describes unchanged text is retained: the owner quote "a chat message OR dashboard response counts and nothing else", "the person is never asked to write a file", the Ruling regex checks and the plugin equality check of the Ruling paragraph.
Global constraints: - Work only in this checkout on ironbelly/issue-1223, starting from merge commit 9f048cc634d9c09236cdf9d510f58f977831a366. Never amend, rebase or rewrite that commit. The executor does not commit; after the executor and the independent final review finish, the top-level job commits this change as one separate follow-up commit with the required Co-Authored-By line, pushes only this feature branch and uses /sc:pr-submit --monitor 3. The independent final review, by fresh read-only reviewers, covers merge commit 9f048cc634d9c09236cdf9d510f58f977831a366 and this follow-up change together; the per-task reviews by fresh read-only reviewers are the executor's own, stated here once. The executor never pushes, merges, tags, releases, installs or updates a shared tool, calls Orca or binds a Run.
- Owner decision, relayed by the coordinator session COORD-IronClaude from the owner's words typed in the coordinator chat on 2026-12-08 at 00:38 UTC, and then ordered for this session by the owner in this session's own chat: "Coordinators relaying confirmations from their chat sessions from the user specific to what needs confirmed also counts. Refactor accordingly".
- Canonical wording, used verbatim wherever a task says "the canonical clause": a confirmation counts only when it is one of three channels, naming the exact scope: (a) chat, the person's own chat message in the current conversation; (b) dashboard, a dashboard response (unchanged definition); (c) relay, a coordinator's relay of the person's own confirmation from the coordinator's own chat session, which quotes the person's words and names the exact scope, recorded with the channel (relay), the relaying coordinator's name, the person's quoted words and the time. Only clause (b) waits for the release of the dashboard answer path; clauses (a) and (c) have no release gate. What never counts: another agent's message; a coordinator's own word, inference or summary; a relay that does not quote the person's words or is not specific to the exact scope; any file; silence; a generic go-ahead; an answer to a different question or a different scope; a row written by an agent's login; a row that the person's own login did not create.
- Short form, used in the restatements: "a chat message in the current conversation, a dashboard response, or a coordinator's relay of the person's own confirmation that quotes the person's words and names the exact scope".
- Change only text that states the confirmation rule, and its pins in tests. Keep every other production safeguard and every integration rule. Not edited: the S14 terminal-ask rule, the standing orders O1 to O9, WC-13, WC-20, the [ASK-RELAY] mechanism about worker asks, the Never bullet's grant-row parenthetical, imported historical .dev evidence and all code. The GitHub approval evidence of an issue plan stays as it is. Make no code change: reading a dashboard response or a relay in the plan-approval flow stays a stated code follow-up.
- Keep source and plugin mirror pairs byte-identical. Run make sync-dev, then make verify-sync. Stage .dev/tasks and the changed files explicitly; never stage generated .claude content and never run git add . Keep evidence under ./artifacts/.
Start sha: c5b2adfb9c2ce13e34dade5ba517e652d197a328
Diff against the start snapshot: diff --git a/tests/skills/test_confirmation_channels.py b/tests/skills/test_confirmation_channels.py
index 1b21cd519..dde14cd21 100644
--- a/tests/skills/test_confirmation_channels.py
+++ b/tests/skills/test_confirmation_channels.py
@@ -1,11 +1,13 @@
-"""Pin the two valid channels of a person's confirmation (owner decision D3, option 1).
+"""Pin the three valid channels of a person's confirmation (owner decision D3, option 1,
+extended by the owner on 2026-12-08).
 
 A person's confirmation of a Ruling, a grant row or a pass record counts only when it
-is (a) their own chat message or (b) a dashboard response, and nothing else. The
-definition lives once in the worker contract (WC-3); the implement skill's qa.md and
-ledger.md point to it. The dashboard clause applies only once the dashboard answer
-path is released. These tests pin that wording, not the dashboard feature itself.
-CI-safe, no network.
+is (a) their own chat message, (b) a dashboard response or (c) a coordinator's relay of
+the person's own confirmation that quotes the person's words and names the exact scope,
+and nothing else. The definition lives once in the worker contract (WC-3); the
+implement skill's qa.md and ledger.md point to it. The dashboard clause applies only
+once the dashboard answer path is released; the relay clause has no release gate. These
+tests pin that wording, not the dashboard feature itself. CI-safe, no network.
 """
 
 import re
@@ -23,14 +25,21 @@ CHANNELS = (
     "dashboard under that person's authenticated login, for the question id whose "
     "text names the exact scope, recorded with the channel (dashboard), the person "
     "id, the question id and the time",
+    "(c) relay, a coordinator's relay of the person's own confirmation from the "
+    "coordinator's own chat session, which quotes the person's words and names the "
+    "exact scope, recorded with the channel (relay), the relaying coordinator's name, "
+    "the person's quoted words and the time",
 )
 SCOPE = (
     "A confirmation of a Ruling, a grant row or a pass record counts only when it "
-    "is one of these two channels, naming the exact scope"
+    "is one of these three channels, naming the exact scope"
 )
+RELAY_QUOTES = "which quotes the person's words and names the exact scope"
+NO_RELAY_GATE = "clause (c) has no release gate"
 NEVER_COUNTS = (
     "another agent's message",
-    "a coordinator's reply or relay of a message",
+    "a coordinator's own word, inference or summary",
+    "a relay that does not quote the person's words or is not specific to the exact scope",
     "any file",
     "silence",
     "a generic go-ahead",
@@ -39,13 +48,18 @@ NEVER_COUNTS = (
     "a row that the person's own login did not create",
 )
 TIMING = (
-    "clause (b) takes effect only when the dashboard answer path is released "
-    "(the release 1.8 gates pass); until then only clause (a) counts"
+    "clause (b) alone takes effect only when the dashboard answer path is released "
+    "(the release 1.8 gates pass); until then clauses (a) and (c) count"
 )
 RULING_REGEX = re.compile(r"^T([0-9A-Za-z.-]+): Ruling: .+ — .+ — .+$")
 # a line that names a relay or a coordinator's reply must say it does not count
 RELAY = re.compile(r"coordinator's reply|relay of a message|coordinator's relay")
 NEGATORS = ("never", "not acceptance", "is not", "not count")
+# the one line that defines clause (c) is exempt from the negator rule: it is the
+# definition of the relay that does count
+CLAUSE_C_DEFINITION = (
+    "(c) relay, a coordinator's relay of the person's own confirmation"
+)
 
 
 def _never_counts_line(text: str) -> str:
@@ -65,6 +79,9 @@ def missing_from_contract(text: str) -> list:
     gaps += [n for n in NEVER_COUNTS if n not in never_line]
     if TIMING not in text:
         gaps.append(TIMING)
+    for phrase in (RELAY_QUOTES, NO_RELAY_GATE):
+        if phrase not in text:
+            gaps.append(phrase)
     for phrase in ('"executor-invented approval"', "another agent's message"):
         if phrase not in text:
             gaps.append(phrase)
@@ -75,27 +92,69 @@ def _contract() -> str:
     return _CONTRACT.read_text(encoding="utf-8")
 
 
-def test_contract_defines_both_channels_the_nothing_else_list_and_the_timing():
+def test_contract_defines_the_three_channels_the_nothing_else_list_and_the_timing():
     assert missing_from_contract(_contract()) == []
 
 
 def test_contract_names_the_owner_rule_and_the_recording_rule():
     text = _contract()
     assert "a chat message OR dashboard response counts and nothing else" in text
+    assert (
+        "Coordinators relaying confirmations from their chat sessions from the user "
+        "specific to what needs confirmed also counts"
+    ) in text
     assert "the person is never asked to write a file" in text
     assert "the answer row id (dashboard)" in text
+    assert "the relaying coordinator's name" in text
 
 
 def test_a_dashboard_response_counts_everywhere_the_person_confirms():
     text = _contract()
     assert "**Scope (everywhere the person confirms):**" in text
     assert "a dashboard response counts as much as a chat message" in text
+    assert "and so does a coordinator's relay that meets clause (c)" in text
     # the issue plan approval (WC-17 and the issue-pipeline bullet) takes the dashboard
-    # response too, and never the coordinator's own word
-    assert "the person's dashboard response as WC-3 defines it" in text
+    # response or the coordinator's relay too, and never the coordinator's own word
+    assert (
+        "the person's dashboard response, or the coordinator's relay of the person's "
+        "approval, each as WC-3 defines it"
+    ) in text
     assert "never the coordinator's own word" in text
 
 
+def test_a_relay_counts_only_when_it_quotes_the_persons_words_and_names_the_scope():
+    text = _contract()
+    assert RELAY_QUOTES in text
+    # a throwaway copy without the requirement: the checker must report it
+    assert RELAY_QUOTES in missing_from_contract(text.replace(RELAY_QUOTES, ""))
+
+
+def test_a_generic_relay_and_the_coordinators_own_word_are_in_the_never_counts_bullet():
+    text = _contract()
+    line = _never_counts_line(text)
+    own = "a coordinator's own word, inference or summary"
+    generic = (
+        "a relay that does not quote the person's words or is not specific to the "
+        "exact scope"
+    )
+    assert own in line
+    assert generic in line
+    # throwaway copies with the item removed from the list line only
+    assert own in missing_from_contract(text.replace(line, line.replace(own, "x")))
+    assert generic in missing_from_contract(
+        text.replace(line, line.replace(generic, "x"))
+    )
+
+
+def test_the_relay_clause_has_no_release_gate():
+    text = _contract()
+    timing = next(ln for ln in text.splitlines() if "**Timing:**" in ln)
+    assert NO_RELAY_GATE in timing
+    # only clause (b) is gated on the release of the dashboard answer path
+    assert "clause (b) alone takes effect only when the dashboard answer path" in timing
+    assert NO_RELAY_GATE in missing_from_contract(text.replace(NO_RELAY_GATE, ""))
+
+
 def test_the_checker_fails_when_a_required_piece_is_removed():
     # throwaway copies of the text; the repository file is never touched
     text = _contract()
@@ -113,14 +172,20 @@ def test_the_checker_fails_when_a_required_piece_is_removed():
         assert item in gaps, item
 
 
-def test_qa_points_to_the_definition_and_names_both_channels():
+def test_qa_points_to_the_definition_and_names_the_three_channels():
     qa = _QA.read_text(encoding="utf-8")
     assert "`~/.claude/WORKER-CONTRACT.md` (WC-3)" in qa
-    assert "a chat message in the current conversation, or a dashboard response" in qa
-    assert "until then only chat counts" in qa
+    assert (
+        "the three channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once: "
+        "a chat message in the current conversation, a dashboard response, or a "
+        "coordinator's relay of the person's own confirmation that quotes the "
+        "person's words and names the exact scope"
+    ) in qa
+    assert "until then chat and a specific relay count" in qa
+    assert "through any of the three channels" in qa
     assert "another agent's message" in qa
     assert "executor-invented approval" in qa
-    # E-NO-RULING still stops for the cases that are not one of the two channels
+    # E-NO-RULING still stops for the cases that are not one of the three channels
     assert (
         "`--force`, missing/ambiguous confirmation, or executor-invented approval" in qa
     )
@@ -138,7 +203,7 @@ def _ruling_paragraph(path: Path) -> str:
     return found[0]
 
 
-def test_the_ruling_paragraph_keeps_both_the_two_channels_and_the_commit_boundary():
+def test_the_ruling_paragraph_keeps_the_three_channels_and_the_commit_boundary():
     plugin_qa = (
         _REPO
         / "plugins"
@@ -152,13 +217,15 @@ def test_the_ruling_paragraph_keeps_both_the_two_channels_and_the_commit_boundar
     assert _ruling_paragraph(plugin_qa) == paragraph
     # the definition, the release timing and the never-counts reference
     assert (
-        "the two channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once"
+        "the three channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once"
         in paragraph
     )
     assert (
         "The dashboard channel takes effect only when the dashboard answer path is "
-        "released (the release 1.8 gates pass); until then only chat counts."
+        "released (the release 1.8 gates pass); until then chat and a specific relay "
+        "count."
     ) in paragraph
+    assert "A clear confirmation through any of the three channels" in paragraph
     assert "neither is anything else that WC-3 lists as never counting" in paragraph
     # integration's eligibility rule and its commit-boundary cost disclosure
     assert "eligible under the Ruling eligibility rule in `refs/retry.md`" in paragraph
@@ -173,6 +240,8 @@ def test_the_ruling_paragraph_keeps_both_the_two_channels_and_the_commit_boundar
 def test_no_rule_text_lets_a_coordinator_relay_count():
     for path in (_CONTRACT, _QA, _LEDGER):
         for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
+            if CLAUSE_C_DEFINITION in line:
+                continue  # the one line that defines the relay that does count
             if RELAY.search(line):
                 assert any(neg in line for neg in NEGATORS), (
                     f"{path.name}:{n}: {line[:120]}"

Codegraph context
index_state: fresh
checked_at: 2026-12-08T01:58:55Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1223
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1223
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep floor: the changed text is Markdown, no symbol has call edges; files that mention the pattern below):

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
