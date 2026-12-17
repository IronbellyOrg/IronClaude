e4403bbba21fb88a27fd0a52a8fac3f98b77bccb
Review one task for spec compliance.

Task brief: ## Task 20: Extend the untrusted-string scan to the write path

In `<tests>/test_untrusted_sites.py` add the new files to both scans (the string-building scan and the worker-text scan): `lib/apply.py`, `lib/journal.py`, `lib/readycheck.py` and the write helpers of `lib/gh.py`. Add a behaviour test that plants an injected phrase, a backtick, a bidi control and a Markdown link in an issue title, a login, a label name, an error line from `gh` and a Project option name, runs the replay world's `apply` and `ready-check`, and asserts that `apply-dry.md`, `apply-log.md`, the `detail` column of `apply-journal.tsv`, `restricted-writes.md` and `ready-check.md` hold none of them raw (the real value appears only in the machine columns that need it). A paired negative inside the file: a copy of `lib/apply.py` that writes one name into `apply-log.md` without `untrusted_title` fails the scan.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_untrusted_sites.py <tests>/test_untrusted_names.py -q` passes and the paired negative fails the scan as intended.

Depends on: Task 17

AC ids (source order):
T20.AC1: `<nolive> uv run pytest <tests>/test_untrusted_sites.py <tests>/test_untrusted_names.py -q` passes and the paired negative fails the scan as intended.
Global constraints: ## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, `<nolive>` is `env -u ITERPLAN_LIVE_CONFIG -u ITERPLAN_LIVE_WRITE_ITEM -u ITERPLAN_LIVE_WRITE_APPROVED_OK`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (its section 7.8 describes `apply` row by row).
- Every test command in this plan is run as `<nolive> uv run pytest ...`, so no inherited setting can turn the opt-in live smoke test on. No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (its autouse fixture makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md`). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses (`E-ITER-LIVE-STALE`) unless the newest live read is later than the approval and the write plan is current, and each row is read again right before its write, so an issue that closed or changed since the live read is `skipped-closed` or `drift`. A repeat of `apply --approved` runs without a new `live` (a new `live` shows the approved issue and changes the plan).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.
Start sha: e4403bbba21fb88a27fd0a52a8fac3f98b77bccb
Diff against the start snapshot: diff --git a/tests/skills/iteration_plan/test_untrusted_sites.py b/tests/skills/iteration_plan/test_untrusted_sites.py
index 68aeb91c5..de59c1ae8 100644
--- a/tests/skills/iteration_plan/test_untrusted_sites.py
+++ b/tests/skills/iteration_plan/test_untrusted_sites.py
@@ -374,7 +374,9 @@ WORKER_KEYS = {
     "unverified",
     "evidence-read",
 }
-WORKER_FILES = ("lib/brief.py", "lib/planrecord.py")
+# the write path: the files that put GitHub text into the apply log, the journal, `restricted-writes.md` and `ready-check.md`
+WRITE_FILES = ("lib/apply.py", "lib/journal.py", "lib/readycheck.py", "lib/gh.py")
+WORKER_FILES = ("lib/brief.py", "lib/planrecord.py", *WRITE_FILES)
 WORKER_NEUTRAL = {"fenced", "untrusted_title", "_one", "_data"}
 COMPARED = "compared or tested, not shown"
 WORKER_ALLOWED = {
@@ -496,3 +498,108 @@ def test_the_scan_catches_a_new_unwrapped_insertion(source):
 )
 def test_the_scan_passes_a_wrapped_or_plain_use(source):
     assert not scan_source(source), source
+
+
+# ================================================================ the write path: apply, the journal, restricted-writes.md and ready-check.md
+def test_the_write_files_exist_and_both_scans_cover_them():
+    for rel in WRITE_FILES:
+        assert (SKILL / "scripts" / rel).is_file(), rel
+        assert rel in WORKER_FILES  # the worker-text scan reads them
+    assert {
+        p.relative_to(SKILL / "scripts").as_posix()
+        for p in (SKILL / "scripts").rglob("*.py")
+    } >= set(WRITE_FILES)  # and so does the whole-skill scan
+
+
+def test_a_copy_of_apply_that_writes_a_name_into_the_log_without_the_neutral_helper_fails_the_scan():
+    source = (SKILL / "scripts" / "lib" / "apply.py").read_text(encoding="utf-8")
+    assert not scan_source(source)  # the real file passes
+    line = '        log(run, f"- {render.untrusted_title(line, 300)}")'
+    assert source.count(line) == 1
+    broken = source.replace(
+        line, "        log(run, f\"- {r['detail']}\")"
+    )  # a GitHub-derived detail goes into apply-log.md raw
+    assert broken != source and scan_source(broken) == ["r['detail']"]
+    worker = source.replace(line, "        log(run, f\"- {x.get('claim')}\")")
+    assert scan_worker_source(worker) == ["x.get('claim')"]
+
+
+def test_apply_and_ready_check_write_none_of_an_injected_name_raw(
+    tmp_path, monkeypatch, capsys
+):
+    import json
+
+    import iterplan
+    from lib import gh, journal, tables
+
+    from . import replay_data as data
+    from .snapworld import single
+    from .test_replay_fixture import (
+        Replay,
+        approve_the_plan,
+        read_again,
+        walk_to_the_brief,
+    )
+
+    rp = Replay(tmp_path, monkeypatch, capsys)
+    mine = [s["n"] for s in data.stories() if s["owner"] != "ceri"][
+        :6
+    ]  # stories that get every piece, `approved` included
+    title_n, login_n, label_n, option_n, error_n, refused_n = mine
+    web = {i["number"]: i for i in rp.world.snap.issues["sample-org/web"]}
+    web[title_n]["title"] = ADV  # an issue title
+    web[login_n]["assignees"].append({"login": ADV_LINE})  # a login nobody planned
+    web[label_n]["labels"].append({"name": ADV_LINE})  # a label name
+    node = next(i for i in rp.world.snap.board if i["content"]["number"] == option_n)
+    node["fieldValues"]["nodes"].append(
+        single("Pipeline", ADV_LINE)
+    )  # a Project option name, as the board shows it
+    walk_to_the_brief(rp)
+    approve_the_plan(rp)
+    read_again(rp)
+    hub = rp.world.attach_hub()
+    error_item = next(
+        i["id"] for i in rp.world.snap.board if i["content"]["number"] == error_n
+    )
+    real_edit, real_rest = hub.edit, hub.rest
+
+    def edit(args):  # an error line of gh on one Pipeline write
+        if args[3] == error_item and "F-pipe" in args:
+            return gh.Result(1, "", "gh: boom " + ADV_LINE)
+        return real_edit(args)
+
+    def rest(args):  # a refusal of one label write, with text in it
+        if args[3] == f"repos/sample-org/web/issues/{refused_n}/labels":
+            return gh.Result(
+                1, "", "gh: Resource not accessible (HTTP 403) " + ADV_LINE
+            )
+        return real_rest(args)
+
+    hub.edit, hub.rest = edit, rest
+    run = rp.run
+    rp.drive("apply")  # the dry run
+    iterplan.main(
+        ["apply", "--approved", "A1", "--run", str(run.path), "--session", "s1"]
+    )
+    iterplan.main(["ready-check", "--run", str(run.path), "--session", "s1"])
+    capsys.readouterr()
+    details = "\n".join(r["detail"] for r in tables.read(run.p("apply-journal.tsv")))
+    outputs = {
+        "apply-dry.md": run.p("apply-dry.md").read_text(encoding="utf-8"),
+        "apply-log.md": run.p("apply-log.md").read_text(encoding="utf-8"),
+        "apply-journal.tsv detail": details,
+        "restricted-writes.md": run.p("restricted-writes.md").read_text(
+            encoding="utf-8"
+        ),
+        "ready-check.md": run.p("ready-check.md").read_text(encoding="utf-8"),
+    }
+    for where, text in outputs.items():
+        neutral(text, where)
+    # the injection did reach the run: the error line and the refusal are shown, neutralised
+    assert "Fix it" in details and "Fix it" in outputs["restricted-writes.md"]
+    states = journal.last_states(run)
+    plan = {r["action id"]: r for r in tables.read(run.p("apply-plan.tsv"))}
+    kinds = {(plan[a]["story key"], plan[a]["kind"]): st for a, st in states.items()}
+    assert kinds[(f"WEB-{error_n}", "pipeline")] == "failed"
+    assert kinds[(f"WEB-{refused_n}", "trigger-label")] == "restricted"
+    assert json.dumps(sorted(set(kinds.values())))  # every row has a state


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): test-only task; no product file changed. The whole-skill scan already walked every file under scripts/, so the four write-path files were covered by it; the task adds them by name (`WRITE_FILES`) to the worker-text scan and a test that they exist. The behaviour test plants the injected text in a title, a login, a label name, a Project option name, a gh error line and a gh refusal on six stories of the replay and reads the five outputs. Mutations: removing the neutral helper in one layer alone (the apply call or the journal sink) leaves the test green because the other layer still neutralises (defence in depth); removing both makes it fail. Acceptance run: artifacts/t20-test.log.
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
