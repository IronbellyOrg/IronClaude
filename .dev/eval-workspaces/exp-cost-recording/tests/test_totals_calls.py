"""Tests for running totals, tool calls with results, record writes and client starts."""

import json

import builders as b
import pytest
from expcost import sessions

SHA = "0" * 40


def one_call(tmp_path, tool, tool_input, cwd="/x", result="ok"):
    """Build a session with one tool call and return its call mapping."""
    records = [b.reply("r1", at=1, cwd=cwd, tool_calls=[b.call("tu1", tool, tool_input)])]
    if result != "none":
        records.append(b.result("tu1", is_error=(result == "error"), at=2))
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
    assert len(calls) == 1
    return calls[0]


def bash(tmp_path, command, **kwargs):
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)


def test_two_running_totals_in_file_order(tmp_path):
    path = b.write_session(tmp_path, "s1", [
        b.reply("r1"),
        b.total({"model-a": (1, 2, 3, 4)}),
        b.other("mode"),
        b.total({"model-a": (5, 6, 7, 8), "model-b": (9, 10, 11, 12)}),
    ])
    assert sessions.running_totals(path) == [
        {"line": 2, "by_model": {"model-a": {"tokens_in": 1, "tokens_cache_read": 2, "tokens_cache_write": 3, "tokens_out": 4}}},
        {"line": 4, "by_model": {
            "model-a": {"tokens_in": 5, "tokens_cache_read": 6, "tokens_cache_write": 7, "tokens_out": 8},
            "model-b": {"tokens_in": 9, "tokens_cache_read": 10, "tokens_cache_write": 11, "tokens_out": 12},
        }},
    ]


def test_running_total_without_model_usage_raises(tmp_path):
    path = b.write_session(tmp_path, "s1", [b.reply("r1"), {"type": "cost-state"}])
    with pytest.raises(sessions.UsageError, match=r"s1\.jsonl:2"):
        sessions.running_totals(path)


def test_call_fields(tmp_path):
    call = bash(tmp_path, "ls /x")
    assert call == {
        "ts": b.ts(1), "reply_id": "r1", "tool": "Bash", "tool_use_id": "tu1", "file": "s1.jsonl",
        "result": "ok", "helper_id": None, "record_path": None, "record_lines": [],
        "whole_file": False, "removes_lines": False, "starts_client": False,
    }


def test_bash_write_through_a_variable(tmp_path):
    call = bash(tmp_path, f'PK=/x/pkg-a; echo "T1: start sha={SHA}" >> $PK/progress.md')
    assert call["record_lines"] == [("1", "start")]
    assert call["record_path"] == "/x/pkg-a/progress.md"


@pytest.mark.parametrize("command", [
    f'PK="/x/pkg-a"; echo "T1: start sha={SHA}" >> "${{PK}}/progress.md"',
    f"echo 'T1: start sha={SHA}' >> pkg-a/progress.md",
    f"PK=pkg-a; echo 'T1: start sha={SHA}' | tee -a $PK/progress.md",
    f"printf 'T1: start sha={SHA}\\n' > /x/pkg-a/progress.md",
    f"cat >> /x/pkg-a/progress.md <<'EOF'\nT1: start sha={SHA}\nEOF",
])
def test_bash_write_forms_resolve_to_the_same_path(tmp_path, command):
    call = bash(tmp_path, command, cwd="/x")
    assert call["record_lines"] == [("1", "start")]
    assert call["record_path"] == "/x/pkg-a/progress.md"


@pytest.mark.parametrize("command", [
    f'echo "T1: start sha={SHA}" >> $PK/progress.md',
    f'PK=$(pwd)/pkg-a; echo "T1: start sha={SHA}" >> $PK/progress.md',
    f'PK=`pwd`/pkg-a; echo "T1: start sha={SHA}" >> $PK/progress.md',
    f'PK=$ROOT/pkg-a; echo "T1: start sha={SHA}" >> $PK/progress.md',
    f'cd /y && echo "T1: start sha={SHA}" >> pkg-a/progress.md',
    f'echo "T1: start sha={SHA}" >> ~/pkg-a/progress.md',
])
def test_bash_write_that_cannot_be_resolved_is_unknown(tmp_path, command):
    call = bash(tmp_path, command)
    assert call["record_lines"] == [("1", "start")]
    assert call["record_path"] == "unknown"


