model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T6.AC1 | The reader file uses the "timeline failed" flag only for Block 3 (attempt-2.diff:346). Block 1 prints T with no remark (attempt-2.diff:333). Block 4 has a remark only for the list of all pull requests (attempt-2.diff:348-353), then may say none was found (attempt-2.diff:357). The repair also added a new way to fail the timeline (attempt-2.diff:72-74), so the loss became easier to reach (review-2.md:12). | Compute the flag once in `reader_case` and state it in Blocks 1, 3 and 4. Add one test covering five ways a timeline read fails. |
| T6.AC2 | Not missed: met (review-2.md:6). | Restore unchanged (attempt-2.diff:125-169, attempt-2.diff:708-735). |
| T6.AC3 | Not missed: met (review-2.md:7). | Restore unchanged (attempt-2.diff:172-220, attempt-2.diff:738-777). The new sentences hold no date after the cutoff and no pull request number. |
| T6.AC4 | Not missed: met (review-2.md:8). | Restore unchanged (attempt-2.diff:386-405, attempt-2.diff:780-797). |
| T6.AC5 | Not missed: met (review-2.md:9). | Restore unchanged (attempt-2.diff:396-405, attempt-2.diff:800-813). |
| T6.AC6 | Not missed: met (review-2.md:10). | No change. `derive` still reads saved files only. |
| T6.AC7 | Not missed: met (review-2.md:11). | Make both logs again, in the order of steps 1 to 5, because both delivery files are reverted. |

differs-by: A failed timeline read is treated as a fact about the whole reader case file, computed once and stated in every block built from the timeline (1, 3 and 4). Earlier attempts marked a failed read only in the block that prints that read.

steps:
1. Work from `/home/coder/workspaces/worktrees/IronClaude/issue-1673`. The saved diff is `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/artifacts/retries/T6/attempt-2.diff`, called DIFF below. Restore the tests first, exactly as in attempt-2.diff:556-898:
   - Run `git apply --check --include='.dev/eval-workspaces/exp-claim-preflight/test_collect.py' DIFF`.
   - Run the same command without `--check`.
   - Do not restore `collect.py` yet.

2. Append this test at the end of `test_collect.py`, after two blank lines:

```python
def test_t6_a_failed_timeline_read_is_said_in_every_block_built_from_it(tmp_path):
    t_note = (
        "The timeline read counts as failed, so T above is the creation time of the claim"
        " comment. An earlier assignment of the claimer may be missing."
    )
    pull_note = (
        "The timeline read counts as failed. A pull request found only by a mention in the"
        " timeline may be absent below."
    )
    late = "2026-12-02T00:00:00Z"
    for name, extra in (
        ("read", None),  # the read itself failed
        ("body", ev("commented", late)),
        ("date", {"event": "commented", "body": "kept words"}),
        ("bad-date", ev("commented", "yesterday", body="kept words")),
        ("repo", xref(late, 77, named=False)),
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
        assert "kept words" not in text, name
        b = blocks(text)
        one = b[1].splitlines()
        at = one.index("Claim moment T of this claim: 2026-12-01T10:00:00Z")
        assert one[at + 1] == t_note, name
        three = b[3].splitlines()[0]
        if extra is None:
            assert three == "This read is missing."
        else:
            assert three == (
                "This read counts as failed: an event may be incomplete or absent below."
            ), name
        # 77 is known only from a mention, 78 also from its branch name
        assert b[4].splitlines()[0] == pull_note, name
        assert "Pull request #77" not in b[4] and "Pull request #78" in b[4], name
        # the other case was read well and says nothing of the kind
        assert "counts as failed" not in case_text(out, 13), name
    # with no pull request left, Block 4 does not claim that there is none
    w = basic_world()
    w.pulls, w.related = [], []
    w.fail = {"timeline-12"}
    out, code = read_cases(tmp_path, w, name="none")
    assert code == 0
    assert blocks(case_text(out, 12))[4].splitlines() == [
        pull_note, "", "No related pull request was found in the saved reads.",
    ]
    # a good read carries no such remark, and T is the assignment time
    out, code = read_cases(tmp_path, basic_world(), name="good")
    assert code == 0
    text = case_text(out, 12)
    assert "counts as failed" not in text
    assert "Claim moment T of this claim: 2026-12-01T09:55:00Z" in text
    assert "Pull request #77" in blocks(text)[4]
```

