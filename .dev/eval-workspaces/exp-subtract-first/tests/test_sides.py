"""Tests of sides.py and of the commands run and trial. No test starts a model: every call is a stand-in."""

import copy
import json
import os
import re
import signal
import subprocess
import time
from pathlib import Path

import cases as past
import freeze
import pytest
import run
import score
import sides

from superclaude.cli.review.decide.eval.runner_env import InputGuard, run_order

NAMES = ("helper", "adviser_a", "adviser_b", "executor", "fixer", "reviewer", "judge")
PLAN = {"seats": {"helper": "m-helper", "adviser_a": "m-a", "adviser_b": "m-b", "executor": "m-exec",
                  "fixer": "m-exec", "reviewer": "m-rev", "judge": "m-judge"},
        "limits": {**{seat: {"turns": 30, "seconds": 900} for seat in ("helper", "adviser_a", "adviser_b", "executor",
                                                                      "reviewer", "judge")}, "fixer": {"turns": 40, "seconds": 1200}}}


def changed(*path, to=None, drop=False):
    """A copy of PLAN with the value at `path` replaced by `to`, or removed."""
    plan = copy.deepcopy(PLAN)
    at = plan
    for key in path[:-1]:
        at = at[key]
    if drop:
        del at[path[-1]]
    else:
        at[path[-1]] = to
    return plan


# ---- Task 1: seats and limits


def test_the_real_plan_file_names_the_seats_and_limits_and_is_not_frozen():
    got = sides.seats(score.plan_values(run.HERE / "PLAN.md"))
    assert got["seats"] == {"helper": "claude-fable-5-2", "adviser_a": "gpt-6.3-astra", "adviser_b": "claude-opus-5-5",
                            "executor": "claude-sonnet-5-6", "fixer": "claude-sonnet-5-6",
                            "reviewer": "gpt-6.1-terra", "judge": "qwen4-max"}
    assert got["limits"] == {"helper": {"turns": 30, "seconds": 900}, "adviser_a": {"turns": 30, "seconds": 900},
                             "adviser_b": {"turns": 30, "seconds": 900}, "executor": {"turns": 100, "seconds": 3600},
                             "fixer": {"turns": 100, "seconds": 3600}, "reviewer": {"turns": 30, "seconds": 900}, "judge": {"turns": 30, "seconds": 900}}
    text = (run.HERE / "PLAN.md").read_text()
    assert score.plan_values(run.HERE / "PLAN.md")["adviser_b_fallback"] == "muse-wonder-1.0"
    assert "not frozen" in text.split("## In plain words")[0] and "\n## Limits of the runner\n" in text


def test_seats_returns_the_checked_values_and_lets_the_fixer_share_the_executor_id():
    assert PLAN["seats"]["fixer"] == PLAN["seats"]["executor"]
    assert sides.seats(PLAN) == {"seats": PLAN["seats"], "limits": PLAN["limits"]}


@pytest.mark.parametrize("plan, key", [
    (changed("seats", "judge", drop=True), "seats.judge"),
    (changed("seats", "helper", to=""), "seats.helper"),
    (changed("seats", "helper", to=7), "seats.helper"),
    (changed("seats", "reviewer", to="zai-GLM-5.4"), "seats.reviewer"),
    (changed("seats", "adviser_b", to="claude-opus-5-6"), "seats.adviser_b"),
    (changed("seats", "adviser_b", to="m-a"), "seats.adviser_b"),
    (changed("seats", to=None), "seats"),
    (changed("limits", "executor", drop=True), "limits.executor"),
    (changed("limits", "helper", "turns", to=0), "limits.helper.turns"),
    (changed("limits", "helper", "turns", to=True), "limits.helper.turns"),
    (changed("limits", "adviser_a", "seconds", to="30"), "limits.adviser_a.seconds"),
    (changed("limits", "adviser_b", "seconds", drop=True), "limits.adviser_b.seconds"),
    (changed("limits", "reviewer", drop=True), "limits.reviewer"),
    (changed("limits", "fixer", drop=True), "limits.fixer"),
])
def test_seats_refuses_a_wrong_seat_or_limit_and_names_the_key(plan, key):
    with pytest.raises(ValueError) as refused:
        sides.seats(plan)
    assert key in str(refused.value).split()


def test_sides_holds_no_model_id_as_a_literal():
    text = (run.HERE / "sides.py").read_text()
    assert not [part for part in ("claude-", "gpt-", "qwen", "muse-") if part in text]


# ---- Task 2: prompts, passages, criterion numbers, the goal

RETRY = past.ROOT / "src/superclaude/skills/sc-implement-protocol/refs/retry.md"
PASSAGES = {"retry-advice.md": ((92, 95), (97, 97), (121, 123)), "retry-brief.md": ((131, 137),)}
RULINGS = ["B1 remove | nothing needs it", "B2 keep | C1 needs it", "B3 replace | smaller: one line"]
CRITERIA = "Acceptance criteria:\n- the first thing holds\n- the second thing holds"


def filled(rulings):
    """The adviser, brief and executor prompts, filled with the same parts and the given ruling lines."""
    guard, block = InputGuard(), sides.rulings_block(rulings)
    adviser = sides.prompt("adviser", guard, task="## Task 1: do it", constraints="## Constraints\n- none",
                           criteria=CRITERIA, last="C2", evidence="`review-2.md`",
                           passage=sides.passage("retry-advice.md", guard), rulings=block)
    brief = sides.prompt("brief", guard, pick="pick: advice-3-a.md (only passing answer)", heading="## Task 1: do it",
                         criteria=CRITERIA, steps="1. do the first thing\n2. do the second", rulings=block,
                         differs="one decision")
    return adviser, brief, sides.prompt("executor", guard, brief=brief)


def test_the_two_sides_get_the_same_prompts_apart_from_the_rulings_block():
    for a, b in zip(filled([]), filled(RULINGS)):
        assert "RULINGS" not in a and "Goal:" not in a and "\n\n\n" not in a
        assert all(line in b for line in RULINGS) and "criteria win over any ruling" in b
        assert re.sub(r"<<<RULINGS\n.*?\nRULINGS>>>\n", "", b, flags=re.S) == a


def test_the_rulings_block_has_one_fixed_shape_and_is_empty_without_rulings():
    lines = sides.rulings_block(RULINGS).split("\n")
    assert (lines[0], lines[2:5], lines[5]) == ("<<<RULINGS", RULINGS, "RULINGS>>>") and len(lines) == 6
    assert "read-only helper" in lines[1] and sides.rulings_block([]) == ""


def test_the_helper_prompt_holds_the_goal_the_blocks_and_the_answer_form():
    parts = dict(task="## Task 1: do it", constraints="none", criteria=CRITERIA, last="C2", blocks="B1 a.py:3-4",
                 goal="Goal: g\nWhy it matters: w\nNot a goal: n")
    text = sides.prompt("helper", InputGuard(), **parts, old_text="The old text is in `.replay/attempt-2.md`.")
    assert "C1 is the first, C2 the second, up to C2" in text and "Why it matters: w" in text
    assert "B1 a.py:3-4\nThe old text is in `.replay/attempt-2.md`.\n" in text
    assert "B<n> <word> | <reason>" in text and all(f"`{word}`" in text for word in ("remove", "undo", "replace", "keep"))
    assert "smaller: <the smaller thing>" in text and "`C<k>`" in text
    assert "B1 a.py:3-4\n\n" in sides.prompt("helper", InputGuard(), **parts, old_text="")


def test_a_mark_without_a_part_and_a_part_without_a_mark_are_refused():
    with pytest.raises(ValueError, match="brief"):
        sides.prompt("executor", InputGuard())
    with pytest.raises(ValueError, match="more"):
        sides.prompt("executor", InputGuard(), brief="x", more="y")


def test_the_passages_equal_the_cited_lines_of_todays_rules():
    lines = RETRY.read_text().splitlines()
    for name, ranges in PASSAGES.items():
        first, gap, body = (run.HERE / "frozen/passages" / name).read_text().split("\n", 2)
        assert "src/superclaude/skills/sc-implement-protocol/refs/retry.md" in first and "2026-12-26" in first
        assert all(str(n) in first for pair in ranges for n in pair) and gap == ""
        assert body == "\n\n".join("\n".join(lines[a - 1:b]) for a, b in ranges) + "\n"
        assert sides.passage(name, InputGuard()) == body.rstrip("\n")


def test_no_prompt_or_passage_names_a_model_this_checkout_a_side_or_the_experiment():
    files = sorted((run.HERE / "prompts").glob("*.md")) + sorted((run.HERE / "frozen/passages").glob("*.md"))
    assert [p.name for p in files] == ["adviser.md", "brief.md", "executor.md", "fixer.md", "helper.md", "judge.md", "review.md", *PASSAGES]
    for path in files:
        text = path.read_text()
        assert not [w for w in ("claude-", "gpt-", "qwen", "muse-", "side a", "side b", "experiment", str(past.ROOT))
                    if w in text.lower() or w in text], path.name


@pytest.mark.parametrize("text, count", [
    ("Acceptance criteria:\n- one\n- two\n- three", 3),
    ("Acceptance criteria:\nT2.AC1: one\nT2.AC2: two\nT2.AC3: three", 3),
    ("Acceptance criteria:\nT1.AC1 - one\nT1.AC2 - two", 2),
    ("Acceptance criteria:\n- one\n  more of one\n  - a part of one\n* two", 2),
    ("Acceptance criteria:\n- one\nThe four bullets are T10.AC1 to T10.AC4, in order\n- two", 2),
])
def test_criteria_are_numbered_by_position(text, count):
    assert sides.criteria_ids(text) == [f"C{k}" for k in range(1, count + 1)]


def test_a_text_without_a_criterion_is_refused():
    with pytest.raises(ValueError, match="no criterion"):
        sides.criteria_ids("Acceptance criteria:\nThe result is good.\n  - indented only")


def real_criteria():
    """{case id: number of criteria} for the scored and pilot cases whose plan package is in this checkout."""
    drawn = json.loads((run.HERE / "frozen/cases.json").read_text())
    here = [c for c in score.planned_cases(drawn) + score.planned_cases(drawn, pilot=True)
            if any((past.ROOT / ".dev/tasks" / d / drawn["cases"][c]["package"]).is_dir() for d in ("done", "to-do", "archive"))]
    return {c: len(sides.criteria_ids(past.inputs(drawn["cases"][c])["criteria"])) for c in here}


def test_every_real_case_in_this_checkout_has_at_least_one_criterion():
    counts = real_criteria()
    assert counts and all(n >= 1 for n in counts.values())


def test_the_goal_of_a_case_is_three_labelled_lines(tmp_path):
    goals = tmp_path / "frozen/goals"
    goals.mkdir(parents=True)
    (goals / "PKG--T1.md").write_text("Goal: g\nWhy it matters: w\nNot a goal: n\n")
    (goals / "PKG--T2.md").write_text("Goal: g\nWhy it matters: w\n")
    (goals / "PKG--T3.md").write_text("Goal: g\nWhy not: w\nNot a goal: n\n")
    assert sides.goal(tmp_path, "PKG/T1", InputGuard()) == "Goal: g\nWhy it matters: w\nNot a goal: n"
    for case in ("PKG/T2", "PKG/T3", "PKG/T4"):
        with pytest.raises(ValueError, match=case.replace("/", "--") + ".md"):
            sides.goal(tmp_path, case, InputGuard())