@pytest.mark.parametrize("command", [
    f'S=pkg-a; P=/x/$S; echo "T1: start sha={SHA}" >> $P/progress.md',
    f'slug=pkg-a; echo "T1: start sha={SHA}" >> /x/$slug/progress.md',
    f'S=pkg-a; P="${{S}}"; echo "T1: start sha={SHA}" >> "$P"/progress.md',
    f'slug=pkg-a; pkg=/x/$slug; echo "T1: start sha={SHA}" >> $pkg/progress.md; echo x > $pkg/other.txt',
])
def test_variable_set_from_a_variable_or_inside_the_target_resolves(tmp_path, command):
    """Found on real packages (Task 10): a value that names an earlier variable, and a variable inside the target."""
    call = bash(tmp_path, command, cwd="/x")
    assert call["record_lines"] == [("1", "start")]
    assert call["record_path"] == "/x/pkg-a/progress.md"


@pytest.mark.parametrize("command", [
    f'S=pkg-a; P=/x/$S; S=pkg-b; echo "T1: start sha={SHA}" >> $P/progress.md',
    f'P=/x; P=$P/pkg-a; echo "T1: start sha={SHA}" >> $P/progress.md',
])
def test_a_variable_keeps_the_value_it_had_when_another_was_set_from_it(tmp_path, command):
    """Review of pull request 1942: a value names the variables as they stood before its own assignment."""
    assert bash(tmp_path, command, cwd="/x")["record_path"] == "/x/pkg-a/progress.md"


@pytest.mark.parametrize("command", [
    f'P=$P/pkg-a; echo "T1: start sha={SHA}" >> $P/progress.md',
    f'S=$(basename x); P=/x/$S; echo "T1: start sha={SHA}" >> $P/progress.md',
    f'echo "T1: start sha={SHA}" >> /x/$slug/progress.md',
])
def test_variable_chain_that_does_not_end_in_a_literal_is_unknown(tmp_path, command):
    assert bash(tmp_path, command)["record_path"] == "unknown"


def test_cd_before_an_absolute_target_still_resolves(tmp_path):
    call = bash(tmp_path, f'cd /y && echo "T1: start sha={SHA}" >> /x/pkg-a/progress.md')
    assert call["record_path"] == "/x/pkg-a/progress.md"


def test_one_call_writes_two_lines_in_order(tmp_path):
    command = f'echo "T1: complete verdict=compliant ac=T1.AC1\nT2: start sha={SHA}" >> /x/pkg-a/progress.md'
    assert bash(tmp_path, command)["record_lines"] == [("1", "complete"), ("2", "start")]


def test_every_record_line_kind_is_found():
    text = "\n".join([
        f"T1: start sha={SHA}", "T1: blocked verdict=missing ac=T1.AC1", "T1: retry n=3 step=open checkpoint=x tier=y",
        "T1: halt review=2 reason=budget", "T1: Ruling: a — b — c", "T1.2-b: complete verdict=compliant ac=T1.AC1",
        "FINAL: pass evidence=x state=y", "FINAL: issues evidence=x state=y",
        "PLAN: sha256=x", "ARCHIVE: start id=x token=y", "xT9: start sha=x", "AT9: start sha=x", "T9: started", "T1: Ruling:x",
    ])
    assert sessions.record_lines(text) == [
        ("1", "start"), ("1", "blocked"), ("1", "retry"), ("1", "halt"), ("1", "ruling"), ("1.2-b", "complete"),
        ("", "final"), ("", "final"),
    ]


@pytest.mark.parametrize("command", [
    "grep 'T1: start sha=' /x/pkg-a/progress.md",
    "cat /x/pkg-a/progress.md",
    "tail -3 /x/pkg-a/progress.md > /tmp/out.txt",
    "echo 'T1: start sha=x' >> /x/pkg-a/notes.md",
])
def test_bash_read_or_other_file_writes_nothing(tmp_path, command):
    call = bash(tmp_path, command)
    assert call["record_lines"] == []
    assert call["record_path"] is None


