5c1f503da94fbde442f4930134e978177f139114
Review one task for spec compliance.

Task brief: ## Task 8: Add the section pins, the status fixtures and the independence fixture

Depends on: Task 7

Create `tests/skills/test_spec_panel_stoprule_unattended.py`. It imports `stoprule.py` by path the way `tests/review/test_review_stoprule_roundtrip.py` does, and reuses the helpers of `tests/skills/test_stoprule_script.py` (`prior_report` at line 97, `finalize` at line 1056, `graded_report` at line 1586, and the tests around lines 306, 327 and 805 that show an exit-4 run and a batch rejected twice) and the fixtures under `tests/skills/fixtures/stoprule/ctl-r1/`. It holds:

- Section pins: the command's `## Unattended mode` section contains `WORKER-CONTRACT.md`, `--report-dir`, `return-contract.yaml`, `--mode critique` and `paths git ignores are left out (WC-4)`, and none of `src/superclaude/`, an Orca command name, `AskUserQuestion` or `nested/`; each refused flag (`--mode socratic`, `--mode discussion`, a missing `--mode`, `--improve`, `--output`, a lone `--re-review` or `--baseline` (G4)) is named as refused; the independence sentence and the sentence that the input plan bytes are never changed are present; the command file has at most 500 lines.
- Skill pins: the skill's `## Unattended mode (worker run)` section contains the paths `<report-dir>/spec/`, `<report-dir>/replies/` and `<report-dir>/revised/`, the sentence that one session runs S0 to S10, that the session dispatches the S4 grader batches and the S6 audit itself, that reviewers cite the specification by the snapshot path, that the Reviser step is a separate step after S10 outside Review Loop rule 4, that its dispatch carries the report path and the instruction to read the `## Reviser brief`, one phrase check for each of five clauses (the specification copied byte for byte to `<report-dir>/spec/<file name>`, every script call run on that snapshot, the replies saved under `<report-dir>/replies/`, the Reviser editing only `<report-dir>/revised/<file name>`, the input plan never written) (G2), and the one-line `blocked_question:` template without the words `quote` and `outcome`; the file `src/superclaude/agents/finding-grader.md` and the skill's `scripts/` and `refs/` are unchanged (checked in the acceptance below).
- Status fixtures: build real finalized reports with `stoprule.py` for each outcome in a temporary directory: PASS with `check` exit 0; FAIL at review 1; FAIL at review 2 with an open prior finding; FAIL at review 3 carrying `## Escalation to the user`; `begin --re-review` on that review-3 FAIL report exiting 4; FAIL with reason `incomplete`; and the mixed case (one grader batch confirmed, another rejected twice, so the sentinel shows reason `confirmed` and `unconfirmed=` above 0). A small function in the test file reads the sentinel line and the last line of a report, takes the `begin` and `check` exit codes (G10), and returns the worker status the skill's table assigns; the test asserts that status for every fixture, and phrase checks pin that the skill's table names the same codes and reasons (parsed from `stoprule.py`: `EXIT_HALT`, `EXIT_STOP`, `EXIT_TAMPER` and the reasons `confirmed`, `unresolved-prior`, `incomplete`, `none`), so a later change to the script's codes or reasons fails the test until the table is updated.
- Independence fixture: read the paths the skill states (`<report-dir>/spec/`, `<report-dir>/revised/`) from the skill text, build that layout with real `stoprule.py` calls in a temporary directory (snapshot copy, the `full_review` helper of `tests/skills/test_stoprule_script.py` for `begin`, `seal`, grading, audit and `finalize` as real script calls, so the report reaches a sentinel and a `verdict:` line (G5), a revised copy, then `begin --re-review <report> --baseline <snapshot> --spec <revised copy>` exiting 0 at review 2), and assert that the original file's sha256 is unchanged and that every file written lies under the temporary report directory.
- Mirror parity: `plugins/superclaude/commands/spec-panel-stoprule.md` equals the source command byte for byte, and `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` equals the source skill.

