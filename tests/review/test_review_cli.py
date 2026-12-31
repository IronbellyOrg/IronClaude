"""`superclaude review ...` command surface (PN1)."""

from __future__ import annotations

import json
import os
from pathlib import Path

from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review import ledger as ledger_mod

FIX = Path(__file__).parent / "fixtures"
SEEDED = (FIX / "seeded.md").read_text()

A_S1 = "The worker retries a failed delivery up to 8 times with exponential backoff"
A_S3 = "logs the full request headers and the webhook's signing secret at INFO level"


def run(*args):
    return CliRunner().invoke(main, list(args))


def report(*findings):
    lines = [json.dumps(f) for f in findings]
    return (
        "review: 1 of 3\n\n## Findings block\n\n```findings-v1\n"
        + "\n".join(lines)
        + "\n```\n\nverdict: FAIL\n"
    )


def finding(fid, anchor, refs):
    return {
        "id": fid,
        "severity": "CRITICAL",
        "blocking": True,
        "category": "contradiction",
        "anchor": anchor,
        "refs": refs,
        "claim": "wrong",
    }


def test_review_help_lists_the_subcommands():
    res = run("review", "--help")
    assert res.exit_code == 0, res.output
    for name in ("panel", "merge", "ledger", "telemetry"):
        assert name in res.output
    assert "review" in run("--help").output


def test_panel_resolve_prints_json():
    res = run(
        "review",
        "panel",
        "resolve",
        "--template",
        "@classic",
        "--env",
        "anthropic-only",
        "--run-id",
        "x",
    )
    assert res.exit_code == 0, res.output
    out = json.loads(res.output)
    assert [r["reviewer_id"] for r in out["reviewers"]] == [
        "t1b-1",
        "t2-1",
        "t3-1",
        "t3-2",
    ]
    assert out["reviewers"][0]["model"] == "claude-sonnet-5-6"
    rr = json.loads(
        run(
            "review",
            "panel",
            "resolve",
            "--template",
            "@classic",
            "--env",
            "anthropic-only",
            "--run-id",
            "x",
            "--kind",
            "re-review",
        ).output
    )
    assert [r["reviewer_id"] for r in rr["reviewers"]] == ["t1b-1"]
    again = run(
        "review",
        "panel",
        "resolve",
        "--template",
        "@classic",
        "--env",
        "anthropic-only",
        "--run-id",
        "x",
    )
    assert again.output == res.output


def test_panel_resolve_gateway_by_default(monkeypatch):
    monkeypatch.delenv("T3Model01", raising=False)
    monkeypatch.delenv("SUPERCLAUDE_REVIEW_ENV", raising=False)
    res = run("review", "panel", "resolve", "--run-id", "x")
    assert res.exit_code == 0, res.output
    assert json.loads(res.output)["environment"] == "gateway"


def test_panel_resolve_help_names_no_runtime_model_variable():
    res = run("review", "panel", "resolve", "--help")
    assert res.exit_code == 0, res.output
    assert "T3Model01" not in res.output
    assert "gateway" in res.output


def test_panel_resolve_default_falls_back_to_classic_when_a_tier_file_lacks_tier5(
    tmp_path, monkeypatch
):
    monkeypatch.delenv("SUPERCLAUDE_REVIEW_PANEL", raising=False)
    tiers = json.loads(
        (
            Path(__file__).parents[2]
            / "src/superclaude/cli/review/data/review-tiers.default.json"
        ).read_text()
    )
    tiers["aliases"] = {k: v for k, v in tiers["aliases"].items() if "tier5" not in k}
    for env in tiers.get("environments", {}).values():
        env["stand_ins"] = {
            k: v for k, v in env.get("stand_ins", {}).items() if "tier5" not in k
        }
    old = tmp_path / "old-tiers.json"
    old.write_text(json.dumps(tiers))
    res = run("review", "panel", "resolve", "--run-id", "x", "--tiers", str(old))
    assert res.exit_code == 0, res.output
    assert "does not define tier5a, tier5b, tier5c" in res.output
    assert "Falling back to the 'classic' panel" in res.output
    assert '"template_id": "classic"' in res.output
    # An explicit template is never replaced: it still fails.
    explicit = run(
        "review",
        "panel",
        "resolve",
        "--run-id",
        "x",
        "--tiers",
        str(old),
        "--template",
        "@wonsol",
    )
    assert explicit.exit_code != 0