def test_edit_reports_only_new_lines(tmp_path):
    old = f"T1: start sha={SHA}\n"
    call = one_call(tmp_path, "Edit", {
        "file_path": "/x/pkg-a/progress.md", "old_string": old, "new_string": old + "T1: complete verdict=compliant\n",
    })
    assert call["record_lines"] == [("1", "complete")]
    assert call["record_path"] == "/x/pkg-a/progress.md"
    assert call["removes_lines"] is False
    assert call["whole_file"] is False


def test_edit_that_drops_a_record_line_is_flagged(tmp_path):
    call = one_call(tmp_path, "Edit", {
        "file_path": "pkg-a/progress.md", "old_string": f"T1: start sha={SHA}\nT1: blocked verdict=missing\n",
        "new_string": f"T1: start sha={SHA}\n",
    })
    assert call["removes_lines"] is True
    assert call["record_lines"] == []
    assert call["record_path"] == "/x/pkg-a/progress.md"


def test_edit_of_another_file_writes_nothing(tmp_path):
    call = one_call(tmp_path, "Edit", {
        "file_path": "/x/pkg-a/my-progress.md", "old_string": "", "new_string": f"T1: start sha={SHA}\n",
    })
    assert (call["record_path"], call["record_lines"]) == (None, [])


def test_write_lists_every_line_and_is_whole_file(tmp_path):
    content = f"# header\nPLAN: sha256=x\nT1: start sha={SHA}\nT1: complete verdict=compliant\n"
    call = one_call(tmp_path, "Write", {"file_path": "/x/pkg-a/progress.md", "content": content})
    assert call["whole_file"] is True
    assert call["record_lines"] == [("1", "start"), ("1", "complete")]
    assert call["record_path"] == "/x/pkg-a/progress.md"


def test_results_error_none_and_helper_id(tmp_path):
    assert bash(tmp_path / "a", "ls", result="error")["result"] == "error"
    assert bash(tmp_path / "b", "ls", result="none")["result"] == "none"
    path = b.write_session(tmp_path, "s3", [b.reply("r1", tool_calls=[b.agent("tu1")]), b.result("tu1", helper_id="h1")])
    assert sessions.tool_calls(path)[0]["helper_id"] == "h1"


def test_request_copy_is_never_a_call(tmp_path):
    item = b.call("tu1", "Bash", {"command": "ls"})
    path = b.write_session(tmp_path, "s1", [b.reply("r1", tool_calls=[item]), b.request_copy([item]), b.result("tu1")])
    assert [call["tool_use_id"] for call in sessions.tool_calls(path)] == ["tu1"]


def test_merge_calls_keeps_one_copy_with_a_result(tmp_path):
    item = b.call("tu1", "Bash", {"command": "ls"})
    without = sessions.tool_calls(b.write_session(tmp_path, "s1", [b.reply("r1", tool_calls=[item])]))
    with_result = sessions.tool_calls(b.write_session(tmp_path, "s2", [b.reply("r1", tool_calls=[item]), b.result("tu1")]))
    for lists in ([without, with_result], [with_result, without]):
        merged = sessions.merge_calls(lists)
        assert [(call["tool_use_id"], call["result"], call["file"]) for call in merged] == [("tu1", "ok", "s2.jsonl")]
    assert sessions.merge_calls([without, without])[0]["file"] == "s1.jsonl"


@pytest.mark.parametrize("command", [
    "claude -p 'do it'",
    "cd /x && claude --model m --print < in.txt",
    "codex exec 'do it'",
    "superclaude reflect run",
    "uv run superclaude review decide eval run --suite x",
    "curl -s https://host.example/v1/messages -d @body.json",
    "curl http://localhost:4000/v1/chat/completions",
    "ls; curl http://localhost:4000/v1/responses",
])
def test_client_start_is_detected(tmp_path, command):
    assert bash(tmp_path, command)["starts_client"] is True


