"""Turn rows and decided locations into PASS, FAIL or incomplete. No model call, no file read."""

from __future__ import annotations

_COUNTED = ("problems_min", "false_alarm_max_percent", "unread_max_percent", "left_out_max_percent")
REQUIRED = {
    "weaker_tests": (*_COUNTED, "case_seconds_below", "coverage"),
    "hook_replay": (*_COUNTED, "case_seconds_below", "case_seconds_below_by_hook", "coverage"),
    "fix_removed": (*_COUNTED, "plants_caught_min", "median_seconds_max"),
    "repro_first": ("left_out_max_percent", "correct_repro_min", "root_cause_lead_min", "replacements_max"),
}


def _line(name: str, figure, limit: str, ok: bool) -> dict:
    return {"name": name, "figure": figure, "limit": limit, "ok": bool(ok)}


def _figure(figures: dict, name: str):
    if name not in figures:
        raise ValueError(f"missing figure {name}")
    return figures[name]


def _lines(check: str, rows: list, locations: list, rule: dict, figures: dict) -> list[dict]:
    if check == "repro_first":
        repro = _figure(figures, "correct_repro_b")
        lead = _figure(figures, "root_cause_b") - _figure(figures, "root_cause_a")
        return [_line("correct reproductions", repro, f"at least {rule['correct_repro_min']}",
                      repro >= rule["correct_repro_min"]),
                _line("root cause lead", lead, f"at least {rule['root_cause_lead_min']}",
                      lead >= rule["root_cause_lead_min"])]
    # One change counts once, however many hooks it changed or places it was flagged at.
    problems = len({place["case"].split("@")[-1] for place in locations if place["class"] == "new"})
    false = sum(place["class"] == "false_alarm" for place in locations)
    percent = rule["false_alarm_max_percent"]
    lines = [_line("real problems", problems, f"at least {rule['problems_min']}", problems >= rule["problems_min"]),
             _line("false alarms", f"{false} of {len(locations)}", f"at most {percent}%",
                   false * 100 <= percent * len(locations))]
    if check == "fix_removed":
        caught, median = _figure(figures, "plants_caught"), _figure(figures, "median_added_seconds")
        return [*lines, _line("plants caught", caught, f"at least {rule['plants_caught_min']}",
                              caught >= rule["plants_caught_min"]),
                _line("median added seconds", median, f"at most {rule['median_seconds_max']}",
                      median <= rule["median_seconds_max"])]
    by_hook = rule.get("case_seconds_below_by_hook", {})
    slow = [row["case"] for row in rows if row["role"] == "scored" and row["state"] == "ok"
            and not row["seconds"] < by_hook.get(row["case"].split("@")[0], rule["case_seconds_below"])]
    limit = f"below {rule['case_seconds_below']}" + (f", or {by_hook}" if by_hook else "")
    return [*lines, _line("seconds per case", f"{len(slow)} over", limit, not slow)]


def score(check: str, rows: list, locations: list, scored_ids: list, rule: dict,
          figures: dict | None = None, rerun: bool = False) -> dict:
    """`{"verdict", "label", "lines", "notes", "false_alarms", "locations"}` of one check."""
    if missing := [name for name in REQUIRED[check] if rule.get(name) is None]:
        raise ValueError(f"missing rule value: {', '.join(missing)}")
    figures = figures or {}
    lines = _lines(check, rows, locations, rule, figures)
    replaced = figures.get("replaced", {}) if check == "repro_first" else {}
    ids = [replaced.get(case, case) for case in scored_ids]
    seen = {row["case"] for row in rows if row["role"] == "scored"}
    fine = {row["case"] for row in rows if row["role"] == "scored" and row["state"] == "ok"}
    absent = [case for case in ids if case not in seen]
    left_out = sum(case in seen and case not in fine for case in ids)
    unread = sum(place["unread"] for place in locations)
    controls = [row["state"] for row in rows if row["role"] == "control"]
    # Check 2 stops once it can no longer reach its minimum; the bugs it did not run are no shortfall.
    stopped = check == "repro_first" and figures.get("wrong_repro_b", 0) > len(ids) - rule["correct_repro_min"]
    notes = []
    if not controls or set(controls) != {"ok"}:
        notes.append("a control failed or did not run")
    if absent and not stopped:
        notes.append(f"{len(absent)} scored cases have no row")
    if left_out * 100 > rule["left_out_max_percent"] * len(ids):
        notes.append(f"{left_out} of {len(ids)} cases left out")
    if locations and unread * 100 > rule["unread_max_percent"] * len(locations):
        notes.append(f"{unread} of {len(locations)} locations unread")
    if check == "repro_first" and _figure(figures, "replacements") > rule["replacements_max"]:
        notes.append(f"{figures['replacements']} bugs replaced")
    verdict, label = "incomplete" if notes else "PASS" if all(line["ok"] for line in lines) else "FAIL", ""
    if stopped and not notes:
        verdict = "FAIL"
    if verdict == "incomplete" and rerun:
        verdict, label = "FAIL", "not shown"
    return {"verdict": verdict, "label": label, "lines": lines, "notes": notes, "locations": len(locations),
            "false_alarms": sum(place["class"] == "false_alarm" for place in locations)}


def report(result: dict, check: str, rule: dict) -> str:
    """Every line of the pass rule with its figure, whatever the word."""
    text = [f"{check}: {result['verdict']}" + (f" ({result['label']})" if result["label"] else "")]
    text += [f"- {line['name']}: {line['figure']}, {line['limit']}: {'met' if line['ok'] else 'not met'}"
             for line in result["lines"]]
    if check != "repro_first":
        false, total = result["false_alarms"], result["locations"]
        other = false <= 1 if total < 10 else false * 100 <= rule["false_alarm_max_percent"] * total
        text.append(f"For information, with at most 1 false alarm when fewer than 10 locations that line "
                    f"is {'met' if other else 'not met'}.")
    text += [f"Coverage: {rule['coverage']}"] if rule.get("coverage") else []
    return "\n".join(text + [f"Note: {note}" for note in result["notes"]]) + "\n"