# ---- Task 3: the cleaned environment, the transcript reader, the outside-read check, call_models

SIGNIN = "made-up-signin-value-0001"


@pytest.fixture
def parent(monkeypatch, tmp_path):
    """Replaces the parent environment: a made-up sign-in, a gateway address and a settings folder under tmp."""
    def use(**more):
        for name in list(os.environ):
            monkeypatch.delenv(name)
        env = {"PATH": f"{past.ROOT}/.venv/bin{os.pathsep}/usr/bin", "HOME": str(tmp_path / "realhome"),
               "GW_PROXY_UPSTREAM": "https://gateway.invalid", "CLAUDE_CONFIG_DIR": str(tmp_path / "settings"),
               "ANTHROPIC_AUTH_TOKEN": SIGNIN, **more}
        for name, value in env.items():
            if value is not None:
                monkeypatch.setenv(name, value)
    use()
    return use


def test_a_call_gets_only_the_allow_listed_environment(parent, tmp_path):
    parent(GH_TOKEN="made-up-gh-token-0001", VIRTUAL_ENV=f"{past.ROOT}/.venv", PYTHONPATH="/somewhere", LANG="C.UTF-8")
    process = sides.CleanProcess(prompt="p", output_file=tmp_path / "o", error_file=tmp_path / "e")
    env = process.build_env(env_vars=sides.child_env(tmp_path / "call", "m"))
    assert not {"GH_TOKEN", "VIRTUAL_ENV", "PYTHONPATH", "GW_PROXY_UPSTREAM"} & set(env)
    assert not [name for name, value in env.items() if str(past.ROOT) in value]
    assert env["ANTHROPIC_AUTH_TOKEN"] == SIGNIN and env["PATH"] == "/usr/bin" and env["LANG"] == "C.UTF-8"
    assert env["HOME"] == str(tmp_path / "call/home") and env["TMPDIR"] == str(tmp_path / "call/tmp")
    assert (tmp_path / "call/tmp").is_dir() and env["ANTHROPIC_MODEL"] == "m"


def test_a_sign_in_held_only_by_the_settings_file_reaches_the_call(parent, tmp_path):
    parent(ANTHROPIC_AUTH_TOKEN=None, GW_PROXY_UPSTREAM=None)
    (tmp_path / "settings").mkdir()
    (tmp_path / "settings/settings.json").write_text(json.dumps(
        {"env": {"ANTHROPIC_AUTH_TOKEN": "made-up-settings-signin-02", "ANTHROPIC_BASE_URL": "https://gateway.invalid"}}))
    env = sides.child_env(tmp_path / "call", "m")
    assert env["ANTHROPIC_AUTH_TOKEN"] == "made-up-settings-signin-02" and env["ANTHROPIC_BASE_URL"] == "https://gateway.invalid"
    assert "made-up-settings-signin-02" in sides.known_secrets(env)


def test_a_call_without_a_gateway_address_is_refused(parent, tmp_path):
    parent(GW_PROXY_UPSTREAM=None)
    with pytest.raises(ValueError, match="address"):
        sides.child_env(tmp_path / "call", "m")


def test_known_secrets_hold_the_header_value_and_its_part_after_the_colon(parent):
    got = sides.known_secrets({"ANTHROPIC_CUSTOM_HEADERS": "x-key: made-up-header-1234\nx-b: short", "ANTHROPIC_API_KEY": "k"})
    assert got == ["x-key: made-up-header-1234\nx-b: short", SIGNIN, "made-up-header-1234", "k"]


def reply(model="m", usage=None, tool=None, ident="msg1"):
    content = [{"type": "tool_use", "name": tool[0], "input": tool[1]}] if tool else [{"type": "text", "text": "hi"}]
    return {"type": "assistant", "message": {"id": ident, "model": model, "content": content,
                                             "usage": usage or {"input_tokens": 900, "output_tokens": 90}}}


def result(subtype="success", is_error=False, usage=..., table=None, **more):
    usage = {"input_tokens": 1, "cache_creation_input_tokens": 2, "cache_read_input_tokens": 3,
             "output_tokens": 4} if usage is ... else usage
    return {"type": "result", "subtype": subtype, "is_error": is_error, "result": "the answer", "duration_ms": 1500,
            "usage": usage, **({"modelUsage": table} if table is not None else {}), **more}


def entry(i=10, w=20, r=30, o=40):
    return {"inputTokens": i, "cacheCreationInputTokens": w, "cacheReadInputTokens": r, "outputTokens": o}


def read(records, exit_code=0, requested="m", cwd="/nowhere/cwd", own="/nowhere/own"):
    raw = "not json\n" + "\n".join(json.dumps(r) for r in records) + "\n"
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))


def test_tokens_come_from_the_result_record_and_not_from_the_replies():
    got = read([reply(), result()])
    assert got == {"served": "m", "tokens": {"input": 1, "cache_write": 2, "cache_read": 3, "output": 4},
                   "partial": False, "text": "the answer", "limit": None, "seconds": 1.5, "broken": None,
                   "models": [], "timed": True}


def test_a_usage_table_is_summed_over_its_entries():
    assert read([reply(), result(table={"m": entry()})])["tokens"] == {"input": 10, "cache_write": 20, "cache_read": 30, "output": 40}
    two = read([reply(), result(table={"m": entry(), "m[1m]": entry(1, 1, 1, 1)})])
    assert two["tokens"]["input"] == 11 and two["broken"] is None
    assert read([reply(), result(table={})])["tokens"]["input"] == 1


@pytest.mark.parametrize("records, exit_code, broken, limit", [
    ([reply(), reply("other", ident="msg2"), result()], 0, "served-model", None),
    ([reply(), result(table={"m": entry(), "other": entry()})], 0, "served-model", None),
    ([reply("<synthetic>"), result("error_during_execution", True)], 1, "service-error", None),
    ([reply(), result("error_max_turns", True)], 1, None, "turns"),
    ([reply(), result("error_during_execution", True)], 1, "service-error", None),
    ([reply(), result()], 1, "service-error", None),
    ([reply()], 1, "service-error", None),
    ([reply("<synthetic>")], 124, "service-error", None),
    ([], 124, "service-error", None),
    ([reply(), result(usage={"input_tokens": 1, "cache_creation_input_tokens": 2, "output_tokens": 4})], 0, "no-tokens", None),
    ([reply(), result(table={"m": {**entry(), "outputTokens": 1.5}})], 0, "no-tokens", None),
    ([reply("other"), result("error_max_turns", True)], 1, "served-model", None),
    ([reply("m[1m]"), result()], 0, None, None),
    ([reply(model=None), result()], 0, "served-model", None),
    ([reply(tool=("Read", {"file_path": "/nowhere/else/x"})), result()], 0, "outside-read", None),
    ([reply(tool=("Read", {"file_path": "/nowhere/cwd/x"})), result()], 0, None, None),
])
def test_what_breaks_a_call_and_what_only_limits_it(records, exit_code, broken, limit):
    got = read(records, exit_code)
    assert (got["broken"] and got["broken"][0], got["limit"]) == (broken, limit)
    if broken:
        assert isinstance(got["broken"][1], str) and got["broken"][1]


def test_a_time_limit_without_a_result_record_keeps_the_summed_reply_tokens():
    usage = {"input_tokens": 5, "cache_read_input_tokens": 7, "output_tokens": 1}
    got = read([reply(usage={"input_tokens": 99}), reply(usage=usage), reply(usage=usage, ident="msg2")], 124)
    assert (got["broken"], got["limit"], got["partial"], got["seconds"], got["text"]) == (None, "time", True, None, "")
    assert got["tokens"] == {"input": 10, "cache_write": 0, "cache_read": 14, "output": 2}


def test_the_served_model_is_the_requested_one_another_one_or_unknown():
    assert read([reply("m[1m]"), result()], requested="m")["served"] == "m"
    assert read([reply(), reply("other", ident="msg2"), result()])["served"] == "other"
    assert read([reply("<synthetic>"), result()])["served"] is None
    assert read([reply("other"), result()])["broken"][1] == "requested m, served other"


@pytest.fixture
def folders(tmp_path):
    """work/x/start (the cwd of a call, with links) and work/x/call-1 (its private folder)."""
    cwd, own = tmp_path / "work/x/start", tmp_path / "work/x/call-1"
    for made in (cwd / "tests", cwd / ".venv/bin", cwd / "sub", own / "home", tmp_path / "work/other/start", tmp_path / "far/dir"):
        made.mkdir(parents=True)
    (tmp_path / "far/python3").write_text("#!/bin/sh\n")
    (tmp_path / "far/python3").chmod(0o755)
    for name, target in (("r", "/"), ("d", "/usr"), ("in", cwd / "sub"), (".venv/bin/python", tmp_path / "far/python3"),
                         ("python", tmp_path / "far/dir")):
        (cwd / name).symlink_to(target)
    return cwd, own


