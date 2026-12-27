8a3280b2e81ef221d242a59039cfc2822f5d6f91
Review one task for spec compliance.

Task brief: 
## Task 2: Apply the rule to a session

Depends on: Task 1

New module `.dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py` with tests in `.dev/eval-workspaces/exp-cost-recording/tests/test_recorderrule.py`. For one session file: R is the `main_plus_helpers` figure and T the `total` figure of `record._totals_check` (given `sessions.replies` of the main file and `sessions.merge_replies` of the main and `sessions.helper_files` replies, as `record.rows` does); F comes from `savedsum`. For every requested model in R, F or T and each of the four token kinds the session fails when R differs from F, or R is above T, or `(T - R) * 100 > 3 * T` in whole numbers. A missing figure is 0, so (F5) a model with a non-zero count only in T, R or F fails. A session with no running total is reported `not-checked`. `python -m expcost.recorderrule <session file> ...` prints one JSON object per session: id, `pass`, `fail` or `not-checked`, and per model and kind F, R, T and the reasons. A file either sum refuses is reported `fail` with the error's file and line.

Acceptance criteria:
- A test each for: equal sums pass; a shortfall of exactly 3% passes and one token more fails; R above T fails; R differing from F fails (with the recorder's figure replaced in the test); a total of 0 with a sum of 0 passes; a model only in T fails; no running total gives `not-checked`; a refused file gives `fail`.
- One test removes from a made-up session a reply worth more than 3% of its total and the session fails; a second removes one worth less and records that the session still passes.
- (F2) One test where one token kind is more than 3% short while all kinds together are under 3%, and one where one model is more than 3% short while all models together are under 3%; the session fails in both.
- No message or command text of a made-up session appears in the output.
- `record._totals_check`, `record.rows` and `explore.compare` are unchanged and their tests still pass.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t2-tests.md`), and `./artifacts/t2-red.md` shows the new tests failing before the module.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/explore.py:101
Global constraints: 
## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/`, `.claude/` or `.dev/issues/`.
- `expcost/sessions.py`, `expcost/record.py`, `expcost/survey.py` and `expcost/explore.py` are not changed.
- Saved session files are read where they are. Keep no message text and no command text; copy no session file into the repository.
- No eligibility walk, no choice of the 12, no verdict on the recorder and no paid model call.
- Nothing is frozen until Task 1 and Task 2 are complete and their tests pass.
Start sha: 8a3280b2e81ef221d242a59039cfc2822f5d6f91
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-cost-recording/expcost/explore.py b/.dev/eval-workspaces/exp-cost-recording/expcost/explore.py
deleted file mode 100644
index fa51284f76..0000000000
--- a/.dev/eval-workspaces/exp-cost-recording/expcost/explore.py
+++ /dev/null
@@ -1,108 +0,0 @@
-"""Compare a session's reply sums with the client's running total, per model and token kind.
-
-`python -m expcost.explore <session file> [<session file> ...]` prints one JSON object per session. It holds ids,
-model names, counts and sums only, never message or command text. Standard library and `expcost` only.
-"""
-
-import json
-import sys
-from pathlib import Path
-
-from expcost import sessions
-from expcost.record import _by_requested
-
-KINDS = sessions.TOKEN_NAMES
-
-
-def _scan(path):
-    """One file: its synthetic lines, the line of each reply's last line, and the line of its last running total."""
-    synthetic, last_line, last_total = 0, {}, None
-    for number, record in sessions.records(path):
-        if record["type"] == "cost-state":
-            last_total = number
-        elif record["type"] == "assistant":
-            message = record.get("message") or {}
-            if message.get("model") == sessions.SYNTHETIC:
-                synthetic += 1
-            else:
-                last_line[message.get("id")] = number
-    return synthetic, last_line, last_total
-
-
-def _counted(reply_list):
-    return {"count": len(reply_list), "by_model": _by_requested(reply_list)}
-
-
-def _falls(totals):
-    """How many times a running total is lower than the one before in any model and token kind."""
-    return sum(
-        any(
-            after["by_model"].get(model, {}).get(kind, 0) < counts[kind]
-            for model, counts in before["by_model"].items()
-            for kind in KINDS
-        )
-        for before, after in zip(totals, totals[1:])
-    )
-
-
-def compare(session_path):
-    session_path = Path(session_path)
-    totals = sessions.running_totals(session_path)
-    if not totals:
-        return {"session": session_path.stem, "running_totals": 0}
-    helpers = sessions.helper_files(session_path)
-    main = sessions.replies(session_path)
-    of_helpers = [sessions.replies(path) for path in helpers.values()]
-    merged = sessions.merge_replies([main, *of_helpers])
-    synthetic, last_line, last_total = _scan(session_path)
-    synthetic += sum(_scan(path)[0] for path in helpers.values())
-
-    files_of = {}
-    for reply_list in [main, *of_helpers]:
-        for reply in reply_list:
-            files_of[reply["call_id"]] = files_of.get(reply["call_id"], 0) + 1
-    main_ids = {reply["call_id"] for reply in main}
-
-    total = totals[-1]["by_model"]
-    sums = {"main": _by_requested(main), "main_plus_helpers": _by_requested(merged)}
-    zero = dict.fromkeys(KINDS, 0)
-    models = {}
-    for model in sorted({*total, *sums["main_plus_helpers"]}):
-        client = total.get(model, zero)
-        own, every = (sums[name].get(model, zero) for name in ("main", "main_plus_helpers"))
-        models[model] = {
-            "total": client,
-            "main": own,
-            "main_plus_helpers": every,
-            "main_diff": {kind: own[kind] - client[kind] for kind in KINDS},
-            "with_helpers_diff": {kind: every[kind] - client[kind] for kind in KINDS},
-        }
-    return {
-        "session": session_path.stem,
-        "running_totals": len(totals),
-        "last_total_line": last_total,
-        "models": models,
-        "facts": {
-            "replies_after_total": _counted([r for r in main if last_line[r["call_id"]] > last_total]),
-            # Replies that only helper files hold.
-            "helper_files": {
-                "count": len(helpers),
-                "by_model": _by_requested([r for r in merged if r["call_id"] not in main_ids]),
-            },
-            "ids_in_several_files": _counted([r for r in merged if files_of[r["call_id"]] > 1]),
-            "synthetic_lines": synthetic,
-            "only_in_total": sorted(set(total) - set(sums["main_plus_helpers"])),
-            "only_in_replies": sorted(set(sums["main_plus_helpers"]) - set(total)),
-            "total_falls": _falls(totals),
-        },
-    }
-
-
-def main(argv):
-    for path in argv:
-        print(json.dumps(compare(path), sort_keys=True), flush=True)
-    return 0
-
-
-if __name__ == "__main__":
-    sys.exit(main(sys.argv[1:]))

--- new file (not in the start snapshot): .dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py
"""The recorder pass rule of issue 1666 part 02 (Decide run 20261227T074224Z-jev-guard-1790-1666, decision d4).

Per requested model and token kind: the recorder's sum R equals the separately computed saved-reply sum F, is not
above the client's running total T, and is at most 3% short of it. `python -m expcost.recorderrule <session file>
[...]` prints one JSON object per session, with ids, model names, counts and reasons only.
"""

import json
import sys
from pathlib import Path

from expcost import record, savedsum, sessions

LIMIT_PERCENT = 3


def _reasons(model, figures):
    for kind in sessions.TOKEN_NAMES:
        saved, recorded, total = (figures[name][kind] for name in ("F", "R", "T"))
        if recorded != saved:
            yield f"{model} {kind}: recorder sum differs from the saved sum"
        if recorded > total:
            yield f"{model} {kind}: recorder sum above the total"
        if (total - recorded) * 100 > LIMIT_PERCENT * total:
            yield f"{model} {kind}: short of the total by over {LIMIT_PERCENT}%"


def judge(session_path):
    session_path = Path(session_path)
    name = session_path.stem
    try:
        totals = sessions.running_totals(session_path)
        if not totals:
            return {"session": name, "result": "not-checked"}
        last = totals[-1]
        if any(type(n) is not int or n < 0 for counts in last["by_model"].values() for n in counts.values()):
            raise sessions.UsageError(
                f"{session_path.name}:{last['line']}: running total has a count that is not a whole number of 0 or more"
            )
        main = sessions.replies(session_path)
        helpers = [sessions.replies(path) for path in sessions.helper_files(session_path).values()]
        row = record._totals_check(session_path, main, sessions.merge_replies([main, *helpers]))
        saved = savedsum.saved_sum(session_path)
    except (sessions.UsageError, savedsum.SavedSumError) as error:
        return {"session": name, "result": "fail", "refused": str(error)}
    zero = dict.fromkeys(sessions.TOKEN_NAMES, 0)
    models = {}
    for model in sorted({*row["by_model"], *saved}):
        recorder = row["by_model"].get(model, {})
        models[model] = {
            "F": saved.get(model, zero),
            "R": recorder.get("main_plus_helpers", zero),
            "T": recorder.get("total", zero),
        }
    reasons = [reason for model, figures in models.items() for reason in _reasons(model, figures)]
    return {"session": name, "result": "fail" if reasons else "pass", "models": models, "reasons": reasons}


def main(argv):
    for path in argv:
        print(json.dumps(judge(path), sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

--- new file (not in the start snapshot): .dev/eval-workspaces/exp-cost-recording/tests/test_recorderrule.py
"""The recorder pass rule Decide picked (issue 1666, part 02)."""

import json

import builders as b
import pytest
from expcost import record, recorderrule


def session(folder, replies, totals, name="s"):
    records = [b.reply(f"r{i}", requested=m, tokens=t, at=i) for i, (m, t) in enumerate(replies)]
    return b.write_session(folder, name, records + [b.total(totals)])


def judged(tmp_path, replies, totals):
    return recorderrule.judge(session(tmp_path, replies, totals))


def test_equal_sums_pass(tmp_path):
    got = judged(tmp_path, [("model-a", (100, 100, 100, 100))], {"model-a": (100, 100, 100, 100)})
    assert got["result"] == "pass" and got["reasons"] == []
    one = got["models"]["model-a"]
    assert one["F"] == one["R"] == one["T"]


def test_a_shortfall_of_exactly_three_percent_passes_and_one_token_more_fails(tmp_path):
    at = judged(tmp_path / "at", [("model-a", (97, 970, 0, 0))], {"model-a": (100, 1000, 0, 0)})
    over = judged(tmp_path / "over", [("model-a", (97, 969, 0, 0))], {"model-a": (100, 1000, 0, 0)})
    assert at["result"] == "pass"
    assert over["result"] == "fail" and over["reasons"] == ["model-a tokens_cache_read: short of the total by over 3%"]


def test_one_short_token_kind_fails_while_all_kinds_together_do_not(tmp_path):
    got = judged(tmp_path, [("model-a", (90, 100000, 0, 0))], {"model-a": (100, 100000, 0, 0)})
    assert got["result"] == "fail" and got["reasons"] == ["model-a tokens_in: short of the total by over 3%"]


def test_one_short_model_fails_while_all_models_together_do_not(tmp_path):
    got = judged(
        tmp_path,
        [("model-a", (90, 0, 0, 0)), ("model-b", (100000, 0, 0, 0))],
        {"model-a": (100, 0, 0, 0), "model-b": (100000, 0, 0, 0)},
    )
    assert got["result"] == "fail" and got["reasons"] == ["model-a tokens_in: short of the total by over 3%"]


def test_a_recorder_sum_above_the_total_fails(tmp_path):
    got = judged(tmp_path, [("model-a", (101, 0, 0, 0))], {"model-a": (100, 0, 0, 0)})
    assert got["reasons"] == ["model-a tokens_in: recorder sum above the total"]


def test_a_recorder_sum_that_differs_from_the_saved_sum_fails(tmp_path, monkeypatch):
    real = record._totals_check

    def short_by_one(*args):
        row = real(*args)
        row["by_model"]["model-a"]["main_plus_helpers"] = dict(row["by_model"]["model-a"]["main_plus_helpers"], tokens_in=99)
        return row

    monkeypatch.setattr(record, "_totals_check", short_by_one)
    got = judged(tmp_path, [("model-a", (100, 0, 0, 0))], {"model-a": (100, 0, 0, 0)})
    assert got["reasons"] == ["model-a tokens_in: recorder sum differs from the saved sum"]


def test_a_total_of_zero_with_a_sum_of_zero_passes(tmp_path):
    assert judged(tmp_path, [("model-a", (0, 0, 0, 0))], {"model-a": (0, 0, 0, 0)})["result"] == "pass"


def test_a_model_only_in_the_total_fails_unless_all_its_counts_are_zero(tmp_path):
    used = judged(tmp_path / "used", [("model-a", (1, 1, 1, 1))], {"model-a": (1, 1, 1, 1), "model-b": (5, 0, 0, 0)})
    zero = judged(tmp_path / "zero", [("model-a", (1, 1, 1, 1))], {"model-a": (1, 1, 1, 1), "model-b": (0, 0, 0, 0)})
    assert used["result"] == "fail" and used["reasons"] == ["model-b tokens_in: short of the total by over 3%"]
    assert zero["result"] == "pass"


def test_a_session_without_a_total_is_not_checked(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1")])
    assert recorderrule.judge(path) == {"session": "s", "result": "not-checked"}


def test_a_file_either_sum_refuses_fails_with_file_and_line(tmp_path, monkeypatch):
    path = session(tmp_path, [("model-a", (1, 1, 1, 1))], {"model-a": (1, 1, 1, 1)})
    b.write_helper(tmp_path, "s", "h1", [{"type": "no-such-type"}])
    got = recorderrule.judge(path)
    assert got["result"] == "fail" and "agent-h1.jsonl:1" in got["refused"]

    def refuse(_):
        raise recorderrule.savedsum.SavedSumError("s.jsonl:1: refused")

    b.write_helper(tmp_path, "s", "h1", [b.reply("h")])
    monkeypatch.setattr(recorderrule.savedsum, "saved_sum", refuse)
    assert recorderrule.judge(path) == {"session": "s", "result": "fail", "refused": "s.jsonl:1: refused"}


@pytest.mark.parametrize("bad", [float("nan"), float("inf"), 1.5, True, None, "1", -1])
def test_a_total_that_is_not_a_whole_number_fails_and_later_sessions_are_still_judged(tmp_path, capsys, bad):
    first = session(tmp_path, [("model-a", (1, 1, 1, 1))], {"model-a": (bad, 1, 1, 1)}, name="one")
    second = session(tmp_path, [("model-a", (1, 1, 1, 1))], {"model-a": (1, 1, 1, 1)}, name="two")
    assert recorderrule.main([str(first), str(second)]) == 0
    lines = [json.loads(line) for line in capsys.readouterr().out.splitlines()]
    assert [x["result"] for x in lines] == ["fail", "pass"]
    assert lines[0]["refused"] == "one.jsonl:2: running total has a count that is not a whole number of 0 or more"


def removal(tmp_path, small):
    """A session whose replies add up to its total of 1000, judged with the reply worth `small` taken out."""
    replies = [("model-a", (100, 0, 0, 0))] * 9 + [("model-a", (100 - small, 0, 0, 0)), ("model-a", (small, 0, 0, 0))]
    total = {"model-a": (1000, 0, 0, 0)}
    assert judged(tmp_path / "whole", replies, total)["result"] == "pass"
    return judged(tmp_path / "cut", replies[:-1], total)


def test_removing_a_reply_worth_more_than_three_percent_fails(tmp_path):
    assert removal(tmp_path, 40)["result"] == "fail"


def test_removing_a_reply_worth_less_than_three_percent_still_passes(tmp_path):
    assert removal(tmp_path, 20)["result"] == "pass"


def test_the_command_prints_one_object_per_session_and_no_text(tmp_path, capsys):
    first = b.write_session(
        tmp_path,
        "one",
        [
            b.reply("r1", tool_calls=[b.call("t1", "Bash", {"command": b.MARKER})]),
            b.result("t1"),
            b.total({"model-a": (1, 1, 1, 1)}),
        ],
    )
    second = b.write_session(tmp_path, "two", [b.reply("r2")])
    third = b.write_session(tmp_path, "three", [b.reply("r3"), b.other("no-such-type")])
    assert recorderrule.main([str(first), str(second), str(third)]) == 0
    out, err = capsys.readouterr()
    lines = [json.loads(line) for line in out.splitlines()]
    assert [(x["session"], x["result"]) for x in lines] == [("one", "pass"), ("two", "not-checked"), ("three", "fail")]
    assert b.MARKER not in out + err

Codegraph context
index_state: fresh
checked_at: 2026-12-27T02:44:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/eval-workspaces/exp-cost-recording/expcost/explore.py b/.dev/eval-workspaces/exp-cost-recording/expcost/explore.py
deleted file mode 100644
index fa51284f76..0000000000
--- a/.dev/eval-workspaces/exp-cost-recording/expcost/explore.py
+++ /dev/null
@@ -1,108 +0,0 @@
-"""Compare a session's reply sums with the client's running total, per model and token kind.
-
-`python -m expcost.explore <session file> [<session file> ...]` prints one JSON object per session. It holds ids,
-model names, counts and sums only, never message or command text. Standard library and `expcost` only.
-"""
-
-import json
-import sys
-from pathlib import Path
-
-from expcost import sessions
-from expcost.record import _by_requested
-
-KINDS = sessions.TOKEN_NAMES
-
-
-def _scan(path):
-    """One file: its synthetic lines, the line of each reply's last line, and the line of its last running total."""
-    synthetic, last_line, last_total = 0, {}, None
-    for number, record in sessions.records(path):
-        if record["type"] == "cost-state":
-            last_total = number
-        elif record["type"] == "assistant":
-            message = record.get("message") or {}
-            if message.get("model") == sessions.SYNTHETIC:
-                synthetic += 1
-            else:
-                last_line[message.get("id")] = number
-    return synthetic, last_line, last_total
-
-
-def _counted(reply_list):
-    return {"count": len(reply_list), "by_model": _by_requested(reply_list)}
-
-
-def _falls(totals):
-    """How many times a running total is lower than the one before in any model and token kind."""
-    return sum(
-        any(
-            after["by_model"].get(model, {}).get(kind, 0) < counts[kind]
-            for model, counts in before["by_model"].items()
-            for kind in KINDS
-        )
-        for before, after in zip(totals, totals[1:])
-    )
-
-
-def compare(session_path):
-    session_path = Path(session_path)
-    totals = sessions.running_totals(session_path)
-    if not totals:
-        return {"session": session_path.stem, "running_totals": 0}
-    helpers = sessions.helper_files(session_path)
-    main = sessions.replies(session_path)
-    of_helpers = [sessions.replies(path) for path in helpers.values()]
-    merged = sessions.merge_replies([main, *of_helpers])
-    synthetic, last_line, last_total = _scan(session_path)
-    synthetic += sum(_scan(path)[0] for path in helpers.values())
-
-    files_of = {}
-    for reply_list in [main, *of_helpers]:
-        for reply in reply_list:
-            files_of[reply["call_id"]] = files_of.get(reply["call_id"], 0) + 1
-    main_ids = {reply["call_id"] for reply in main}
-
-    total = totals[-1]["by_model"]
-    sums = {"main": _by_requested(main), "main_plus_helpers": _by_requested(merged)}
-    zero = dict.fromkeys(KINDS, 0)
-    models = {}
-    for model in sorted({*total, *sums["main_plus_helpers"]}):
-        client = total.get(model, zero)
-        own, every = (sums[name].get(model, zero) for name in ("main", "main_plus_helpers"))
-        models[model] = {
-            "total": client,
-            "main": own,
-            "main_plus_helpers": every,
-            "main_diff": {kind: own[kind] - client[kind] for kind in KINDS},
-            "with_helpers_diff": {kind: every[kind] - client[kind] for kind in KINDS},
-        }
-    return {
-        "session": session_path.stem,
-        "running_totals": len(totals),
-        "last_total_line": last_total,
-        "models": models,
-        "facts": {
-            "replies_after_total": _counted([r for r in main if last_line[r["call_id"]] > last_total]),
-            # Replies that only helper files hold.
-            "helper_files": {
-                "count": len(helpers),
-                "by_model": _by_requested([r for r in merged if r["call_id"] not in main_ids]),
-            },
-            "ids_in_several_files": _counted([r for r in merged if files_of[r["call_id"]] > 1]),
-            "synthetic_lines": synthetic,
-            "only_in_total": sorted(set(total) - set(sums["main_plus_helpers"])),
-            "only_in_replies": sorted(set(sums["main_plus_helpers"]) - set(total)),
-            "total_falls": _falls(totals),
-        },
-    }
-
-
-def main(argv):
-    for path in argv:
-        print(json.dumps(compare(path), sort_keys=True), flush=True)
-    return 0
-
-
-if __name__ == "__main__":
-    sys.exit(main(sys.argv[1:]))
diff --git a/.dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py b/.dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py
deleted file mode 100644
index e4f1ca08a8..0000000000
--- a/.dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py
+++ /dev/null
@@ -1,60 +0,0 @@
-"""The recorder pass rule of issue 1666 part 02 (Decide run 20261227T074224Z-jev-guard-1790-1666, decision d4).
-
-Per requested model and token kind: the recorder's sum R equals the separately computed saved-reply sum F, is not
-above the client's running total T, and is at most 3% short of it. `python -m expcost.recorderrule <session file>
-[...]` prints one JSON object per session, with ids, model names, counts and reasons only.
-"""
-
-import json
-import sys
-from pathlib import Path
-
-from expcost import record, savedsum, sessions
-
-LIMIT_PERCENT = 3
-
-
-def _reasons(model, figures):
-    for kind in sessions.TOKEN_NAMES:
-        saved, recorded, total = (figures[name][kind] for name in ("F", "R", "T"))
-        if recorded != saved:
-            yield f"{model} {kind}: recorder sum differs from the saved sum"
-        if recorded > total:
-            yield f"{model} {kind}: recorder sum above the total"
-        if (total - recorded) * 100 > LIMIT_PERCENT * total:
-            yield f"{model} {kind}: short of the total by over {LIMIT_PERCENT}%"
-
-
-def judge(session_path):
-    session_path = Path(session_path)
-    name = session_path.stem
-    try:
-        if not sessions.running_totals(session_path):
-            return {"session": name, "result": "not-checked"}
-        main = sessions.replies(session_path)
-        helpers = [sessions.replies(path) for path in sessions.helper_files(session_path).values()]
-        row = record._totals_check(session_path, main, sessions.merge_replies([main, *helpers]))
-        saved = savedsum.saved_sum(session_path)
-    except (sessions.UsageError, savedsum.SavedSumError) as error:
-        return {"session": name, "result": "fail", "refused": str(error)}
-    zero = dict.fromkeys(sessions.TOKEN_NAMES, 0)
-    models = {}
-    for model in sorted({*row["by_model"], *saved}):
-        recorder = row["by_model"].get(model, {})
-        models[model] = {
-            "F": saved.get(model, zero),
-            "R": recorder.get("main_plus_helpers", zero),
-            "T": recorder.get("total", zero),
-        }
-    reasons = [reason for model, figures in models.items() for reason in _reasons(model, figures)]
-    return {"session": name, "result": "fail" if reasons else "pass", "models": models, "reasons": reasons}
-
-
-def main(argv):
-    for path in argv:
-        print(json.dumps(judge(path), sort_keys=True), flush=True)
-    return 0
-
-
-if __name__ == "__main__":
-    sys.exit(main(sys.argv[1:]))
diff --git a/.dev/eval-workspaces/exp-cost-recording/tests/test_recorderrule.py b/.dev/eval-workspaces/exp-cost-recording/tests/test_recorderrule.py
deleted file mode 100644
index ed3a4271d2..0000000000
--- a/.dev/eval-workspaces/exp-cost-recording/tests/test_recorderrule.py
+++ /dev/null
@@ -1,126 +0,0 @@
-"""The recorder pass rule Decide picked (issue 1666, part 02)."""
-
-import json
-
-import builders as b
-from expcost import record, recorderrule
-
-
-def session(folder, replies, totals, name="s"):
-    records = [b.reply(f"r{i}", requested=m, tokens=t, at=i) for i, (m, t) in enumerate(replies)]
-    return b.write_session(folder, name, records + [b.total(totals)])
-
-
-def judged(tmp_path, replies, totals):
-    return recorderrule.judge(session(tmp_path, replies, totals))
-
-
-def test_equal_sums_pass(tmp_path):
-    got = judged(tmp_path, [("model-a", (100, 100, 100, 100))], {"model-a": (100, 100, 100, 100)})
-    assert got["result"] == "pass" and got["reasons"] == []
-    one = got["models"]["model-a"]
-    assert one["F"] == one["R"] == one["T"]
-
-
-def test_a_shortfall_of_exactly_three_percent_passes_and_one_token_more_fails(tmp_path):
-    at = judged(tmp_path / "at", [("model-a", (97, 970, 0, 0))], {"model-a": (100, 1000, 0, 0)})
-    over = judged(tmp_path / "over", [("model-a", (97, 969, 0, 0))], {"model-a": (100, 1000, 0, 0)})
-    assert at["result"] == "pass"
-    assert over["result"] == "fail" and over["reasons"] == ["model-a tokens_cache_read: short of the total by over 3%"]
-
-
-def test_one_short_token_kind_fails_while_all_kinds_together_do_not(tmp_path):
-    got = judged(tmp_path, [("model-a", (90, 100000, 0, 0))], {"model-a": (100, 100000, 0, 0)})
-    assert got["result"] == "fail" and got["reasons"] == ["model-a tokens_in: short of the total by over 3%"]
-
-
-def test_one_short_model_fails_while_all_models_together_do_not(tmp_path):
-    got = judged(
-        tmp_path,
-        [("model-a", (90, 0, 0, 0)), ("model-b", (100000, 0, 0, 0))],
-        {"model-a": (100, 0, 0, 0), "model-b": (100000, 0, 0, 0)},
-    )
-    assert got["result"] == "fail" and got["reasons"] == ["model-a tokens_in: short of the total by over 3%"]
-
-
-def test_a_recorder_sum_above_the_total_fails(tmp_path):
-    got = judged(tmp_path, [("model-a", (101, 0, 0, 0))], {"model-a": (100, 0, 0, 0)})
-    assert got["reasons"] == ["model-a tokens_in: recorder sum above the total"]
-
-
-def test_a_recorder_sum_that_differs_from_the_saved_sum_fails(tmp_path, monkeypatch):
-    real = record._totals_check
-
-    def short_by_one(*args):
-        row = real(*args)
-        row["by_model"]["model-a"]["main_plus_helpers"] = dict(row["by_model"]["model-a"]["main_plus_helpers"], tokens_in=99)
-        return row
-
-    monkeypatch.setattr(record, "_totals_check", short_by_one)
-    got = judged(tmp_path, [("model-a", (100, 0, 0, 0))], {"model-a": (100, 0, 0, 0)})
-    assert got["reasons"] == ["model-a tokens_in: recorder sum differs from the saved sum"]
-
-
-def test_a_total_of_zero_with_a_sum_of_zero_passes(tmp_path):
-    assert judged(tmp_path, [("model-a", (0, 0, 0, 0))], {"model-a": (0, 0, 0, 0)})["result"] == "pass"
-
-
-def test_a_model_only_in_the_total_fails_unless_all_its_counts_are_zero(tmp_path):
-    used = judged(tmp_path / "used", [("model-a", (1, 1, 1, 1))], {"model-a": (1, 1, 1, 1), "model-b": (5, 0, 0, 0)})
-    zero = judged(tmp_path / "zero", [("model-a", (1, 1, 1, 1))], {"model-a": (1, 1, 1, 1), "model-b": (0, 0, 0, 0)})
-    assert used["result"] == "fail" and used["reasons"] == ["model-b tokens_in: short of the total by over 3%"]
-    assert zero["result"] == "pass"
-
-
-def test_a_session_without_a_total_is_not_checked(tmp_path):
-    path = b.write_session(tmp_path, "s", [b.reply("r1")])
-    assert recorderrule.judge(path) == {"session": "s", "result": "not-checked"}
-
-
-def test_a_file_either_sum_refuses_fails_with_file_and_line(tmp_path, monkeypatch):
-    path = session(tmp_path, [("model-a", (1, 1, 1, 1))], {"model-a": (1, 1, 1, 1)})
-    b.write_helper(tmp_path, "s", "h1", [{"type": "no-such-type"}])
-    got = recorderrule.judge(path)
-    assert got["result"] == "fail" and "agent-h1.jsonl:1" in got["refused"]
-
-    def refuse(_):
-        raise recorderrule.savedsum.SavedSumError("s.jsonl:1: refused")
-
-    b.write_helper(tmp_path, "s", "h1", [b.reply("h")])
-    monkeypatch.setattr(recorderrule.savedsum, "saved_sum", refuse)
-    assert recorderrule.judge(path) == {"session": "s", "result": "fail", "refused": "s.jsonl:1: refused"}
-
-
-def removal(tmp_path, small):
-    """A session whose replies add up to its total of 1000, judged with the reply worth `small` taken out."""
-    replies = [("model-a", (100, 0, 0, 0))] * 9 + [("model-a", (100 - small, 0, 0, 0)), ("model-a", (small, 0, 0, 0))]
-    total = {"model-a": (1000, 0, 0, 0)}
-    assert judged(tmp_path / "whole", replies, total)["result"] == "pass"
-    return judged(tmp_path / "cut", replies[:-1], total)
-
-
-def test_removing_a_reply_worth_more_than_three_percent_fails(tmp_path):
-    assert removal(tmp_path, 40)["result"] == "fail"
-
-
-def test_removing_a_reply_worth_less_than_three_percent_still_passes(tmp_path):
-    assert removal(tmp_path, 20)["result"] == "pass"
-
-
-def test_the_command_prints_one_object_per_session_and_no_text(tmp_path, capsys):
-    first = b.write_session(
-        tmp_path,
-        "one",
-        [
-            b.reply("r1", tool_calls=[b.call("t1", "Bash", {"command": b.MARKER})]),
-            b.result("t1"),
-            b.total({"model-a": (1, 1, 1, 1)}),
-        ],
-    )
-    second = b.write_session(tmp_path, "two", [b.reply("r2")])
-    third = b.write_session(tmp_path, "three", [b.reply("r3"), b.other("no-such-type")])
-    assert recorderrule.main([str(first), str(second), str(third)]) == 0
-    out, err = capsys.readouterr()
-    lines = [json.loads(line) for line in out.splitlines()]
-    assert [(x["session"], x["result"]) for x in lines] == [("one", "pass"), ("two", "not-checked"), ("three", "fail")]
-    assert b.MARKER not in out + err

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py:46 anchor="`(T - R) * 100 > 3 * T` in whole numbers" chk=y,n,n,n family=unchecked-total-counts fix=Require every count of the last running total to be a whole number of 0 or more; otherwise report fail with the file and line. first=A1 origin=new: A total of NaN or Infinity gives pass; 1.02 or true passes; null or a string raises an uncaught TypeError and skips every later session.
Saved-probe re-check hit locations (may be empty): 
after: unchecked-total-counts hit lines 32 36 48 49 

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