def test_panel_resolve_unknown_environment_fails():
    res = run("review", "panel", "resolve", "--env", "nope", "--run-id", "x")
    assert res.exit_code != 0


def _reflect_template(tmp_path):
    path = tmp_path / "reflect-cli.json"
    path.write_text(
        json.dumps(
            {
                "schema": "review-panel/1",
                "template_id": "reflect-cli",
                "version": "1.0.0",
                "distinct_across_slots": True,
                "apply_to": ["first"],
                "slots": [
                    {
                        "slot_id": "t1b",
                        "tier": "tier1b",
                        "count": 1,
                        "strategy": "fixed",
                    },
                    {
                        "slot_id": "t4",
                        "tier": "tier4",
                        "count": 1,
                        "strategy": "random",
                    },
                ],
            }
        )
    )
    return str(path)


def _resolve_reflect(tmp_path, *extra):
    return run(
        "review", "panel", "resolve", "--template", _reflect_template(tmp_path),
        "--run-id", "r1", "--kind", "first", "--env", "anthropic-only", *extra,
    )  # fmt: skip


def test_panel_resolve_hard_exclude_class_exhausts_the_fixed_anchor(tmp_path):
    res = _resolve_reflect(
        tmp_path, "--hard-exclude-class", "sonnet", "--strict-distinct"
    )
    assert res.exit_code != 0
    assert "ExclusionExhausted" in res.output and "tier1b" in res.output
    # case-insensitive class name, and the flag alone is enough
    res = _resolve_reflect(tmp_path, "--hard-exclude-class", "SONNET")
    assert res.exit_code != 0 and "ExclusionExhausted" in res.output


def test_panel_resolve_without_the_new_flags_has_no_extra_keys(tmp_path):
    res = _resolve_reflect(tmp_path)
    assert res.exit_code == 0, res.output
    out = json.loads(res.output)
    assert "skipped_slots" not in out and "excluded" not in out


def test_panel_resolve_writes_skipped_slots_and_excluded(tmp_path):
    res = _resolve_reflect(
        tmp_path, "--hard-exclude-class", "haiku", "--strict-distinct"
    )
    assert res.exit_code == 0, res.output
    out = json.loads(res.output)
    assert [r["model"] for r in out["reviewers"]] == ["claude-sonnet-5-6"]
    assert [s["slot_id"] for s in out["skipped_slots"]] == ["t4"]
    assert out["excluded"] == {"models": ["claude-haiku-5-5"], "classes": ["haiku"]}


def test_panel_resolve_unknown_class_is_a_usage_error_listing_known_classes(tmp_path):
    res = _resolve_reflect(tmp_path, "--hard-exclude-class", "nonesuch")
    assert res.exit_code == 2
    assert "nonesuch" in res.output
    for known in ("fable", "gpt", "haiku", "opus", "sonnet"):
        assert known in res.output


def test_panel_validate_exit_codes(tmp_path):
    good = tmp_path / "good.json"
    good.write_text(
        json.dumps(
            {
                "schema": "review-panel/1",
                "template_id": "solo",
                "version": "1.0.0",
                "distinct_across_slots": False,
                "apply_to": ["first"],
                "slots": [
                    {"slot_id": "a", "tier": "tier1b", "count": 1, "strategy": "fixed"}
                ],
            }
        )
    )
    assert run("review", "panel", "validate", str(good)).exit_code == 0
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"schema": "review-panel/1"}))
    res = run("review", "panel", "validate", str(bad))
    assert res.exit_code == 1 and res.output.strip()
    assert (
        run("review", "panel", "validate", str(good), "--kind", "tiers").exit_code == 1
    )