@pytest.mark.parametrize("command", [
    "claude --version",
    "claude mcp list",
    "superclaude evidence capture --kind pytest --out X --owner Y -- uv run pytest",
    "cat /home/x/.claude/settings.json -p",
    "ls claude/ -p",
    "codex --version; echo exec",
    "curl https://host.example/v1/models",
    "uv run pytest -p no:cacheprovider",
])
def test_harmless_command_is_not_a_client_start(tmp_path, command):
    assert bash(tmp_path, command)["starts_client"] is False


def test_only_bash_starts_a_client(tmp_path):
    call = one_call(tmp_path, "Write", {"file_path": "/x/run.sh", "content": "claude -p x"})
    assert call["starts_client"] is False


def test_no_returned_value_holds_the_marker(tmp_path):
    item = b.call("tu1", "Bash", {"command": f"echo {b.MARKER} 'T1: start sha={SHA}' >> /x/{b.MARKER}/progress.md", "description": b.MARKER})
    edit = b.call("tu2", "Edit", {"file_path": "/x/pkg-a/progress.md", "old_string": b.MARKER, "new_string": b.MARKER})
    path = b.write_session(tmp_path, "s1", [
        b.reply("r1", tool_calls=[item, edit, b.agent("tu3")]), b.result("tu1"), b.result("tu2", is_error=True),
        b.result("tu3", helper_id="h1"), b.request_copy([item]), b.total({"model-a": (1, 1, 1, 1)}),
    ])
    calls = sessions.tool_calls(path)
    dumped = json.dumps([{**call, "record_path": None} for call in calls]) + json.dumps(sessions.running_totals(path))
    assert b.MARKER not in dumped
    assert len(calls) == 3


def after_write(tmp_path, file_path, content, command, edit=None, cwd="/x"):
    """A session that writes a file with the Write tool, optionally edits it, then runs a shell command; the last call."""
    first = [b.call("tu1", "Write", {"file_path": file_path, "content": content})]
    if edit:
        first.append(b.call("tu3", "Edit", {"file_path": file_path, "old_string": edit[0], "new_string": edit[1]}))
    records = [
        b.reply("r1", at=1, cwd=cwd, tool_calls=first), b.result("tu1", at=2),
        b.reply("r2", at=3, cwd=cwd, tool_calls=[b.call("tu2", "Bash", {"command": command, "description": b.MARKER})]),
        b.result("tu2", at=4),
    ]
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
    assert calls[0]["record_path"] is None and calls[0]["record_lines"] == []
    return calls[-1]


@pytest.mark.parametrize("file_path, content, command, path", [
    ("/tmp/t1.line", f"T1: start sha={SHA}\n", "cat /tmp/t1.line >> /x/pkg-a/progress.md", "/x/pkg-a/progress.md"),
    ("/tmp/w.sh", f'echo "T1: start sha={SHA}" >> /x/pkg-a/progress.md\n', "bash /tmp/w.sh", "/x/pkg-a/progress.md"),
    ("/tmp/w.sh", f'P=pkg-a\necho "T1: start sha={SHA}" >> $P/progress.md\n', "bash /tmp/w.sh", "/x/pkg-a/progress.md"),
    ("/x/tools/w.sh", f'echo "T1: start sha={SHA}" >> /x/pkg-a/progress.md\n', "bash tools/w.sh", "/x/pkg-a/progress.md"),
    ("/tmp/w.sh", f'cd /y\necho "T1: start sha={SHA}" >> pkg-a/progress.md\n', "bash /tmp/w.sh", "unknown"),
    ("/tmp/w.sh", f'echo "T1: start sha={SHA}" >> "$1/progress.md"\n', "bash /tmp/w.sh /x/pkg-a", "unknown"),
])
def test_record_line_in_a_file_the_session_wrote_counts_for_the_shell_call_that_names_it(tmp_path, file_path, content, command, path):
    """Found on real packages (Task 10): the line or the whole write sits in a file written first, then appended or run."""
    call = after_write(tmp_path, file_path, content, command)
    assert call["record_lines"] == [("1", "start")]
    assert call["record_path"] == path


