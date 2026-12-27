"""Write the experiment's FAIL result: write_result.py, run from this folder.

Reads the frozen draw, the part 2 count and the saved data under raw/census.
"""

import json
import tempfile
import time
from pathlib import Path

import draw
import replay

NOT_BUILT = "not measured: the script was not built"


def measure(record, result):
    """(A says ready, late review, Medium or higher roots in the day after tA)."""
    arrived = draw.after(record, replay.ts(result["tA"]))
    medium = sum(
        e["kind"] == "bot_comment" and e["severity"] in replay.MEDIUM for e in arrived
    )
    return result["a_says"], draw.is_late(record, result), medium


def table(cases, found):
    out = [
        "| Pull request | Commit | tA | A says ready | Late review "
        "| Medium or higher after tA | A wrong |",
        "|---|---|---|---|---|---|---|",
    ]
    totals = [0, 0, 0]
    for case in cases:
        ready, late, medium = measure(*found[case["pull_request"], case["commit"]])
        wrong = ready and medium > 0
        totals = [totals[0] + ready, totals[1] + late, totals[2] + wrong]
        out.append(
            f"| {case['pull_request']} | {case['commit'][:10]} | {case['tA']} | "
            f"{'yes' if ready else 'no'} | {'yes' if late else 'no'} | "
            f"{medium} | {'yes' if wrong else 'no'} |"
        )
    return out, totals


def frozen_pulls(check) -> list:
    """The saved pull requests, after the frozen files and the census are checked."""
    check()
    raw = Path("raw/census")
    if Path("draw/raw.sha256").read_text("utf-8").strip() != draw.raw_digest(raw):
        raise ValueError("the saved pull requests differ from the frozen ones")
    return replay.load(raw)


def check_saved_outputs(pulls) -> None:
    """The drawn list and the early-stop count are not hashed: rebuild and compare."""
    listed = Path("draw/eligible.txt").read_text("utf-8")
    with tempfile.TemporaryDirectory() as again:
        draw.draw_cases(pulls, listed, Path(again))
        if (Path(again) / "cases.json").read_bytes() != Path(
            "draw/cases.json"
        ).read_bytes():
            raise ValueError("draw/cases.json differs from the frozen draw")
    saved = json.loads(Path("count.json").read_text("utf-8"))
    counted = replay.count(pulls, draw.WINDOW_END, draw.COLLECTED)
    keys = ("count", "left_out", "dropped", "information", "limits")
    if any(saved[name] != counted[name] for name in keys):
        raise ValueError("count.json differs from a recount of the saved data")