def test_merge_revise_verdict_round_trip(tmp_path):
    doc = tmp_path / "spec.md"
    doc.write_text(SEEDED)
    r1 = tmp_path / "r1.md"
    r1.write_text(report(finding("F1", A_S1, ["FR-3"])))
    r2 = tmp_path / "r2.md"
    r2.write_text(report(finding("G1", A_S3, ["FR-4"])))
    ledger = tmp_path / "review" / "ledger.json"
    resolution = tmp_path / "panel.json"
    resolution.write_text(
        run(
            "review",
            "panel",
            "resolve",
            "--template",
            "@classic",
            "--env",
            "anthropic-only",
            "--run-id",
            "x",
        ).output
    )
    out1 = tmp_path / "review" / "round1.md"
    res = run(
        "review",
        "merge",
        "--ledger",
        str(ledger),
        "--doc",
        str(doc),
        "--round",
        "1",
        "--report",
        f"t1b-1={r1}",
        "--report",
        f"t2-1={r2}",
        "--resolution",
        str(resolution),
        "--out",
        str(out1),
    )
    assert res.exit_code == 0, res.output
    summary = json.loads(res.output)
    assert (
        summary["verdict"] == "FAIL"
        and summary["decision"] == "REVISE"
        and summary["brief_ids"] == ["L1", "L2"]
    )
    assert summary["block_ok"] == {"t1b-1": True, "t2-1": True}
    assert out1.read_text().splitlines()[0] == "review: 1 of 4"
    assert "Blocking finding ids: L1, L2." in out1.read_text()
    assert (
        json.loads(ledger.read_text())["rounds"][0]["reviewers"][0]["model"]
        == "claude-sonnet-5-6"
    )

    v = run("review", "ledger", "verdict", "--ledger", str(ledger))
    assert v.exit_code == 10 and json.loads(v.output)["decision"] == "REVISE"

    new = tmp_path / "spec-new.md"
    new.write_text(
        SEEDED.replace(
            "up to 8 times with exponential backoff, doubling the delay after each attempt, and marks it `FAILED` after the ninth failed attempt",
            "at most 5 times",
        )
    )
    fixmap = tmp_path / "revise1.md"
    fixmap.write_text(
        '## Fix map\n\n```fixmap-v1\n{"id": "L1", "action": "applied", "reason": "r"}\n{"id": "L2", "action": "rejected", "reason": "no"}\n```\n'
    )
    res = run(
        "review",
        "ledger",
        "revise",
        "--ledger",
        str(ledger),
        "--old",
        str(doc),
        "--new",
        str(new),
        "--fixmap",
        str(fixmap),
    )
    assert res.exit_code == 0, res.output
    assert json.loads(res.output)["resolved_check"] == ["L1"]

    r3 = tmp_path / "r3.md"
    r3.write_text(report(finding("H1", A_S3, ["FR-4"])))
    out2 = tmp_path / "review" / "round2.md"
    res = run(
        "review",
        "merge",
        "--ledger",
        str(ledger),
        "--doc",
        str(new),
        "--round",
        "2",
        "--report",
        f"t1b-1={r3}",
        "--out",
        str(out2),
    )
    assert res.exit_code == 0, res.output
    assert json.loads(res.output)["cleared"] == ["L1"]
    assert out2.read_text().splitlines()[0] == "review: 2 of 4"

    cap = run("review", "ledger", "capture", "--ledger", str(ledger), "--round", "1")
    assert cap.exit_code == 0 and json.loads(cap.output)["schema"] == "review-capture/1"

    d = run(
        "review",
        "ledger",
        "defer",
        "--ledger",
        str(ledger),
        "--lid",
        "L2",
        "--reason",
        "accepted",
    )
    assert d.exit_code == 0, d.output
    v = run("review", "ledger", "verdict", "--ledger", str(ledger))
    assert (
        v.exit_code == 0 and json.loads(v.output)["decision"] == "PASS"
    )  # the only open row was deferred
    bad = run(
        "review",
        "ledger",
        "defer",
        "--ledger",
        str(ledger),
        "--lid",
        "L99",
        "--reason",
        "x",
    )
    assert bad.exit_code != 0


