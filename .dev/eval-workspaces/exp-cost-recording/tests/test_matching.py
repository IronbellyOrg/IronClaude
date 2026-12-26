"""The task record parser and the pairing of record lines with tool calls (Task 6)."""

import builders as b
import pytest
from expcost import record, sessions

PKG = "TASK-WF-made-up-1"
REC = "/x/.dev/tasks/to-do/" + PKG + "/progress.md"
START1 = "T1: start sha=abc"
DONE1 = "T1: complete verdict=compliant ac=T1.AC1"
START2 = "T2: start sha=def"


def bash(call_id, text, path=REC):
    return b.call(call_id, "Bash", {"command": 'echo "' + text + '" >> ' + path})


def edit(call_id, old, new, path=REC):
    return b.call(call_id, "Edit", {"file_path": path, "old_string": old, "new_string": new})


def write(call_id, lines, path=REC):
    return b.call(call_id, "Write", {"file_path": path, "content": "".join(line + "\n" for line in lines)})


def session_records(steps, first=0):
    """One reply per step; a step is (call item, 'ok' | 'error' | None)."""
    records = []
    for number, (item, outcome) in enumerate(steps):
        records.append(b.reply("m-" + item["id"], at=first + 10 * number, tool_calls=[item]))
        if outcome is not None:
            records.append(b.result(item["id"], is_error=outcome == "error", at=first + 10 * number + 1))
    return records


def match(tmp_path, steps, lines, helper_steps=()):
    files = [b.write_session(tmp_path, "s", session_records(steps))]
    if helper_steps:
        files.append(b.write_helper(tmp_path, "s", "h1", session_records(helper_steps, first=1000)))
    calls = sessions.merge_calls([sessions.tool_calls(path) for path in files])
    path = b.write_record(tmp_path / PKG, lines)
    return record.match_record(record.parse_record(path), calls, PKG)


def test_parse_record_passes_over_other_lines(tmp_path):
    path = b.write_record(tmp_path / PKG, [
        "# progress of " + PKG, "PLAN: sha256=abc", START1, "", "T1: blocked verdict=missing ac=T1.AC1",
        "T1: retry n=1 step=revert", "T1: halt review=r3-1", "T1: Ruling: accepted", DONE1,
        "FINAL: pass evidence=x", "ARCHIVE: done", "see T9: start sha=abc in the text",
    ])
    assert record.parse_record(path) == [
        ("1", "start"), ("1", "blocked"), ("1", "retry"), ("1", "halt"), ("1", "ruling"), ("1", "complete"), ("", "final"),
    ]


def test_start_line_no_call_wrote_names_the_record_side(tmp_path):
    with pytest.raises(record.UnmatchedRecord) as error:
        match(tmp_path, [(bash("c1", DONE1), "ok")], [START1, DONE1])
    assert (error.value.task_id, error.value.kind, error.value.side) == ("1", "start", "record")
    assert "T1" in str(error.value) and "start" in str(error.value) and "record side" in str(error.value)


def test_sure_call_line_missing_from_record_names_the_call_side(tmp_path):
    with pytest.raises(record.UnmatchedRecord) as error:
        match(tmp_path, [(bash("c1", START1), "ok"), (bash("c2", DONE1), "ok")], [START1])
    assert (error.value.task_id, error.value.kind, error.value.side) == ("1", "complete", "call")


def test_refused_edit_then_successful_edit_gives_one_pairing(tmp_path):
    steps = [
        (bash("c1", START1), "ok"),
        (edit("c2", START1, START1 + "\n" + DONE1), "error"),
        (edit("c3", START1, START1 + "\n" + DONE1), "ok"),
    ]
    matched = match(tmp_path, steps, [START1, DONE1])
    assert [(line["task_id"], line["kind"], line["tool_use_id"]) for line in matched] == [
        ("1", "start", "c1"), ("1", "complete", "c3"),
    ]
    assert matched[1] == {
        "task_id": "1", "kind": "complete", "ts": b.ts(20), "reply_id": "m-c3", "tool_use_id": "c3", "file": "s.jsonl",
    }


