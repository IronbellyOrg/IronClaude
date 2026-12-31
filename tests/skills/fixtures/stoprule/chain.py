"""Build a real earlier stop-rule report for tests, through stoprule.py's own commands.

Used by tests/skills/test_stoprule_script.py and tests/review/test_review_stoprule_roundtrip.py.
Every review of the chain runs begin, seal, grading, the audit when the verdict needs it and
finalize, with the review limit of 4, so the report carries its own chain links and digest.
"""

import json

DRAFT = " (draft)"


def _ok(result):
    code, out = result
    assert code == 0, out


def _records(sr, report):
    return sr.load_ledger(report.read_text(encoding="utf-8"))


def _add_lines(sr, report, records):
    lines = report.read_text(encoding="utf-8").splitlines()
    _, end = sr.ledger_bounds(lines)
    lines[end:end] = [json.dumps(r) for r in records]
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _reply(folder, name, rows):
    path = folder / name
    path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    return path


def build_report(
    sr, run, folder, report, spec_text, review, claims, blocking, verdict, rubric=None
):
    """Write review `review` of a new loop to `report` and return its path.

    Reviews before the last are PASS reviews of a draft in which every line differs from
    `spec_text`, so the claims of the last review all quote changed lines. `claims` are the
    reviewer's claim records of the last review; the ids in `blocking` are graded blocking.
    """
    folder.mkdir()
    head = ["--rubric", rubric] if rubric else []
    draft = "".join(line + DRAFT + "\n" for line in spec_text.splitlines())
    previous = None
    for n in range(1, review + 1):
        last = n == review
        text = spec_text if last else draft
        spec = folder / f"spec-r{n}.md"
        spec.write_text(text, encoding="utf-8")
        out = report if last else folder / f"report-r{n}.md"
        args = [*head, "--cap", 4, "begin", "--report", out, "--spec", spec]
        if previous:
            args += ["--re-review", previous[0], "--baseline", previous[1]]
        _ok(run(*args))
        lines = list(claims) if last else []
        if previous:
            lines.append({"k": "checked", "lines": f"1-{len(text.splitlines())}"})
        _add_lines(sr, out, lines)
        code, output = run("seal", "--report", out, "--spec", spec)
        if code == 3:  # repairable first seal: the second seal is final
            code, output = run("seal", "--report", out, "--spec", spec)
        assert code == 0, output
        for batch in sr.build_batches(_records(sr, out), sr.DEFAULT_CANARIES):
            rows = [
                {
                    "cid": cid,
                    "blocking": item["answer"]
                    if "canary" in item
                    else item["claim"] in blocking,
                    "q2": "na",
                    "why": "graded under B1 to B3",
                }
                for cid, item in batch["map"].items()
            ]
            path = _reply(folder, f"grades-r{n}-{batch['batch']}.txt", rows)
            _ok(
                run(
                    "apply-grades",
                    "--report",
                    out,
                    "--batch",
                    batch["batch"],
                    "--reply",
                    path,
                )
            )
        if not last or verdict == "PASS":
            rows = [
                {"aid": aid, "real": False, "why": "not blocking"}
                for aid in sr.audit_items(_records(sr, out))
            ]
            path = _reply(folder, f"audit-r{n}.txt", rows)
            _ok(run("apply-audit", "--report", out, "--reply", path))
        _ok(run("finalize", "--report", out))
        want = verdict if last else "PASS"
        assert sr.last_line(out.read_text(encoding="utf-8")) == f"verdict: {want}"
        previous = (out, spec)
    return report