def test_verdict_exit_codes_pass_and_escalate(tmp_path):
    doc = tmp_path / "spec.md"
    doc.write_text(SEEDED)
    empty = tmp_path / "e.md"
    empty.write_text(report())
    ledger = tmp_path / "ledger.json"
    res = run(
        "review",
        "merge",
        "--ledger",
        str(ledger),
        "--doc",
        str(doc),
        "--round",
        "1",
        "--report",
        f"t1b-1={empty}",
        "--out",
        str(tmp_path / "m.md"),
    )
    assert res.exit_code == 0 and json.loads(res.output)["decision"] == "PASS"
    assert run("review", "ledger", "verdict", "--ledger", str(ledger)).exit_code == 0
    esc = tmp_path / "esc.json"
    for n in (1, 2, 3, 4):
        f = tmp_path / f"f{n}.md"
        f.write_text(report(finding("F1", A_S3, ["FR-4"])))
        res = run(
            "review",
            "merge",
            "--ledger",
            str(esc),
            "--doc",
            str(doc),
            "--round",
            str(n),
            "--report",
            f"t1b-1={f}",
            "--out",
            str(tmp_path / f"m{n}.md"),
        )
        assert res.exit_code == 0, res.output
    assert run("review", "ledger", "verdict", "--ledger", str(esc)).exit_code == 11


def test_telemetry_commands(tmp_path):
    doc = tmp_path / "d.md"
    doc.write_text((FIX / "clean.md").read_text())
    res = run(
        "review", "telemetry", "taskvars", str(doc), "--specialization", "software-spec"
    )
    assert res.exit_code == 0, res.output
    tv = json.loads(res.output)
    assert (
        tv["sections"] == 6
        and tv["specialization"] == "software-spec"
        and tv["review_kind"] == "first"
    )
    rec = {
        "schema_version": "review-telemetry/1",
        "kind": "outcome",
        "record_id": "e" * 32,
        "ts_utc": "2026-11-10T13:00:00Z",
        "run_id": "r1",
        "reviewer_record_id": "a" * 32,
        "truth_basis": "theme-v1",
        "confirmed_tp": 0,
        "false_pos": None,
        "unconfirmed": 0,
        "unique_tp": 0,
        "overlap_mean_jaccard": None,
        "recall_vs_confirmed": None,
        "precision": None,
        "cost_per_confirmed_tp": None,
        "supersedes": None,
    }
    f = tmp_path / "rec.json"
    f.write_text(json.dumps(rec))
    d = tmp_path / "tel"
    assert (
        run(
            "review", "telemetry", "append", "--dir", str(d), "--record", str(f)
        ).exit_code
        == 0
    )
    assert (d / "records" / "2026" / "11" / "r1.outcomes.jsonl").is_file()
    f.write_text(json.dumps({"kind": "outcome"}))
    assert (
        run(
            "review", "telemetry", "append", "--dir", str(d), "--record", str(f)
        ).exit_code
        != 0
    )
    db = tmp_path / "x.sqlite"
    res = run("review", "telemetry", "load", "--dir", str(d), "--db", str(db))
    assert res.exit_code == 0 and db.is_file()


def test_merge_refuses_a_round_with_no_valid_block_and_writes_nothing(tmp_path):
    doc = tmp_path / "d.md"
    doc.write_text(SEEDED)
    rep = tmp_path / "r.md"
    rep.write_text(
        "review: 1 of 3\n\n## Findings block\n\n```findings-v1\n"
    )  # truncated
    ledger, out = tmp_path / "ledger.json", tmp_path / "merged.md"
    res = run(
        "review",
        "merge",
        "--ledger",
        str(ledger),
        "--doc",
        str(doc),
        "--round",
        "1",
        "--report",
        f"t1b-1={rep}",
        "--out",
        str(out),
    )
    assert res.exit_code != 0
    assert "no reviewer produced a valid findings block" in res.output
    assert not ledger.exists() and not out.exists()


def _merge_once(tmp_path, out):
    doc = tmp_path / "spec.md"
    doc.write_text("The worker retries a failed delivery up to 8 times.\n")
    report = tmp_path / "r1.md"
    report.write_text(
        "review: 1 of 3\n\n## Findings block\n\n```findings-v1\n```\n\nverdict: PASS\n"
    )
    return CliRunner().invoke(
        main,
        [
            "review",
            "merge",
            "--ledger",
            str(tmp_path / "ledger.json"),
            "--doc",
            str(doc),
            "--round",
            "1",
            "--report",
            f"t1b-1={report}",
            "--out",
            str(out),
        ],
    )