def test_a_written_file_the_command_does_not_name_adds_nothing(tmp_path):
    call = after_write(tmp_path, "/tmp/w.sh", f'echo "T1: start sha={SHA}" >> /x/pkg-a/progress.md\n', "bash /tmp/other.sh")
    assert call["record_path"] is None and call["record_lines"] == []


def test_a_line_a_script_builds_from_its_arguments_is_not_found(tmp_path):
    """The shape of the real helper scripts that rejected four packages in Task 10: the id and the line come from arguments."""
    call = after_write(tmp_path, "/tmp/q0.sh", 'echo "T$1: start sha=$2" >> /x/pkg-a/progress.md\n', f"bash /tmp/q0.sh 1 {SHA}")
    assert call["record_path"] == "/x/pkg-a/progress.md"
    assert call["record_lines"] == []


def test_an_edit_of_a_written_file_is_followed(tmp_path):
    call = after_write(tmp_path, "/tmp/w.sh", f'echo "T1: start sha={SHA}" >> /x/pkg-a/progress.md\n', "bash /tmp/w.sh",
                       edit=("T1: start sha=", "T2: start sha="))
    assert call["record_lines"] == [("2", "start")]


def test_a_script_that_starts_a_client_is_still_not_detected(tmp_path):
    call = after_write(tmp_path, "/tmp/w.sh", "claude -p hello\n", "bash /tmp/w.sh")
    assert call["starts_client"] is False


SCRIPT = "/tmp/w.sh"


def _edit(call_id, old, new):
    return b.call(call_id, "Edit", {"file_path": SCRIPT, "old_string": old, "new_string": new})


@pytest.mark.parametrize("edits, refused, lines", [
    ([_edit("e1", "T1:", "T2:")], {"e1"}, [("1", "start")]),
    ([_edit("e1", "T1:", "T2:"), _edit("e2", "T1:", "T3:")], {"e1"}, [("3", "start")]),
    ([_edit("e1", "T1:", "T2:")], {"w1"}, []),
    ([], {"w1"}, []),
])
def test_a_refused_write_or_edit_of_a_written_file_is_not_applied(tmp_path, edits, refused, lines):
    """Review of pull request 1942: a file change with an error result changed nothing; every result here comes after all calls."""
    ids = ["w1", *(item["id"] for item in edits)]
    content = f'echo "T1: start sha={SHA}" >> /x/pkg-a/progress.md\n'
    records = [
        b.reply("r1", at=1, tool_calls=[b.call("w1", "Write", {"file_path": SCRIPT, "content": content}), *edits]),
        *(b.result(call_id, is_error=call_id in refused, at=2) for call_id in ids),
        b.reply("r2", at=3, tool_calls=[b.call("b1", "Bash", {"command": "bash " + SCRIPT, "description": b.MARKER})]),
        b.result("b1", at=4),
    ]
    assert sessions.tool_calls(b.write_session(tmp_path, "s1", records))[-1]["record_lines"] == lines


WRITES_T1 = f'echo "T1: start sha={SHA}" >> /x/pkg-a/progress.md\n'


@pytest.mark.parametrize("file_path, command", [
    (SCRIPT, "chmod +x /tmp/w.sh && /tmp/w.sh"),
    (SCRIPT, "cd /x && bash /tmp/w.sh"),
    (SCRIPT, "VAR=1 bash /tmp/w.sh"),
    (SCRIPT, "VAR=1 /tmp/w.sh"),
    (SCRIPT, "bash -x /tmp/w.sh"),
    (SCRIPT, 'bash "/tmp/w.sh"'),
    (SCRIPT, "(sh /tmp/w.sh)"),
    (SCRIPT, "echo go; source /tmp/w.sh"),
    (SCRIPT, ". /tmp/w.sh"),
    ("/x/tools/w.sh", "./tools/w.sh"),
    ("/x/tools/w.sh", "ls tools | wc -l\nbash ./tools/w.sh now"),
])
def test_a_command_that_runs_a_written_script_gets_its_record_line(tmp_path, file_path, command):
    call = after_write(tmp_path, file_path, WRITES_T1, command)
    assert call["record_lines"] == [("1", "start")] and call["record_path"] == "/x/pkg-a/progress.md"


