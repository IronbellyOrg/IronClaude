# Remediation source: private-repo protection decision record, four review notes (issue 1367)

Built from `REPORT.md` of the troubleshoot run in this folder. Impact warning from `/sc:impact`: `check_staleness` (test line 108) has 0 production dependents and 2 direct test callers (`_run_rules`, `test_staleness_line_follows_the_sentence`) plus 1 transitive (`test_rules_on_strings`); degraded token `graph:ambiguous` (a different function of the same name exists in `src/superclaude/cli/audit/docs_audit.py` and is not touched).

## Summary

Four review notes were left on the decision record `docs/developer-guide/private-repo-protection-decision.md` and its test `tests/docs/test_private_repo_protection_decision.py`. Diagnosis (verified, see REPORT.md):

- Note 1 (assumption markers): not a defect today; markers were added to rows A and B of both revisions by commit 49f944d2e (pull request 1343) before issue 1367 was filed. No edit.
- Note 3 (markdownlint rule vs a second revision block): not a defect on the page; the pinned linter (v0.38.0) passes the page, an unbracketed repeat of the headings fails MD024, a bracketed one passes. No edit to the page or `.markdownlint.json`.
- Note 2 (billing wording): real. Reword one paragraph (two places).
- Note 4 (failing-case coverage): real. Exactly 1 of the 9 named rules has a failing case. Add one assertion message and one parametrized test with 26 named failing cases.