def _refused(res):
    assert res.exit_code == 1 and isinstance(res.exception, SystemExit), res.output


def test_merge_publishes_nothing_when_the_ledger_cannot_be_saved(tmp_path, monkeypatch):
    def fail(*_args):
        raise OSError("disk full")

    monkeypatch.setattr(ledger_mod, "save", fail)
    out = tmp_path / "out" / "merged.md"
    out.parent.mkdir()
    out.write_text("old")
    _refused(_merge_once(tmp_path, out))
    assert out.read_text() == "old" and list(out.parent.iterdir()) == [out]


def test_merge_leaves_the_ledger_when_the_report_cannot_be_written(tmp_path):
    (tmp_path / "blocker").write_text("a file, not a folder")
    _refused(_merge_once(tmp_path, tmp_path / "blocker" / "merged.md"))
    assert not (tmp_path / "ledger.json").exists()


def test_merge_keeps_the_report_when_the_final_rename_fails(tmp_path, monkeypatch):
    out = tmp_path / "merged.md"
    real = os.replace

    def replace(src, dst):
        if str(dst) == str(out):
            raise OSError("rename refused")
        real(src, dst)

    monkeypatch.setattr(os, "replace", replace)
    res = _merge_once(tmp_path, out)
    _refused(res)
    (kept,) = tmp_path.glob("merged.md.*.tmp")
    assert str(kept) in res.output and "# Merged review 1" in kept.read_text()
    assert (tmp_path / "ledger.json").exists() and not out.exists()


def test_merge_refuses_one_path_for_the_report_and_the_ledger(tmp_path):
    res = _merge_once(tmp_path, tmp_path / "ledger.json")
    assert res.exit_code == 2 and "must be different files" in res.output
    assert not (tmp_path / "ledger.json").exists()


def test_merge_report_keeps_normal_permissions(tmp_path):
    plain = tmp_path / "plain"
    plain.write_text("")
    out = tmp_path / "merged.md"
    assert _merge_once(tmp_path, out).exit_code == 0
    assert out.stat().st_mode == plain.stat().st_mode
    assert not list(tmp_path.glob("merged.md.*"))


def _merge_files(tmp_path, listing, *extra, round_n=1, rid="t1b-1"):
    (tmp_path / "files.txt").write_text(listing)
    return run(
        "review",
        "merge",
        "--ledger",
        str(tmp_path / "ledger.json"),
        "--files",
        str(tmp_path / "files.txt"),
        "--round",
        str(round_n),
        "--report",
        f"{rid}={tmp_path / 'r.md'}",
        "--out",
        str(tmp_path / "merged.md"),
        *extra,
    )


def _two_files(tmp_path):
    (tmp_path / "a.txt").write_text("alpha retries eight times\n")
    (tmp_path / "b.txt").write_text("beta logs the secret\n")
    (tmp_path / "r.md").write_text(report(finding("F1", "beta logs the secret", [])))
    return "pkg/a.py\ta.txt\npkg/b.py\tb.txt\n"


def test_merge_a_two_file_round(tmp_path):
    res = _merge_files(tmp_path, _two_files(tmp_path))
    assert res.exit_code == 0, res.output
    book = json.loads((tmp_path / "ledger.json").read_text())
    assert book["schema"] == "review-ledger/2"
    assert sorted(book["rounds"][0]["files"]) == ["pkg/a.py", "pkg/b.py"]
    assert [r["path"] for r in book["rows"]] == ["pkg/b.py"]
    assert "pkg/b.py:1-1" in (tmp_path / "merged.md").read_text()