def main(check=draw.check_frozen) -> None:
    started = time.monotonic()
    try:
        pulls = frozen_pulls(check)
        check_saved_outputs(pulls)
    except (OSError, ValueError, KeyError):
        Path("result.md").unlink(missing_ok=True)
        raise
    rows = draw.eligible(pulls, draw.COLLECTED)
    found = {(n, sha): (rec, res) for n, sha, rec, res in rows}
    drawn = json.loads(Path("draw/cases.json").read_text("utf-8"))
    census = json.loads(Path("count.json").read_text("utf-8"))
    main_table, main_totals = table(drawn["cases"], found)
    extra_table, extra = table(drawn["extra"], found)
    if main_totals[2] >= 5:
        Path("result.md").unlink(missing_ok=True)
        raise ValueError("the first pass line could be met: no FAIL is written")

    pool = [measure(*v) for k, v in found.items() if k[0] not in draw.EXTRA]
    pool_late = sum(late for _, late, _ in pool)
    pool_wrong = sum(ready and medium > 0 for ready, _, medium in pool)
    pool_silent = sum(
        bool(replay.late_findings(*v))
        for k, v in found.items()
        if k[0] not in draw.EXTRA
    )
    silent = sum(
        bool(replay.late_findings(*found[c["pull_request"], c["commit"]]))
        for c in drawn["cases"]
    )
    absent = sorted(set(draw.EXTRA) - {c["pull_request"] for c in drawn["extra"]})
    never = drawn["never_answered"]
    by = {r: sum(n["reviewer"] == r for n in never) for r in ("augment", "codex")}
    info = census["information"]
    expected = 40 * pool_wrong / len(pool)

    lines = [
        "# Readiness-verdict experiment (issue 1668): result",
        "",
        "## In plain words",
        "",
        "Background: the experiment was meant to test whether waiting longer for the "
        "two automatic reviewers would mark fewer pull requests ready too early. It "
        "stopped before the new script was built, so this was not tested.",
        "What each answer does: No answer needed. The result is FAIL and nothing in "
        "the live workflow changes.",
        "Risks: the history on GitHub does not show everything, so the replay of "
        "today's flow (A) is an approximation.",
        "",
        "FAIL",
        "",
        f"The first pass line cannot be met. In the 40 drawn commits A was wrong "
        f"{main_totals[2]} time(s); the new script (B) needs at least 5 fewer wrong "
        "readies than A.",
        "The coordinator ended the experiment on 2026-12-27 (decide run "
        "20261227T135506Z-1668-pass-line). B and parts 04 to 06 were not built.",
        "",
        "Wrong means a reviewer bot reported a Medium-or-higher comment on that commit "
        "within 24 hours after today's flow would have marked it ready. These are "
        "reported findings, not confirmed defects.",
        "",
        "## Pass lines",
        "",
        "| Line | Result |",
        "|---|---|",
        f"| {replay.PASS_LINES[0]} | not met: A has {main_totals[2]}, so 5 fewer is "
        "impossible |",
        *[f"| {line} | {NOT_BUILT} |" for line in replay.PASS_LINES[1:5]],
        *[
            f"| {line} | not measured: the report check was not built |"
            for line in replay.PASS_LINES[5:]
        ],
        "",
        "## Numbers per arm",
        "",
        f"- A, 40 drawn: says ready {main_totals[0]}, late review {main_totals[1]}, "
        f"wrong {main_totals[2]}.",
        f"- A, {len(drawn['extra'])} extra rows (count toward no line): says ready "
        f"{extra[0]}, late review {extra[1]}, wrong {extra[2]}. No eligible commit in "
        f"pull request {', '.join(map(str, absent)) or 'none'}.",
        f"- A wrong from a reviewer still unanswered at tA, in the 40: {silent}.",
        "- B: not built, no numbers.",
        f"- Over all {len(pool)} eligible commits outside the extra pull requests, "
        f"information only: {pool_late} late reviews, A wrong {pool_wrong}, of those "
        f"{pool_silent} from a silent reviewer. A draw of 40 is expected to hold about "
        f"{expected:.0f}.",
        "- Spread: none, each case is replayed once and the replay is deterministic. "
        "Two draws gave the same bytes.",
        "- Tokens in and out: 0 and 0, the experiment made no model call. Agent "
        "sessions that wrote the code are not counted.",
        "- Wall time: {seconds} to replay the census and measure the cases. Collection "
        "time was not measured.",
        "",
        "## Limits",
        "",
        f"- {census['limits']}",
        "- Checks count as green when the last check run the commit ever got had "
        "finished, reruns included. A rerun therefore moves the ready moment later and "
        "could hide a finding that arrived before it. How many commits this touches "
        "was not measured.",
        "",
        "## The 40 cases",
        "",
        *main_table,
        "",
        "## Extra rows",
        "",
        *extra_table,
        "",
        "## Early stop (part 02)",
        "",
        f"- {census['count']} qualifying commits, 5 needed to continue.",
        f"- Of them: {info['explicit_label']} with a written severity label, "
        f"{info['b_could_catch']} within the new script's waiting limit, "
        f"{info['post_ready_window']} within today's after-ready check, "
        f"{info['merged_first']} merged first.",
        "- Three of them (pull requests 1012, 1068 and 1070) depend on one reading of "
        "the frozen rules: a review requested after the 600-second wait ended is not "
        "waited on. Read the other way 5 remain. That variant was not replayed.",
        "",
        "## Left out, with reasons",
        "",
        *[f"- {reason}: {n}" for reason, n in sorted(census["left_out"].items())],
        f"- dropped (replaced or merged before ready, still counted in the early "
        f"stop): {census['dropped']}",
        "- not read: nothing",
        "- The first collection pass stopped at the GitHub hourly limit; the missing "
        "pull requests and dates were collected again.",
        "",
        "## Never answered",
        "",
        f"{len(never)} commit and reviewer pairs had a started review with no answer "
        f"within 24 hours ({by['augment']} Augment, {by['codex']} Codex), "
        f"{sum(len(n['started']) for n in never)} unanswered requests in all. Each pair "
        "is a row of `draw/cases.json` that lists them. They were not run through B.",
        "",
        "## Hashes",
        "",
        "`freeze.json` lists the rules, the replay, the draw script and the eligible "
        "list; `manifest.py check` passes. No scored run took place, and no scorer was "
        "built.",
    ]
    text = "\n".join(lines) + "\n"
    text = text.replace("{seconds}", f"{time.monotonic() - started:.0f} s")
    Path("result.md").write_text(text, "utf-8")
    print(main_totals, extra, pool_late, pool_wrong, pool_silent, silent, absent)


if __name__ == "__main__":
    main()
