model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T6.AC1 | A failed timeline read is told only inside Block 3 (attempt-2.diff:251-252). Block 1 prints T with no caveat (attempt-2.diff:332-335). Block 4 has a caveat only for the list of all pull requests (attempt-2.diff:347-353), then prints what is left (attempt-2.diff:357). So T moves and pull request 77 vanishes without a word (review-2.md:12). | One table of fixed sentences says what a failed timeline read does to Blocks 1, 3 and 4. Each block prints its own sentence. One new test covers five ways the timeline can fail. |
| T6.AC2 | Not missed: met (review-2.md:6). | Restore attempt-2.diff:125-169 and the test at attempt-2.diff:708-735 unchanged. |
| T6.AC3 | Not missed: met (review-2.md:7). | Restore attempt-2.diff:172-220 and the test at attempt-2.diff:738-777 unchanged. The new Block 3 code keeps the same cutoff rule. |
| T6.AC4 | Not missed: met (review-2.md:8). | Restore attempt-2.diff:386-405 and the test at attempt-2.diff:780-797 unchanged. |
| T6.AC5 | Not missed: met (review-2.md:9). | Restore attempt-2.diff:396-405 and the test at attempt-2.diff:800-813 unchanged. |
| T6.AC6 | Not missed: met (review-2.md:10). | No change. |
| T6.AC7 | Not missed: met (review-2.md:11), with a passing run at extras-2.log:5. | Record both logs again, because the code is written again: steps 3 and 6. |

differs-by: A failed timeline read is treated as a fact about the whole case, held in one table and stated in every block that rests on the timeline (1, 3 and 4). Every earlier attempt reported a failed read only in the block that displays that read.

steps:

1. Work from the checkout root `/home/coder/workspaces/worktrees/IronClaude/issue-1673`. Both delivery files are at the task's start. Below, `DIFF` means `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/artifacts/retries/T6/attempt-2.diff`. Restore only the tests first, which are attempt-2.diff:556-898, unchanged: `sed -n '556,898p' DIFF | git apply -`. Do not edit any restored test.

2. Append this test at the end of `test_collect.py`, after two blank lines:

```python
def test_t6_a_failed_timeline_is_named_in_every_block_that_rests_on_it(tmp_path):
    note_1 = (
        "The timeline read of this issue counts as failed, so T above is only the creation"
        " time of the claim comment. An assignment before it, if there was one, was not used."
    )
    note_4 = (
        "The timeline read of this issue counts as failed. A pull request found only by a"
        " mention in the timeline may be absent below."
    )
    # a sound timeline: T is the assignment, #77 is shown, no block speaks of a failure
    out, code = read_cases(tmp_path, basic_world(), name="sound")
    assert code == 0
    sound = case_text(out, 12)
    assert "Claim moment T of this claim: 2026-12-01T09:55:00Z" in sound
    assert "Pull request #77" in blocks(sound)[4]
    assert "counts as failed" not in sound

    at = "2026-12-02T00:00:00Z"
    wordless = ev("commented", at, actor={"login": "ann"})
    undated = ev("commented", "yesterday", body="undated words", actor={"login": "ann"})
    dateless = assigned(at, "ann")
    del dateless["created_at"]
    unnamed = xref(at, 90, named=False)
    failed_3 = "This read counts as failed: an event may be incomplete or absent below."
    missing = "This read is missing."
    for name, extra, shown in (
        ("read", None, [missing]),
        ("words", wordless, [failed_3, "    The words of this comment: " + missing]),
        ("date", undated, [failed_3, "- A comment without a date: " + missing]),
        ("event", dateless, [failed_3, "- An event without a date (assigned): " + missing]),
        ("mention", unnamed, [failed_3]),
    ):
        w = basic_world()
        if extra is None:
            w.fail = {"timeline-12"}
        else:
            w.timelines[12].append(extra)
        out, code = read_cases(tmp_path, w, name=name)
        assert code == 0, name
        case = by(lines(out / "cases.jsonl"), "issue")[12]
        assert "timeline" in case["read_failed"], name
        assert case["t_source"] == "comment", name
        text = case_text(out, 12)
        b = blocks(text)
        one = b[1].splitlines()
        assert one[0] == "Claim moment T of this claim: 2026-12-01T10:00:00Z", name
        assert one[1] == note_1, name
        assert "Claimer: bot" in one, name
        for line in shown:
            assert line in b[3].splitlines(), name
        assert note_4 in b[4].splitlines(), name
        assert "Pull request #77" not in b[4], name
        assert "Pull request #78" in b[4], name  # still found by its branch name
        assert "undated words" not in text, name
        # the other case has a sound timeline and says nothing of a failure
        assert "counts as failed" not in case_text(out, 13), name
```