def test_failed_shell_call_whose_line_is_in_the_record_is_paired(tmp_path):
    matched = match(tmp_path, [(bash("c1", START1), "error")], [START1])
    assert [line["tool_use_id"] for line in matched] == ["c1"]


def test_call_with_no_result_is_unsure_and_paired(tmp_path):
    matched = match(tmp_path, [(bash("c1", START1), None)], [START1])
    assert [line["tool_use_id"] for line in matched] == ["c1"]


def test_unsure_call_followed_by_a_sure_call_is_left_unused(tmp_path):
    matched = match(tmp_path, [(bash("c1", START1), "error"), (bash("c2", START1), "ok")], [START1])
    assert [line["tool_use_id"] for line in matched] == ["c2"]


def test_whole_file_write_contributes_its_new_line_only(tmp_path):
    steps = [
        (bash("c1", START1), "ok"),
        (bash("c2", DONE1), "ok"),
        (write("c3", [START1, DONE1, START2]), "ok"),
    ]
    matched = match(tmp_path, steps, [START1, DONE1, START2])
    assert [line["tool_use_id"] for line in matched] == ["c1", "c2", "c3"]


def test_whole_file_write_after_an_unknown_path_append_contributes_its_new_line_only(tmp_path):
    """Review of pull request 1942: a line appended through a path the reader cannot resolve is not new in a later Write."""
    steps = [(bash("c1", START1, path="$PKG/progress.md"), "ok"), (write("c2", [START1, DONE1]), "ok")]
    matched = match(tmp_path, steps, [START1, DONE1])
    assert [line["tool_use_id"] for line in matched] == ["c1", "c2"]


def test_unknown_path_calls_are_paired_like_others(tmp_path):
    steps = [(bash("c1", START1, path="$PKG/progress.md"), "ok")]
    calls = sessions.tool_calls(b.write_session(tmp_path, "s", session_records(steps)))
    assert calls[0]["record_path"] == sessions.UNKNOWN
    assert [line["tool_use_id"] for line in match(tmp_path, steps, [START1])] == ["c1"]


def test_unknown_path_calls_of_two_packages_raise(tmp_path):
    steps = [
        (bash("c1", START1, path="$PKG/progress.md"), "ok"),
        (bash("c2", START1, path="$OTHER/progress.md"), "ok"),
    ]
    with pytest.raises(record.UnmatchedRecord) as error:
        match(tmp_path, steps, [START1])
    assert error.value.side == "call"


def test_call_for_another_packages_record_is_ignored(tmp_path):
    steps = [
        (bash("c1", START1), "ok"),
        (bash("c2", START1, path="/x/.dev/tasks/to-do/TASK-WF-other-2/progress.md"), "ok"),
        (bash("c3", START2, path="/x/.dev/tasks/to-do/other-" + PKG + "/progress.md"), "ok"),
    ]
    assert [line["tool_use_id"] for line in match(tmp_path, steps, [START1])] == ["c1"]


def test_line_written_inside_a_helper_file_is_matched(tmp_path):
    matched = match(tmp_path, [(bash("c1", START1), "ok")], [START1, DONE1], helper_steps=[(bash("c2", DONE1), "ok")])
    assert [(line["tool_use_id"], line["file"]) for line in matched] == [("c1", "s.jsonl"), ("c2", "agent-h1.jsonl")]


def test_call_that_removes_a_line_raises(tmp_path):
    steps = [(bash("c1", START1), "ok"), (edit("c2", START1, DONE1), "ok")]
    with pytest.raises(record.UnmatchedRecord) as error:
        match(tmp_path, steps, [DONE1])
    assert "record line removed" in str(error.value)


def test_refused_edit_that_removes_a_line_does_not_raise(tmp_path):
    steps = [(bash("c1", START1), "ok"), (edit("c2", START1, DONE1), "error")]
    assert [line["tool_use_id"] for line in match(tmp_path, steps, [START1])] == ["c1"]


def test_error_message_holds_no_text(tmp_path):
    with pytest.raises(record.UnmatchedRecord) as error:
        match(tmp_path, [], [START1])
    assert b.MARKER not in str(error.value)