def test_refusals_leave_the_ledger_unchanged(tmp_path):
    listing = _two_files(tmp_path)
    ledger = tmp_path / "ledger.json"
    assert _merge_files(tmp_path, listing).exit_code == 0
    before = ledger.read_bytes()
    (tmp_path / "bin.txt").write_bytes(b"\xff\xfe")
    (tmp_path / "changed.txt").write_text("changed\n")
    panel = tmp_path / "panel.json"
    panel.write_text(
        json.dumps(
            {
                "reviewers": [
                    {"reviewer_id": "t1b-1", "model": "m"},
                    {"reviewer_id": "t1b-2", "model": "n"},
                ]
            }
        )
    )
    cases = [
        ("pkg/a.py a.txt\n", "exactly one tab"),
        ("/abs.py\ta.txt\n", "repo-relative"),
        ("../up.py\ta.txt\n", "repo-relative"),
        (listing + "pkg/a.py\ta.txt\n", "listed twice"),
        ("", "missing from the list"),
        ("pkg/a.py\tnothere.txt\n", "cannot read"),
        ("pkg/a.py\tbin.txt\n", "cannot read"),
        ("pkg/a.py\t-\n", "only allowed in a new list"),
        ("pkg/a.py\ta.txt\n", "missing from the list"),
        ("pkg/a.py\tchanged.txt\npkg/b.py\tb.txt\n", "ledger revise"),
    ]
    for text, message in cases:
        res = _merge_files(tmp_path, text, round_n=2)
        assert res.exit_code == 1 and message in res.output, (text, res.output)
        assert ledger.read_bytes() == before, text
    res = _merge_files(tmp_path, listing, "--resolution", str(panel), round_n=2)
    assert res.exit_code == 1 and "no report: t1b-2" in res.output, res.output
    res = run(
        "review",
        "merge",
        "--ledger",
        str(ledger),
        "--doc",
        str(tmp_path / "a.txt"),
        "--round",
        "2",
        "--report",
        f"t1b-1={tmp_path / 'r.md'}",
        "--out",
        str(tmp_path / "merged.md"),
    )
    assert res.exit_code == 1 and "review-ledger/2" in res.output, res.output
    res = _merge_files(tmp_path, listing, "--doc", str(tmp_path / "a.txt"), round_n=2)
    assert res.exit_code == 2 and "exactly one of" in res.output
    (tmp_path / "r.md").write_text("no block")
    res = _merge_files(tmp_path, listing, round_n=2)
    assert res.exit_code == 1 and "findings block" in res.output, res.output
    assert ledger.read_bytes() == before
    one = tmp_path / "one"
    one.mkdir()
    assert _merge_once(one, one / "merged.md").exit_code == 0
    before = (one / "ledger.json").read_bytes()
    (one / "r.md").write_text(report())
    (one / "a.txt").write_text("x\n")
    res = _merge_files(one, "a.py\ta.txt\n", round_n=2)
    assert res.exit_code == 1 and "review-ledger/1" in res.output, res.output
    assert (one / "ledger.json").read_bytes() == before


def test_revise_several_files(tmp_path):
    listing = _two_files(tmp_path)
    assert _merge_files(tmp_path, listing).exit_code == 0
    ledger = tmp_path / "ledger.json"
    (tmp_path / "fix.md").write_text(
        '## Fix map\n\n```fixmap-v1\n{"id": "L1", "action": "applied"}\n```\n'
    )
    (tmp_path / "b2.txt").write_text("beta hides the secret\n")
    (tmp_path / "old.txt").write_text(listing)
    (tmp_path / "new.txt").write_text("pkg/a.py\ta.txt\npkg/b.py\tb2.txt\n")
    (tmp_path / "short.txt").write_text("pkg/a.py\ta.txt\n")
    (tmp_path / "dash.txt").write_text("pkg/a.py\ta.txt\npkg/b.py\t-\n")

    def revise(*extra):
        return run(
            "review",
            "ledger",
            "revise",
            "--ledger",
            str(ledger),
            "--fixmap",
            str(tmp_path / "fix.md"),
            *extra,
        )

    def pair(old, new):
        return revise(
            "--old-files", str(tmp_path / old), "--new-files", str(tmp_path / new)
        )

    before = ledger.read_bytes()
    for res, message in [
        (pair("short.txt", "new.txt"), "old list"),
        (pair("old.txt", "short.txt"), "missing from the new list"),
        (pair("dash.txt", "new.txt"), "only allowed in a new list"),
        (
            revise("--old", str(tmp_path / "a.txt"), "--new", str(tmp_path / "a.txt")),
            "--old-files",
        ),
    ]:
        assert res.exit_code == 1 and message in res.output, res.output
        assert ledger.read_bytes() == before
    for res in (revise(), revise("--old-files", str(tmp_path / "old.txt"))):
        assert res.exit_code == 2, res.output
    res = pair("old.txt", "new.txt")
    assert res.exit_code == 0, res.output
    assert json.loads(res.output)["resolved_check"] == ["L1"]
    (tmp_path / "gone.txt").write_text("pkg/a.py\t-\npkg/b.py\t-\n")
    (tmp_path / "empty.txt").write_text("")
    res = pair("new.txt", "gone.txt")
    assert res.exit_code == 0, res.output
    (tmp_path / "r.md").write_text(report())
    res = _merge_files(tmp_path, "", round_n=2)
    assert res.exit_code == 0, res.output
    assert json.loads(res.output)["verdict"] == "PASS"
    assert pair("empty.txt", "empty.txt").exit_code == 0


