5b71a6e09bf4432ad721bb28de2efb8785862fa7
Review one task for spec compliance.

Task brief: 
## Task 1: Compute the saved-reply sum in separate code

New module `.dev/eval-workspaces/exp-cost-recording/expcost/savedsum.py` with tests in `.dev/eval-workspaces/exp-cost-recording/tests/test_savedsum.py`. It uses the standard library only and imports nothing from `expcost`: it finds the helper files itself (`<session>/subagents/**/agent-*.jsonl`), parses each line itself, and returns, per requested model name and token kind, the sum over every reply id of that reply's counts. Within one file the last line of a reply id counts. A reply id in several files counts once: the copy whose four counts are all at least as large as every other copy's; when no copy is, it raises. Lines whose model is `<synthetic>` are not replies. A line that is not JSON, or a reply line without a requested model or one of the four counts, raises and names file and line only. The tests are written first and shown failing, and build their files with `tests/builders.py`.

Acceptance criteria:
- A test each for: main file only; a helper file, a nested one included; a reply with several lines; one reply id in two files; crossed counts raise; a synthetic line; a broken line raises without printing its text.
- A test reads the module's imports and fails on any import from `expcost`.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t1-tests.md`), and `./artifacts/t1-red.md` shows the new tests failing before the module.
Global constraints: 
## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/`, `.claude/` or `.dev/issues/`.
- `expcost/sessions.py`, `expcost/record.py`, `expcost/survey.py` and `expcost/explore.py` are not changed.
- Saved session files are read where they are. Keep no message text and no command text; copy no session file into the repository.
- No eligibility walk, no choice of the 12, no verdict on the recorder and no paid model call.
- Nothing is frozen until Task 1 and Task 2 are complete and their tests pass.
Start sha: 5b71a6e09bf4432ad721bb28de2efb8785862fa7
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

--- new file (not in the start snapshot): .dev/eval-workspaces/exp-cost-recording/expcost/savedsum.py
"""The sum of a session's saved replies, computed apart from the recorder.

The recorder rule compares the recorder's sum with this one, so this module reads the files itself and imports
nothing from `expcost`. Errors name the file, the line and a reply id, never text.
"""

import json
from pathlib import Path

# (output name, name in a reply's usage)
_COUNTS = (
    ("tokens_in", "input_tokens"),
    ("tokens_cache_read", "cache_read_input_tokens"),
    ("tokens_cache_write", "cache_creation_input_tokens"),
    ("tokens_out", "output_tokens"),
)


class SavedSumError(Exception):
    """A file this sum refuses."""


def _last_lines(path):
    """Reply id -> (requested model, four counts) from the last line of each reply in one file."""
    found = {}
    with open(path, "rb") as handle:
        for number, line in enumerate(handle, 1):
            where = f"{path.name}:{number}"
            try:
                record = json.loads(line.decode("utf-8"))
            except ValueError:
                raise SavedSumError(f"{where}: line is not valid JSON") from None
            if not isinstance(record, dict):
                raise SavedSumError(f"{where}: record is not a mapping")
            if record.get("type") != "assistant":
                continue
            message = record.get("message")
            if not isinstance(message, dict):
                raise SavedSumError(f"{where}: reply line has no message")
            if message.get("model") == "<synthetic>":
                continue
            reply_id, model, usage = message.get("id"), record.get("requestedModel"), message.get("usage")
            if not (isinstance(reply_id, str) and reply_id and isinstance(model, str) and model):
                raise SavedSumError(f"{where}: reply line has no id or requested model")
            counts = [usage.get(name) if isinstance(usage, dict) else None for _, name in _COUNTS]
            if any(type(value) is not int or value < 0 for value in counts):
                raise SavedSumError(f"{where}: reply line lacks a count")
            found[reply_id] = (model, counts)
    return found


def saved_sum(session_path):
    """Requested model -> token kind -> sum over every reply id of the session and helper files, each id once."""
    session_path = Path(session_path)
    helpers = sorted((session_path.with_suffix("") / "subagents").rglob("agent-*.jsonl"))
    copies = {}
    for path in (session_path, *helpers):
        for reply_id, copy in _last_lines(path).items():
            copies.setdefault(reply_id, []).append(copy)
    sums = {}
    for reply_id, found in copies.items():
        model = found[0][0]
        counts = [max(column) for column in zip(*(c for _, c in found))]
        if any(other != model for other, _ in found) or all(c != counts for _, c in found):
            raise SavedSumError(f"reply {reply_id}: its copies name different models or have crossed counts")
        per_model = sums.setdefault(model, dict.fromkeys((name for name, _ in _COUNTS), 0))
        for (name, _), value in zip(_COUNTS, counts):
            per_model[name] += value
    return sums

