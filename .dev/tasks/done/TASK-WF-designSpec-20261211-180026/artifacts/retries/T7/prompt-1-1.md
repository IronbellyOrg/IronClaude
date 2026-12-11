dbe285cbba1fce8dfc7f72ddc5ed90528171652f
Review one task for spec compliance.

Task brief:
## Task 7: Create the test file with the structure and status tests

Depends on: Task 4

Create tests/docs/test_private_repo_protection_decision.py in the style of tests/docs/test_branch_protection_rulesets.py (module docstring, `from pathlib import Path`, `import re`, `import pytest`, `_REPO = Path(__file__).resolve().parents[2]`). The module docstring says the tests read the latest bounded block of the page, so a later revision added as a new block is pinned in the same way. Add a module-level helper that returns the page text and a helper that returns the latest bounded block as a list of lines: the latest header is the last line that matches `^Decision record rev (\d+)$`, and its block ends at the first following line `^End of decision record rev <same number>$`; a latest header with no such end marker makes the helper raise an assertion error that says the block is unterminated. Add these tests, one rule each, all on the latest block unless said otherwise:

- paired blocks (whole page): every header line has an end marker line with the same number after it and before the next header line, and the first header comes before its end marker.
- not-authorized sentence: the first non-blank line after the header equals the sentence of Task 1 byte for byte, and the sentence occurs once in the latest block.
- staleness line: the line "A later revision may replace this one; the canonical copy is the latest unsuperseded revision on #839." is the next non-blank line after the sentence.
- one status: exactly one line starting `Status:` with a value from proposed, confirmed, superseded.
- decision only when confirmed: a line starting `Decision:` exists if and only if the status is confirmed.
- confirmed needs its lines: when the status is confirmed, lines starting `Direction:`, `Spending:`, `Route:`, `Execution:` and `Evidence:` exist.
- open route sentence: when a line `Route: open` exists, the next non-blank line after it equals `How these repositories get protection is not decided.`
- recommendation dependencies: every token `F\d+` (whole token) in the `## Reason` and `## Options considered` sections of the latest block is also on the line starting `Recommendation depends on:`.
- section order: the headings Reason, Options considered, Facts requiring refresh before reliance, Refresh log, Follow-ups, Open questions and Risks appear in this order in the latest block.

Also add one small parametrized test in the same file that runs the helpers on strings, not on the real page: a string with a `Decision:` line while the status is proposed fails the decision rule; a string with two compliant bounded blocks (each repeating the not-authorized sentence once, the second with the status confirmed and the lines it needs) passes the sentence, header and end-marker rules; a string whose second header has no end marker raises the unterminated-block assertion.

Acceptance criteria:
- `uv run pytest tests/docs/test_private_repo_protection_decision.py -q` passes against the page of Tasks 1 to 4.
- Each rule fails when the page text is changed to break it: the string-based test shows the decision rule failing, the two-block string passing the sentence, header and end-marker rules, and the unterminated block raising.
- The file holds no list of private repository names.
Global constraints:
## Constraints

