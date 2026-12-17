49eed8aea0a2d94fc404c637140e5bf562e6a724
Review one task for spec compliance.

Task brief:
## Task 8: Add the label, id, owner and link tests

Depends on: Task 7, Task 5, Task 6

In tests/docs/test_private_repo_protection_decision.py add these tests, reusing the helpers of Task 7:

- labeled figures: every line of the latest block that matches the case-sensitive word `USD`, or a number followed by up to two words and then one of the counting words seat, seats, repositories, repository, in total, live, archived (the pattern is `\d+\s+(?:\w+\s+){0,2}(?:seats?|repositor(?:y|ies)|in total|live|archived)`), also contains `observed`, `unverified` or `historical`. The bare word seat with no number before it is not a figure.
- ids resolve: every whole token (the pattern is `\b(?:F\d+|FU-\d+|Q-\d+|R-\d+)\b`) in the latest block is the first cell of a table row of the block (a row that starts with `| <id> |`). No token is read out of a REQ-n or AC-n reference.
- owners: the latest block contains neither the whole word `scribe` (case-insensitive, `\bscribe\b`) nor the text `#839 worker`.
- page links: every relative Markdown link target of the page (a target that is not http and not an anchor) resolves to an existing file relative to the page, and no target contains `.dev/` or starts with a path into a folder named .dev.
- pointer links: docs/developer-guide/branch-protection-multi-repo.md and docs/developer-guide/documentation-index.md each contain a link to private-repo-protection-decision.md, and the index contains it exactly twice.

Also add a small parametrized test on strings, not on the real page: the risk row text "A stale price or seat count drives the money call" does not match the labeled-figures pattern, and "13 seats, unverified as of 2026-12-11" and "46 in total, 45 live, 1 archived" match it; the text "REQ-14" and "REQ-34" contain no token of the ids pattern while "Q-14" alone does; the word "described" does not match the owners rule.

Acceptance criteria:
- `uv run pytest tests/docs/test_private_repo_protection_decision.py tests/org_rulesets/test_page.py tests/docs/test_branch_protection_rulesets.py -q` passes.
- `uv run ruff check tests/docs/test_private_repo_protection_decision.py` reports no errors.
- A grep of the new or edited documentation files and the test file for the names of the private repositories finds nothing (the check is done by the executor with the names known to it and is not recorded in any file; when the executor knows no names it says so in its summary).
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
Start sha: 49eed8aea0a2d94fc404c637140e5bf562e6a724
Diff against the start snapshot:
diff --git aa/tests/docs/test_private_repo_protection_decision.py b/tests/docs/test_private_repo_protection_decision.py
index 5ff1e99d5..eadd1282b 100644
--- aa/tests/docs/test_private_repo_protection_decision.py
+++ b/tests/docs/test_private_repo_protection_decision.py
@@ -256,3 +256,78 @@ def test_rules_on_strings(text, message):
     else:
         with pytest.raises(AssertionError, match=message):
             _run_rules(text)
+
+
+_FIGURE = re.compile(
+    r"\d+\s+(?:\w+\s+){0,2}(?:seats?|repositor(?:y|ies)|in total|live|archived)"
+)
+_LABEL = re.compile(r"observed|unverified|historical")
+_ID = re.compile(r"\b(?:F\d+|FU-\d+|Q-\d+|R-\d+)\b")
+_OWNER = re.compile(r"\bscribe\b", re.IGNORECASE)
+_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
+_PAGE_FILE = "private-repo-protection-decision.md"
+_GUIDES = _REPO / "docs" / "developer-guide"
+
+
+def _is_figure(line):
+    return bool(re.search(r"\bUSD\b", line) or _FIGURE.search(line))
+
+
+def _first_cells(block):
+    return {m.group(1) for line in block if (m := re.match(r"\| (\S+) \|", line))}
+
+
+def test_every_figure_carries_a_label(block):
+    bare = [line for line in block if _is_figure(line) and not _LABEL.search(line)]
+    assert not bare, f"figures without observed, unverified or historical: {bare}"
+
+
+def test_every_id_is_defined_by_a_table_row(block):
+    tokens = set(_ID.findall("\n".join(block)))
+    assert tokens - _first_cells(block) == set()
+
+
+def test_no_owner_is_an_assumed_agent(block):
+    text = "\n".join(block)
+    assert not _OWNER.search(text)
+    assert "#839 worker" not in text
+
+
+def test_page_links_resolve_and_never_enter_dev():
+    for target in _LINK.findall(_page_text()):
+        if target.startswith(("http", "#")):
+            continue
+        assert ".dev/" not in target and not target.startswith(".dev"), target
+        assert (_PAGE.parent / target.split("#")[0]).is_file(), target
+
+
+def test_guide_and_index_link_to_the_page():
+    guide = (_GUIDES / "branch-protection-multi-repo.md").read_text(encoding="utf-8")
+    index = (_GUIDES / "documentation-index.md").read_text(encoding="utf-8")
+    assert f"]({_PAGE_FILE})" in guide
+    assert index.count(f"]({_PAGE_FILE})") == 2
+
+
+@pytest.mark.parametrize(
+    ("text", "is_figure"),
+    [
+        ("A stale price or seat count drives the money call", False),
+        ("13 seats, unverified as of 2026-12-11", True),
+        ("46 in total, 45 live, 1 archived", True),
+    ],
+)
+def test_figure_pattern_on_strings(text, is_figure):
+    assert bool(_FIGURE.search(text)) is is_figure
+
+
+@pytest.mark.parametrize(
+    ("text", "found"),
+    [("REQ-14", False), ("REQ-34", False), ("Q-14", True)],
+)
+def test_id_pattern_on_strings(text, found):
+    assert bool(_ID.search(text)) is found
+
+
+def test_owner_rule_ignores_a_longer_word():
+    assert not _OWNER.search("described")
+    assert _OWNER.search("The Scribe posts it")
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
