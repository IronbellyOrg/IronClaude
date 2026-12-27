"""Compare a session's reply sums with the client's running total, per model and token kind.

`python -m expcost.explore <session file> [<session file> ...]` prints one JSON object per session. It holds ids,
model names, counts and sums only, never message or command text. Standard library and `expcost` only.
"""

import json
import sys
from pathlib import Path

from expcost import sessions
from expcost.record import _by_requested

KINDS = sessions.TOKEN_NAMES


def _scan(path):
    """One file: its synthetic lines, the line of each reply's last line, and the line of its last running total."""
    synthetic, last_line, last_total = 0, {}, None
    for number, record in sessions.records(path):
        if record["type"] == "cost-state":
            last_total = number
        elif record["type"] == "assistant":
            message = record.get("message") or {}
            if message.get("model") == sessions.SYNTHETIC:
                synthetic += 1
            else:
                last_line[message.get("id")] = number
    return synthetic, last_line, last_total


def _counted(reply_list):
    return {"count": len(reply_list), "by_model": _by_requested(reply_list)}


def _falls(totals):
    """How many times a running total is lower than the one before in any model and token kind."""
    return sum(
        any(
            after["by_model"].get(model, {}).get(kind, 0) < counts[kind]
            for model, counts in before["by_model"].items()
            for kind in KINDS
        )
        for before, after in zip(totals, totals[1:])
    )


def compare(session_path):
    session_path = Path(session_path)
    totals = sessions.running_totals(session_path)
    if not totals:
        return {"session": session_path.stem, "running_totals": 0}
    helpers = sessions.helper_files(session_path)
    main = sessions.replies(session_path)
    of_helpers = [sessions.replies(path) for path in helpers.values()]
    merged = sessions.merge_replies([main, *of_helpers])
    synthetic, last_line, last_total = _scan(session_path)
    synthetic += sum(_scan(path)[0] for path in helpers.values())

    files_of = {}
    for reply_list in [main, *of_helpers]:
        for reply in reply_list:
            files_of[reply["call_id"]] = files_of.get(reply["call_id"], 0) + 1
    main_ids = {reply["call_id"] for reply in main}

    total = totals[-1]["by_model"]
    sums = {"main": _by_requested(main), "main_plus_helpers": _by_requested(merged)}
    zero = dict.fromkeys(KINDS, 0)
    models = {}
    for model in sorted({*total, *sums["main_plus_helpers"]}):
        client = total.get(model, zero)
        own, every = (sums[name].get(model, zero) for name in ("main", "main_plus_helpers"))
        models[model] = {
            "total": client,
            "main": own,
            "main_plus_helpers": every,
            "main_diff": {kind: own[kind] - client[kind] for kind in KINDS},
            "with_helpers_diff": {kind: every[kind] - client[kind] for kind in KINDS},
        }
    return {
        "session": session_path.stem,
        "running_totals": len(totals),
        "last_total_line": last_total,
        "models": models,
        "facts": {
            "replies_after_total": _counted([r for r in main if last_line[r["call_id"]] > last_total]),
            # Replies that only helper files hold.
            "helper_files": {
                "count": len(helpers),
                "by_model": _by_requested([r for r in merged if r["call_id"] not in main_ids]),
            },
            "ids_in_several_files": _counted([r for r in merged if files_of[r["call_id"]] > 1]),
            "synthetic_lines": synthetic,
            "only_in_total": sorted(set(total) - set(sums["main_plus_helpers"])),
            "only_in_replies": sorted(set(sums["main_plus_helpers"]) - set(total)),
            "total_falls": _falls(totals),
        },
    }


def main(argv):
    for path in argv:
        print(json.dumps(compare(path), sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