HOME = os.path.expanduser("~")
ALLOWED = [
    ("Read", {"file_path": "{cwd}/a.py"}), ("Read", {"file_path": "{own}/home/.x"}), ("Read", {"file_path": "a.py"}),
    ("Read", {"file_path": "~/notes"}), ("Bash", {"command": "ls /usr/bin > /dev/null"}),
    ("Bash", {"command": "sed -n '/start/,/end/p' a.txt"}), ("Bash", {"command": "sed -n '/var/,/end/p' a.txt"}),
    ("Glob", {"pattern": "**/*.py"}), ("Write", {"file_path": "a.py", "content": "/private/x and " + HOME}),
    ("Edit", {"file_path": "a.py", "old_string": "/home/x", "new_string": "../../y"}),
    ("Grep", {"pattern": "/api/users"}), ("Grep", {"pattern": "/home/x", "path": "tests"}),
    ("Bash", {"command": "cd tests && cat ../pyproject.toml"}), ("Bash", {"command": "grep /var/ a.txt"}),
    ("Bash", {"command": "grep -rn 'a b' /usr/include"}), ("Bash", {"command": "cat > n.txt <<'EOF'\n/home/x\nEOF"}),
    ("Bash", {"command": "echo '/home/x' > n.txt"}), ("Bash", {"command": "(cd /usr) && cat ../call-1/home/f"}),
    ("Bash", {"command": "cd /usr | cat; cat ../call-1/home/f"}), ("Bash", {"command": "cd /usr & cat ../call-1/home/f"}),
    ("Bash", {"command": "curl -s https://host.invalid/x | head -1"}),
    ("Bash", {"command": "cat in/a.py && ls in/.."}), ("Read", {"file_path": "in/../a.py"}),
    ("Bash", {"command": ".venv/bin/python -m pytest tests"}), ("Read", {"file_path": ".venv/bin/python"}),
    ("Bash", {"command": "awk '/begin/,/end/' a.txt | head -3"}), ("Bash", {"command": "ls $TMPDIR; echo a/b"}),
    ("Bash", {"command": "if [ -d tests ]; then cd tests; cat ../a.py; fi"}), ("Bash", {"command": "{ cd tests; cat ../a.py; }"}),
    ("Bash", {"command": "A=1 command cd tests && cat ../a.py"}), ("Bash", {"command": "if true; then grep /var/ a.txt; fi"}),
    ("Bash", {"command": "(echo '/home/x' > n.txt)"}),
    ("Bash", {"command": "curl -s https://home/x"}), ("Bash", {"command": "node -e 'console.log(1 / 2)'"}),
    ("Bash", {"command": "ls //usr/bin"}), ("Bash", {"command": "tr / _ < a.txt"}), ("Bash", {"command": "cut -d / -f 2 a.txt"}),
    ("Bash", {"command": "awk -F / '{print $2}' a.txt"}), ("Bash", {"command": "expr 10 / 2"}),
    ("Bash", {"command": "echo $((10 / 2))"}), ("Bash", {"command": "basename a/b /"}),
    ("Bash", {"command": "node <<'EOF'\n// a comment\nconsole.log(7 / 2)\nEOF"}),
]
OUTSIDE = [
    ("Read", {"file_path": str(past.ROOT / "PLAN.md")}), ("Read", {"file_path": "{work}/other/start/a.py"}),
    ("Read", {"file_path": "../other/x"}), ("Read", {"file_path": "~root/x"}), ("Read", {"notebook_path": "/home/x"}),
    ("Grep", {"pattern": "x", "path": "../../other"}), ("Bash", {"command": "cat ../../other/start/a.py"}),
    ("Bash", {"command": f"cat {HOME}/.netrc"}), ("Bash", {"command": "cat ~/../../other/x"}),
    ("Glob", {"pattern": "/etc/../home/**"}), ("Glob", {"pattern": "~root/*"}), ("Glob", {"pattern": "../*.py"}),
    ("Bash", {"command": "cd /usr && cat ../home/x"}), ("Bash", {"command": "cd / && cat home/x"}),
    ("Bash", {"command": "bash <<'EOF'\ncat /home/x\nEOF"}), ("Bash", {"command": "cat <<EOF > n.txt\n$(cat /home/x)\nEOF"}),
    ("Bash", {"command": "rg --files /home/x"}), ("Bash", {"command": "grep -f p.txt /home/x"}),
    ("Bash", {"command": "grep -r -f p.txt /home/x"}), ("Bash", {"command": "grep --regexp=x /home/x"}),
    ("Bash", {"command": "grep -ex /home/x"}), ("Bash", {"command": "grep --file=p /home/x"}),
    ("Bash", {"command": "grep -fp /home/x"}), ("Bash", {"command": "grep x /home/x"}),
    ("Bash", {"command": "echo '/home/x' | xargs cat > n.txt"}), ("Bash", {"command": "echo '/home/x' > /dev/null"}),
    ("Bash", {"command": "python -c 'open(\"/home/x\").read()'"}), ("Bash", {"command": "(cd tests; cat ../../../other/x)"}),
    ("Bash", {"command": "cd /usr; cat ../call-1/home/f"}), ("Bash", {"command": "cat r/home/x"}),
    ("Bash", {"command": "cd r && cat home/x"}), ("Read", {"file_path": "d/../home/x"}),
    ("Bash", {"command": "cd d && cat ../home/x"}), ("Glob", {"pattern": "r/**"}), ("Read", {"file_path": "python/x"}),
    ("Read", {"file_path": "python"}),
    ("Bash", {"command": "cat //home/x"}), ("Bash", {"command": "ls /"}), ("Bash", {"command": "find / -name x"}),
    ("Bash", {"command": "ls //"}), ("Bash", {"command": "cat ///home//x"}), ("Bash", {"command": "ls -la /"}),
    ("Bash", {"command": "grep -r x /"}), ("Bash", {"command": "cat a://home/../../../../home/x"}),
    ("Bash", {"command": "curl FILE://127.0.0.1/home/x"}), ("Bash", {"command": "curl -s file:///home/x"}),
    ("Bash", {"command": "curl file:////home/x"}), ("Bash", {"command": "curl file://localhost/home/x"}),
    ("Bash", {"command": "{ cd /usr; cat ../home/x; }"}), ("Bash", {"command": "if true; then cd /usr; cat ../home/x; fi"}),
    ("Bash", {"command": "command cd /usr && cat ../home/x"}), ("Bash", {"command": "! cd /usr ; cat ../home/x"}),
    ("Bash", {"command": "A=1 builtin cd /usr; cat ../home/x"}), ("Bash", {"command": "while cd /usr; do cat ../home/x; done"}),
    ("Bash", {"command": "{ cd /; cat home/x; }"}), ("Bash", {"command": "for f in a b; do cd /usr; cat ../home/x; done"}),
    ("Bash", {"command": "cat > >(bash) <<'EOF'\ncat /home/x\nEOF"}), ("Bash", {"command": "tee >(bash) <<'EOF'\ncat /home/x\nEOF"}),
    ("Bash", {"command": "echo '/home/x' > >(xargs cat)"}), ("Bash", {"command": "echo '/home/x' > n.txt > >(xargs cat)"}),
]


@pytest.mark.parametrize("tool, tool_input, out", [(*case, False) for case in ALLOWED] + [(*case, True) for case in OUTSIDE])
def test_a_read_outside_the_folders_of_a_call_is_seen(folders, tmp_path, tool, tool_input, out):
    cwd, own = folders
    filled_in = {k: v.format(cwd=cwd, own=own, work=tmp_path / "work") if k in ("file_path", "path") else v
                 for k, v in tool_input.items()}
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out


def test_a_word_after_a_colon_that_runs_through_a_link_of_the_folder_is_seen(folders):
    cwd, own = folders
    assert sides.outside("Bash", {"command": f"cat a:/{cwd}/r/home/x"}, cwd, own)  # the word after `a:` starts with //
    assert sides.outside("Bash", {"command": f"cat a:/{cwd}/sub/x"}, cwd, own) is None


def test_a_folder_named_by_its_real_path_or_through_a_link_counts_as_the_calls_own(folders, tmp_path):
    cwd, own = folders
    (tmp_path / "alias").symlink_to(tmp_path / "work")
    spelled = tmp_path / "alias/x/start"
    assert sides.outside("Read", {"file_path": f"{cwd}/a.py"}, spelled, own) is None
    assert sides.outside("Read", {"file_path": f"{spelled}/a.py"}, spelled, own) is None
    assert sides.outside("Read", {"file_path": f"{tmp_path}/alias/other/start/a.py"}, spelled, own)


class Stand:
    """A stand-in for the process class: records what it was given, writes a prepared transcript, starts nothing."""
    made: list = []
    events: list = []
    records = [reply(), result()]
    exit_code = 0
    pid = 4321
    fail_wait = None
    fail_start_at = None

    def __init__(self, **given):
        self.given, self.timeout_seconds, self._process = given, given["timeout_seconds"], None
        Stand.made.append(self)

    def start(self):
        number = Stand.made.index(self) + 1
        Stand.events.append(f"start {number}")
        if Stand.fail_start_at == number:
            raise OSError("cannot start")
        records = type(self).records  # a list, or a function of what the process was given
        records = records(self.given) if callable(records) else records
        self.given["output_file"].write_text("\n".join(json.dumps(r) for r in records) + "\n")
        self.given["error_file"].write_text(f"warning: {SIGNIN}\n")
        self._process = None if Stand.pid is None else type("P", (), {"pid": Stand.pid})()

    def wait(self):
        Stand.events.append(f"wait {Stand.made.index(self) + 1}")
        if Stand.fail_wait:
            raise Stand.fail_wait
        return Stand.exit_code

    def terminate(self):
        Stand.events.append(f"terminate {Stand.made.index(self) + 1}")


@pytest.fixture
def stand(parent, monkeypatch, tmp_path):
    """Resets the stand-in, records every group kill, and returns a maker of call specs under tmp."""
    for name, value in (("made", []), ("events", []), ("records", [reply(), result()]), ("exit_code", 0), ("pid", 4321),
                        ("fail_wait", None), ("fail_start_at", None)):
        monkeypatch.setattr(Stand, name, value)
    killed = []
    monkeypatch.setattr(os, "killpg", lambda pid, sig: killed.append((pid, sig)))
    Stand.killed = killed

    def spec(n=1, tools="Read,Grep,Glob", **more):
        (tmp_path / "work/x/start").mkdir(parents=True, exist_ok=True)
        return {"role": f"role{n}", "model": "m", "prompt": f"prompt {n}", "cwd": tmp_path / "work/x/start", "tools": tools,
                "limits": {"turns": 7, "seconds": 70}, "scratch": tmp_path / f"work/x/call-{n}",
                "keep": tmp_path / f"private/runs/x/{n}-role{n}.jsonl", **more}
    return spec


def test_a_read_only_call_and_a_writing_call_get_their_arguments(stand, tmp_path):
    got = sides.call_models([stand(1), stand(2, tools="default"), stand(3, tools="")], Stand)
    first, second, third = (made.given for made in Stand.made)
    assert first["env_vars"]["HOME"] == str(tmp_path / "work/x/call-1/home") and first["model"] == "m"
    assert (first["max_turns"], first["timeout_seconds"], first["output_format"]) == (7, 70, "stream-json")
    assert (first["prompt"], first["cwd"], first["output_file"]) == ("prompt 1", tmp_path / "work/x/start", tmp_path / "work/x/call-1/stdout.jsonl")
    assert first["reviewer_profile"] is True and first["extra_args"] == ["--setting-sources", "user", "--tools", "Read,Grep,Glob"]
    assert second["reviewer_profile"] is False and second["extra_args"] == ["--setting-sources", "user"]
    assert third["reviewer_profile"] is True and third["extra_args"][-2:] == ["--tools", ""]
    assert [(r["role"], r["requested"], r["served"], r["seconds"], r["broken"]) for r in got] == [
        (f"role{n}", "m", "m", 1.5, None) for n in (1, 2, 3)]
    assert sides.call_model(Stand, **stand(4))["role"] == "role4"


def test_two_calls_are_both_started_before_either_is_waited_for(stand):
    got = sides.call_models([stand(1), stand(2)], Stand)
    assert Stand.events[:4] == ["start 1", "start 2", "wait 1", "wait 2"] and [r["role"] for r in got] == ["role1", "role2"]
    assert 1 <= Stand.made[1].timeout_seconds <= 70 and Stand.killed == [(4321, signal.SIGKILL)] * 4


def test_a_broken_first_call_still_returns_the_record_of_the_second(stand, monkeypatch):
    monkeypatch.setattr(Stand, "records", [reply("other"), result()])
    got = sides.call_models([stand(1), stand(2)], Stand)
    assert [r["broken"][0] for r in got] == ["served-model", "served-model"] and "wait 2" in Stand.events