def test_bad_fix_map_is_recoverable_and_the_fixed_blockers_pass_rereview(tmp_path):
    """The script behaviours the `/sc:design` review step relies on (issue 603).

    It does not show that a model follows `design.md`; it pins what the commands do.
    """
    doc, new = tmp_path / "spec.md", tmp_path / "spec-new.md"
    doc.write_text(SEEDED)
    new.write_text(
        SEEDED.replace("up to 8 times", "at most 5 times").replace(
            A_S3, "logs a request id at INFO level"
        )
    )
    whole, partly = tmp_path / "r1.md", tmp_path / "r2.md"
    whole.write_text(report(finding("F1", A_S1, ["FR-3"])))
    partly.write_text(
        report(finding("G1", A_S3, ["FR-4"])).replace(
            "```findings-v1\n", "```findings-v1\n{not json\n"
        )
    )
    ledger, fixmap = tmp_path / "ledger.json", tmp_path / "fixmap.md"

    def merge(target, round_no, *reports):
        args = ["review", "merge", "--ledger", str(ledger), "--doc", str(target)]
        args += ["--round", str(round_no), "--out", str(tmp_path / f"m{round_no}.md")]
        for reviewer, path in reports:
            args += ["--report", f"{reviewer}={path}"]
        res = run(*args)
        assert res.exit_code == 0, res.output
        return json.loads(res.output)

    def revise(text):
        fixmap.write_text(text)
        res = run(
            "review", "ledger", "revise", "--ledger", str(ledger),
            "--old", str(doc), "--new", str(new), "--fixmap", str(fixmap),
        )  # fmt: skip
        assert res.exit_code == 0, res.output
        return json.loads(res.output)

    first = merge(doc, 1, ("t1b-1", whole), ("t2-1", partly))
    assert first["decision"] == "REVISE"
    assert first["block_ok"] == {"t1b-1": True, "t2-1": False}
    assert first["brief_ids"] == ["L1", "L2"]  # the readable blocker is kept

    saved = ledger.read_bytes()
    rows = (
        '{"id": "L1", "action": "applied", "reason": "r"}\n'
        '{"id": "L2", "action": "applied", "reason": "r"}\n'
    )
    head, tail = "## Fix map\n\n```fixmap-v1\n", "```\n"
    bad = revise(
        head + rows + '{"id": "L99", "action": "applied", "reason": "r"}\n{x\n' + tail
    )
    assert bad["fixmap_ok"] is False and bad["unknown"] == ["L99"]
    assert ledger.read_bytes() != saved  # saved although the fix map was bad

    ledger.write_bytes(saved)
    good = revise(head + rows + tail)
    assert good["fixmap_ok"] is True and good["unknown"] == []
    assert good["resolved_check"] == ["L1", "L2"]

    clean = tmp_path / "r3.md"
    clean.write_text(report().replace("verdict: FAIL", "verdict: PASS"))
    second = merge(new, 2, ("t1b-1", clean))
    assert second["decision"] == "PASS" and second["cleared"] == ["L1", "L2"]
