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