@pytest.mark.parametrize("command", [
    "chmod +x /tmp/w.sh", "ls -l /tmp/w.sh", "cat /tmp/w.sh", "grep -n bash /tmp/w.sh", "echo bash /tmp/w.sh",
    "bash /tmp/w.sh.bak", "bash /var/tmp/w.sh", "wc -l < /tmp/w.sh",
])
def test_a_command_that_only_names_a_written_script_gets_nothing(tmp_path, command):
    """Review of pull request 1942: naming a script (chmod, ls, cat, grep) is not running it."""
    call = after_write(tmp_path, SCRIPT, WRITES_T1, command)
    assert call["record_path"] is None and call["record_lines"] == []


@pytest.mark.parametrize("command", [
    "cat /tmp/head.line /tmp/t1.line >> /x/pkg-a/progress.md",
    "cat /tmp/t1.line | tee -a /x/pkg-a/progress.md",
    "tee -a /x/pkg-a/progress.md < /tmp/t1.line",
])
def test_a_written_file_passed_on_by_a_command_that_writes_the_record_counts(tmp_path, command):
    call = after_write(tmp_path, "/tmp/t1.line", f"T1: start sha={SHA}\n", command)
    assert call["record_lines"] == [("1", "start")] and call["record_path"] == "/x/pkg-a/progress.md"


def test_merge_calls_keeps_the_copy_that_saw_the_record_write(tmp_path):
    """Review of pull request 1942: a copy that lacks the earlier Write of a script derives no record line for its run."""
    run = b.call("b1", "Bash", {"command": "bash " + SCRIPT})
    tail = [b.reply("r2", at=3, tool_calls=[run]), b.result("b1", at=4)]
    head = [b.reply("r1", at=1, tool_calls=[b.call("w1", "Write", {"file_path": SCRIPT, "content": WRITES_T1})]), b.result("w1", at=2)]
    partial = sessions.tool_calls(b.write_session(tmp_path, "s1", tail))
    full = sessions.tool_calls(b.write_session(tmp_path, "s2", head + tail))
    for lists in ([partial, full], [full, partial]):
        merged = {call["tool_use_id"]: call for call in sessions.merge_calls(lists)}
        assert merged["b1"]["record_lines"] == [("1", "start")] and merged["b1"]["file"] == "s2.jsonl"


@pytest.mark.parametrize("joiner", ["; ", " && ", "\n"])
def test_a_written_file_only_printed_beside_a_record_write_is_not_counted(tmp_path, joiner):
    """Review of pull request 1942: `cat file` in one statement and a record write in another passes nothing on."""
    command = "cat /tmp/w.sh" + joiner + WRITES_T1.strip()
    call = after_write(tmp_path, SCRIPT, WRITES_T1, command)
    assert call["record_lines"] == [("1", "start")] and call["record_path"] == "/x/pkg-a/progress.md"


STORES_T1 = "cat > /tmp/w.sh <<'EOF'\n" + WRITES_T1 + "EOF"


@pytest.mark.parametrize("command", [
    STORES_T1,
    STORES_T1 + "\nchmod +x /tmp/w.sh",
    "cat <<EOF > /tmp/w.sh\n" + WRITES_T1 + "EOF",
    "tee /tmp/w.sh <<-'END'\n\t" + WRITES_T1 + "\tEND",
])
def test_a_heredoc_that_only_stores_a_script_is_not_a_record_write(tmp_path, command):
    """Review of pull request 1942: creating a script with a heredoc does not run the record append inside it."""
    call = bash(tmp_path, command)
    assert call["record_path"] is None and call["record_lines"] == []


@pytest.mark.parametrize("command", [
    STORES_T1 + "\nbash /tmp/w.sh",
    "bash <<'EOF'\n" + WRITES_T1 + "EOF",
    "cat <<'EOF' | bash\n" + WRITES_T1 + "EOF",
])
def test_a_heredoc_that_is_run_still_writes_the_record(tmp_path, command):
    call = bash(tmp_path, command)
    assert call["record_lines"] == [("1", "start")] and call["record_path"] == "/x/pkg-a/progress.md"