--- new file (not in the start snapshot): .dev/eval-workspaces/exp-cost-recording/tests/test_savedsum.py
"""The saved-reply sum computed apart from the recorder (issue 1666, part 02)."""

import ast
from pathlib import Path

import builders as b
import pytest
from expcost import savedsum

KINDS = ("tokens_in", "tokens_cache_read", "tokens_cache_write", "tokens_out")


def four(a, c, d, e):
    return dict(zip(KINDS, (a, c, d, e)))


def test_the_main_file_is_summed_per_requested_model(tmp_path):
    path = b.write_session(
        tmp_path,
        "s",
        [
            b.reply("r1", served="other-name", tokens=(1, 2, 3, 4)),
            b.reply("r2", tokens=(10, 20, 30, 40)),
            b.reply("r3", requested="model-b", tokens=(5, 0, 0, 0)),
            b.total({"model-a": (1, 1, 1, 1)}),
        ],
    )
    assert savedsum.saved_sum(path) == {"model-a": four(11, 22, 33, 44), "model-b": four(5, 0, 0, 0)}


def test_helper_files_are_summed_nested_ones_included(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1")])
    b.write_helper(tmp_path, "s", "h1", [b.reply("r2", tokens=(2, 2, 2, 2))])
    b.write_helper(tmp_path, "s", "h2", [b.reply("r3", tokens=(3, 3, 3, 3))], depth=2)
    assert savedsum.saved_sum(path) == {"model-a": four(6, 6, 6, 6)}


def test_the_last_line_of_a_reply_counts(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1", tokens=(1, 1, 1, 1)), b.reply("r1", tokens=(1, 1, 1, 9))])
    assert savedsum.saved_sum(path) == {"model-a": four(1, 1, 1, 9)}


def test_a_reply_id_in_two_files_counts_once_with_the_larger_copy(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1", tokens=(2, 2, 2, 2))])
    b.write_helper(tmp_path, "s", "h1", [b.reply("r1", tokens=(2, 2, 2, 7))])
    assert savedsum.saved_sum(path) == {"model-a": four(2, 2, 2, 7)}


def test_crossed_counts_raise(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1", tokens=(3, 2, 2, 2))])
    b.write_helper(tmp_path, "s", "h1", [b.reply("r1", tokens=(2, 3, 2, 2))])
    with pytest.raises(savedsum.SavedSumError, match="r1"):
        savedsum.saved_sum(path)


def test_a_synthetic_line_is_not_a_reply(tmp_path):
    path = b.write_session(tmp_path, "s", [b.synthetic(), b.reply("r1")])
    assert savedsum.saved_sum(path) == {"model-a": four(1, 1, 1, 1)}


@pytest.mark.parametrize("broken", ['{"type": "assistant", "x": "' + b.MARKER, '["' + b.MARKER + '"]'])
def test_a_broken_line_raises_naming_file_and_line_only(tmp_path, broken):
    path = b.write_session(tmp_path, "s", [b.reply("r1")])
    path.write_text(path.read_text() + broken + "\n")
    with pytest.raises(savedsum.SavedSumError) as caught:
        savedsum.saved_sum(path)
    assert "s.jsonl:2" in str(caught.value) and b.MARKER not in str(caught.value)
    error = caught.value
    assert error.__cause__ is None and (error.__context__ is None or error.__suppress_context__)


@pytest.mark.parametrize("field", ["requestedModel", "output_tokens"])
def test_a_reply_without_a_model_or_a_count_raises(tmp_path, field):
    line = b.reply("r1")
    del (line if field == "requestedModel" else line["message"]["usage"])[field]
    path = b.write_session(tmp_path, "s", [line])
    with pytest.raises(savedsum.SavedSumError, match="s.jsonl:1"):
        savedsum.saved_sum(path)


def test_the_module_imports_nothing_from_the_recorder():
    tree = ast.parse(Path(savedsum.__file__).read_text())
    names = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names]
    from_imports = [n for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)]
    assert not [n for n in names if n.split(".")[0] == "expcost"]
    assert not [n for n in from_imports if n.level or (n.module or "").split(".")[0] == "expcost"]

Codegraph context
index_state: fresh
checked_at: 2026-12-27T02:44:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
call codegraph only when index_state: fresh, never to widen scope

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