- This repository is public. No file written by this plan may name a private repository: not the sibling decision issue's repository, not the two repositories named in that issue's quotation, and not the repository at the start of the #900 quotation. Refer to the sibling issue only as "the sibling decision issue". Write counts, never lists of repository names.
- The plan posts nothing on issue 839 or on the sibling decision issue, and changes no billing, repository, ruleset or visibility. The record stays `Status: proposed`; no `Decision:` line is written.
- The brainstorm folder under .dev/brainstorms is working notes and is not tracked by git. This plan does not stage it, does not link to it, and the new page must not contain a Markdown link whose target is inside a folder named .dev. The page may name the merged requirements file as plain text in backticks.
- Do not edit docs/developer-guide/branch-protection.md, scripts/apply_org_rulesets.py or any ruleset file under .github/rulesets.
- Existing pins stay green: tests/org_rulesets/test_page.py reads docs/developer-guide/branch-protection-multi-repo.md and docs/developer-guide/documentation-index.md, and tests/docs/test_branch_protection_rulesets.py reads the guide and the rulesets.
- Every id pattern in the new test is a whole token with a word boundary on both sides, so `Q-14` is never read out of `REQ-14`. A figure is a number followed by a counting word, or the word USD; the bare word seat is not a figure.
- The final pull request says `Refs #839`, not `Fixes #839`, because the issue closes only on a confirmed record whose route is fixed. The honest outcome of this plan is partial: a reviewed draft and its test, with the human confirmation still pending.
- Reference for the record's wording (not linked from the page): the file .dev/brainstorms/20261211-owner-decision-private-repo-protection-839/merged-requirements.md, with requirements REQ-1 to REQ-47, facts F1 to F11, follow-ups FU-1 to FU-9, open questions Q-1 to Q-13 and risks R-1 to R-14.
Start sha: dbe285cbba1fce8dfc7f72ddc5ed90528171652f
Diff against the start snapshot:
diff --git a/tests/docs/test_private_repo_protection_decision.py b/tests/docs/test_private_repo_protection_decision.py
new file mode 100644
index 000000000..5ff1e99d5
--- /dev/null
+++ b/tests/docs/test_private_repo_protection_decision.py
@@ -0,0 +1,258 @@
+"""Pin the rules of the private-repository protection decision record (issue 839).
+
+The tests read the latest bounded block of the page (the lines from the last
+"Decision record rev N" header to its "End of decision record rev N" marker), so a
+later revision added to the page as a new block is pinned in the same way.
+"""
+
+import re
+from pathlib import Path
+
+import pytest
+
+_REPO = Path(__file__).resolve().parents[2]
+_PAGE = _REPO / "docs" / "developer-guide" / "private-repo-protection-decision.md"
+
+_HEADER = re.compile(r"^Decision record rev (\d+)$")
+_END = re.compile(r"^End of decision record rev (\d+)$")
+
+_SENTENCE = (
+    "This decision record does not authorize billing changes, an upgrade click, "
+    "repository transfers, visibility changes, or ruleset application. Each "
+    "operational step needs separate approval. No repository may be made public for "
+    "this purpose. The #900 choice to keep the approvers list in public IronClaude "
+    "is not reopened."
+)
+_STALENESS = (
+    "A later revision may replace this one; the canonical copy is the latest "
+    "unsuperseded revision on #839."
+)
+_OPEN_ROUTE = "How these repositories get protection is not decided."
+_SECTIONS = [
+    "Reason",
+    "Options considered",
+    "Facts requiring refresh before reliance",
+    "Refresh log",
+    "Follow-ups",
+    "Open questions",
+    "Risks",
+]
+_STATUSES = {"proposed", "confirmed", "superseded"}
+
+
+def _page_text():
+    return _PAGE.read_text(encoding="utf-8")
+
+
+def _latest_block(text):
+    """Return the lines of the latest bounded block; raise if it has no end marker."""
+    lines = text.splitlines()
+    headers = [
+        (i, m.group(1)) for i, line in enumerate(lines) if (m := _HEADER.match(line))
+    ]
+    assert headers, "the page has no 'Decision record rev N' header"
+    start, number = headers[-1]
+    for end in range(start + 1, len(lines)):
+        found = _END.match(lines[end])
+        if found and found.group(1) == number:
+            return lines[start : end + 1]
+    raise AssertionError(
+        f"the latest block (rev {number}) is unterminated: no end marker"
+    )
+
+
+def _next_nonblank(block, index):
+    return next((line for line in block[index + 1 :] if line.strip()), None)
+
+
+def _value(block, key):
+    values = [line[len(key) :].strip() for line in block if line.startswith(key)]
+    return values
+
+
+def _section(block, name):
+    """Lines under '## <name>' up to the next '## ' heading."""
+    heading = f"## {name}"
+    assert heading in block, f"the block has no '{heading}' section"
+    rest = block[block.index(heading) + 1 :]
+    stop = next((i for i, line in enumerate(rest) if line.startswith("## ")), len(rest))
+    return rest[:stop]
+
+
+def check_paired(text):
+    open_number = None
+    seen = 0
+    for line in text.splitlines():
+        header, end = _HEADER.match(line), _END.match(line)
+        if header:
+            assert open_number is None, "a header comes before the previous block ended"
+            open_number, seen = header.group(1), seen + 1
+        elif end:
+            assert open_number == end.group(1), (
+                "an end marker has no matching header before it"
+            )
+            open_number = None
+    assert seen, "the page has no header"
+    assert open_number is None, "a header has no end marker"
+
+
+def check_sentence(block):
+    assert _next_nonblank(block, 0) == _SENTENCE, (
+        "the not-authorized sentence is not first"
+    )
+    assert "\n".join(block).count(_SENTENCE) == 1, (
+        "the not-authorized sentence is not once"
+    )
+
+
+def check_staleness(block):
+    assert _SENTENCE in block, "the not-authorized sentence is missing"
+    assert _next_nonblank(block, block.index(_SENTENCE)) == _STALENESS
+
+
+def check_status(block):
+    values = _value(block, "Status:")
+    assert len(values) == 1, "expected exactly one Status line"
+    assert values[0] in _STATUSES, (
+        f"status {values[0]!r} is not one of {sorted(_STATUSES)}"
+    )
+    return values[0]
+
+
+def check_decision(block):
+    has_decision = bool(_value(block, "Decision:"))
+    assert has_decision == (check_status(block) == "confirmed"), (
+        "a Decision: line must exist if and only if the status is confirmed"
+    )
+
+
+def check_confirmed_lines(block):
+    if check_status(block) == "confirmed":
+        for key in ("Direction:", "Spending:", "Route:", "Execution:", "Evidence:"):
+            assert _value(block, key), f"a confirmed block needs a {key} line"
+
+
+def check_open_route(block):
+    for i, line in enumerate(block):
+        if line == "Route: open":
+            assert _next_nonblank(block, i) == _OPEN_ROUTE, (
+                "Route: open needs the printed sentence"
+            )
+
+
+def check_dependencies(block):
+    lines = _value(block, "Recommendation depends on:")
+    assert len(lines) == 1, "expected one 'Recommendation depends on:' line"
+    listed = set(re.findall(r"\bF\d+\b", lines[0]))
+    cited = set(
+        re.findall(
+            r"\bF\d+\b",
+            "\n".join(
+                _section(block, "Reason") + _section(block, "Options considered")
+            ),
+        )
+    )
+    assert cited <= listed, (
+        f"cited but not listed as a dependency: {sorted(cited - listed)}"
+    )
+
+
+def check_section_order(block):
+    positions = [
+        block.index(f"## {name}") for name in _SECTIONS if f"## {name}" in block
+    ]
+    assert len(positions) == len(_SECTIONS), "a required section is missing"
+    assert positions == sorted(positions), "the sections are out of order"
+
+
+@pytest.fixture(scope="module")
+def block():
+    return _latest_block(_page_text())
+
+
+def test_blocks_are_paired():
+    check_paired(_page_text())
+
+
+def test_not_authorized_sentence_is_first_and_once(block):
+    check_sentence(block)
+
+
+def test_staleness_line_follows_the_sentence(block):
+    check_staleness(block)
+
+
+def test_one_status_with_a_known_value(block):
+    check_status(block)
+
+
+def test_decision_line_only_when_confirmed(block):
+    check_decision(block)
+
+
+def test_confirmed_block_has_its_lines(block):
+    check_confirmed_lines(block)
+
+
+def test_open_route_is_followed_by_the_printed_sentence(block):
+    check_open_route(block)
+
+
+def test_recommendation_dependencies_cover_reason_and_options(block):
+    check_dependencies(block)
+
+
+def test_sections_are_in_order(block):
+    check_section_order(block)
+
+
+def _record(number, status="proposed", extra=()):
+    lines = [
+        f"Decision record rev {number}",
+        _SENTENCE,
+        _STALENESS,
+        f"Status: {status}",
+        *extra,
+        f"End of decision record rev {number}",
+    ]
+    return "\n\n".join(lines)
+
+
+_CONFIRMED_LINES = (
+    "Decision: A",
+    "Direction: A, confirmed",
+    "Spending: given",
+    "Route: fixed",
+    "Execution: pending",
+    "Evidence: a comment link",
+)
+
+
+def _run_rules(text):
+    block = _latest_block(text)
+    check_paired(text)
+    check_sentence(block)
+    check_staleness(block)
+    check_decision(block)
+    check_confirmed_lines(block)
+
+
+@pytest.mark.parametrize(
+    ("text", "message"),
+    [
+        (_record(1, extra=("Decision: A",)), "Decision:"),
+        (_record(1) + "\n\n" + _record(2, "confirmed", _CONFIRMED_LINES), None),
+        (_record(1) + "\n\n" + _record(2).rsplit("\n\n", 1)[0], "unterminated"),
+    ],
+    ids=[
+        "decision-while-proposed",
+        "two-compliant-blocks",
+        "unterminated-second-block",
+    ],
+)
+def test_rules_on_strings(text, message):
+    if message is None:
+        _run_rules(text)
+    else:
+        with pytest.raises(AssertionError, match=message):
+            _run_rules(text)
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