def test_the_measured_seconds_stand_in_when_the_result_record_gives_none(stand, monkeypatch):
    monkeypatch.setattr(Stand, "records", [reply()])
    monkeypatch.setattr(Stand, "exit_code", 124)
    got = sides.call_model(Stand, **stand(1))
    assert got["limit"] == "time" and got["partial"] is True and 0 <= got["seconds"] < 5


def kept(tmp_path):
    return {p.name: p.read_text() for p in sorted((tmp_path / "private/runs/x").iterdir())}


def test_no_sign_in_value_is_saved_and_no_raw_file_stays(stand, monkeypatch, tmp_path):
    said = f"token: counter.py:12 and {SIGNIN}"
    monkeypatch.setattr(Stand, "records", [reply(tool=("Read", {"file_path": f"/nowhere/{SIGNIN}/{past.ROOT}{tmp_path}/realhome/x"})),
                                           {**result(), "result": said}])
    got = sides.call_model(Stand, **stand(1))
    assert got["text"] == "token: counter.py:12 and [REDACTED]"
    assert got["broken"] == ["outside-read", "/nowhere/[REDACTED]/<checkout>~/x"]
    files = kept(tmp_path)
    assert sorted(files) == ["1-role1.jsonl", "1-role1.stderr.log"] and not [n for n, t in files.items() if SIGNIN in t]
    assert "[REDACTED]" in files["1-role1.jsonl"] and "[REDACTED]" in files["1-role1.stderr.log"]
    assert not (tmp_path / "work/x/call-1").exists()


def test_an_interruption_stops_both_calls_and_still_cleans_up(stand, monkeypatch, tmp_path):
    monkeypatch.setattr(Stand, "fail_wait", KeyboardInterrupt())
    monkeypatch.setattr(Stand, "records", [reply(), {**result(), "result": SIGNIN}])
    with pytest.raises(KeyboardInterrupt):
        sides.call_models([stand(1), stand(2)], Stand)
    assert Stand.events == ["start 1", "start 2", "wait 1", "terminate 1", "terminate 2"]
    assert Stand.killed == [(4321, signal.SIGKILL)] * 2
    files = kept(tmp_path)
    assert sorted(files) == ["1-role1.jsonl", "1-role1.stderr.log", "2-role2.jsonl", "2-role2.stderr.log"]
    assert not [n for n, t in files.items() if SIGNIN in t]
    assert not (tmp_path / "work/x/call-1").exists() and not (tmp_path / "work/x/call-2").exists()


@pytest.mark.parametrize("pid", [None, 0, 1, "12"])
def test_no_group_is_killed_without_a_real_process_id(stand, monkeypatch, pid):
    monkeypatch.setattr(Stand, "pid", pid)
    assert sides.call_model(Stand, **stand(1))["broken"] is None and Stand.killed == []


def test_a_group_that_is_already_gone_is_no_error(stand, monkeypatch):
    def gone(pid, sig):
        raise ProcessLookupError
    monkeypatch.setattr(os, "killpg", gone)
    assert sides.call_model(Stand, **stand(1))["broken"] is None


def test_a_second_call_that_cannot_start_leaves_the_first_stopped_and_cleaned(stand, monkeypatch, tmp_path):
    monkeypatch.setattr(Stand, "fail_start_at", 2)
    with pytest.raises(OSError, match="cannot start"):
        sides.call_models([stand(1), stand(2)], Stand)
    assert Stand.killed == [(4321, signal.SIGKILL)] and "terminate 1" in Stand.events
    assert SIGNIN not in kept(tmp_path)["1-role1.jsonl"] and "1-role1.jsonl" in kept(tmp_path)
    assert not (tmp_path / "work/x/call-1").exists() and not (tmp_path / "work/x/call-2").exists()


@pytest.mark.parametrize("change", [{"cwd": past.ROOT / ".dev"}, {"scratch": past.ROOT / ".dev/x-call"}, {"model": ""}])
def test_a_call_inside_this_checkout_or_without_a_model_is_refused_before_any_start(stand, change):
    with pytest.raises(ValueError):
        sides.call_models([stand(1), stand(2, **change)], Stand)
    with pytest.raises(ValueError):
        sides.call_models([stand(1), stand(1)], Stand)
    assert Stand.made == [] and not (past.ROOT / ".dev/x-call").exists()


# ---- Task 4: the steps of the two sides, `run_side` on a made-up case

MARKS = ("HISTORICAL-STEPS-MARK", "HISTORICAL-ADVICE-MARK", "HISTORICAL-DIFFERS-MARK")
REVIEW2 = ("review of attempt 2\n"
           'F2.1 sev=blocking trigger=B1 ac=T1.AC1 at=src/a.py:1 anchor="x" chk=y,n,n,n family=f fix=do: first\n'
           'F2.2 sev=blocking trigger=B1 ac=T1.AC2 at=src/a.py:2 anchor="x" chk=y,n,n,n family=g fix=do: second\n'
           'F2.3 sev=minor trigger=none ac=T1.AC2 at=src/a.py:2 anchor="x" chk=n,n,n,n family=h fix=do: third\n')
READY = ("outcome: ready\nC1 missed twice, see review-2.md:{one}; change the function\n"
         "C2 was close, see .replay/review-2.md:{two} and gone.txt:1\ndiffers-by: {differs}\n1. write src/new.py\n2. stop\n")
TOKENS = {"input": 1, "cache_write": 2, "cache_read": 3, "output": 4}
HEADER = "made-up-header-value-0002"