@pytest.mark.parametrize("opener, closer", [
    ("<<'END-SCRIPT'", "END-SCRIPT"),
    ("<<END.1", "END.1"),
    ('<< "END OF FILE"', "END OF FILE"),
    ("<<\\EOF", "EOF"),
    ("<<!", "!"),
    ('<<"$TAG"', "$TAG"),
    ("<<E'O'F", "EOF"),
    ("<<EOF", "  EOF"),
    ("<<EOF", "NEVER CLOSED"),
    ("<<A <<B", "A\nB"),
])
def test_a_stored_heredoc_is_never_a_record_write_whatever_its_tag(tmp_path, opener, closer):
    """Review of pull request 1942: a tag the reader cannot read must not turn a stored script into a record write."""
    call = bash(tmp_path, f"cat > /tmp/w.sh {opener}\n{WRITES_T1}{closer}")
    assert call["record_path"] is None and call["record_lines"] == []


@pytest.mark.parametrize("opener", ["<<'E'OF", '<<"E"OF', "<<E'OF'"])
@pytest.mark.parametrize("head", ["cat > /tmp/w.sh", "bash"])
def test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted(tmp_path, head, opener):
    """Issue 1947: the short tag the old pattern read (`E`) must not close the body early and expose a record append."""
    call = bash(tmp_path, f"{head} {opener}\nE\n{WRITES_T1}EOF")
    assert call["record_path"] is None and call["record_lines"] == []


@pytest.mark.parametrize("glue", ["\r", "\f", "\v", "\xa0", "\x1c"])
@pytest.mark.parametrize("opener", ["<<'E'", "<<E"])
def test_a_tag_followed_by_a_character_that_is_no_shell_blank_is_unreadable(tmp_path, opener, glue):
    """Issue 1947: only a blank and a tab end a tag; a carriage return or a form feed is part of the shell's word."""
    call = bash(tmp_path, f"cat > /tmp/w.sh {opener}{glue}OF\nE\n{WRITES_T1}E{glue}OF")
    assert call["record_path"] is None and call["record_lines"] == []


@pytest.mark.parametrize("opener, closer", [("<<'END-SCRIPT'", "END-SCRIPT"), ("<<-\\END.1", "\tEND.1")])
def test_a_run_heredoc_with_a_punctuated_tag_still_writes_the_record(tmp_path, opener, closer):
    call = bash(tmp_path, f"bash {opener}\n{WRITES_T1}{closer}")
    assert call["record_lines"] == [("1", "start")] and call["record_path"] == "/x/pkg-a/progress.md"


def test_a_stored_heredoc_gives_no_record_line_to_a_write_beside_it(tmp_path):
    """The lines of a stored script are not counted for a real record write in the same command."""
    stored = "cat > /tmp/w.sh <<'EOF'\n" + WRITES_T1.replace("T1:", "T2:") + "EOF\n"
    call = bash(tmp_path, stored + WRITES_T1)
    assert call["record_lines"] == [("1", "start")] and call["record_path"] == "/x/pkg-a/progress.md"


def test_the_patterns_of_a_written_file_are_built_once_and_only_when_a_command_names_it(tmp_path):
    """Issue 1947: thirty written files and thirty shell calls must not build a pattern per file for every call."""
    writes = [b.call(f"w{n}", "Write", {"file_path": f"/x/f{n}.sh", "content": WRITES_T1}) for n in range(30)]
    shells = [b.call(f"c{n}", "Bash", {"command": "bash /x/f0.sh" if n % 2 else "ls"}) for n in range(30)]
    sessions._use_patterns.cache_clear()
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", [b.reply("r1", at=1, cwd="/x", tool_calls=writes + shells)]))
    assert sessions._use_patterns.cache_info().misses == 1  # only /x/f0.sh is named by a command, and its patterns are built once for the 15 commands
    assert [call["record_lines"] for call in calls[30:32]] == [[], [("1", "start")]]


def test_a_here_string_is_not_a_heredoc(tmp_path):
    call = bash(tmp_path, "cat <<< hello\n" + WRITES_T1)
    assert call["record_lines"] == [("1", "start")]