3. Run `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q` while `collect.py` is still at the task's start. Save the output as `t6-red.log` in the package's `artifacts` folder, replacing the old one. The Task 6 tests must fail and the tests of Tasks 1 to 5 must pass.

4. Restore the `collect.py` part, exactly as in attempt-2.diff:1-555:
   - Use the same two `git apply` commands with `--include='.dev/eval-workspaces/exp-claim-preflight/collect.py'`.
   - Run the new test alone once. It must fail on the missing Block 1 sentence, which proves that it catches the finding. Do not save this run as a log.
   - Then make only these edits in `collect.py`:

   a. In `_event`, for a comment, replace the line `need("at")` (attempt-2.diff:73) with the line below. A comment date that cannot be read then also fails the timeline instead of dropping the comment silently.

```python
        parse_time(fields["at"])
```

   b. In `_timeline_block`, replace the sentence at attempt-2.diff:252 with:

```python
        lines.append("This read counts as failed: an event may be incomplete or absent below.")
```

   c. In `reader_case`, replace the lines at attempt-2.diff:331-338 with:

```python
    # T, the timeline block and the mentions all come from this one read
    timeline_failed = "timeline" in case["read_failed"]
    lines = [DATA_LINE, "", "## Block 1: the claim"]
    lines.append("Claim moment T of this claim: %s" % case["t"])
    if timeline_failed:
        lines.append(
            "The timeline read counts as failed, so T above is the creation time of the claim"
            " comment. An earlier assignment of the claimer may be missing."
        )
    lines += [
        "Rule for T: %s" % texts["rule"],
        "Claimer: %s" % case["claimer"],
        "",
        "## Block 2: the issue title and body",
    ]
```

   d. In `reader_case`, replace the line at attempt-2.diff:346 with:

```python
    lines += _timeline_block(timeline, timeline_failed, cutoff)
```

   e. In `reader_case`, directly after the `if not list_ok:` block (attempt-2.diff:348-353) and before `shown = [`, add:

```python
    if timeline_failed:
        lines += [
            "The timeline read counts as failed. A pull request found only by a mention in the"
            " timeline may be absent below.",
            "",
        ]
```

   f. In `reader_case`, replace the line at attempt-2.diff:357 with:

```python
    lines += shown or ["No related pull request was found in the saved reads.", ""]
```

5. Run `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q` and save the output as `t6-green.log` in the same `artifacts` folder. Expect 237 passed: the 236 of attempt 2 (extras-2.log:5) plus the new test. Then run `uv run ruff check .dev/eval-workspaces/exp-claim-preflight/collect.py .dev/eval-workspaces/exp-claim-preflight/test_collect.py`, which must exit 0.

6. Confirm that the three earlier findings stay resolved. These restored parts must be present and their tests must pass:
   - the query that asks a claimed pull request for its title and body (attempt-2.diff:20, test at attempt-2.diff:816-836);
   - the open periods in Block 4 (attempt-2.diff:305-308, test at attempt-2.diff:839-866);
   - the comment without its date or words (attempt-2.diff:255-264, test at attempt-2.diff:869-898).

7. Leave `plan-faults.md` in the package's `artifacts` folder as it is. It was not reverted and already holds the two Task 6 entries, on the branch-name limit and on the date of an `integration` commit. Only confirm that both are there. Do not edit `plan.md`.

8. Keep these limits:
   - Do not change `_case`, the fields of `cases.jsonl` or `prs.jsonl`, or any function name or signature.
   - Do not rebuild T or the mentions from the readable part of a failed timeline. The frozen plan removes such a case from the set (.dev/eval-workspaces/exp-claim-preflight/plan.md:112), so the reader file only has to say what may be missing.
   - Not checked by this adviser: nothing was run, and whether real GitHub replies ever lack these fields is left to part 03.