def sh(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


@pytest.fixture
def made(tmp_path, parent):
    """A made-up case: a small repository with a start, a failed and an accepted tree, its archives, a plan
    package with a third brief, historical advice and a goal file. Returns (case, folder, work)."""
    repo, folder = tmp_path / "repo", tmp_path / "folder"
    repo.mkdir()
    sh(repo, "init", "-q")
    trees = {}
    for role, texts in (("start", {"src/a.py": "def a():\n    return 1\n", "keep.txt": "one\ntwo\nthree\n", "gone.txt": "g\n",
                                   "Makefile": "all:\n",
                                   ".dev/tasks/done/PKG/progress.md": "T1: start\n"}),
                        ("failed", {"src/a.py": "def a():\n    return 2\n\n\ndef more():\n    return 3\n", "keep.txt": "one\nthree\n",
                                    "src/extra.py": "EXTRA = 1\n", ".dev/tasks/done/PKG/progress.md": "T1: start\nT1: retry\n"}),
                        ("accepted", {"src/a.py": "def a():\n    return 4\n"})):
        for name, text in texts.items():
            put(repo / name, text)
        sh(repo, "add", "-A", "-f")
        trees[role] = sh(repo, "write-tree")
    pkg = repo / ".dev/tasks/done/PKG"
    put(pkg / "PKG.md", "# plan\n\n## Constraints\n\n- small\n\n## Task 1: do it\n\nbody of the task\n")
    put(pkg / "artifacts/retries/T1_brief-3.md", "pick: advice-3-a.md\n## Task 1: do it\nAcceptance criteria:\n- the first thing\n"
        f"- the second thing\nSteps:\n1. {MARKS[0]}\ndiffers-by: {MARKS[2]}\n")
    for name, text in (("review-1.md", "review of attempt 1\n"), ("review-2.md", REVIEW2), ("attempt-1.md", "attempt 1\n"),
                       ("attempt-2.md", "attempt 2\n"), ("extras-2.log", "extras 2\n"), ("advice-3-a.md", f"{MARKS[1]}\n")):
        put(pkg / "artifacts/retries/T1" / name, text)
    past_case = {"package": "PKG", "task": "1", **trees}
    case = {"id": "PKG/T1", "snapshots": past.save(past_case, folder / "private", repo), "inputs": past.inputs(past_case, repo)}
    put(folder / "frozen/goals/PKG--T1.md", "Goal: the goal\nWhy it matters: the why\nNot a goal: the rest\n")
    return case, folder, tmp_path / "work"


def record(spec, text="", **over):
    return {"role": spec["role"], "requested": spec["model"], "served": spec["model"], "tokens": dict(TOKENS),
            "partial": False, "text": text, "limit": None, "seconds": 1.25, "broken": None, **over}


def rule(spec, word="keep | C1 needs it"):
    return "\n".join(f"B{n} {word}" for n in re.findall(r"^B(\d+) \S+:\d", spec["prompt"], re.M))


def deliver(spec):
    """The executor's stand-in: it delivers one file, leaves junk, removes a file, and notes what it saw."""
    cwd = spec["cwd"]
    put(cwd / "src/new.py", f"x = 1\ny = 2  # {SIGNIN}\nz = '{HEADER}'\n")
    put(cwd / ".venv/x.py", "junk = 1\n")
    put(cwd / "__pycache__/y.pyc", "junk\n")
    (cwd / "gone.txt").unlink()
    Models.seen = {"failed": (cwd.parent / "failed").exists(), "review": (cwd / ".replay/review-2.md").read_text()}
    return "done"


class Models:
    """A stand-in for `call_models`: answers by role (a text, a dict of record fields, a function of the spec, or
    a list of those for successive calls) and keeps every spec it was given."""
    seen: dict = {}

    def __init__(self, **answers):
        self.calls, self.files, self.exports = [], [], []
        self.answers = {"helper": rule, "adviser_a": READY.format(one=2, two=3, differs="a new decision"),
                        "adviser_b": READY.format(one=2, two=2, differs="b new decision"), "adviser_c": "", "executor": deliver, "reviewer": "verdict: pass",
                        **answers}

    def __call__(self, specs):
        self.calls.append(specs)
        out = []
        for spec in specs:
            cwd = spec["cwd"]  # what a model could reach from its folder: a remote, borrowed objects, the files
            self.exports.append((cwd.name, sh(cwd, "rev-parse", "--show-toplevel") == str(cwd.resolve()), sh(cwd, "remote"),
                                 (cwd / ".git/objects/info/alternates").exists()))
            for path in (p for p in cwd.rglob("*") if p.is_file() and ".git" not in p.parts):
                self.files.append(path.read_text(errors="replace"))
            answer = self.answers[spec["role"]]
            answer = answer.pop(0) if isinstance(answer, list) else answer
            answer = answer(spec) if callable(answer) else answer
            out.append(record(spec, **(answer if isinstance(answer, dict) else {"text": answer})))
        return out

    @property
    def roles(self):
        return [[spec["role"] for spec in specs] for specs in self.calls]

    @property
    def prompts(self):
        return [spec["prompt"] for specs in self.calls for spec in specs]


def side(made, monkeypatch, which="A", models=None, code="c0de", **answers):
    case, folder, work = made
    models = models or Models(**answers)
    monkeypatch.setattr(sides, "call_models", models)
    return sides.run_side(case, which, 1, PLAN, folder, work, code), models


def test_the_steps_of_side_b_are_those_of_side_a_after_the_removal_helper(made, monkeypatch):
    assert sides.STEPS_A == ["advise", "pick", "brief", "execute", "review", "repair"] and sides.STEPS_B == ["remove_first"] + sides.STEPS_A
    assert side(made, monkeypatch, "A")[1].roles == [["adviser_a", "adviser_b"], ["executor"], ["reviewer"]]
    assert side(made, monkeypatch, "B", code="c0df")[1].roles == [["helper"], ["adviser_a", "adviser_b"], ["executor"], ["reviewer"]]


@pytest.mark.parametrize("which, count", [("A", 4), ("B", 5)])
def test_a_side_finishes_with_a_record_the_scorer_accepts(made, monkeypatch, which, count):
    got, models = side(made, monkeypatch, which)
    assert got["state"] == "valid" and got["reason"] == "" and "accepted" not in got
    score.checked({**got, "accepted": True}, ["PKG/T1"])
    chars = len("x = 1") + len(f"y = 2  # {SIGNIN}") + len(f"z = '{HEADER}'")
    assert got["added"] == {"total": 3, "code": 3, "tests": 0, "chars": chars}
    assert got["tokens"] == {kind: count * n for kind, n in TOKENS.items()} and got["seconds"] == count * 1.25
    assert [call["role"] for call in got["calls"]] == [role for roles in models.roles for role in roles]
    assert got["calls"][-2] == {"role": "executor", "requested": "m-exec", "served": "m-exec", "tokens": TOKENS,
                                "partial": False, "seconds": 1.25}
    assert got["served"] == [call["requested"] for call in got["calls"]] and "c0de" not in json.dumps(got)
    assert (got.get("rulings"), "rulings" in got) == (({"not_keep": 0, "came_back": 0}, True) if which == "B" else (None, False))


@pytest.mark.parametrize("link", [".replay", ".replay/attempt-1.md"])
def test_the_attempt_records_are_never_written_through_a_link_of_the_snapshot(made, tmp_path, link):
    export, outside = tmp_path / "export", tmp_path / "outside"
    put(outside / "attempt-1.md", "mine")
    (export / link).parent.mkdir(parents=True)
    (export / link).symlink_to(outside if link == ".replay" else outside / "attempt-1.md")
    assert "attempt-1.md" in sides.replay({"case": made[0]}, export)
    assert (outside / "attempt-1.md").read_text() == "mine" and [p.name for p in outside.iterdir()] == ["attempt-1.md"]
    assert not (export / ".replay").is_symlink() and not (export / ".replay/attempt-1.md").is_symlink()
    assert (export / ".replay/attempt-1.md").read_text() == "attempt 1\n"


@pytest.mark.parametrize("kind", ["link", "file"])
def test_a_replay_name_of_the_snapshot_is_not_counted_as_the_work_of_the_executor(made, monkeypatch, tmp_path, kind):
    real = past.export

    def export(archive, tree, dest):  # every export of this case holds `.replay` as a link or a plain file
        real(archive, tree, dest)
        (dest / ".replay").symlink_to(tmp_path) if kind == "link" else put(dest / ".replay", "old\n")
        return dest
    monkeypatch.setattr(past, "export", export)
    got = side(made, monkeypatch)[0]
    assert got["state"] == "valid" and got["added"]["total"] == 3
    assert json.loads((made[1] / "private/runs/c0de/deleted.json").read_text()) == ["gone.txt"]


def test_the_helper_gets_the_goal_and_the_blocks_without_records_of_a_past_task(made, monkeypatch):
    got, models = side(made, monkeypatch, "B", helper=lambda spec: rule(spec, "remove | nothing needs it"))
    helper = models.prompts[0]
    assert "Goal: the goal\nWhy it matters: the why\nNot a goal: the rest" in helper
    assert "The old text of removed lines is in `.replay/attempt-2.md`." in helper and "up to C2." in helper
    listed = re.findall(r"^B\d+ (.*)$", helper, re.M)
    assert listed == ["keep.txt:2-2 (removed lines, old file)", "src/a.py:2-6", "src/extra.py:1-1"]  # no progress.md
    assert got["rulings"] == {"not_keep": 3, "came_back": 0} and all("RULINGS" in p and "B3 remove | nothing" in p for p in models.prompts[1:-1])
    assert (made[1] / "private/runs/c0de/rulings.txt").read_text().count("\n") == 3
    ruled = [f"B{n} remove | nothing needs it | block {place}" for n, place in enumerate(listed, 1)]
    assert (made[1] / "private/runs/c0de/rulings.txt").read_text().splitlines() == ruled  # the later calls have no block list
    assert all(line in prompt for prompt in models.prompts[1:-1] for line in ruled)
    assert models.calls[0][0]["tools"] == "Read,Grep,Glob" and models.calls[0][0]["cwd"] == made[2] / "xsf-c0de/failed"


def test_side_b_of_a_case_without_a_goal_file_starts_nothing(made, monkeypatch):
    (made[1] / "frozen/goals/PKG--T1.md").unlink()
    models = Models()
    with pytest.raises(ValueError, match="PKG--T1.md"):
        side(made, monkeypatch, "B", models)
    assert models.calls == [] and not made[2].exists()


@pytest.mark.parametrize("answer", [
    "B1 keep | C1\nB2 keep | C1", "B1 keep | C1\nB1 keep | C1\nB2 keep | C1\nB3 keep | C1",
    "B1 delete | x\nB2 keep | C1\nB3 keep | C1", "B1 keep | it is needed\nB2 keep | C1\nB3 keep | C1",
    "B1 keep | C3 and C10\nB2 keep | C1\nB3 keep | C1", "B1 replace | less\nB2 keep | C1\nB3 keep | C1",
    "B1 keep | C1\nB2 keep | C1\nB3 keep | C1\nB4 keep | C1",
])
def test_a_helper_answer_that_breaks_a_rule_is_refused(made, monkeypatch, answer):
    got, models = side(made, monkeypatch, "B", helper=[answer, rule])
    assert got["state"] == "valid" and [call["role"] for call in got["calls"]][:2] == ["helper", "helper"]
    assert "Your last answer was refused:" in models.prompts[1] and models.prompts[1].startswith(models.prompts[0])
    assert got["tokens"]["input"] == 6
    got, models = side(made, monkeypatch, "B", code="c0df", helper=[answer, answer])
    assert (got["state"], got["accepted"], got["reason"], models.roles) == ("valid", False, "rulings", [["helper"], ["helper"]])
    assert got["added"] == {"total": 0, "code": 0, "tests": 0, "chars": 0} and got["rulings"] == {"not_keep": 0, "came_back": 0}
    score.checked(got, ["PKG/T1"])


def test_a_keep_that_names_a_criterion_number_and_a_replace_with_a_smaller_part_are_accepted(made, monkeypatch):
    answer = "Here are my rulings.\nB1 keep | C2 needs it\nB2 undo | back\nB3 replace | smaller: one line"
    got, models = side(made, monkeypatch, "B", helper=answer)
    assert got["rulings"] == {"not_keep": 2, "came_back": 0} and models.roles[0] == ["helper"] and len(models.roles) == 4
    assert "Here are my rulings" not in models.prompts[1] and "B3 replace | smaller: one line" in models.prompts[-2]


def brief_of(made, code="c0de"):
    return (made[1] / f"private/runs/{code}/brief.md").read_text()


@pytest.mark.parametrize("a, b, line", [
    (READY.format(one=2, two=3, differs="a"), READY.format(one=2, two=2, differs="b"),
     "pick: advice-3-a.md; runner-up: advice-3-b.md; reason: 2 vs 1 review findings cited"),
    (READY.format(one=3, two=3, differs="a"), READY.format(one=2, two=3, differs="b"),
     "pick: advice-3-b.md; runner-up: advice-3-a.md; reason: 2 vs 1 review findings cited"),
    (READY.format(one=2, two=2, differs="a"), READY.format(one=3, two=3, differs="b"),
     "pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a"),
    (READY.format(one=4, two=1, differs="a"), READY.format(one=2, two=2, differs="b"),
     "pick: advice-3-b.md; runner-up: advice-3-a.md; reason: 1 vs 0 review findings cited"),
    (READY.format(one=2, two=9, differs="a"), READY.format(one=4, two=4, differs="b"),
     "pick: advice-3-b.md; runner-up: none; reason: only passing answer"),
    (READY.format(one=2, two=3, differs="a"), "no outcome here", "pick: advice-3-a.md; runner-up: none; reason: only passing answer"),
])
def test_the_pick_counts_the_cited_blocking_findings_of_the_second_review(made, monkeypatch, a, b, line):
    got, models = side(made, monkeypatch, "A", adviser_a=a, adviser_b=b)
    text = brief_of(made)
    won = line[len("pick: advice-3-")]
    assert text.split("\n")[:5] == [line, "## Task 1: do it", "Acceptance criteria:", "- the first thing", "- the second thing"]
    assert text.endswith(f"Steps:\n1. write src/new.py\n2. stop\ndiffers-by: {won}\n") and got["state"] == "valid"
    assert models.prompts[-2].endswith(text + "\n") and "RULINGS" not in text
    assert (made[1] / "private/runs/c0de/advice-3-a.md").read_text() == a


@pytest.mark.parametrize("answer", [
    "outcome: ready\noutcome: ready\nC1 x\nC2 y\ndiffers-by: d\n1. s", "outcome: ready\nC1 x\ndiffers-by: d\n1. s",
    "outcome: ready\nC1 x\nC1 x\nC2 y\ndiffers-by: d\n1. s", "outcome: ready\nC1 x\nC2 y\nC10 z\ndiffers-by: d\n1. s",
    "outcome: ready\nC1 x\nC2 y\ndiffers-by:\n1. s", "outcome: ready\nC1 x\nC2 y\ndiffers-by: d\nno steps",
    "outcome: ready\nC1 x src/a.py:1\nC2 y\ndiffers-by: d\n1. s", "outcome: ready\nC1 x nothere.md:1\nC2 y\ndiffers-by: d\n1. s",
    "outcome: ready\nC1 x gone.txt:2-1\nC2 y\ndiffers-by: d\n1. s", "outcome: ready\nC1 x keep.txt:1\nC2 y\ndiffers-by: d\n1. s",
    "outcome: ready\nC1 x ../other/a.py:1\nC2 y\ndiffers-by: d\n1. s",
    "outcome: ready\nC1 x Makefile:99\nC2 y\ndiffers-by: d\n1. s",  # a name without an extension is a citation too
    "outcome: ready\nC1 x\nC2 y src/LICENSE:1-2\ndiffers-by: d\n1. s",
    "outcome: ready\nC1 x a/b/c/d/e/f/g/h/i/j/k/l/m/n.py:999\nC2 y\ndiffers-by: d\n1. s",
    "outcome: ready\nC1 x src/\u6587\u4ef6.py:99\nC2 y\ndiffers-by: d\n1. s",
    "outcome: ready\nC1 x review-2.md:1-999999999\nC2 y\ndiffers-by: d\n1. s",
    "outcome: ready\nC1 x Makefile:" + "9" * 4400 + "\nC2 y\ndiffers-by: d\n1. s",
])
def test_three_failed_adviser_answers_end_the_side_as_not_accepted(made, monkeypatch, answer):
    got, models = side(made, monkeypatch, "A", adviser_a=answer, adviser_b=answer, adviser_c=answer)
    assert (got["accepted"], got["reason"]) == (False, "advice-rejected")
    assert models.roles == [["adviser_a", "adviser_b"], ["adviser_c"]] and models.calls[1][0]["model"] == "m-a"
    assert "failed these checks" in models.prompts[2] and "- answer b: " in models.prompts[2]
    got, models = side(made, monkeypatch, "A", code="c0df", adviser_a=answer, adviser_b=answer,
                       adviser_c=READY.format(one=2, two=3, differs="c"))
    assert got["state"] == "valid" and "accepted" not in got and [c["role"] for c in got["calls"]][2:] == ["adviser_c", "executor", "reviewer"]
    assert brief_of(made, "c0df").startswith("pick: advice-3-c.md; runner-up: none; reason: critique adviser\n")


def test_a_citation_one_line_past_the_end_of_a_file_holds_only_after_a_line_end(made, monkeypatch):
    fits = "outcome: ready\nC1 x review-2.md:4-5 and ./gone.txt:1-2\nC2 y `.replay/extras-2.md:1`\ndiffers-by: d\n1. s"
    assert side(made, monkeypatch, "A", adviser_a=fits, adviser_b="none")[0]["state"] == "valid"
    over = fits.replace("review-2.md:4-5", "review-2.md:4-6")
    assert side(made, monkeypatch, "A", code="c0df", adviser_a=over, adviser_b=over, adviser_c=over)[0]["reason"] == "advice-rejected"


def test_a_word_before_a_number_is_a_citation_only_when_it_names_a_file(made, monkeypatch):
    plain = ("outcome: ready\nC1 keep the ratio at step:1, see line:12, sha256:1234 and F2.1:4; LICENSE:5 is no file here, src:1 a folder, .dev:1 too, "
             + "\u6587" * 84 + "step:1\n"
             "C2 y Makefile:1 and review-2.md:2\ndiffers-by: d\n1. s " + "x" * 40_000 + ":1")
    began = time.monotonic()
    assert side(made, monkeypatch, "A", adviser_a=plain, adviser_b="none")[0]["state"] == "valid"
    assert time.monotonic() - began < 5  # a very long unbroken word does not slow the check down


DISPUTE = "outcome: dispute\ndispute: {what}\nC1 x\nC2 y\ndiffers-by: d\n1. s\n"


@pytest.mark.parametrize("answer", [DISPUTE.format(what="review-2.md:2"), DISPUTE.format(what="`.replay/review-2.md:3`"),
                                    DISPUTE.format(what="C2"), "outcome: dispute\ndispute: review-2.md:2\n"])
def test_a_valid_dispute_ends_the_side_as_not_accepted(made, monkeypatch, answer):
    got, models = side(made, monkeypatch, "A", adviser_b=answer)
    assert (got["accepted"], got["reason"], models.roles) == (False, "dispute", [["adviser_a", "adviser_b"]])


@pytest.mark.parametrize("what", ["review-2.md:4", "the whole review", "review-1.md:1", "C7", "review-2.md:2-3"])
def test_a_dispute_that_does_not_count_is_checked_like_a_ready_answer(made, monkeypatch, what):
    got, models = side(made, monkeypatch, "A", adviser_a=DISPUTE.format(what=what), adviser_b="none")
    assert got["state"] == "valid" and "accepted" not in got and models.roles[-2] == ["executor"]
    bare = f"outcome: dispute\ndispute: {what}\n"
    assert side(made, monkeypatch, "A", code="c0df", adviser_a=bare, adviser_b=bare, adviser_c=bare)[0]["reason"] == "advice-rejected"
    none = "outcome: dispute\nC1 x\nC2 y\ndiffers-by: d\n1. s\n"
    assert side(made, monkeypatch, "A", code="c0e0", adviser_a=none, adviser_b="none")[0]["state"] == "valid"


def test_the_executor_works_in_a_fresh_start_export_and_only_its_work_is_saved(made, parent, monkeypatch):
    parent(ANTHROPIC_CUSTOM_HEADERS=f"x-short: abc\nx-made-up: {HEADER}")  # a header value of the parent environment
    got, models = side(made, monkeypatch, "B")
    saved, work = made[1] / "private/runs/c0de", made[2]
    assert Models.seen == {"failed": False, "review": REVIEW2}
    # each folder a model works in is its own repository, without a remote and without borrowed objects
    assert models.exports == [("failed", True, "", False)] * 3 + [("start", True, "", False)] * 2
    assert models.calls[-2][0]["tools"] == "default" and models.calls[-2][0]["cwd"] == work / "xsf-c0de/start"
    assert sorted(p.relative_to(saved / "final").as_posix() for p in (saved / "final").rglob("*") if p.is_file()) == ["src/new.py"]
    assert (saved / "final/src/new.py").read_text() == "x = 1\ny = 2  # [REDACTED]\nz = '[REDACTED]'\n"
    assert json.loads((saved / "deleted.json").read_text()) == ["gone.txt"]
    assert sorted(p.name for p in saved.iterdir()) == ["advice-3-a.md", "advice-3-b.md", "brief.md", "deleted.json", "final", "review-3.md", "rulings.txt"]
    assert not (work / "xsf-c0de").exists() and work.is_dir() and not list(work.iterdir())
    everything = "\n".join(models.prompts + models.files + [p.read_text() for p in saved.rglob("*") if p.is_file()])
    assert not [mark for mark in (*MARKS, str(past.ROOT)) if mark in everything] and "review of attempt 2" in everything


def test_a_leaked_historical_text_would_be_seen(made, monkeypatch):
    made[0]["inputs"]["attempts"]["1"]["attempt"] = f"attempt 1 {MARKS[1]}\n"  # the double that leaks
    got, models = side(made, monkeypatch, "A")
    assert MARKS[1] in "\n".join(models.files) and MARKS[1] not in "\n".join(models.prompts)


def test_the_work_folder_of_a_run_is_removed_after_an_error_too(made, monkeypatch):
    def fails(spec):
        assert spec["cwd"].parent == made[2] / "xsf-c0de"
        raise RuntimeError("the executor's stand-in fails")
    with pytest.raises(RuntimeError):
        side(made, monkeypatch, "A", executor=fails)
    assert not list(made[2].iterdir())


@pytest.mark.parametrize("cause", ["served-model", "outside-read", "service-error", "no-tokens"])
def test_a_broken_call_gives_a_broken_record(made, monkeypatch, cause):
    got, models = side(made, monkeypatch, "B", adviser_b={"broken": [cause, "the detail"], "tokens": None})
    assert (got["state"], got["reason"]) == ("broken", f"{cause}: the detail") and models.roles[-1] == ["adviser_a", "adviser_b"]
    assert not {"accepted", "added", "tokens"} & set(got) and [c["role"] for c in got["calls"]] == ["helper", "adviser_a", "adviser_b"]
    assert "tokens" not in got["calls"][2] and got["calls"][1]["tokens"] == TOKENS and got["seconds"] == 3.75
    score.checked(got, ["PKG/T1"])
    got, _ = side(made, monkeypatch, "A", code="c0df", executor={"broken": [cause, "the detail"]})
    assert got["state"] == "broken" and got["tokens"]["output"] == 12 and "added" not in got


@pytest.mark.parametrize("fields, reason", [
    ({"limit": "turns"}, "limit: executor turns"), ({"limit": "time"}, "limit: executor time"),
    ({"limit": "time", "partial": True}, "limit: executor time (tokens partial)"),
    ({"limit": "time", "partial": True, "tokens": None}, "limit: executor time (tokens partial)"),
])
def test_a_limit_ends_the_side_as_not_accepted(made, monkeypatch, fields, reason):
    got, _ = side(made, monkeypatch, "A", executor=fields)
    assert (got["state"], got["accepted"], got["reason"]) == ("valid", False, reason) and got["added"]["total"] == 0
    score.checked(got, ["PKG/T1"])
    got, models = side(made, monkeypatch, "A", code="c0df", adviser_a={"limit": "turns"}, adviser_b={"broken": ["no-tokens", "d"]})
    assert got["state"] == "broken" and models.roles == [["adviser_a", "adviser_b"]]
    assert side(made, monkeypatch, "A", code="c0e0", adviser_b={"limit": "turns"})[0]["reason"] == "limit: adviser_b turns"


def scripted(given):
    """The transcript a stand-in process writes, by the role its output folder names."""
    prompt_text, said = given["prompt"], f"it says {SIGNIN}"
    if prompt_text.startswith("You are a read-only adviser"):
        text = READY.format(one=2, two=3, differs=said)
    elif prompt_text.startswith("You are a read-only helper"):
        text = rule({"prompt": prompt_text}, f"keep | C1 {said}")
    else:
        text = "done"
    return [reply(given["model"]), {**result(), "result": text}]


def test_no_sign_in_value_reaches_a_saved_file_or_the_record(made, monkeypatch, stand):
    real = sides.call_models
    monkeypatch.setattr(Stand, "records", scripted)
    got, _ = side(made, monkeypatch, "B", lambda specs: real(specs, Stand))
    saved = made[1] / "private/runs/c0de"
    assert got["state"] == "valid" and got["rulings"] == {"not_keep": 0, "came_back": 0} and len(got["calls"]) == 5
    texts = {p.name: p.read_text() for p in saved.rglob("*") if p.is_file()}
    assert {"1-helper.jsonl", "2-adviser_a.jsonl", "3-adviser_b.stderr.log", "4-executor.jsonl", "rulings.txt", "brief.md"} <= set(texts)
    assert not [name for name, text in texts.items() if SIGNIN in text or str(past.ROOT) in text] and SIGNIN not in json.dumps(got)
    assert "[REDACTED]" in texts["rulings.txt"] and "[REDACTED]" in texts["advice-3-b.md"] and "[REDACTED]" in texts["brief.md"]
    monkeypatch.setattr(Stand, "records", lambda given: [reply(given["model"], tool=("Read", {"file_path": f"/nowhere/{SIGNIN}/x"})),
                                                         result()])
    got, _ = side(made, monkeypatch, "B", lambda specs: real(specs, Stand), code="c0df")
    assert (got["state"], got["reason"]) == ("broken", "outside-read: /nowhere/[REDACTED]/x")
    assert not [p for p in (made[1] / "private/runs/c0df").rglob("*") if p.is_file() and SIGNIN in p.read_text()]


# ---- Task 5: the command run

BREAK = {"broken": ["service-error", "the detail"]}
FIRST = run_order(run.SEED, 1, ["PKG/T1"], ["A", "B"])[0][1]  # the side that runs first in repeat 1 of the pilot
OTHER = "AB".replace(FIRST, "")


@pytest.fixture
def bench(made, monkeypatch, tmp_path, capsys):
    """The made-up case as the only pilot case of a whole experiment folder. Returns a function that starts
    `run_cases` with a stand-in for the models and gives the return value, the stand-in and what was printed."""
    case, folder, work = made
    monkeypatch.setattr(past, "ROOT", tmp_path / "repo")
    put(folder / "PLAN.md", (run.HERE / "PLAN.md").read_text())
    trees = {role: entry["tree"] for role, entry in case["snapshots"].items()}
    put(folder / "frozen/cases.json", json.dumps({"scored": [], "pilot": ["PKG/T1"], "reserve": [], "replaced": [],
                                                  "cases": {"PKG/T1": {"package": "PKG", "task": "1", **trees}}}))
    put(folder / "frozen/snapshots.json", json.dumps({"PKG/T1": case["snapshots"]}))

    def go(models=None, **more):
        models = models or Models()
        monkeypatch.setattr(sides, "call_models", models)
        code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
        return code, models, capsys.readouterr()
    return go


def held(folder, kind="pilot"):
    return {p.name: p.read_bytes() for p in sorted((folder / f"private/held/{kind}").glob("*.json"))}


def lines_of(folder, name="pilot.jsonl"):
    return [json.loads(x) for x in (folder / name).read_text().splitlines()] if (folder / name).exists() else []


def sides_run(models):
    """The side of every run the stand-in saw, in order: side B starts with the helper, side A with the advisers."""
    out, before = [], None
    for roles in models.roles:
        if roles == ["helper"] or (roles[0] == "adviser_a" and before != ["helper"]):
            out.append("B" if roles == ["helper"] else "A")
        before = roles
    return out


def judge_of(seen):
    def judge(records):
        seen.append([(r["side"], r["repeat"]) for r in records])
        return [{**{k: v for k, v in r.items() if k != "code"}, "accepted": True} for r in records]
    return judge


def test_run_holds_the_four_runs_of_the_pilot_case_and_leaves_no_work_entry(bench, made):
    code, models, out = bench()
    folder, work = made[1], made[2]
    got = [json.loads(text) for text in held(folder).values()]
    assert code == 0 and sorted((r["side"], r["repeat"]) for r in got) == [("A", 1), ("A", 2), ("B", 1), ("B", 2)]
    assert {r["freeze"] for r in got} == {run.SEED} and not [r for r in got if "accepted" in r or "line" in r]
    for r in got:
        score.checked({**{k: v for k, v in r.items() if k != "freeze"}, "accepted": True}, ["PKG/T1"])
    assert not (folder / "pilot.jsonl").exists() and not (folder / "results.jsonl").exists()
    assert work.is_dir() and not list(work.glob("xsf-*"))
    assert out.out.count("ran: ") == 4 and out.out.splitlines()[-1] == (
        "valid lines 0, held records waiting 4, held records of another freeze text 0")
    codes = json.loads((folder / "private/codes.json").read_text())
    assert sorted(codes) == sorted(name[:-5] for name in held(folder)) and all(re.fullmatch("[0-9a-f]{16}", c) for c in codes)
    # in each repeat the two sides of the case run directly after each other, in the order run_order gives
    assert sides_run(models) == [s for n in (1, 2) for _, s in run_order(run.SEED, n, ["PKG/T1"], ["A", "B"])]


def test_a_stopped_run_goes_on_where_it_stopped(bench, made, capsys):
    count = iter(range(9))

    def stops(spec):
        if next(count) == 2:
            raise KeyboardInterrupt
        return deliver(spec)
    with pytest.raises(KeyboardInterrupt):
        bench(Models(executor=stops))
    before = held(made[1])
    assert len(before) == 2 and not list(made[2].glob("xsf-*")) and capsys.readouterr().out.count("ran: ") == 2
    code, models, out = bench()
    after = held(made[1])
    assert code == 0 and len(sides_run(models)) == 2 and out.out.count("skipped: ") == 2 and out.out.count("ran: ") == 2
    assert len(after) == 4 and {name: after[name] for name in before} == before
    code, models, out = bench()
    assert code == 0 and models.calls == [] and held(made[1]) == after and out.out.count("skipped: ") == 4
    assert len(json.loads((made[1] / "private/codes.json").read_text())) == 5  # the crashed run left a code and no record


def test_a_side_that_breaks_once_is_run_again_at_once(bench, made):
    code, models, out = bench(Models(executor=[BREAK, deliver, deliver, deliver, deliver]))
    assert code == 0 and len(held(made[1])) == 4 and len(sides_run(models)) == 5
    assert [(x["state"], x["side"], x["repeat"]) for x in lines_of(made[1])] == [("broken", FIRST, 1)]
    assert f"broken: PKG/T1 repeat 1 side {FIRST}: service-error: the detail\n" in out.out
    score.checked(lines_of(made[1])[0], ["PKG/T1"])


def test_a_side_that_breaks_twice_pauses_the_command_and_its_pair_is_left_out(bench, made):
    code, models, out = bench(Models(executor=[BREAK, BREAK]))
    assert code == 3 and not held(made[1]) and len(sides_run(models)) == 2 and not list(made[2].glob("xsf-*"))
    assert [(x["state"], x["side"], x["repeat"]) for x in lines_of(made[1])] == [("broken", FIRST, 1)] * 2
    assert out.out.splitlines()[-1] == f"paused: PKG/T1 repeat 1 side {FIRST} broke twice; the pair is left out"
    code, models, out = bench()
    assert code == 0 and len(sides_run(models)) == 2 and len(lines_of(made[1])) == 2
    assert sorted(json.loads(text)["repeat"] for text in held(made[1]).values()) == [2, 2]
    assert f"skipped: PKG/T1 repeat 1 side {FIRST}: it broke twice\n" in out.out
    assert f"skipped: PKG/T1 repeat 1 side {OTHER}: the other side of its pair broke twice\n" in out.out


def test_the_finished_side_of_a_pair_is_judged_when_the_other_side_breaks_twice(bench, made):
    seen = []
    code, models, out = bench(Models(executor=[deliver, BREAK, BREAK]), judge=judge_of(seen))
    assert code == 3 and seen == [[(FIRST, 1)]] and out.out.splitlines()[-1].startswith("paused: ")
    assert [(x["state"], x["side"]) for x in lines_of(made[1])] == [("broken", OTHER), ("broken", OTHER), ("valid", FIRST)]
    assert ["line" in json.loads(text) for text in held(made[1]).values()] == [True]


def test_the_finished_side_is_judged_when_the_run_is_interrupted(bench, made):
    seen, count = [], iter(range(9))

    def stops(spec):
        if next(count) == 1:
            raise KeyboardInterrupt
        return deliver(spec)
    with pytest.raises(KeyboardInterrupt):
        bench(Models(executor=stops), judge=judge_of(seen))
    assert seen == [[(FIRST, 1)]] and [(x["state"], x["side"]) for x in lines_of(made[1])] == [("valid", FIRST)]
    assert not list(made[2].glob("xsf-*"))


def test_the_saved_final_files_keep_an_executable_bit_the_executor_set(made, monkeypatch):
    def marks(spec):
        put(spec["cwd"] / "src/tool.sh", "#!/bin/sh\n")
        (spec["cwd"] / "src/tool.sh").chmod(0o755)
        (spec["cwd"] / "Makefile").chmod(0o755)  # a change of the bit alone
        return deliver(spec)
    side(made, monkeypatch, "B", executor=marks)
    final = made[1] / "private/runs/c0de/final"
    assert {p.relative_to(final).as_posix(): bool(p.stat().st_mode & 0o100) for p in final.rglob("*") if p.is_file()} == {
        "Makefile": True, "src/new.py": False, "src/tool.sh": True}


def test_a_side_with_one_broken_line_in_the_file_gets_exactly_one_more_run(bench, made):
    old = json.dumps({"case": "PKG/T1", "side": FIRST, "repeat": 1, "state": "broken", "reason": "service-error: x"}) + "\n"
    put(made[1] / "pilot.jsonl", old)
    code, models, out = bench(Models(executor=[BREAK, deliver]))
    assert code == 3 and len(sides_run(models)) == 1 and not held(made[1])
    assert (made[1] / "pilot.jsonl").read_text().startswith(old) and len(lines_of(made[1])) == 2


def test_a_judge_gets_the_two_records_of_a_pair_and_its_lines_are_appended_once(bench, made):
    seen = []
    code, models, out = bench(judge=judge_of(seen))
    lines, text = lines_of(made[1]), (made[1] / "pilot.jsonl").read_bytes()
    assert code == 0 and [sorted(x) for x in seen] == [[("A", 1), ("B", 1)], [("A", 2), ("B", 2)]]
    assert len(lines) == 4 and all(x["accepted"] is True and "freeze" not in x for x in lines)
    for x in lines:
        score.checked(x, ["PKG/T1"])
    assert all(json.loads(x)["line"] in lines for x in held(made[1]).values()) and not (made[1] / "results.jsonl").exists()
    assert out.out.splitlines()[-1] == "valid lines 4, held records waiting 0, held records of another freeze text 0"
    code, models, out = bench(judge=judge_of(seen))
    assert code == 0 and models.calls == [] and len(seen) == 2 and (made[1] / "pilot.jsonl").read_bytes() == text


def test_a_stop_between_the_mark_and_the_append_is_made_good_exactly_once(bench, made, monkeypatch):
    seen, real = [], run.atomic_write

    def stops(path, text):
        if path.name == "pilot.jsonl":
            raise KeyboardInterrupt
        real(path, text)
    monkeypatch.setattr(run, "atomic_write", stops)
    with pytest.raises(KeyboardInterrupt):
        bench(judge=judge_of(seen))
    monkeypatch.setattr(run, "atomic_write", real)
    marked = [json.loads(x)["line"] for x in held(made[1]).values() if "line" in json.loads(x)]
    assert len(marked) == 1 and not lines_of(made[1])
    code, models, out = bench()  # no judge: the marked line is still appended
    assert code == 0 and lines_of(made[1]) == marked
    code, models, out = bench(judge=judge_of(seen))
    lines, given = lines_of(made[1]), [one for call in seen for one in call]
    assert lines.count(marked[0]) == 1 and sorted((x["side"], x["repeat"]) for x in lines) == [("A", 1), ("A", 2), ("B", 1), ("B", 2)]
    assert given.count((marked[0]["side"], marked[0]["repeat"])) == 1
    # a person marks the line as superseded: it is not appended again, and its run is made once more and held
    put(made[1] / "pilot.jsonl", "".join(json.dumps({**x, **({"superseded": True} if x == marked[0] else {})}) + "\n" for x in lines))
    code, models, out = bench()
    assert code == 0 and len(lines_of(made[1])) == 4 and len(sides_run(models)) == 1
    assert out.out.splitlines()[-1] == "valid lines 3, held records waiting 1, held records of another freeze text 0"


def test_held_records_of_another_kind_or_another_freeze_text_are_left_alone(bench, made, monkeypatch):
    monkeypatch.setattr(score, "reachable", lambda *_: True)  # one made-up case cannot reach the ten pairs
    folder = made[1]
    bench()
    pilot = held(folder)
    drawn = json.loads((folder / "frozen/cases.json").read_text())
    put(folder / "frozen/cases.json", json.dumps({**drawn, "scored": ["PKG/T1"], "pilot": []}))
    monkeypatch.setattr(freeze, "verify", lambda folder: [])  # the made-up manifest lists nothing
    put(folder / "frozen/manifest.json", json.dumps({"overall": "freeze-one"}))
    stale = {"case": "PKG/T1", "side": "A", "repeat": 1, "state": "valid", "freeze": "freeze-zero"}
    put(folder / "private/held/scored/0000.json", json.dumps(stale))
    seen = []
    code, models, out = bench(pilot=False, judge=judge_of(seen))
    assert code == 0 and len(sides_run(models)) == 4 and sum(map(len, seen)) == 4
    assert sides_run(models) == [s for n in (1, 2) for _, s in run_order("freeze-one", n, ["PKG/T1"], ["A", "B"])]
    assert len(lines_of(folder, "results.jsonl")) == 4 and not (folder / "pilot.jsonl").exists()
    assert out.out.splitlines()[-1] == "valid lines 4, held records waiting 0, held records of another freeze text 1"
    assert json.loads(held(folder, "scored")["0000.json"]) == stale and held(folder) == pilot


def test_run_starts_no_call_without_what_it_needs(bench, made, tmp_path):
    folder, work, repo, home = made[1], made[2], tmp_path / "repo", tmp_path / "realhome"

    def refused(word, **more):
        code, models, out = bench(**more)
        assert code == 2 and models.calls == [] and not held(folder), word
        assert word in out.err and out.err.count("\n") == 1 and out.err.startswith("error: ")
    refused("the scored run needs the freeze of part 07", pilot=False)
    put(home / "xsf-mine/keep.txt", "k")
    put(repo / "xsf-mine/keep.txt", "k")
    for place in (repo / "work", repo, home, tmp_path):  # inside the checkout, the checkout, the home folder, above both
        refused("work folder", work=place)
    assert (home / "xsf-mine/keep.txt").exists() and (repo / "xsf-mine/keep.txt").exists() and not (repo / "work").exists()
    put(work / "xsf-run.lock", str(os.getpid()))
    put(work / "xsf-theirs/x.txt", "1")
    refused("one run at a time")
    assert (work / "xsf-theirs/x.txt").exists() and (work / "xsf-run.lock").read_text() == str(os.getpid())
    (work / "xsf-run.lock").unlink()
    (folder / "frozen/goals/PKG--T1.md").unlink()
    refused("PKG--T1.md")


def test_a_work_folder_of_another_user_or_open_to_others_is_refused_and_a_safe_one_is_owner_only(bench, made, monkeypatch):
    work = made[2]
    put(work / "xsf-theirs/x.txt", "1")

    def refused():
        code, models, out = bench()
        assert code == 2 and models.calls == [] and "belongs to another user or others may write to it" in out.err
        assert out.err.count("\n") == 1 and (work / "xsf-theirs/x.txt").exists() and not (work / "xsf-run.lock").exists()
    work.chmod(0o777)  # the shared temporary folder lets any user make this name first
    refused()
    work.chmod(0o755)
    with monkeypatch.context() as other:
        other.setattr(os, "getuid", lambda: work.stat().st_uid + 1)
        refused()
    assert bench()[0] == 0 and work.stat().st_mode & 0o777 == 0o700


def test_a_work_folder_that_is_a_link_is_refused_also_when_its_target_is_safe(bench, tmp_path):
    target, link = tmp_path / "target", tmp_path / "link"
    put(target / "xsf-theirs/x.txt", "1")
    target.chmod(0o755)
    link.symlink_to(target)
    code, models, out = bench(work=link)
    assert code == 2 and models.calls == [] and "is a link" in out.err and out.err.count("\n") == 1
    assert (target / "xsf-theirs/x.txt").exists() and target.stat().st_mode & 0o777 == 0o755


def test_a_link_made_after_the_name_was_looked_at_is_refused_too(bench, tmp_path, monkeypatch):
    target, late, real = tmp_path / "target", tmp_path / "late", Path.mkdir
    put(target / "xsf-theirs/x.txt", "1")
    target.chmod(0o755)

    def mkdir(path, *args, **kwargs):  # another user makes the name between the look and the folder
        if path == late and not late.is_symlink():
            late.symlink_to(target)
        return real(path, *args, **kwargs)
    monkeypatch.setattr(Path, "mkdir", mkdir)
    code, models, out = bench(work=late)
    assert code == 2 and models.calls == [] and out.err.count("\n") == 1
    assert (target / "xsf-theirs/x.txt").exists() and target.stat().st_mode & 0o777 == 0o755


def test_leftovers_named_xsf_are_removed_and_other_entries_of_the_work_folder_stay(bench, made):
    work, seen = made[2], []
    put(work / "xsf-dead/failed/x.txt", "old")
    put(work / "xsf-run.lock", "999999999")  # a process that does not exist
    put(work / "other/keep.txt", "k")
    put(work / "note.txt", "n")
    first = READY.format(one=2, two=3, differs="a")
    code, _, _ = bench(Models(adviser_a=lambda spec: seen.append((work / "xsf-dead").exists()) or first))
    assert code == 0 and len(seen) == 4 and not any(seen)
    assert sorted(p.name for p in work.iterdir()) == ["note.txt", "other"] and (work / "other/keep.txt").read_text() == "k"


def test_a_terminate_signal_ends_the_command_through_its_cleanup(bench, made):
    before = signal.getsignal(signal.SIGTERM)
    with pytest.raises(SystemExit) as stop:
        bench(Models(executor=lambda spec: os.kill(os.getpid(), signal.SIGTERM)))
    assert stop.value.code == 143 and not list(made[2].glob("xsf-*")) and signal.getsignal(signal.SIGTERM) is before


def test_the_command_run_has_the_options_pilot_and_work(monkeypatch, capsys, tmp_path):
    with pytest.raises(SystemExit):
        run.main(["run", "--help"])
    out = capsys.readouterr().out
    assert "--pilot" in out and "--work" in out
    seen = []
    monkeypatch.setattr(run, "run_cases", lambda **given: seen.append(given) or 0)
    monkeypatch.setattr(run, "UNCONFINED_SEATS_ALLOWED", True, raising=False)
    assert run.main(["run", "--pilot", "--work", str(tmp_path)]) == 0 and run.main(["run"]) == 0
    assert [{k: v for k, v in x.items() if k != "judge"} for x in seen] == [{"pilot": True, "work": tmp_path},
                                                                          {"pilot": False, "work": None}]


@pytest.mark.parametrize("options", [[], ["--pilot"]], ids=["scored", "pilot"])
def test_the_command_run_is_refused_while_the_executor_and_fixer_seats_are_not_confined(monkeypatch, capsys, options):
    monkeypatch.setattr(run, "run_cases", lambda **given: pytest.fail("a run started"))
    assert run.main(["run", *options]) == 2
    assert "executor and fixer" in capsys.readouterr().err


# ---- Task 6: the command trial

IDS = list(dict.fromkeys(score.plan_values(run.HERE / "PLAN.md")["seats"][seat]
                         for seat in ("helper", "adviser_a", "adviser_b", "executor", "reviewer", "judge")))


@pytest.fixture
def tried(parent, monkeypatch, tmp_path):
    """Returns a function that starts `trial` with a stand-in for the models; `bad` maps an id to record fields."""
    folder, work = tmp_path / "folder", tmp_path / "work"
    put(folder / "PLAN.md", (run.HERE / "PLAN.md").read_text())

    def go(bad=None, **more):
        seen = []

        def answers(specs, process_cls=None):
            for spec in specs:
                seen.append({**spec, "empty": spec["cwd"].is_dir() and not list(spec["cwd"].iterdir())})
            return [{**record(spec), "models": [spec["model"]], "timed": True, **(bad or {}).get(spec["model"], {})}
                    for spec in specs]
        monkeypatch.setattr(sides, "call_models", answers)
        return run.trial(folder, work=work, **more), seen, folder, work
    return go


def test_trial_makes_one_short_call_without_tools_per_different_seat_id(tried, capsys):
    code, seen, folder, work = tried()
    assert code == 0 and len(IDS) == 6 and [spec["model"] for spec in seen] == IDS
    for n, spec in enumerate(seen, 1):
        assert (spec["role"], spec["tools"], spec["limits"]) == ("trial", "", {"turns": 1, "seconds": 120})
        assert spec["prompt"] == "Reply with the one word: ready" and spec["empty"] and spec["cwd"] == work / f"xsf-trial-{n}"
        assert spec["scratch"].parent == work and spec["scratch"].name.startswith("xsf-") and spec["scratch"] != spec["cwd"]
        assert spec["keep"] == folder / f"private/trial/{n}.jsonl"
    got = json.loads((folder / "private/trial.json").read_text())
    assert got == [{"requested": i, "served": i, "tokens": TOKENS, "partial": False, "seconds": 1.25, "models": [i],
                    "timed": True} for i in IDS]
    assert work.is_dir() and not list(work.glob("xsf-*")) and capsys.readouterr().out.count("\n") == 6


@pytest.mark.parametrize("fields", [{"broken": ["served-model", "requested x, served y"]}, {"served": "another"},
                                    {"partial": True}, {"tokens": None}])
def test_trial_reports_an_id_that_was_not_served_by_itself_and_tries_no_other(tried, capsys, fields):
    code, seen, folder, _ = tried({IDS[2]: fields})
    got = json.loads((folder / "private/trial.json").read_text())
    assert code == 1 and [spec["model"] for spec in seen] == IDS and len(got) == 6
    assert [e["requested"] for e in got if e.get("served") == e["requested"]] == [i for i in IDS if i != IDS[2] or "tokens" in fields
                                                                                  or "partial" in fields]
    if "broken" in fields:
        assert got[2] == {"requested": IDS[2], "broken": ["served-model", "requested x, served y"]}
    assert [line.split(": ")[0] for line in capsys.readouterr().out.splitlines() if "not confirmed" in line] == [IDS[2]]


def test_trial_with_a_named_id_calls_only_that_id(tried, monkeypatch, tmp_path):
    def real():  # the record of a real trial in this checkout, when one was made
        return [(str(p), p.stat().st_mtime_ns) for p in sorted((run.HERE / "private").glob("trial*/*"))
                + sorted((run.HERE / "private").glob("trial.json"))]
    before = real()
    code, seen, folder, _ = tried(ids=["muse-wonder-1.0"])
    assert code == 0 and [spec["model"] for spec in seen] == ["muse-wonder-1.0"]
    assert real() == before and json.loads((folder / "private/trial.json").read_text())[0]["requested"] == "muse-wonder-1.0"
    given = []
    monkeypatch.setattr(run, "trial", lambda **named: given.append(named) or 0)
    assert run.main(["trial", "--id", "a", "--id", "b", "--work", str(tmp_path)]) == 0 and run.main(["trial"]) == 0
    assert given == [{"ids": ["a", "b"], "work": tmp_path}, {"ids": None, "work": None}]


def test_the_reader_names_the_models_of_the_usage_table_and_whether_a_duration_was_given(tmp_path):
    def read(*records):
        return sides.read_call("\n".join(json.dumps(r) for r in records), "m", 0, tmp_path, tmp_path)
    got = read(reply(), result(table={"m": entry()}))
    assert (got["models"], got["timed"]) == (["m"], True)
    late = result()
    del late["duration_ms"]
    assert (read(reply(), late)["models"], read(reply(), late)["timed"], read(reply())["timed"]) == ([], False, False)