Acceptance criteria:
- `uv run pytest tests/skills/test_spec_panel_stoprule_unattended.py -q` passes, and the status test fails when one row of a copy of the skill's table is changed (for example `incomplete` mapped to `blocked`, or the `begin` exit 4 row mapped to `failed`) (G10), shown by a case inside the file, and `check` exits 0 on every finalized fixture report (G11).
- `uv run pytest tests/skills tests/commands tests/core tests/review tests/recommend -q` and `make lint` pass, with `tests/skills/test_stoprule_script.py` unchanged and green.
- `git diff --quiet HEAD --` exits 0 for `scripts/stoprule.py`, `refs/rubric.md` and `refs/canaries.json` of the skill and for `src/superclaude/agents/finding-grader.md`, and `git status --short` lists no path under the `.claude/` folder as a staged change.
Global constraints: ## Constraints

- Source of truth is `src/superclaude/`. Edit only there, in `tests/`, in the three `plugins/superclaude/` mirrors named in Tasks 4 and 5, and on the five documentation lines named in Task 4 (G8). The development copies under `.claude/` are sync-dev output made by `make sync-dev`; they are never edited by hand and never staged. When the work is later committed, whoever commits stages `.dev/tasks` (`git add .dev/tasks`) together with the `src/`, `plugins/` and `tests/` changes (issue 734, Step 5; the staging line of `./source.md` is a short paraphrase and its Revision 1 section corrects it). No task here commits, pushes or opens a pull request; the coordinator does those later (`/sc:pr-submit --monitor 3`).
- Installed primitives (the command file, the protocol skill, the worker contract, the routing guide) never name a `src/superclaude/` path or an Orca command. They name installed locations only, for example `~/.claude/WORKER-CONTRACT.md` and `~/.claude/rules/prompts/document_review_loop_prompts.md`. `tests/skills/test_spec_panel_stoprule.py::test_no_new_src_superclaude_paths` and `_check_unattended_section` in `tests/skills/test_worker_contract.py` enforce this.
- Out of scope, enforced by leaving the files byte-identical (`git diff --quiet HEAD -- <path>` exits 0 before any commit): `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, `refs/rubric.md` (pinned hash prefix `dbc4926c7421`), `refs/canaries.json`, `src/superclaude/agents/finding-grader.md`, the 3-review cap, and every attended path of the command. Also out of scope: any waiver of the `/sc:implement` plan-review gate (issue 733), the coordinator's own rules for consuming the contract, and unattended modes for other commands.
- Reading of the issue that this plan fixes (the issue text points two ways): the worker runs the Reviser itself on a copy under its report directory, ends `blocked`, and the coordinator decides what to do with the copy and starts the next review as a new Task (WC-6). The Reviser never touches the input plan. A review that follows an unattended fix cycle takes the revised copy as its specification and the previous review's saved snapshot as `--baseline`, because `stoprule.py seal` refuses a specification that changed after `begin`. The Reviser is a separate step after S10 and outside Review Loop rule 4 of the command (rule 4 concerns the review run and its `--re-review` mode, which writes no revised specification).
- Stale claim carried from the 2026-11-24 issue comment: the stoprule command, protocol skill, `stoprule.py`, rubric, canaries and grader agent are NOT absent. They already exist under `src/superclaude/` and the mirrors under `plugins/superclaude/` (promotion commit `d31dc295f`). No promotion work is part of this plan.
- Review number rule, to be stated in the skill and never described any other way: `stoprule.py begin` takes the review number from the one prior report's sentinel (prior N plus 1); it does not count earlier reports. A review that ends `failed` keeps the number it was given, and a retry that reuses the same prior report reruns the same review number.
- The command file is a line-pinned variant of the 472-line base fixture `tests/skills/fixtures/stoprule/spec-panel-armb-base.md`, and `make lint-architecture` fails any command file above 500 lines. The file is 481 lines today, so the whole added block (heading through its trailing blank line) is at most 18 lines and the file at most 500 lines. Every new or changed line needs a matching exact rule in `expected_lines` of `tests/skills/test_spec_panel_stoprule.py`, so Task 1 and Task 6 must agree line for line.
- New lines in the command file and the skill must not trip the write-verb audit (`test_every_write_verb_hit_is_classified` in `tests/skills/test_worker_contract.py`): write "stages, commits and pushes nothing" in plain words and never type a git or gh verb phrase.
- Task order rule: each task's own acceptance check must be able to pass when that task is checked, because `/sc:implement` checks a task's criteria before it starts the next. The sync and mirror copy (Task 5) therefore comes before the tests that compare mirrors (Task 8). A later task that edits the command or the skill repeats the copy of Task 5 and names the equality check in its acceptance.
Start sha: 5c1f503da94fbde442f4930134e978177f139114
Diff against the start snapshot: diff --git a/tests/skills/test_spec_panel_stoprule_unattended.py b/tests/skills/test_spec_panel_stoprule_unattended.py
new file mode 100644
index 000000000..5e2a9202f
--- /dev/null
+++ b/tests/skills/test_spec_panel_stoprule_unattended.py
@@ -0,0 +1,503 @@
+"""Pins for the unattended mode of /sc:spec-panel-stoprule (issue 734).
+
+Enforcement type: STATIC for the section and skill pins (they prove the text exists), EXECUTABLE
+for the status fixtures and the independence fixture (they run stoprule.py and read what it wrote).
+stoprule.py, the rubric, the canaries and the grader agent are out of scope and stay unchanged; this
+file only reads them. The helpers of tests/skills/test_stoprule_script.py build the real reports.
+"""
+
+import hashlib
+import inspect
+import re
+import shutil
+from pathlib import Path
+
+import pytest
+
+from tests.skills import test_stoprule_script
+
+T = test_stoprule_script  # its helpers build the real reports
+sr = T.sr
+
+_REPO = Path(__file__).resolve().parents[2]
+COMMAND = _REPO / "src/superclaude/commands/spec-panel-stoprule.md"
+SKILL = _REPO / "src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md"
+PLUGIN_COMMAND = _REPO / "plugins/superclaude/commands/spec-panel-stoprule.md"
+PLUGIN_SKILL = (
+    _REPO / "plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md"
+)
+
+# The same pattern as _ORCA_NAME_RE in tests/skills/test_worker_contract.py.
+ORCA_NAME_RE = re.compile(
+    r"\borca(-ide)?\s+(orchestration|worktree|terminal|agent)\b", re.I
+)
+SKILL_HEADING = "## Unattended mode (worker run)"
+
+
+def text(path):
+    return path.read_text(encoding="utf-8")
+
+
+def command_section(body):
+    """The text of `## Unattended mode` up to the next `## ` heading."""
+    lines = body.splitlines()
+    start = next(i for i, ln in enumerate(lines) if ln.rstrip() == "## Unattended mode")
+    end = next(
+        (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
+        len(lines),
+    )
+    return "\n".join(lines[start:end])
+
+
+def skill_section(body):
+    assert body.count(SKILL_HEADING) == 1, "the worker-run section is not there once"
+    return body.split(SKILL_HEADING, 1)[1].split("\n## ", 1)[0]
+
+
+# --- section pins (command) ---------------------------------------------------------------
+
+COMMAND_PHRASES = (
+    "WORKER-CONTRACT.md",
+    "--report-dir",
+    "return-contract.yaml",
+    "--mode critique",
+    "paths git ignores are left out (WC-4)",
+    # each refused flag is named as refused
+    "`--mode socratic`, `--mode discussion` or a missing `--mode` is refused",
+    "`--improve` is refused",
+    "the attended `--output <file>` is refused under `--unattended`",
+    "one without the other is refused before any work with a `failed` contract naming the missing flag",
+    # independence, and the input plan is never written
+    "never the Task that wrote the plan and never the Task that builds it",
+    "the input plan bytes are never changed",
+)
+COMMAND_FORBIDDEN = ("src/superclaude/", "AskUserQuestion", "nested/")
+
+
+def check_command_section(body):
+    section = command_section(body)
+    for phrase in COMMAND_PHRASES:
+        assert phrase in section, f"command section lacks {phrase!r}"
+    for bad in COMMAND_FORBIDDEN:
+        assert bad not in section, f"command section names {bad!r}"
+    assert not ORCA_NAME_RE.search(section), "command section names an Orca command"
+    assert len(body.splitlines()) <= 500, "the command file is over 500 lines"
+
+
+def test_command_section_pins():
+    check_command_section(text(COMMAND))
+
+
+@pytest.mark.parametrize("phrase", COMMAND_PHRASES)
+def test_command_section_check_fails_when_a_phrase_is_removed(phrase):
+    body = text(
+        COMMAND
+    )  # every occurrence goes: a phrase may also appear outside the section
+    with pytest.raises(AssertionError):
+        check_command_section(body.replace(phrase, ""))
+
+
+@pytest.mark.parametrize("bad", COMMAND_FORBIDDEN + ("orca worktree create",))
+def test_command_section_check_fails_when_a_forbidden_text_is_added(bad):
+    body = text(COMMAND)
+    with pytest.raises(AssertionError):
+        check_command_section(
+            body.replace("## Boundaries", f"- {bad}\n\n## Boundaries")
+        )
+
+
+# --- skill pins ---------------------------------------------------------------------------
+
+SKILL_PHRASES = (
+    "<report-dir>/spec/",
+    "<report-dir>/replies/",
+    "<report-dir>/revised/",
+    'One session runs both columns of the "Who runs which step" table in order S0 to S10',
+    "The session dispatches the S4 grader batches",
+    "and the S6 audit itself",
+    "Reviewers cite the specification by the snapshot path",
+    "a separate step after S10 and outside Review Loop rule 4 of the command",
+    "give it the report path and the instruction to read the report's `## Reviser brief`",
+    # the five clauses of issue 734, one phrase each
+    "copies the specification byte for byte to `<report-dir>/spec/<file name>`",
+    "runs every script call on that snapshot",
+    "saves each reply verbatim under `<report-dir>/replies/`",
+    "The Reviser edits only the revised copy.",
+    "the original is read once and never written",
+)
+
+
+def check_skill_section(body):
+    section = skill_section(body)
+    for phrase in SKILL_PHRASES:
+        assert phrase in section, f"skill section lacks {phrase!r}"
+    template = re.search(r"`(blocked_question: <text>)`", section)
+    assert template, "the skill lacks the one-line blocked_question template"
+    assert "quote" not in template.group(1) and "outcome" not in template.group(1)
+    assert "src/superclaude" not in section
+
+
+def test_skill_section_pins():
+    check_skill_section(text(SKILL))
+
+
+@pytest.mark.parametrize("phrase", SKILL_PHRASES)
+def test_skill_section_check_fails_when_a_sentence_is_reworded(phrase):
+    body = text(SKILL)
+    with pytest.raises(AssertionError):
+        check_skill_section(body.replace(phrase, phrase[:-1] + "?"))
+    with pytest.raises(AssertionError):
+        check_skill_section(body.replace(phrase, ""))
+
+
+def test_mirror_parity():
+    assert PLUGIN_COMMAND.read_bytes() == COMMAND.read_bytes()
+    assert PLUGIN_SKILL.read_bytes() == SKILL.read_bytes()
+
+
+# --- the status table and the exit codes and reasons of stoprule.py -------------------------
+
+ROW_KEYS = {  # outcome -> text that identifies its row of the skill's table
+    "begin4": "`begin` exit 4",
+    "failed": "`check` exit 6",
+    "pass": "verdict PASS",
+    "fail12": "at review 1 or 2",
+    "fail3": "at review 3",
+}
+
+
+def table_rows(body):
+    """The (condition, status cell) pairs of the worker-status table, in order."""
+    rows = []
+    for line in skill_section(body).splitlines():
+        if line.startswith("|") and not re.match(r"^\|[-| ]+\|$", line):
+            cells = [c.strip() for c in line.strip().strip("|").split("|")]
+            assert len(cells) == 2, f"table row has {len(cells)} cells: {line}"
+            rows.append(tuple(cells))
+    assert rows[0] == ("Condition", "Worker status"), rows[0]
+    return rows[1:]
+
+
+def table_status(rows, key):
+    hits = [status for cond, status in rows if ROW_KEYS[key] in cond]
+    assert len(hits) == 1, f"{key}: {len(hits)} rows hold {ROW_KEYS[key]!r}"
+    return re.search(r"`(\w+)`", hits[0]).group(1)
+
+
+def verdict_reasons():
+    """The (value, reason) pairs compute_verdict assigns, read from its source."""
+    src = inspect.getsource(sr.compute_verdict)
+    return set(
+        re.findall(r'value, reason = \(?\s*"(PASS|FAIL)",\s*"([a-z-]+)"', src, re.S)
+    )
+
+
+def classify(begin_exit, check_exit, report_text):
+    """(table row, worker status) for one finished review, from the exit codes of the script
+    and the last sentinel and last line of its report."""
+    if begin_exit == sr.EXIT_HALT:
+        return "begin4", "blocked"
+    sentinel = sr.parse_sentinel(report_text) or {}
+    last = sr.last_line(report_text)
+    if (
+        begin_exit == sr.EXIT_STOP
+        or check_exit == sr.EXIT_TAMPER
+        or not sentinel
+        or sentinel["reason"] == "incomplete"
+        or int(sentinel["unconfirmed"]) > 0
+    ):
+        return "failed", "failed"
+    if last == "verdict: PASS" and check_exit == sr.EXIT_OK:
+        return "pass", "succeeded"
+    review = int(sentinel["review"].split("/")[0])
+    assert last == "verdict: FAIL" and sentinel["reason"] in (
+        "confirmed",
+        "unresolved-prior",
+    ), (last, sentinel)
+    return ("fail12" if review in (1, 2) else "fail3"), "blocked"
+
+
+def check_status_table(skill_body, outcomes):
+    """Every fixture: the status this file computes equals the status of the skill's row."""
+    rows = table_rows(skill_body)
+    for name, outcome in outcomes.items():
+        key, status = classify(
+            outcome["begin"], outcome["check"], outcome["report_text"]
+        )
+        assert status == outcome["status"], f"{name}: classify gave {status}"
+        assert table_status(rows, key) == status, (
+            f"{name}: the skill's {key} row does not say {status}"
+        )
+
+
+def check_table_codes(skill_body):
+    """The table names the exit codes and reasons the script really uses, failed row first."""
+    rows = table_rows(skill_body)
+    conds = [c for c, _ in rows]
+    by_key = {}
+    for key in ROW_KEYS:
+        found = [c for c in conds if ROW_KEYS[key] in c]
+        assert len(found) == 1, f"{key}: {len(found)} rows hold {ROW_KEYS[key]!r}"
+        by_key[key] = found[0]
+    assert f"exit {sr.EXIT_HALT}" in by_key["begin4"]
+    assert f"exit {sr.EXIT_STOP}" in by_key["failed"]
+    assert f"exit {sr.EXIT_TAMPER}" in by_key["failed"]
+    reasons = {r for _, r in verdict_reasons()}
+    assert reasons == {"confirmed", "unresolved-prior", "incomplete", "none"}, reasons
+    assert "`reason=incomplete`" in by_key["failed"]
+    assert "`unconfirmed=`" in by_key["failed"]
+    assert (
+        "`confirmed`" in by_key["fail12"] and "`unresolved-prior`" in by_key["fail12"]
+    )
+    assert "`confirmed`" in by_key["fail3"] and "`unresolved-prior`" in by_key["fail3"]
+    order = [conds.index(by_key[k]) for k in ("failed", "pass", "fail12", "fail3")]
+    assert order == sorted(order), "the failed row is not first among the verdict rows"
+
+
+def test_script_exit_codes_and_reasons_are_the_ones_the_table_names():
+    assert (sr.EXIT_OK, sr.EXIT_HALT, sr.EXIT_STOP, sr.EXIT_TAMPER) == (0, 4, 5, 6)
+    check_table_codes(text(SKILL))
+
+
+def test_table_check_fails_when_a_code_or_reason_is_dropped():
+    body = text(SKILL)
+    for old in ("`check` exit 6", "`unconfirmed=`", "`begin` exit 4 (no report"):
+        assert old in body, old
+        with pytest.raises(AssertionError):
+            check_table_codes(body.replace(old, "x", 1))
+
+
+# --- status fixtures: real finalized reports ------------------------------------------------
+
+
+def sub(tmp_path, name):
+    d = tmp_path / name
+    d.mkdir()
+    return d
+
+
+def spec_variant(base, changes):
+    lines = base.splitlines()
+    for number, new in changes.items():
+        lines[number - 1] = new
+    return "\n".join(lines) + "\n"
+
+
+LINE3 = "Line 3: the Pedalbay kiosk now releases a locker only after the rider scans out (fixed text)."
+LINE9 = "Line 9: refunds are paid to the original card within two days of the dispute (fixed text)."
+LINE5 = "Line 5: the Pedalbay kiosk now charges the deposit when the rider scans in (fixed text)."
+OPEN_PRIOR = {"k": "prior", "id": "R1-1", "status": "open", "resolved_by": None}
+CLAIM_LINE3 = T.claim("R1-1", "Line 3: the Pedalbay kiosk rule number 3 applies")
+
+
+def outcome(report, spec, status, begin=0, check=None):
+    if check is None:
+        check = T.run("check", "--report", report, "--spec", spec)[0]
+    return {
+        "begin": begin,
+        "check": check,
+        "report": report,
+        "report_text": report.read_text(encoding="utf-8"),
+        "status": status,
+    }
+
+
+@pytest.fixture(scope="module")
+def outcomes(tmp_path_factory):
+    root = tmp_path_factory.mktemp("stoprule-status")
+    base = T.spec_lines()
+    out = {}
+
+    # PASS: nothing graded blocking, the audit finds nothing.
+    d = sub(root, "pass")
+    report, spec = T.full_review(d, 1, base, T.many_claims(2), lambda cid: False)
+    out["pass"] = outcome(report, spec, "succeeded")
+
+    # FAIL at review 1: one confirmed finding.
+    d = sub(root, "chain")
+    report1, spec1 = T.full_review(d, 1, base, [CLAIM_LINE3], lambda cid: True)
+    out["fail-review-1"] = outcome(report1, spec1, "blocked")
+
+    # FAIL at review 2 with an open prior finding.
+    spec2_text = spec_variant(base, {3: LINE3, 9: LINE9})
+    claims2 = [
+        T.claim("R2-1", "now releases a locker only after the rider scans out"),
+        {"k": "checked", "lines": "9"},
+        OPEN_PRIOR,
+    ]
+    report2, spec2 = T.full_review(
+        d, 2, spec2_text, claims2, lambda cid: False, prior=report1, baseline=spec1
+    )
+    out["fail-review-2-open-prior"] = outcome(report2, spec2, "blocked")
+
+    # FAIL at review 3, carrying the escalation section.
+    spec3_text = spec_variant(spec2_text, {5: LINE5})
+    claims3 = [{"k": "checked", "lines": "5"}, OPEN_PRIOR]
+    report3, spec3 = T.full_review(
+        d, 3, spec3_text, claims3, lambda cid: False, prior=report2, baseline=spec2
+    )
+    out["fail-review-3"] = outcome(report3, spec3, "blocked")
+
+    # begin on that review-3 FAIL report exits 4 and writes no report.
+    report4 = d / "report-r4.md"
+    code, printed = T.run(
+        "begin", "--report", report4, "--spec", spec3,
+        "--re-review", report3, "--baseline", spec3,
+    )  # fmt: skip
+    assert code == sr.EXIT_HALT and not report4.exists(), printed
+    out["begin-exit-4"] = {
+        "begin": code,
+        "check": None,
+        "report": None,
+        "report_text": None,
+        "status": "blocked",
+        "printed": printed,
+    }
+
+    # FAIL incomplete: the auditor reply is missing.
+    d = sub(root, "incomplete")
+    spec = d / "spec.md"
+    spec.write_text(base, encoding="utf-8")
+    report = d / "report.md"
+    assert T.run("begin", "--report", report, "--spec", spec)[0] == 0
+    T.sealed(report, spec, T.many_claims(2))
+    T.grade_all(report, d, lambda cid: False)
+    T.run("apply-audit", "--report", report)
+    T.finalize(report)
+    out["fail-incomplete"] = outcome(report, spec, "failed")
+
+    # Mixed: one grader batch confirmed, the other rejected twice (reason confirmed, unconfirmed > 0).
+    d = sub(root, "mixed")
+    spec = d / "spec.md"
+    spec.write_text(base, encoding="utf-8")
+    report = d / "report.md"
+    assert T.run("begin", "--report", report, "--spec", spec)[0] == 0
+    records = T.sealed(report, spec, T.many_claims(8))
+    batches = sr.build_batches(records, T.CANARIES)
+    assert len(batches) == 2
+    first = T.apply(report, d, batches[0], T.reply_by(batches[0], lambda cid: True))
+    assert first[0] == 0, first
+    assert T.apply(report, d, batches[1], "{}\n")[0] == 3
+    assert T.apply(report, d, batches[1], "{}\n")[0] == 0
+    T.finalize(report)
+    out["mixed-confirmed-and-unconfirmed"] = outcome(report, spec, "failed")
+
+    # A finalized report whose ledger was edited afterwards: check exits 6.
+    d = sub(root, "tamper")
+    report, spec = T.full_review(d, 1, base, [CLAIM_LINE3], lambda cid: True)
+    report.write_text(
+        text(report).replace("double charges the rider", "charges the rider once"),
+        encoding="utf-8",
+    )
+    out["tampered"] = outcome(report, spec, "failed")
+    return out
+
+
+def test_every_finalized_fixture_report_passes_check(outcomes):
+    for name, item in outcomes.items():
+        if item["report"] is not None and name != "tampered":
+            assert item["check"] == sr.EXIT_OK, name
+    assert outcomes["tampered"]["check"] == sr.EXIT_TAMPER
+
+
+def test_the_fixtures_have_the_shape_the_table_assumes(outcomes):
+    def sentinel(name):
+        return sr.parse_sentinel(outcomes[name]["report_text"])
+
+    assert sr.last_line(outcomes["pass"]["report_text"]) == "verdict: PASS"
+    assert sentinel("fail-review-1")["review"] == "1/3"
+    assert sentinel("fail-review-2-open-prior")["review"] == "2/3"
+    assert sentinel("fail-review-2-open-prior")["reason"] == "unresolved-prior"
+    assert sentinel("fail-review-3")["review"] == "3/3"
+    assert "## Escalation to the user" in outcomes["fail-review-3"]["report_text"]
+    assert "## Reviser brief" in outcomes["fail-review-1"]["report_text"]
+    assert sentinel("fail-incomplete")["reason"] == "incomplete"
+    mixed = sentinel("mixed-confirmed-and-unconfirmed")
+    assert mixed["reason"] == "confirmed" and int(mixed["unconfirmed"]) > 0
+    assert "ESCALATION" in outcomes["begin-exit-4"]["printed"]
+
+
+def test_status_per_outcome_matches_the_skill_table(outcomes):
+    check_status_table(text(SKILL), outcomes)
+
+
+@pytest.mark.parametrize(
+    ("row_marker", "wrong"),
+    [
+        ("`check` exit 6", "`blocked`"),  # incomplete (and exit 5, 6) mapped to blocked
+        ("`begin` exit 4 (no report", "`failed`"),  # the exit 4 row mapped to failed
+        ("verdict PASS", "`blocked`"),
+        ("at review 1 or 2", "`failed`"),
+        ("at review 3", "`succeeded`"),
+    ],
+)
+def test_status_check_fails_when_a_table_row_is_changed(outcomes, row_marker, wrong):
+    body = text(SKILL)
+    line = next(
+        ln for ln in body.splitlines() if ln.startswith("|") and row_marker in ln
+    )
+    cond, status = line.strip().strip("|").split("|")
+    changed = re.sub(r"`\w+`", wrong, status.strip(), count=1)
+    broken_line = f"| {cond.strip()} | {changed} |"
+    assert broken_line != line
+    with pytest.raises(AssertionError):
+        check_status_table(body.replace(line, broken_line), outcomes)
+
+
+def test_the_original_table_passes_the_same_check(outcomes):
+    check_status_table(text(SKILL), outcomes)
+    check_table_codes(text(SKILL))
+
+
+# --- independence fixture -------------------------------------------------------------------
+
+
+def sha(path):
+    return hashlib.sha256(path.read_bytes()).hexdigest()
+
+
+def test_the_original_plan_is_unchanged_and_every_write_is_in_the_report_directory(
+    tmp_path,
+):
+    body = text(SKILL)
+    # the paths come from the skill text
+    dirs = set(re.findall(r"<report-dir>/(spec|replies|revised)/", skill_section(body)))
+    assert dirs == {"spec", "replies", "revised"}
+    plan_dir = sub(tmp_path, "plan")
+    original = plan_dir / "plan.md"
+    original.write_text(T.spec_lines(), encoding="utf-8")
+    before = sha(original)
+
+    rd = sub(tmp_path, "report-dir")
+    for name in sorted(dirs):
+        (rd / name).mkdir()
+    snapshot = rd / "spec" / original.name
+    shutil.copyfile(original, snapshot)
+    assert sha(snapshot) == before  # byte for byte
+    report = rd / "spec-panel-stoprule-report.md"
+    assert T.run("begin", "--report", report, "--spec", snapshot)[0] == 0
+    T.sealed(report, snapshot, [CLAIM_LINE3])
+    T.grade_all(report, rd / "replies", lambda cid: True)
+    T.finalize(report)
+    assert T.run("check", "--report", report, "--spec", snapshot)[0] == sr.EXIT_OK
+
+    # the Reviser's copy: the snapshot edited, never the original
+    revised = rd / "revised" / original.name
+    revised.write_text(spec_variant(text(snapshot), {3: LINE3}), encoding="utf-8")
+    rd2 = sub(tmp_path, "report-dir-2")
+    report2 = rd2 / "spec-panel-stoprule-report.md"
+    code, printed = T.run(
+        "begin", "--report", report2, "--spec", revised,
+        "--re-review", report, "--baseline", snapshot,
+    )  # fmt: skip
+    assert code == 0, printed
+    assert (
+        next(r for r in sr.load_ledger(text(report2)) if r["k"] == "begin")["review"]
+        == 2
+    )
+
+    assert sha(original) == before
+    written = {p for p in tmp_path.rglob("*") if p.is_file()} - {original}
+    assert written, "no file was written"
+    assert all(rd in p.parents or rd2 in p.parents for p in written), sorted(written)
+    assert any((rd / "replies").iterdir()), "no reply was saved under replies/"

Implementer check results: the new file passes alone (44 passed); the sweep uv run pytest tests/skills tests/commands tests/core tests/review tests/recommend -q gave 7234 passed, 3 skipped, 2 xfailed; make lint exit 0; git diff --quiet HEAD exit 0 for stoprule.py, rubric.md, canaries.json, finding-grader.md; tests/skills/test_stoprule_script.py unchanged; nothing under .claude/ is staged or changed.

Codegraph context: index_state: fresh; checked_at: 2026-12-14T13:19:01Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-734; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-734
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b: a new test file only; no changed symbol has a dependent outside it. It reads sr (stoprule.py), the helpers of tests/skills/test_stoprule_script.py and the two installed texts it pins.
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