The accepted decision (the owner's "839 - C": no branch protection, nothing bought, moved or applied) must not change. Name no private or sibling repository.

## Files to change

### 1. `docs/developer-guide/private-repo-protection-decision.md`

The same paragraph occurs twice (revision 1 at line 51, revision 2 at line 186). Replace this exact text (identical in both places; use replace-all):

```text
The values of F1, F2, F3, F6 and F10 were read on 2026-12-11 by read-only GitHub API calls made through the organization owner's logged-in account, aggregate numbers only; no repository name was printed or recorded. This is how REQ-20 (billing facts are refreshed by the organization owner) is read here: the calls ran through the organization owner's logged-in account but the executor ran them, and no billing page was read, so the billing seat count of F3 and the price of F4 stay unverified.
```

with:

```text
The values of F1, F2, F6 and F10, and the filled-seat count of F3, were read on 2026-12-11 by read-only GitHub API calls that the executor ran through the organization owner's logged-in account, aggregate numbers only; no repository name was printed or recorded. Using that account is access, not a billing check and not an approval to change any setting, and no billing page was read. REQ-20 (billing facts are refreshed by the organization owner) assigns the billing seat count of F3 and the price of F4 to the organization owner (FU-1): no call checked them, so they stay unverified.
```

Line 186 keeps its two trailing sentences ("Option C needs neither of those two facts. No fact was refreshed for revision 2, so every label below is as of 2026-12-11."). Do not touch record lines 136 and 138 (pinned byte for byte by the test), any `ASSUMPTION` or `UNVERIFIED` marker, option C, or `.markdownlint.json`. The replacement keeps the word "unverified" (the figure-label test) and adds no new id token (the id test).

### 2. `tests/docs/test_private_repo_protection_decision.py`

(a) In `check_staleness` (line 110) give the assertion a message so a failing-case test can match it:

```python
    assert _next_nonblank(block, block.index(_SENTENCE)) == _STALENESS, (
        "the staleness line does not follow the sentence"
    )
```

(b) Add the following after `test_rules_on_strings` (after line 258) and before `_FIGURE`. It must come after `_CONFIRMED_LINES` and `_record` (both defined above that point) because the list is built at import time. Format it with `uv run ruff format` on this one file. Do not name any repository.

```python
def _on_block(rule):
    return lambda text: rule(_latest_block(text))


def _without(key):
    return tuple(line for line in _CONFIRMED_LINES if not line.startswith(key))


def _headings(names):
    return tuple(f"## {name}" for name in names)


_DEP = "Recommendation depends on:"
_BODY = ("## Reason", "x", "## Options considered", "y")
_NO_SENTENCE = _record(1).replace(_SENTENCE, "Something else.", 1)
_KEYS = ("Direction:", "Spending:", "Route:", "Execution:", "Evidence:")

# (id, rule applied to the text, broken text, match for that rule's own message)
_BROKEN = [
    ("paired-header-before-end", check_paired,
     "Decision record rev 1\n\nDecision record rev 2",
     "a header comes before the previous block ended"),
    ("paired-orphan-end", check_paired,
     "End of decision record rev 1", "no matching header"),
    ("paired-wrong-number", check_paired,
     "Decision record rev 1\n\nEnd of decision record rev 2", "no matching header"),
    ("paired-no-end", check_paired,
     "Decision record rev 1", "a header has no end marker"),
    ("paired-no-header", check_paired, "nothing here", "the page has no header"),
    ("sentence-not-first", _on_block(check_sentence), _NO_SENTENCE, "is not first"),
    ("sentence-twice", _on_block(check_sentence),
     _record(1, extra=(_SENTENCE,)), "is not once"),
    ("staleness-wrong-line", _on_block(check_staleness),
     _record(1).replace(_STALENESS, "Some other line."),
     "staleness line does not follow the sentence"),
    ("staleness-sentence-missing", _on_block(check_staleness),
     _NO_SENTENCE, "sentence is missing"),
    ("status-unknown-value", _on_block(check_status),
     _record(1, "maybe"), "is not one of"),
    ("status-two-lines", _on_block(check_status),
     _record(1, extra=("Status: proposed",)), "expected exactly one Status line"),
    ("status-none", _on_block(check_status),
     _record(1).replace("Status: proposed", "Note: proposed"),
     "expected exactly one Status line"),
    ("decision-while-proposed", _on_block(check_decision),
     _record(1, extra=("Decision: A",)), "if and only if"),
    ("decision-missing-when-confirmed", _on_block(check_decision),
     _record(1, "confirmed"), "if and only if"),
    *[
        (f"confirmed-lines-no-{key.rstrip(':').lower()}",
         _on_block(check_confirmed_lines),
         _record(2, "confirmed", _without(key)),
         re.escape(f"needs a {key} line"))
        for key in _KEYS
    ],
    ("open-route-other-sentence", _on_block(check_open_route),
     _record(1, extra=("Route: open", "Some other sentence.")),
     "Route: open needs the printed sentence"),
    ("dependencies-reason-cites-unlisted", _on_block(check_dependencies),
     _record(1, extra=(f"{_DEP} F1", "## Reason", "F1 and F2 are cited.",
                       "## Options considered", "y")),
     re.escape("cited but not listed as a dependency: ['F2']")),
    ("dependencies-options-cites-unlisted", _on_block(check_dependencies),
     _record(1, extra=(f"{_DEP} F1", "## Reason", "F1.",
                       "## Options considered", "F3 is cited.")),
     re.escape("cited but not listed as a dependency: ['F3']")),
    ("dependencies-whole-token", _on_block(check_dependencies),
     _record(1, extra=(f"{_DEP} F10", "## Reason", "F1 is cited.",
                       "## Options considered", "y")),
     re.escape("cited but not listed as a dependency: ['F1']")),
    ("dependencies-line-missing", _on_block(check_dependencies),
     _record(1, extra=_BODY),
     re.escape("expected one 'Recommendation depends on:' line")),
    ("section-order-swapped", _on_block(check_section_order),
     _record(1, extra=_headings([_SECTIONS[1], _SECTIONS[0], *_SECTIONS[2:]])),
     "the sections are out of order"),
    ("section-order-missing", _on_block(check_section_order),
     _record(1, extra=_headings(_SECTIONS[:-1])),
     "a required section is missing"),
]


@pytest.mark.parametrize(
    ("rule", "text", "message"),
    [case[1:] for case in _BROKEN],
    ids=[case[0] for case in _BROKEN],
)
def test_each_rule_fails_when_its_input_is_broken(rule, text, message):
    with pytest.raises(AssertionError, match=message):
        rule(text)
```

Notes for the implementer (from the calibrators; the code above already follows them): `check_paired` takes the raw text, the other eight rules take `_latest_block(text)`; section-order extras need the `## ` prefix; confirmed-lines keys keep their colon; use `line`/`x`, never `l` (ruff E741); the `match=` strings are regular expressions, so list reprs are escaped; the `dependencies-whole-token` case catches a substring-containment mutation, not deleting `\b`. The 26 cases are predictions from hand-tracing: if one fails on the first run, fix the case (its input or its match string), never weaken the rule it tests. If a case reveals a real wording problem in a message, adjust only the test.

## Acceptance criteria

- REQ-1367001: Each of the four points is fixed in the record or its test, or written down as not a defect with the reason; the decision itself (option C) is unchanged. Delivery: notes 2 and 4 by the edits above; notes 1 and 3 written down as not defects, with the reasons above, in this plan's progress notes and in the pull request body.
- REQ-1367002: `uv run pytest tests/docs/test_private_repo_protection_decision.py -q` passes, including one new failing-case test per rule the acceptance claim names (point 4): nine rules, each with at least one named case, 26 cases in total.
- `npx markdownlint-cli@0.38.0 docs/developer-guide/private-repo-protection-decision.md` exits 0 after the edit (pinned version, `.pre-commit-config.yaml:87-91`).
- `uv run ruff check tests/docs/test_private_repo_protection_decision.py` passes.
- The page still has the not-authorized sentence first and once, the staleness line after it, no new id token, no repository name, and `git diff` shows no change to option C, to `.markdownlint.json`, or to any `ASSUMPTION`/`UNVERIFIED` marker.

## References

- `.dev/troubleshoot/bug-private-repo-protection-decision-20261221201749/REPORT.md` (diagnosis, evidence, validation)
- `.dev/troubleshoot/bug-private-repo-protection-decision-20261221201749/candidate-fixes.md` (what was adopted and rejected, with reasons)
- `.dev/troubleshoot/bug-private-repo-protection-decision-20261221201749/impact/impact.md` (impact warning)
- `.dev/issues/1367/issue-summary.md` and `.dev/issues/1367/criteria.md` (issue text and acceptance criteria)
- `.dev/tasks/done/TASK-WF-designSpec-20261211-180026/TASK-WF-designSpec-20261211-180026.md` lines 146-170 (the nine rules and the acceptance claim of note 4)

## Pipeline Hardening

Not applicable: the defects sit in one hand-written Markdown page and the test that checks it; no runtime, generated-artifact, shared-contract or review-input boundary is crossed or changed (`hc0-boundary-scan.md`, closure verdict `not_applicable`).

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261221-205611 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261221-205611/)
- Review report: .dev/reflect/pre-remediationSourc-20261221205935/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261221-220346 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261221-220346/)
- Review report: .dev/reflect/pre-remediationSourc-20261221205935/rereview-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