3. Run `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q` while `collect.py` is still at the task's start. Save the whole output as `artifacts/t6-red.log` in the package folder, replacing the old log. The tests whose names start with `test_t6_` must fail, and the tests of Tasks 1 to 5 must pass.

4. Restore the code, which is attempt-2.diff:1-555, unchanged: `sed -n '1,555p' DIFF | git apply -`. This keeps the three resolved findings resolved: the wider query at attempt-2.diff:20, the open periods at attempt-2.diff:305-308, and the failed read for an incomplete comment at attempt-2.diff:72-74.

5. Make these four edits in `collect.py`. No function name or signature changes.

   a. In `_event`, replace the three lines restored from attempt-2.diff:72-74 with the lines below. A comment whose date cannot be parsed then also counts as a failed read, instead of being dropped silently.

```python
    if kind == "commented":
        parse_time(fields["at"])
        need("body")
```

   b. Directly after the line `MISSING = "This read is missing."` (attempt-2.diff:116), add:

```python
# A failed timeline read changes every block that rests on the timeline, so each one says so.
_TIMELINE_FAILED = {
    1: "The timeline read of this issue counts as failed, so T above is only the creation"
    " time of the claim comment. An assignment before it, if there was one, was not used.",
    3: "This read counts as failed: an event may be incomplete or absent below.",
    4: "The timeline read of this issue counts as failed. A pull request found only by a"
    " mention in the timeline may be absent below.",
}
```

   c. Replace the whole function `_timeline_block` (attempt-2.diff:247-265) with:

```python
def _timeline_block(read, failed, cutoff):
    if not _ok(read):
        return [MISSING]
    lines = [_TIMELINE_FAILED[3]] if failed else []
    last = parse_time(cutoff)
    for shown in map(_event_fields, read["items"]):
        comment = shown["kind"] == "commented"
        try:
            moment = parse_time(shown["at"])
        except ReplyFieldMissing:
            # its date is unknown, so its words are not shown
            if comment:
                lines.append("- A comment without a date: %s" % MISSING)
            elif shown["kind"] in _USED_KINDS:
                lines.append("- An event without a date (%s): %s" % (shown["kind"], MISSING))
            continue
        if moment > last:
            continue
        lines.append(_event_line(shown))
        if comment and shown["body"] is None:
            lines.append("    The words of this comment: %s" % MISSING)
        elif comment:
            lines.extend(_quoted(shown["body"]))
    return lines or ["No event at or before the cutoff."]
```

   d. In `reader_case`, replace the lines restored from attempt-2.diff:329-353 with the lines below. Everything from `shown = [` (attempt-2.diff:354) onward stays as restored.

```python
    number = case["issue"]
    raw = Path(raw)
    failed = "timeline" in case["read_failed"]
    lines = [DATA_LINE, "", "## Block 1: the claim"]
    lines += ["Claim moment T of this claim: %s" % case["t"]]
    if failed:
        lines += [_TIMELINE_FAILED[1]]
    lines += [
        "Rule for T: %s" % texts["rule"],
        "Claimer: %s" % case["claimer"],
        "",
        "## Block 2: the issue title and body",
    ]
    if issue_text is None:
        lines += ["Issue #%d: %s" % (number, MISSING)]
    else:
        lines += ["Issue #%d" % number, "Title:"] + _quoted(issue_text[0])
        lines += ["Body:"] + _quoted(issue_text[1])
    lines += ["", "## Block 3: the timeline with comments and dates"]
    timeline = load_read(raw, "issue-%d-timeline" % number)
    lines += _timeline_block(timeline, failed, cutoff)
    lines += ["", "## Block 4: each related pull request"]
    if failed:
        lines += [_TIMELINE_FAILED[4], ""]
    if not list_ok:
        lines += [
            "The list of all pull requests: %s A pull request found only by its"
            " branch name may be absent below." % MISSING,
            "",
        ]
```

   Do not rebuild T or the mentions from the readable part of a failed timeline. `cases.jsonl` and `prs.jsonl` must keep treating the whole read as failed. An incomplete timeline removes the case from the set (.dev/eval-workspaces/exp-claim-preflight/plan.md:115), so the fix is to tell the reader, not to guess.

6. Run `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q` and save the whole output as `artifacts/t6-green.log` in the package folder, replacing the old log. Every test must pass: the earlier 236 (extras-2.log:5) plus the new one. Then run `uv run ruff check .dev/eval-workspaces/exp-claim-preflight/collect.py .dev/eval-workspaces/exp-claim-preflight/test_collect.py`, which must exit 0.

7. Leave `artifacts/plan-faults.md` as it is. It was not reverted and already holds both Task 6 entries (the branch name limit and the commit date), so do not add them again. Change no other file, and never edit the frozen plan.
