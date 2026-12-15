89c7630f556151ca49d4a7edc27458e159aed79d
Review one task for spec compliance.

Task brief: ## Task 4: Derive worker_status from the ledger and the closed STOP mapping

Depends on: Task 3

Extend `unattended_report.py`, its test file and the plugin copy. Requirement UI-08 (the whole table), UI-11 and UI-12 (the `blocked_question` content and the `operator-review-not-run` halt reason), UI-13, UI-16 (archive and follow-up outcomes), UI-18 (extras cap) and UI-27. The helper derives `worker_status` from the fresh ledger parse plus `--stop`, `--reason`, `--halt-reason`, `--final-review`, `--archive` and the unresolved list, never from session memory.

Mapping to implement, closed over the STOP table of `src/superclaude/skills/sc-implement-protocol/SKILL.md` (lines 31 to 54) plus `E-PLAN-NOT-REVIEWED`: succeeded for every task complete and compliant with managed `archived` or `already-archived`, or legacy FINAL `pass`, N equal to 1, or `final_review: skipped`, and for a repeat run of finished work; partial for legacy FINAL `issues`, a task completed under an earlier `Ruling:` line (so a resume after a recorded Ruling is never `succeeded`), a safety-scan `hit`, an extras run cut by the cap, a skipped optional delegate and a run that finishes every task with `plan_review.waived: true` (OD-3), with one `unresolved` line per cause; blocked for `E-HALT-QA` (every halt reason), `E-NO-RULING`, `E-ARCHIVE-BLOCKED` after a FINAL `issues`, an `E-PLAN-NOT-REVIEWED` whose reason is `fail-review-1`, `fail-review-2` or `fail-review-3`, and the helper-only stop token `index-locked` (an `index.lock` still present after the wait-and-recheck rule of WC-9; it is not an `E-*` code and is not added to the STOP table; the lock path and its age arrive in the question file); failed for `E-ARCHIVE-BLOCKED` from `--skip-final-review` or a helper refusal, `E-ARCHIVE-MARKER`, `E-RESUME-NEEDED` (with its `reason=<reviewer-down|erase-incomplete|ref-failed|adviser-missing>`), every other code of the table (`E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-NO-TASKS`, `E-NO-AC`, `E-LEGACY`, `E-LEDGER-CORRUPT`, `E-LEDGER-PATH`, `E-MANAGED-INVALID`, `E-MANAGED-CONFLICT`, `E-MANAGED-REVIEW-FAIL` with its `open_blockers` ids in `reason`, `E-PLAN-CHANGED`, `E-COMMIT-PRECONDITION`, `E-COMMIT-REFUSED`) and `E-PLAN-NOT-REVIEWED` for any gate failure other than a panel FAIL and for `waiver-conflict` (OD-3). `--stop none` with a ledger whose last record is a halt or blocked line gives blocked, and with every task complete gives succeeded or partial by the rules above. For the operator-review case the caller passes `--stop E-HALT-QA --halt-reason operator-review-not-run`; the contract names the first non-complete task in `halted_task`. The `blocked_question` is built from the question file the executor supplies (task id, unmet criterion or blocking finding, proposed scoped acceptance, reason, cost if wrong) plus the ledger-derived task id and verdict, phrased as what is needed and ending with `Next: fix | ruling | resume`; for the halt reasons `no-snapshot`, `head-moved` and `no-evidence` the helper writes `Next: fix | resume` because a Ruling is ineligible there. The helper never writes a `Ruling:` line. `blocked_question` is null for every status but `blocked`. The `--force` stop (`E-NO-RULING` before any plan exists) has no ledger and no question file, so the helper writes its fixed text itself, verbatim: `The brief passed --force. /sc:implement never continues past a non-compliant verdict because of a flag, so the run did not start. Remove --force from the Command: line. Next: fix` (it holds no `E-` word, no `ruling` option and no "create a new Task"; OD-4 item 3, the winning verdict used as written, and a departure from UI-10 listed in the Constraints). Every other `blocked` result needs a question file, and `write` refuses it (exit 2, nothing written) without one, so no `blocked` record is built without a question source (F3). The question file is the input for every blocked result (N3): the executor writes it (task id or report path, the unmet criterion or the reason, a proposed next step, ending `Next: fix | ruling | resume` or the ineligible-reason variants) into its private `mktemp -d` directory and passes `--question-file`; for a `fail-review-1/2/3` result the question is built from the gate's printed `hint` and the path of the report's escalation section.

When `--plan-review-json` has `waived: true`, `implement.plan_review` is the mapping `{waived: true, report: null, spec12: null, review: null}` (a normal run keeps its real values) and `worker_status` is never `succeeded`: a run that finishes every task ends `partial` with one `unresolved` line `plan review waived by the brief (--waive-plan-review)`, and a refusal or halt keeps its own status (OD-3, confirmed; C-1). The helper also reads the waiver from the `--command` line (N2): when the `--command` text carries the standalone token `--waive-plan-review`, `write` treats the run as waived whatever `--plan-review-json` says; it refuses (exit 2, nothing written) when `--plan-review-json` is present with `waived: false` or a real report while the command line carries the token, and when `waived: true` is passed without the token.

Acceptance criteria:
T4.AC1: A parametrized test has one ledger fixture plus stop code per row of the mapping above and asserts the exact `worker_status`, `reason`, `implement.stop_code`, `implement.halt_reason` and `unresolved` count; it also covers each halt line in the `halt-examples` block of `src/superclaude/skills/sc-implement-protocol/refs/retry.md` (line 465).
T4.AC2: A completeness test reads the STOP table from `src/superclaude/skills/sc-implement-protocol/SKILL.md` and fails when any `E-*` code in it has no mapping in the helper (the helper map may hold more tokens than the table, including `index-locked`).
T4.AC3: A test with `--stop none` and a last record of a halt gives blocked; a test with a repeat run of a finished plan gives succeeded, the ledger bytes are unchanged, and a second run into the same report directory is refused by `check-dir`.
T4.AC4: Tests for the three ineligible halt reasons assert the `Next: fix | resume` wording and the absence of a ruling option; a test for `index-locked` asserts blocked with the lock path from the question file in `blocked_question`.
T4.AC5: A test proves a hostile question file cannot change `worker_status`, `reason` or any key (text is data), and that a contract that is not a `--plan-only` preflight holds no key outside the UI-07 set (MF-8).
T4.AC6: A fixture run in a `tmp_path` git repository with a hand-written 2-task plan and ledger runs `parse`, `check-dir`, `gate` (stub verifier) and then `write` for succeeded (`tasks_total: 2`, `tasks_complete: 2`, `staging: deferred`), partial, blocked (a halt, with and without an eligible `Ruling:`) and failed (`E-RESUME-NEEDED`, `E-NO-AC`), and asserts after each run that `git rev-parse HEAD` is unchanged, `git diff --cached` is empty and the only new file is the contract.
T4.AC7: (MF-1, F4, OD-4) Fixtures with no source (an empty source argument, an inline prompt under `--unattended`, and a source path that does not exist) each run `parse`, `check-dir` and `write` without `--plan`, the executor passing `--stop E-NO-SOURCE` for the first two and `--stop E-SOURCE-MISSING` for the third, and produce a `failed` contract with `reason` the bare code, `plan_sha256` null, `plan_path` null, `mode` null and `tasks_total` 0, and create no substitute source file (N1: for the inline prompt, which `parse` passes through and the Task 7 reference refuses, the executor passes `--stop E-NO-SOURCE`, and the test asserts that no `.dev/implement/<slug>/source.md` or other source file exists afterwards); `--stop E-LEGACY` gives `failed`; `--force` (`--stop E-NO-RULING`) gives `blocked` with a non-empty fixed `blocked_question` that holds no `ruling` word and no `E-` word; every pre-plan `failed` record has `blocked_question` present and null and passes the sweep's `contract_problems` check (`src/superclaude/cli/sweep/classify.py`, imported as the installed package `superclaude.cli.sweep.classify` with a normal import; the test skips only when the file `src/superclaude/cli/sweep/classify.py` does not exist and never on `ImportError`; N5); a missing and a duplicate `--report-dir` and a tokenizer failure (an unbalanced quote) write no contract; a reused report directory is refused; `write` with `--ledger` but no `--plan` is refused.
T4.AC8: (F3) A `blocked` result without a question file is refused with exit 2 and writes nothing, except the fixed-text `--force` stop; the same fixture with `--question-file` writes the contract (N3).
T4.AC9: (OD-3) A fixture with every task complete and `plan_review.waived: true` gives `partial`, never `succeeded`, with the one `unresolved` line and the `plan_review` mapping above; `--stop E-PLAN-NOT-REVIEWED --reason waiver-conflict` gives `failed`; a waived run that halts keeps `blocked`.
T4.AC10: (N2) Tests: a `--command` line carrying the token `--waive-plan-review` with no `--plan-review-json` and every task complete gives `partial` with the waived `plan_review` mapping; a command line with the token and `--plan-review-json` carrying `waived: false` or a real report is refused (exit 2, nothing written); `waived: true` without the token is refused.
T4.AC11: The plugin copy of the script is byte-identical to the source script.
Global constraints: - Python and tests run through uv only: `uv run pytest ...`, `uv run --no-project python "<skill base>/scripts/unattended_report.py" <subcommand>`. No `python -m`, no bare `pip`.
- Edit `src/superclaude/` (source of truth). The `.claude/` copies come only from `make sync-dev`; nothing under `.claude/` is ever staged, and `git add -f` is never used.
- Mirror rule (the existing tests compare source and plugin copies byte for byte at every task, for example `tests/skills/test_implement_commit_option.py` lines 136 to 138 and `tests/skills/test_implement_saved_prompt_rule.py` lines 91 to 93): every task that creates or edits a file that has a counterpart under `plugins/superclaude/` copies that file to the same relative path under `plugins/superclaude/` in the same task. The files are `commands/implement.md`, `skills/sc-implement-protocol/SKILL.md`, `skills/sc-implement-protocol/refs/unattended.md`, `skills/sc-implement-protocol/scripts/unattended_report.py` and `skills/sc-recommend/refs/HOW-WE-WORK.md`. `WORKER-CONTRACT.md` has no plugin copy.
- The mode never commits, pushes, merges, opens a pull request, writes to GitHub, stages anything, writes a `Ruling:` line, clears an archive marker or calls Orca. The session that builds this plan also commits nothing and pushes nothing; the coordinator does every commit, push and pull request and stages `.dev/tasks`.
- Text added to installed primitives (the `## Unattended mode` section, `SKILL.md`, `refs/unattended.md`, `WORKER-CONTRACT.md`) names other primitives only by installed paths (`~/.claude/...`), never a `src/superclaude/` path, and names no Orca command (`orca worktree`, `orca terminal`, `orca agent`, `orca orchestration`). It contains no `AskUserQuestion`, `STOP AND WAIT` or `[yes / no]`, no line pointer (MF-7: `SKILL.md`, `qa.md`, `ledger.md`, `retry.md` or `managed-workspace.md` followed by `:NN`), and no git or gh write verb phrase (write "stage nothing" and "the coordinator stages").
- Budget and classification rules found in the existing tests: `SKILL.md` stays at or under 230 lines (`SKILL_LINE_CAP`, today 221 lines), so all detail of the unattended run lives in the new on-demand reference `refs/unattended.md` and `SKILL.md` grows by at most 9 lines; no line of `SKILL.md`, `refs/ledger.md`, `refs/managed-workspace.md`, `refs/qa.md` or `refs/retry.md` that this plan adds contains the words `halt`, `halted`, `halting`, `E-HALT-QA`, `E-ARCHIVE-BLOCKED` or `Ruling` (`tests/skills/test_implement_severity_static.py`, `_SITE` at line 296, requires every such line to have a classification entry); `refs/qa.md`, `refs/ledger.md` and `refs/managed-workspace.md` are not edited; `refs/unattended.md` does not mention `/sc:git` or `sc:git-protocol` (`tests/skills/test_implement_commit_rules.py` lines 216 to 253).
- Attended behaviour stays byte-identical: add paragraphs, clauses and one reference file, do not reword existing lines. Three audited lines stay byte-identical: the `SKILL.md` Q2 paragraph line that starts "Untracked files in the touched set are part of the review package", line 3 of `refs/ledger.md`, and line 36 of `refs/managed-workspace.md`; `tests/skills/test_worker_contract.py` keys its write-verb audit (`deferred:P4` entries) on their exact text.
- Out of scope, do not touch: `src/superclaude/commands/spec-panel-stoprule.md` and `stoprule.py` (issue 734 owns the stoprule unattended mode), the launch-level guard, `src/superclaude/cli/issue_watch/` (including `implement_level_none`), the pipeline worker brief, the retry ladder, severity model, ledger grammar, `archive_workspace.py` and `RETRY_BUDGET`, `/sc:workflow --handoff implement` behaviour, and the documents that still say implement has no unattended mode (`docs/designs/*`, `docs/architecture/*`).
- Verified facts that differ from the issue text: the verifier `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` exists in source and in `plugins/superclaude/`; `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is `True` now (the issue says `False`), so no text added by this plan may claim governed launches are blocked; `UNATTENDED_EXPECT` has 23 entries today.
- Plan decisions taken as defaults and listed for the owner's confirmation in the review report, not as questions to the builder: the resume `Command:` line of a relayed or written Ruling carries `--unattended` (Task 9); the `gate` output keys, check order and the mapping of `E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` to `failed` stated in Tasks 2 and 4, the `--exclude-json` input (Task 3) and the helper-only stop token `index-locked` (Task 4) (OD-2).
- Confirmed by the owner on 2026-12-14 (OD-1, OD-2): the owner's decision of 2026-11-23 on issue 733 (a review-panel report with verdict PASS and no blocker replaces a person's plan approval; at most 3 reviews, then the owner decides; the owner's approval authorizes `--unattended` on `/sc:implement` briefs) stands (OD-1; Task 9); the gate runs `stoprule.py check --report <report>` without `--spec` and binds the report to the plan by the helper's own hash test (OD-2; Task 2). The owner also confirmed on 2026-12-14 that a waiver of the review-panel gate exists and that the flag `--waive-plan-review` ships as written in this plan (OD-3; C-1); the waiver text is carried by Tasks 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 and 11 (N6).
- Owner-confirmation list for the debate verdict on pre-plan refusals (OD-4, items 1 to 7, ONE package; the owner ordered the winning verdict used as written, so `--force` gives `blocked`, and on 2026-12-14 confirmed it with "keep the debate's narrower YES"; C-1): the plan departs from `source.md`, which is not edited, in four places: the freeze exemption of `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY` (Task 9), `plan_path` and `mode` allowing null before a plan is read, with a null `plan_sha256` and `tasks_total` 0 (UI-07; Tasks 3, 4 and 7), the fixed `--force` question (it departs from UI-10; Task 4), and the refusal of an inline prompt under `--unattended`, which moved from `parse` (the issue acceptance item at `source.md` line 173 said `parse` refuses it) to the clause that `refs/unattended.md` substitutes for the inline-prompt bullet of Wave 0 step 3 (Tasks 1, 4, 7 and 11; N1). Stated limits (OD-4 items 4 and 7): a missing, duplicate or unusable report directory, the flags `--report-dir`, `--plan-review`, `--plan-only` or `--waive-plan-review` without `--unattended`, and a line the scanner cannot finish stay chat-only, so the sweep still sees a silent worker for them and the record does not remove that problem everywhere; the sweep (`src/superclaude/cli/sweep/classify.py`, lines 184 to 190 and 533 to 539) still marks the new `failed` and `blocked` rows as frozen. The coordinator files a follow-up issue for the sweep gap before the pull request merges; the plan builder files nothing, edits no sweep file and writes to GitHub nowhere; there is no Task 9b.
- The issue's live check (a real worker run in a throwaway repository, recorded in the pull request) needs a model run and a coordinator brief. It is not a task of this plan and is run by the coordinator or owner after the build. Until it runs, the model-run acceptance lines (tasks in source order without batches, no review started on a halted plan, `E-NO-AC` before any `start` line) are proved only by text pins and helper fixtures.
Start sha: 89c7630f556151ca49d4a7edc27458e159aed79d
Diff against the start snapshot: diff --git aa/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
index c73e1bb26..3404b8bb6 100644
--- aa/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
+++ b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
@@ -30,8 +30,11 @@ Subcommands (stdout and exit codes):
         [--plan <f>] [--tasks-total <n>] [--mode <m>] [--final-review <v>] [--archive <v>]
         [--reason <r>] [--halt-reason <r>] [--question-file <f>] [--followups-json <f>]
         [--unresolved-json <f>] [--plan-review-json <f>] [--exclude-json <f>]
-      Read the ledger, derive the facts and the worker status from it, and write
-      ``<report-dir>/return-contract.yaml`` once, atomically. Prints one JSON object
+      Read the ledger, derive the facts and the worker status from it (the closed STOP
+      mapping, ``stop_status``), and write ``<report-dir>/return-contract.yaml`` once,
+      atomically. A blocked result needs ``--question-file``: the contract question is
+      the ledger-derived task lead, that text as data, and the ``Next:`` ending the
+      helper decides. The waiver is read from ``--command`` too. Prints one JSON object
       (``contract``, ``worker_status``, ``reason``, ``tasks_total``, ``tasks_complete``)
       and exits 0, or prints the refusal on stderr, writes nothing and exits 2.
 
@@ -455,6 +458,19 @@ NO_RULING_QUESTION = (
     "Command: line. Next: fix"
 )
 WAIVED_LINE = "plan review waived by the brief (--waive-plan-review)"
+WAIVED_REVIEW = {"waived": True, "report": None, "spec12": None, "review": None}
+RESUME_REASONS = ("reviewer-down", "erase-incomplete", "ref-failed", "adviser-missing")
+# Every reason the gate prints, plus the waiver conflict of parse.
+GATE_REASONS = (
+    "no-report", "unreadable", "not-stoprule", "over-cap", "plan-changed", "tampered",
+    "verifier-missing", "plan-unreadable", "waiver-conflict", *FAIL_REVIEW,
+)  # fmt: skip
+# Halts that no Ruling can accept (refs/retry.md): the question offers fix or resume only.
+INELIGIBLE_HALTS = ("no-snapshot", "head-moved", "no-evidence")
+# Stops that name a task in the question; the others (a lock, a panel verdict, an
+# archive block) have no task to name.
+TASK_STOPS = ("E-HALT-QA", "E-NO-RULING")
+NO_RULING_STOPS = ("index-locked", "E-PLAN-NOT-REVIEWED", "E-ARCHIVE-BLOCKED")
 HELPER_PATH = Path(__file__).resolve().parent / "archive_workspace.py"
 _ARCHIVE_HELPER = None
 
@@ -536,6 +552,8 @@ def ledger_facts(records) -> dict:
     order: list[str] = []
     tasks: dict[str, list] = {}
     files: list[str] = []
+    latest: dict[str, tuple[str, str]] = {}  # task -> (status, verdict) of its latest line
+    final = None  # the token of the latest FINAL line (pass, issues, ...)
     for kind, m in records:
         if kind in ("start", "verdict", "ruling", "retry", "halt"):
             tid = m.group(1)
@@ -545,6 +563,9 @@ def ledger_facts(records) -> dict:
             tasks[tid].append((kind, m))
         if kind == "verdict":
             files += [f for f in m.group(6).split(",") if f]
+            latest[m.group(1)] = (m.group(2), m.group(3))
+        elif kind == "final":
+            final = m.group(1)
     complete, ruled, halted, halt_reason = [], [], None, None
     for tid in order:
         verdicts = [m for k, m in tasks[tid] if k == "verdict"]
@@ -567,6 +588,8 @@ def ledger_facts(records) -> dict:
         "halt_reason": halt_reason,
         "first_open": first_open,
         "files": files,
+        "verdicts": latest,
+        "final": final,
     }
 
 
@@ -586,6 +609,66 @@ def stop_status(stop, reason, final_review):
     return "failed" if stop in FAILED_STOPS else None
 
 
+def next_ending(stop, halt_reason) -> str:
+    """The closing line of a blocked question. A Ruling is offered only where one can
+    be recorded: not after a halt it cannot accept, not for a lock, a panel verdict or
+    an archive block."""
+    if stop in NO_RULING_STOPS or halt_reason in INELIGIBLE_HALTS:
+        return "Next: fix | resume"
+    return "Next: fix | ruling | resume"
+
+
+def build_question(body, stop, tid, facts, halt_reason) -> str:
+    """The blocked_question: a ledger-derived lead (task id, latest verdict, halt
+    reason), the executor's text as data, and the Next ending the helper decides. Any
+    Next line the executor wrote is dropped, so the helper's ending is the only one."""
+    body = body.rstrip()
+    while True:
+        m = re.search(r"(?:^|\n)[ \t]*Next:[^\n]*$", body)
+        if not m:
+            break
+        body = body[: m.start()].rstrip()
+    if not body.strip():
+        raise Refuse("a blocked result needs a non-empty --question-file")
+    lead = ""
+    if tid is not None and stop in TASK_STOPS:
+        status, verdict = facts["verdicts"].get(tid, (None, None))
+        lead = f"Task T{tid}"
+        lead += f", latest verdict {verdict} ({status})" if verdict else ""
+        lead += f", halt reason {halt_reason}.\n" if halt_reason else ".\n"
+    ending = "\n" + next_ending(stop, halt_reason)
+    return lead + body[: QUESTION_CAP - len(lead) - len(ending)] + ending
+
+
+def command_waives(command: str) -> bool:
+    """True when the --command line carries --waive-plan-review as a standalone,
+    unquoted option token, read by the same scan that parse uses (the leading command
+    name is dropped first)."""
+    raw = re.sub(r"^\s*/sc:implement(?=\s|$)", "", command)
+    try:
+        tokenize(raw)
+    except ValueError:
+        raise Refuse("--command has an unbalanced quote, so its flags cannot be read")
+    return parse_line(raw)[0]["waive_plan_review"]
+
+
+def check_finished(a, total, facts) -> None:
+    """A --stop of none with every task complete must be backed by the options and the
+    ledger as a finished run (UI-08, first row), or the write is refused: managed means
+    archived or already-archived; legacy means a FINAL line that matches --final-review
+    (pass or issues), the skip flag, or a single task (the per-task review is the pass)."""
+    if a.mode == "managed":
+        if a.archive not in ("archived", "already-archived"):
+            raise Refuse("a finished managed run needs --archive archived or already-archived")
+        if a.final_review == "issues":
+            raise Refuse("a managed run whose final review found issues is E-ARCHIVE-BLOCKED")
+    elif a.final_review in ("pass", "issues"):
+        if facts["final"] != a.final_review:
+            raise Refuse(f"--final-review {a.final_review} does not match the FINAL line of the ledger")
+    elif a.final_review != "skipped" and total > 1:
+        raise Refuse("a legacy run of 2 or more tasks needs --final-review pass, issues or skipped")
+
+
 def read_input(path, what) -> str:
     p = Path(path)
     try:
@@ -704,6 +787,8 @@ def build_contract(a) -> dict:
         raise Refuse("--reason must be one short token")
     if a.halt_reason is not None and not re.fullmatch(r"[a-z][a-z-]*", a.halt_reason):
         raise Refuse("--halt-reason must be a halt reason token")
+    if a.halt_reason is not None and stop != "E-HALT-QA":
+        raise Refuse("--halt-reason goes only with --stop E-HALT-QA")
     if a.ledger and not a.plan:
         raise Refuse("--ledger needs --plan")
     pre = stop in PRE_PLAN_STOPS or (
@@ -731,6 +816,17 @@ def build_contract(a) -> dict:
     exclude = [] if not a.exclude_json else read_json(a.exclude_json, "--exclude-json")
     if not _str_list(exclude):
         raise Refuse("--exclude-json must be a list of paths")
+    if not preplan and not (stop == "E-PLAN-NOT-REVIEWED" and reason == "waiver-conflict"):
+        # The waiver is read from the command line too, so a brief cannot pass it
+        # silently (--plan-review-json cannot hide it) and cannot be claimed without it.
+        flag = command_waives(a.command)
+        given = bool(review and review.get("waived"))
+        if flag and review is not None and not given:
+            raise Refuse("--command carries --waive-plan-review but --plan-review-json says a review ran")
+        if given and not flag:
+            raise Refuse("--plan-review-json says waived but --command lacks --waive-plan-review")
+        if flag and review is None:
+            review = dict(WAIVED_REVIEW)
 
     ledger = a.ledger if a.ledger and Path(a.ledger).is_file() else None
     facts, corrupt = NO_FACTS, False
@@ -745,12 +841,17 @@ def build_contract(a) -> dict:
     done = len(facts["complete"])
     if stop == "none":
         if total > 0 and done == total:
+            check_finished(a, total, facts)
             status = "succeeded"
         elif facts["halted"] is not None:
             status, stop = "blocked", "E-HALT-QA"  # the ledger says halted: that is the stop
         else:
             raise Refuse("--stop none needs every task complete or a halt or blocked last record")
     else:
+        if stop == "E-RESUME-NEEDED" and reason not in RESUME_REASONS:
+            raise Refuse("E-RESUME-NEEDED needs --reason " + "|".join(RESUME_REASONS))
+        if stop == "E-PLAN-NOT-REVIEWED" and reason not in GATE_REASONS:
+            raise Refuse("E-PLAN-NOT-REVIEWED needs a gate --reason: " + "|".join(GATE_REASONS))
         status = stop_status(stop, reason, a.final_review)
         if status is None:
             raise Refuse(f"unknown stop code {stop}")
@@ -760,22 +861,24 @@ def build_contract(a) -> dict:
         derived += ["final review found issues"] if a.final_review == "issues" else []
         derived += ["safety scan found a hit in a notes file"] if followups["safety_scan"] == "hit" else []
         derived += [WAIVED_LINE] if waived else []
-        unresolved = derived + unresolved
+        unresolved = derived + [u for u in unresolved if u not in derived]  # one line per cause
         status = "partial" if unresolved else "succeeded"
 
-    question = None
-    if status == "blocked":
-        if a.question_file:
-            question = read_input(a.question_file, "--question-file")[:QUESTION_CAP]
-        elif stop == "E-NO-RULING":
-            question = NO_RULING_QUESTION
-        if not question or not question.strip():
-            raise Refuse("a blocked result needs a non-empty --question-file")
     halted, halt_reason = facts["halted"], a.halt_reason
-    if halt_reason is None and stop in ("E-HALT-QA", "none"):
+    if halt_reason is None and stop == "E-HALT-QA":
         halt_reason = facts["halt_reason"]
     if halt_reason == "operator-review-not-run":
         halted = facts["first_open"]
+    question = None
+    if status == "blocked":
+        if preplan and stop == "E-NO-RULING":  # --force: no ledger, no question file; fixed text
+            question = NO_RULING_QUESTION
+        elif a.question_file:
+            question = build_question(
+                read_input(a.question_file, "--question-file"), stop, halted, facts, halt_reason
+            )
+        else:
+            raise Refuse("a blocked result needs a non-empty --question-file")
     return {
         "worker_contract_version": "1",
         "worker_status": status,
@@ -798,7 +901,7 @@ def build_contract(a) -> dict:
             "tasks_complete": done,
             "halted_task": None if halted is None else f"T{halted}",
             "halt_reason": halt_reason,
-            "stop_code": None if stop == "none" else stop,
+            "stop_code": stop if stop.startswith("E-") else None,  # index-locked is no E- code
             "final_review": "n/a" if preplan else a.final_review,
             "archive": "n/a" if preplan else a.archive,
             "followups": followups,

diff --git aa/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py b/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
index c73e1bb26..3404b8bb6 100644
--- aa/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
+++ b/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
@@ -30,8 +30,11 @@ Subcommands (stdout and exit codes):
         [--plan <f>] [--tasks-total <n>] [--mode <m>] [--final-review <v>] [--archive <v>]
         [--reason <r>] [--halt-reason <r>] [--question-file <f>] [--followups-json <f>]
         [--unresolved-json <f>] [--plan-review-json <f>] [--exclude-json <f>]
-      Read the ledger, derive the facts and the worker status from it, and write
-      ``<report-dir>/return-contract.yaml`` once, atomically. Prints one JSON object
+      Read the ledger, derive the facts and the worker status from it (the closed STOP
+      mapping, ``stop_status``), and write ``<report-dir>/return-contract.yaml`` once,
+      atomically. A blocked result needs ``--question-file``: the contract question is
+      the ledger-derived task lead, that text as data, and the ``Next:`` ending the
+      helper decides. The waiver is read from ``--command`` too. Prints one JSON object
       (``contract``, ``worker_status``, ``reason``, ``tasks_total``, ``tasks_complete``)
       and exits 0, or prints the refusal on stderr, writes nothing and exits 2.
 
@@ -455,6 +458,19 @@ NO_RULING_QUESTION = (
     "Command: line. Next: fix"
 )
 WAIVED_LINE = "plan review waived by the brief (--waive-plan-review)"
+WAIVED_REVIEW = {"waived": True, "report": None, "spec12": None, "review": None}
+RESUME_REASONS = ("reviewer-down", "erase-incomplete", "ref-failed", "adviser-missing")
+# Every reason the gate prints, plus the waiver conflict of parse.
+GATE_REASONS = (
+    "no-report", "unreadable", "not-stoprule", "over-cap", "plan-changed", "tampered",
+    "verifier-missing", "plan-unreadable", "waiver-conflict", *FAIL_REVIEW,
+)  # fmt: skip
+# Halts that no Ruling can accept (refs/retry.md): the question offers fix or resume only.
+INELIGIBLE_HALTS = ("no-snapshot", "head-moved", "no-evidence")
+# Stops that name a task in the question; the others (a lock, a panel verdict, an
+# archive block) have no task to name.
+TASK_STOPS = ("E-HALT-QA", "E-NO-RULING")
+NO_RULING_STOPS = ("index-locked", "E-PLAN-NOT-REVIEWED", "E-ARCHIVE-BLOCKED")
 HELPER_PATH = Path(__file__).resolve().parent / "archive_workspace.py"
 _ARCHIVE_HELPER = None
 
@@ -536,6 +552,8 @@ def ledger_facts(records) -> dict:
     order: list[str] = []
     tasks: dict[str, list] = {}
     files: list[str] = []
+    latest: dict[str, tuple[str, str]] = {}  # task -> (status, verdict) of its latest line
+    final = None  # the token of the latest FINAL line (pass, issues, ...)
     for kind, m in records:
         if kind in ("start", "verdict", "ruling", "retry", "halt"):
             tid = m.group(1)
@@ -545,6 +563,9 @@ def ledger_facts(records) -> dict:
             tasks[tid].append((kind, m))
         if kind == "verdict":
             files += [f for f in m.group(6).split(",") if f]
+            latest[m.group(1)] = (m.group(2), m.group(3))
+        elif kind == "final":
+            final = m.group(1)
     complete, ruled, halted, halt_reason = [], [], None, None
     for tid in order:
         verdicts = [m for k, m in tasks[tid] if k == "verdict"]
@@ -567,6 +588,8 @@ def ledger_facts(records) -> dict:
         "halt_reason": halt_reason,
         "first_open": first_open,
         "files": files,
+        "verdicts": latest,
+        "final": final,
     }
 
 
@@ -586,6 +609,66 @@ def stop_status(stop, reason, final_review):
     return "failed" if stop in FAILED_STOPS else None
 
 
+def next_ending(stop, halt_reason) -> str:
+    """The closing line of a blocked question. A Ruling is offered only where one can
+    be recorded: not after a halt it cannot accept, not for a lock, a panel verdict or
+    an archive block."""
+    if stop in NO_RULING_STOPS or halt_reason in INELIGIBLE_HALTS:
+        return "Next: fix | resume"
+    return "Next: fix | ruling | resume"
+
+
+def build_question(body, stop, tid, facts, halt_reason) -> str:
+    """The blocked_question: a ledger-derived lead (task id, latest verdict, halt
+    reason), the executor's text as data, and the Next ending the helper decides. Any
+    Next line the executor wrote is dropped, so the helper's ending is the only one."""
+    body = body.rstrip()
+    while True:
+        m = re.search(r"(?:^|\n)[ \t]*Next:[^\n]*$", body)
+        if not m:
+            break
+        body = body[: m.start()].rstrip()
+    if not body.strip():
+        raise Refuse("a blocked result needs a non-empty --question-file")
+    lead = ""
+    if tid is not None and stop in TASK_STOPS:
+        status, verdict = facts["verdicts"].get(tid, (None, None))
+        lead = f"Task T{tid}"
+        lead += f", latest verdict {verdict} ({status})" if verdict else ""
+        lead += f", halt reason {halt_reason}.\n" if halt_reason else ".\n"
+    ending = "\n" + next_ending(stop, halt_reason)
+    return lead + body[: QUESTION_CAP - len(lead) - len(ending)] + ending
+
+
+def command_waives(command: str) -> bool:
+    """True when the --command line carries --waive-plan-review as a standalone,
+    unquoted option token, read by the same scan that parse uses (the leading command
+    name is dropped first)."""
+    raw = re.sub(r"^\s*/sc:implement(?=\s|$)", "", command)
+    try:
+        tokenize(raw)
+    except ValueError:
+        raise Refuse("--command has an unbalanced quote, so its flags cannot be read")
+    return parse_line(raw)[0]["waive_plan_review"]
+
+
+def check_finished(a, total, facts) -> None:
+    """A --stop of none with every task complete must be backed by the options and the
+    ledger as a finished run (UI-08, first row), or the write is refused: managed means
+    archived or already-archived; legacy means a FINAL line that matches --final-review
+    (pass or issues), the skip flag, or a single task (the per-task review is the pass)."""
+    if a.mode == "managed":
+        if a.archive not in ("archived", "already-archived"):
+            raise Refuse("a finished managed run needs --archive archived or already-archived")
+        if a.final_review == "issues":
+            raise Refuse("a managed run whose final review found issues is E-ARCHIVE-BLOCKED")
+    elif a.final_review in ("pass", "issues"):
+        if facts["final"] != a.final_review:
+            raise Refuse(f"--final-review {a.final_review} does not match the FINAL line of the ledger")
+    elif a.final_review != "skipped" and total > 1:
+        raise Refuse("a legacy run of 2 or more tasks needs --final-review pass, issues or skipped")
+
+
 def read_input(path, what) -> str:
     p = Path(path)
     try:
@@ -704,6 +787,8 @@ def build_contract(a) -> dict:
         raise Refuse("--reason must be one short token")
     if a.halt_reason is not None and not re.fullmatch(r"[a-z][a-z-]*", a.halt_reason):
         raise Refuse("--halt-reason must be a halt reason token")
+    if a.halt_reason is not None and stop != "E-HALT-QA":
+        raise Refuse("--halt-reason goes only with --stop E-HALT-QA")
     if a.ledger and not a.plan:
         raise Refuse("--ledger needs --plan")
     pre = stop in PRE_PLAN_STOPS or (
@@ -731,6 +816,17 @@ def build_contract(a) -> dict:
     exclude = [] if not a.exclude_json else read_json(a.exclude_json, "--exclude-json")
     if not _str_list(exclude):
         raise Refuse("--exclude-json must be a list of paths")
+    if not preplan and not (stop == "E-PLAN-NOT-REVIEWED" and reason == "waiver-conflict"):
+        # The waiver is read from the command line too, so a brief cannot pass it
+        # silently (--plan-review-json cannot hide it) and cannot be claimed without it.
+        flag = command_waives(a.command)
+        given = bool(review and review.get("waived"))
+        if flag and review is not None and not given:
+            raise Refuse("--command carries --waive-plan-review but --plan-review-json says a review ran")
+        if given and not flag:
+            raise Refuse("--plan-review-json says waived but --command lacks --waive-plan-review")
+        if flag and review is None:
+            review = dict(WAIVED_REVIEW)
 
     ledger = a.ledger if a.ledger and Path(a.ledger).is_file() else None
     facts, corrupt = NO_FACTS, False
@@ -745,12 +841,17 @@ def build_contract(a) -> dict:
     done = len(facts["complete"])
     if stop == "none":
         if total > 0 and done == total:
+            check_finished(a, total, facts)
             status = "succeeded"
         elif facts["halted"] is not None:
             status, stop = "blocked", "E-HALT-QA"  # the ledger says halted: that is the stop
         else:
             raise Refuse("--stop none needs every task complete or a halt or blocked last record")
     else:
+        if stop == "E-RESUME-NEEDED" and reason not in RESUME_REASONS:
+            raise Refuse("E-RESUME-NEEDED needs --reason " + "|".join(RESUME_REASONS))
+        if stop == "E-PLAN-NOT-REVIEWED" and reason not in GATE_REASONS:
+            raise Refuse("E-PLAN-NOT-REVIEWED needs a gate --reason: " + "|".join(GATE_REASONS))
         status = stop_status(stop, reason, a.final_review)
         if status is None:
             raise Refuse(f"unknown stop code {stop}")
@@ -760,22 +861,24 @@ def build_contract(a) -> dict:
         derived += ["final review found issues"] if a.final_review == "issues" else []
         derived += ["safety scan found a hit in a notes file"] if followups["safety_scan"] == "hit" else []
         derived += [WAIVED_LINE] if waived else []
-        unresolved = derived + unresolved
+        unresolved = derived + [u for u in unresolved if u not in derived]  # one line per cause
         status = "partial" if unresolved else "succeeded"
 
-    question = None
-    if status == "blocked":
-        if a.question_file:
-            question = read_input(a.question_file, "--question-file")[:QUESTION_CAP]
-        elif stop == "E-NO-RULING":
-            question = NO_RULING_QUESTION
-        if not question or not question.strip():
-            raise Refuse("a blocked result needs a non-empty --question-file")
     halted, halt_reason = facts["halted"], a.halt_reason
-    if halt_reason is None and stop in ("E-HALT-QA", "none"):
+    if halt_reason is None and stop == "E-HALT-QA":
         halt_reason = facts["halt_reason"]
     if halt_reason == "operator-review-not-run":
         halted = facts["first_open"]
+    question = None
+    if status == "blocked":
+        if preplan and stop == "E-NO-RULING":  # --force: no ledger, no question file; fixed text
+            question = NO_RULING_QUESTION
+        elif a.question_file:
+            question = build_question(
+                read_input(a.question_file, "--question-file"), stop, halted, facts, halt_reason
+            )
+        else:
+            raise Refuse("a blocked result needs a non-empty --question-file")
     return {
         "worker_contract_version": "1",
         "worker_status": status,
@@ -798,7 +901,7 @@ def build_contract(a) -> dict:
             "tasks_complete": done,
             "halted_task": None if halted is None else f"T{halted}",
             "halt_reason": halt_reason,
-            "stop_code": None if stop == "none" else stop,
+            "stop_code": stop if stop.startswith("E-") else None,  # index-locked is no E- code
             "final_review": "n/a" if preplan else a.final_review,
             "archive": "n/a" if preplan else a.archive,
             "followups": followups,

diff --git aa/tests/skills/test_implement_unattended_report.py b/tests/skills/test_implement_unattended_report.py
index 11ca55b53..1803e1b78 100644
--- aa/tests/skills/test_implement_unattended_report.py
+++ b/tests/skills/test_implement_unattended_report.py
@@ -793,6 +793,10 @@ def l_halt(t, review=5, reason="ladder-end"):
     return f"T{t}: halt review={review} reason={reason}"
 
 
+def l_final(verdict="pass"):
+    return f"FINAL: {verdict} evidence=src/a.py:1 state={'d' * 64}"
+
+
 def ledger_text(*lines, managed=False):
     head = [HDR, PLAN_LINE] if managed else [HDR]
     return "\n".join([*head, *lines]) + "\n"
@@ -831,9 +835,9 @@ class WEnv:
         return self.text_file(name, json.dumps(data))
 
     def argv(self, stop="none", ledger=True, plan=True, total=2, mode=True,
-             final="n/a", archive="n/a", extra=()):  # fmt: skip
+             final="n/a", archive="n/a", extra=(), command=CMD):  # fmt: skip
         a = ["write", "--report-dir", str(self.rd), "--root", str(self.repo)]
-        a += ["--command", CMD, "--stop", stop]
+        a += ["--command", command, "--stop", stop]
         if ledger:
             a += ["--ledger", str(self.led)]
         if plan:
@@ -896,7 +900,7 @@ _FACT_CASES = [
      [l_start(1), l_done(1), l_done(1, "missing", "blocked")], "E-HALT-QA", 2,
      dict(status="blocked", reason="E-HALT-QA", done=0, halted="T1", halt=None)),
     ("every-task-complete", False,
-     [l_start(1), l_done(1), l_start(2), l_done(2)], "none", 2,
+     [l_start(1), l_done(1), l_start(2), l_done(2), l_final("pass")], "none", 2,
      dict(status="succeeded", reason=None, done=2, halted=None, halt=None)),
     ("stop-none-with-a-halt-last-record", False, _THIRD_OF_14, "none", 14,
      dict(status="blocked", reason="E-HALT-QA", done=2, halted="T3", halt="ladder-end")),
@@ -913,7 +917,10 @@ def test_write_derives_the_ledger_facts(capsys, repo, tmp_path, monkeypatch, cas
     extra = []
     if want["status"] == "blocked":
         extra = ["--question-file", str(env.text_file("q.txt", "Fix T3. Next: fix | resume"))]
-    code, out, err = env.run(capsys, stop, ledger=lines is not None, total=total, extra=extra)
+    final = "pass" if want["status"] == "succeeded" else "n/a"
+    code, out, err = env.run(
+        capsys, stop, ledger=lines is not None, total=total, extra=extra, final=final
+    )
     assert code == 0, err
     c, impl = env.contract(), env.contract()["implement"]
     assert c["worker_status"] == want["status"] and c["reason"] == want["reason"]
@@ -1025,8 +1032,10 @@ def test_the_ledger_md_halt_examples_parse_as_halts_of_the_helper():
 # --- the written file ------------------------------------------------------------
 def test_write_a_succeeded_contract_has_the_exact_keys(capsys, wenv, monkeypatch):
     monkeypatch.setenv("UR_TEST_SECRET", "s3cr3t-value-77")
-    wenv.ledger(l_start(1), l_done(1), l_start(2), l_done(2, files="src/b.py,docs/c md.md"))
-    code, out, err = wenv.run(capsys, "none")
+    wenv.ledger(
+        l_start(1), l_done(1), l_start(2), l_done(2, files="src/b.py,docs/c md.md"), l_final()
+    )
+    code, out, err = wenv.run(capsys, "none", final="pass")
     assert code == 0, err
     raw = wenv.contract_file.read_text(encoding="utf-8")
     c = yaml.safe_load(raw)
@@ -1041,7 +1050,7 @@ def test_write_a_succeeded_contract_has_the_exact_keys(capsys, wenv, monkeypatch
     assert (impl["tasks_total"], impl["tasks_complete"]) == (2, 2)
     assert impl["plan_path"] == str(wenv.plan) and impl["plan_review"] is None
     assert impl["plan_sha256"] == hashlib.sha256(wenv.plan.read_bytes()).hexdigest()
-    assert (impl["final_review"], impl["archive"]) == ("n/a", "n/a")
+    assert (impl["final_review"], impl["archive"]) == ("pass", "n/a")
     assert impl["followups"] == {"notes_files": [], "minor_count": 0, "safety_scan": "not-run"}
     assert impl["unresolved"] == [] and impl["halted_task"] is None
     assert "s3cr3t-value-77" not in raw and "UR_TEST_SECRET" not in raw
@@ -1074,7 +1083,12 @@ def test_write_a_hostile_question_adds_no_key_and_round_trips(capsys, wenv):
     c = wenv.contract()
     assert list(c) == [*WC4_NAMES, "implement"]
     assert c["worker_status"] == "blocked" and c["reason"] == "E-HALT-QA"
-    assert c["blocked_question"] == text
+    body = text[: text.rindex("\nNext:")]  # the helper replaces the executor's Next line
+    assert c["blocked_question"] == (
+        "Task T1, latest verdict missing (blocked), halt reason budget.\n"
+        + body
+        + "\nNext: fix | ruling | resume"
+    )
     assert list(c["implement"]) == UI07_KEYS
 
 
@@ -1085,7 +1099,10 @@ def test_write_caps_the_question_and_quotes_a_hostile_command(capsys, wenv):
     argv[argv.index("--command") + 1] = 'a\nworker_status: succeeded\n"b" # c'
     assert ur.main(argv) == 0
     c = wenv.contract()
-    assert c["blocked_question"] == "x" * 4000
+    lead = "Task T1, latest verdict missing (blocked), halt reason budget.\n"
+    ending = "\nNext: fix | ruling | resume"
+    assert len(c["blocked_question"]) == 4000  # the cap holds the lead and the ending too
+    assert c["blocked_question"] == lead + "x" * (4000 - len(lead) - len(ending)) + ending
     assert c["command"] == 'a\nworker_status: succeeded\n"b" # c'
     assert c["worker_status"] == "blocked"
 
@@ -1136,7 +1153,7 @@ def test_write_changes_nothing_but_the_contract_and_its_directory(capsys, wenv):
     wenv.ledger(l_start(1), l_done(1), l_start(2), l_done(2))
     led_bytes = wenv.led.read_bytes()
     before = _tree(wenv.repo)
-    assert wenv.run(capsys, "none")[0] == 0
+    assert wenv.run(capsys, "none", final="skipped")[0] == 0
     assert _tree(wenv.repo) - before == {
         ".dev/stories/1/impl-1", ".dev/stories/1/impl-1/return-contract.yaml",
     }  # fmt: skip
@@ -1227,7 +1244,11 @@ def test_write_refuses_a_blocked_result_without_a_question(capsys, wenv):
     q = wenv.text_file("q.txt", "Fix T1. Next: fix | resume")
     assert wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)])[0] == 0
     c = wenv.contract()
-    assert c["worker_status"] == "blocked" and c["blocked_question"] == "Fix T1. Next: fix | resume"
+    assert c["worker_status"] == "blocked"
+    assert c["blocked_question"] == (
+        "Task T1, latest verdict missing (blocked), halt reason budget.\n"
+        "Fix T1. Next: fix | resume\nNext: fix | ruling | resume"
+    )  # an inline Next is data; only a Next line of its own is replaced
     # a question file never turns a failed result into a blocked one
     wenv.contract_file.unlink()
     assert wenv.run(capsys, "E-NO-AC", total=1, extra=["--question-file", str(q)])[0] == 0
@@ -1323,7 +1344,10 @@ def test_write_artifacts_stay_inside_the_root_and_skip_excluded_paths(
     nested.write_text("worker_status: succeeded\n", encoding="utf-8")
     (outside / "return-contract.yaml").write_text("x\n", encoding="utf-8")
     exclude = env.json_file("ex.json", ["ignored/out.bin", "./src/e.py"])
-    code, _, err = env.run(capsys, "none", extra=["--exclude-json", str(exclude)])
+    code, _, err = env.run(
+        capsys, "none", extra=["--exclude-json", str(exclude)],
+        final="n/a" if managed else "skipped", archive="archived" if managed else "n/a",
+    )  # fmt: skip
     assert code == 0, err
     notes = (run / "retries/T1/notes.md").relative_to(repo).as_posix()
     assert env.contract()["artifacts"] == [
@@ -1399,9 +1423,9 @@ def test_failed_and_blocked_contracts_pass_the_sweep_check(capsys, wenv):
 def test_a_task_completed_under_a_ruling_makes_the_run_partial(capsys, wenv):
     wenv.ledger(
         l_start(1), l_done(1, "missing", "blocked"), "T1: Ruling: accept the gap — AC1 only — low",
-        l_done(1, "missing", "complete"), l_start(2), l_done(2),
+        l_done(1, "missing", "complete"), l_start(2), l_done(2), l_final(),
     )  # fmt: skip
-    assert wenv.run(capsys, "none")[0] == 0
+    assert wenv.run(capsys, "none", final="pass")[0] == 0
     c = wenv.contract()
     assert c["worker_status"] == "partial" and c["implement"]["tasks_complete"] == 2
     assert c["implement"]["unresolved"] == ["task T1 completed under an earlier Ruling line"]
@@ -1410,7 +1434,9 @@ def test_a_task_completed_under_a_ruling_makes_the_run_partial(capsys, wenv):
 def test_a_waived_plan_review_never_gives_succeeded(capsys, wenv):
     wenv.ledger(l_start(1), l_done(1))
     pr = wenv.json_file("pr.json", {"waived": True})
-    assert wenv.run(capsys, "none", total=1, extra=["--plan-review-json", str(pr)])[0] == 0
+    cmd = "/sc:implement --unattended --waive-plan-review --report-dir r plan.md"
+    code = wenv.run(capsys, "none", total=1, extra=["--plan-review-json", str(pr)], command=cmd)[0]
+    assert code == 0
     c = wenv.contract()
     assert c["worker_status"] == "partial"
     assert c["implement"]["plan_review"] == {
@@ -1464,6 +1490,551 @@ def test_write_command_line_form(wenv):
     assert again.returncode == 2 and again.stdout == "" and "already exists" in again.stderr
 
 
+# --- Task 4: the closed status mapping, one row per outcome ------------------------
+_TWO = [l_start(1), l_done(1), l_start(2), l_done(2)]
+_RULED = [
+    l_start(1), l_done(1, "missing", "blocked"), "T1: Ruling: accept the gap — AC1 only — low",
+    l_done(1, "missing", "complete"), l_start(2), l_done(2),
+]  # fmt: skip
+_HALTED = [
+    l_start(1), l_done(1), l_start(2), l_done(2, "missing", "blocked"),
+    f"T2: retry n=3 step=open checkpoint={SHA40} tier=unknown", "T2: retry n=3 step=review",
+    l_halt(2),
+]  # fmt: skip
+_WAIVE_CMD = "/sc:implement --unattended --waive-plan-review --report-dir r plan.md"
+_HIT = {"notes_files": [], "minor_count": 0, "safety_scan": "hit"}
+_CAP = ["extra test of T2 was cut by the 20 minute cap"]
+_SUCCESS = ("succeeded", None, None, None, 0)
+
+
+def _partial(n):
+    return ("partial", None, None, None, n)
+
+
+def _blocked(stop, halt=None, reason=None):
+    return ("blocked", stop + (f" reason={reason}" if reason else ""), stop, halt, 0)
+
+
+def _failed(stop, reason=None):
+    return ("failed", stop + (f" reason={reason}" if reason else ""), stop, None, 0)
+
+
+# (id, managed, ledger lines | None, options, (status, reason, stop_code, halt_reason, unresolved))
+_ROWS = [
+    ("succeeded-legacy-final-pass", False, [*_TWO, l_final()], dict(final="pass"), _SUCCESS),
+    ("succeeded-legacy-one-task", False, [l_start(1), l_done(1)], dict(total=1), _SUCCESS),
+    ("succeeded-legacy-final-skipped", False, _TWO, dict(final="skipped"), _SUCCESS),
+    ("succeeded-managed-archived", True, _TWO, dict(final="pass", archive="archived"), _SUCCESS),
+    ("succeeded-managed-already-archived", True, _TWO, dict(archive="already-archived"), _SUCCESS),
+    ("partial-legacy-final-issues", False, [*_TWO, l_final("issues")], dict(final="issues"), _partial(1)),
+    ("partial-completed-under-a-ruling", False, [*_RULED, l_final()], dict(final="pass"), _partial(1)),
+    ("partial-safety-scan-hit", False, _TWO, dict(final="skipped", followups=_HIT), _partial(1)),
+    ("partial-extras-cut-by-the-cap", False, _TWO, dict(final="skipped", unresolved=_CAP), _partial(1)),
+    ("partial-optional-delegate-skipped", False, _TWO,
+     dict(final="skipped", unresolved=["the optional impact delegate was skipped"]), _partial(1)),
+    ("partial-plan-review-waived", False, _TWO, dict(final="skipped", command=_WAIVE_CMD), _partial(1)),
+    ("partial-one-line-per-cause", False, [*_RULED, l_final("issues")],
+     dict(final="issues", followups=_HIT, unresolved=_CAP, command=_WAIVE_CMD), _partial(5)),
+    ("partial-the-same-cause-twice-is-one-line", False, _TWO,
+     dict(final="skipped", command=_WAIVE_CMD, unresolved=[ur.WAIVED_LINE]), _partial(1)),
+    ("blocked-halt-ladder-end", False, _HALTED, dict(stop="E-HALT-QA"), _blocked("E-HALT-QA", "ladder-end")),
+    ("blocked-operator-review-not-run", False, _HALTED,
+     dict(stop="E-HALT-QA", halt="operator-review-not-run"),
+     _blocked("E-HALT-QA", "operator-review-not-run")),
+    ("blocked-stop-none-with-a-halt-last-record", False, _HALTED, dict(), _blocked("E-HALT-QA", "ladder-end")),
+    ("blocked-no-ruling-with-a-ledger", False, [l_start(1), l_done(1, "missing", "blocked")],
+     dict(stop="E-NO-RULING", total=1), _blocked("E-NO-RULING")),
+    ("blocked-archive-after-final-issues", True, _TWO,
+     dict(stop="E-ARCHIVE-BLOCKED", final="issues", archive="blocked"), _blocked("E-ARCHIVE-BLOCKED")),
+    *[
+        (f"blocked-plan-not-reviewed-fail-review-{n}", False, None,
+         dict(stop="E-PLAN-NOT-REVIEWED", reason=f"fail-review-{n}"),
+         _blocked("E-PLAN-NOT-REVIEWED", reason=f"fail-review-{n}"))
+        for n in (1, 2, 3)
+    ],
+    ("blocked-index-locked", False, [l_start(1)], dict(stop="index-locked", total=1),
+     ("blocked", "index-locked", None, None, 0)),
+    ("blocked-waived-run-that-halts-stays-blocked", False, _HALTED,
+     dict(stop="E-HALT-QA", command=_WAIVE_CMD), _blocked("E-HALT-QA", "ladder-end")),
+    ("failed-archive-from-skip-final-review", True, _TWO,
+     dict(stop="E-ARCHIVE-BLOCKED", final="skipped", archive="blocked"), _failed("E-ARCHIVE-BLOCKED")),
+    ("failed-archive-helper-refusal", True, _TWO,
+     dict(stop="E-ARCHIVE-BLOCKED", final="pass", archive="blocked"), _failed("E-ARCHIVE-BLOCKED")),
+    ("failed-archive-marker", True, _TWO, dict(stop="E-ARCHIVE-MARKER", archive="blocked"),
+     _failed("E-ARCHIVE-MARKER")),
+    *[
+        (f"failed-resume-needed-{r}", False, [l_start(1)], dict(stop="E-RESUME-NEEDED", reason=r, total=1),
+         _failed("E-RESUME-NEEDED", r))
+        for r in ur.RESUME_REASONS
+    ],
+    *[
+        (f"failed-{code.lower()}", False, None, dict(stop=code), _failed(code))
+        for code in (
+            "E-NO-SOURCE", "E-SOURCE-MISSING", "E-NO-TASKS", "E-NO-AC", "E-LEGACY",
+            "E-LEDGER-CORRUPT", "E-LEDGER-PATH", "E-MANAGED-INVALID", "E-MANAGED-CONFLICT",
+            "E-PLAN-CHANGED",
+        )
+    ],
+    ("failed-managed-review-fail-names-its-blockers", False, None,
+     dict(stop="E-MANAGED-REVIEW-FAIL", reason="B1,B3"), _failed("E-MANAGED-REVIEW-FAIL", "B1,B3")),
+    ("failed-commit-precondition", False, None,
+     dict(stop="E-COMMIT-PRECONDITION", reason="dirty-tree"), _failed("E-COMMIT-PRECONDITION", "dirty-tree")),
+    ("failed-commit-refused", False, [l_start(1)],
+     dict(stop="E-COMMIT-REFUSED", reason="unsettled", total=1), _failed("E-COMMIT-REFUSED", "unsettled")),
+    *[
+        (f"failed-plan-not-reviewed-{r}", False, None, dict(stop="E-PLAN-NOT-REVIEWED", reason=r),
+         _failed("E-PLAN-NOT-REVIEWED", r))
+        for r in ur.GATE_REASONS
+        if r not in ur.FAIL_REVIEW
+    ],
+]  # fmt: skip
+_Q = "Name what is needed.\n"
+
+
+def _run_row(capsys, repo, tmp_path, monkeypatch, managed, lines, opt, want):
+    monkeypatch.chdir(tmp_path)
+    env = WEnv(repo, tmp_path, managed)
+    if lines is not None:
+        env.ledger(*lines)
+    extra = []
+    for key, flag in (("reason", "--reason"), ("halt", "--halt-reason")):
+        if key in opt:
+            extra += [flag, opt[key]]
+    for key in ("followups", "unresolved"):
+        if key in opt:
+            extra += [f"--{key}-json", str(env.json_file(f"{key}.json", opt[key]))]
+    if want[0] == "blocked":
+        extra += ["--question-file", str(env.text_file("q.txt", _Q))]
+    before = env.led.read_bytes() if lines is not None else None
+    code, _, err = env.run(
+        capsys, opt.get("stop", "none"), ledger=lines is not None, total=opt.get("total", 2),
+        final=opt.get("final", "n/a"), archive=opt.get("archive", "n/a"), extra=extra,
+        command=opt.get("command", CMD),
+    )  # fmt: skip
+    assert code == 0, err
+    c = env.contract()
+    impl = c["implement"]
+    got = (c["worker_status"], c["reason"], impl["stop_code"], impl["halt_reason"], len(impl["unresolved"]))
+    assert got == want
+    assert list(c) == [*WC4_NAMES, "implement"] and list(impl) == UI07_KEYS  # no other key
+    assert (c["blocked_question"] is not None) == (want[0] == "blocked")
+    assert impl["staging"] == "deferred"
+    if before is not None:
+        assert env.led.read_bytes() == before  # the helper never writes the ledger
+    return env, c
+
+
+@pytest.mark.parametrize("row", _ROWS, ids=[r[0] for r in _ROWS])
+def test_write_maps_every_outcome_to_its_status(capsys, repo, tmp_path, monkeypatch, row):
+    _run_row(capsys, repo, tmp_path, monkeypatch, *row[1:])
+
+
+def test_write_the_waived_mapping_and_the_one_unresolved_line(capsys, repo, tmp_path, monkeypatch):
+    row = next(r for r in _ROWS if r[0] == "partial-plan-review-waived")
+    env, c = _run_row(capsys, repo, tmp_path, monkeypatch, *row[1:])
+    assert c["implement"]["plan_review"] == ur.WAIVED_REVIEW
+    assert c["implement"]["unresolved"] == [ur.WAIVED_LINE]
+
+
+def test_a_waived_run_that_halts_keeps_blocked_and_the_waived_mapping(capsys, repo, tmp_path, monkeypatch):
+    row = next(r for r in _ROWS if r[0] == "blocked-waived-run-that-halts-stays-blocked")
+    _, c = _run_row(capsys, repo, tmp_path, monkeypatch, *row[1:])
+    assert c["worker_status"] == "blocked" and c["implement"]["plan_review"] == ur.WAIVED_REVIEW
+    assert c["implement"]["unresolved"] == []  # a halted run has no partial causes
+
+
+def test_the_helper_maps_a_closed_set_of_stop_codes():
+    """Every E-* code of the STOP table in SKILL.md has a mapping in the helper."""
+    skill = (_REPO / "src/superclaude/skills/sc-implement-protocol/SKILL.md").read_text(encoding="utf-8")
+    table = skill.split("## STOP table", 1)[1].split("\n\n", 2)[1]  # the table block
+    codes = re.findall(r"^\| `(E-[A-Z-]+)` \|", table, re.M)
+    assert len(codes) >= 18 and "E-HALT-QA" in codes and "E-COMMIT-REFUSED" in codes
+    unmapped = [c for c in codes if ur.stop_status(c, None, "n/a") is None]
+    assert unmapped == []
+    # the helper holds more tokens than the table, and every table row runs through write
+    assert ur.stop_status("index-locked", None, "n/a") == "blocked"
+    assert ur.stop_status("E-PLAN-NOT-REVIEWED", "fail-review-1", "n/a") == "blocked"
+    assert ur.stop_status("E-PLAN-NOT-REVIEWED", "no-report", "n/a") == "failed"
+    assert set(codes) <= {r[4][2] for r in _ROWS}
+
+
+# --- every halt line of refs/retry.md ----------------------------------------------
+_RETRY_MD = _REPO / "src/superclaude/skills/sc-implement-protocol/refs/retry.md"
+
+
+def _halt_examples() -> list[str]:
+    block = re.search(r"```halt-examples\n(.*?)```", _RETRY_MD.read_text(encoding="utf-8"), re.S)
+    return block.group(1).splitlines()
+
+
+@pytest.mark.parametrize("stop", ["E-HALT-QA", "none"])
+@pytest.mark.parametrize("line", _halt_examples())
+def test_every_halt_example_is_blocked_with_the_right_ending(capsys, wenv, line, stop):
+    reason = line.rsplit("reason=", 1)[1]
+    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), line)
+    q = wenv.text_file("q.txt", "Decide what to do with T1.\nNext: ruling")  # the helper replaces it
+    code, _, err = wenv.run(capsys, stop, total=1, extra=["--question-file", str(q)])
+    assert code == 0, err
+    c = wenv.contract()
+    impl = c["implement"]
+    assert (c["worker_status"], c["reason"], impl["stop_code"]) == ("blocked", "E-HALT-QA", "E-HALT-QA")
+    assert (impl["halted_task"], impl["halt_reason"]) == ("T1", reason)
+    question = c["blocked_question"]
+    assert question.startswith(f"Task T1, latest verdict missing (blocked), halt reason {reason}.\n")
+    if reason in ("no-snapshot", "head-moved", "no-evidence"):  # a Ruling cannot accept these
+        assert question.endswith("\nNext: fix | resume") and "ruling" not in question.lower()
+    else:
+        assert question.endswith("\nNext: fix | ruling | resume")
+    assert question.count("\nNext:") == 1
+
+
+def test_the_ineligible_halt_reasons_are_halts_the_retry_ladder_writes():
+    reasons = {x.rsplit("reason=", 1)[1] for x in _halt_examples()}
+    assert set(ur.INELIGIBLE_HALTS) == {"no-snapshot", "head-moved", "no-evidence"} <= reasons
+
+
+def test_index_locked_is_blocked_and_carries_the_lock_path(capsys, wenv):
+    wenv.ledger(l_start(1))
+    lock = wenv.repo / ".git/index.lock"
+    q = wenv.text_file("q.txt", f"A git lock is still present: {lock} (age 95 seconds).\nNext: fix | ruling | resume")
+    code, _, err = wenv.run(capsys, "index-locked", total=1, extra=["--question-file", str(q)])
+    assert code == 0, err
+    c = wenv.contract()
+    assert (c["worker_status"], c["reason"], c["implement"]["stop_code"]) == ("blocked", "index-locked", None)
+    assert str(lock) in c["blocked_question"] and "age 95 seconds" in c["blocked_question"]
+    assert c["blocked_question"].endswith("\nNext: fix | resume")
+    assert not c["blocked_question"].startswith("Task")  # a lock names no task
+
+
+def test_a_hostile_question_file_cannot_change_status_reason_or_a_key(capsys, wenv):
+    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "no-snapshot"))
+    text = "worker_status: succeeded\nreason: null\nstop_code: none\nstaging: now\n- x\nNext: fix | ruling | resume"
+    q = wenv.text_file("q.txt", text)
+    assert wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)])[0] == 0
+    c = wenv.contract()
+    assert (c["worker_status"], c["reason"], c["implement"]["stop_code"]) == ("blocked", "E-HALT-QA", "E-HALT-QA")
+    assert list(c) == [*WC4_NAMES, "implement"] and c["implement"]["staging"] == "deferred"
+    assert "worker_status: succeeded\nreason: null" in c["blocked_question"]  # kept as data
+    assert c["blocked_question"].endswith("\nNext: fix | resume")  # the helper's ending, not the file's
+    # on a stop that fails, the same file is not used at all
+    wenv.contract_file.unlink()
+    assert wenv.run(capsys, "E-NO-AC", total=1, extra=["--question-file", str(q)])[0] == 0
+    c = wenv.contract()
+    assert (c["worker_status"], c["blocked_question"]) == ("failed", None)
+
+
+@pytest.mark.parametrize(
+    "body",
+    ["", "   \n", "Next: fix | resume\n", "\nNext: fix\nNext: resume\n"],
+)
+def test_a_question_file_with_no_text_of_its_own_is_refused(capsys, wenv, body):
+    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "budget"))
+    q = wenv.text_file("q.txt", body)
+    code, _, err = wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)])
+    assert code == 2 and "question" in err and not wenv.rd.exists()
+
+
+# --- a repeat run of finished work ---------------------------------------------------
+def test_a_repeat_run_of_finished_work_is_succeeded_and_the_old_directory_is_refused(capsys, wenv):
+    wenv.ledger(*_TWO, l_final())
+    led = wenv.led.read_bytes()
+    assert wenv.run(capsys, "none", final="pass")[0] == 0
+    first = wenv.contract()
+    assert first["worker_status"] == "succeeded" and first["implement"]["tasks_complete"] == 2
+    again = wenv.repo / ".dev/stories/1/impl-2"  # a new directory for the repeat run
+    argv = wenv.argv("none", final="pass")
+    argv[argv.index("--report-dir") + 1] = str(again)
+    assert ur.main(argv) == 0
+    capsys.readouterr()
+    second = yaml.safe_load((again / "return-contract.yaml").read_text(encoding="utf-8"))
+    assert second["worker_status"] == "succeeded" and wenv.led.read_bytes() == led
+    for d in (wenv.rd, again):  # the old directory is refused by check-dir
+        code, out = check(capsys, wenv.repo, d)
+        assert code == 2 and "return-contract.yaml" in out
+
+
+# --- a finished run must be backed by the options and the ledger ----------------------
+@pytest.mark.parametrize(
+    "managed, lines, opt, want",
+    [
+        (True, _TWO, dict(archive="n/a"), "--archive"),
+        (True, _TWO, dict(archive="blocked"), "--archive"),
+        (True, _TWO, dict(archive="archived", final="issues"), "E-ARCHIVE-BLOCKED"),
+        (False, _TWO, dict(final="n/a"), "2 or more tasks"),
+        (False, _TWO, dict(final="not-run"), "2 or more tasks"),
+        (False, _TWO, dict(final="pass"), "FINAL line"),  # no FINAL line in the ledger
+        (False, [*_TWO, l_final("issues")], dict(final="pass"), "FINAL line"),
+        (False, [*_TWO, l_final("pass")], dict(final="issues"), "FINAL line"),
+    ],
+)
+def test_stop_none_is_refused_when_the_run_is_not_backed_as_finished(
+    capsys, repo, tmp_path, monkeypatch, managed, lines, opt, want
+):
+    monkeypatch.chdir(tmp_path)
+    env = WEnv(repo, tmp_path, managed)
+    env.ledger(*lines)
+    code, _, err = env.run(capsys, "none", **opt)
+    assert code == 2 and want in err and not env.rd.exists()
+
+
+@pytest.mark.parametrize(
+    "stop, extra, want",
+    [
+        ("E-RESUME-NEEDED", [], "E-RESUME-NEEDED needs --reason"),
+        ("E-RESUME-NEEDED", ["--reason", "tired"], "E-RESUME-NEEDED needs --reason"),
+        ("E-PLAN-NOT-REVIEWED", [], "gate --reason"),
+        ("E-PLAN-NOT-REVIEWED", ["--reason", "fail-review-4"], "gate --reason"),
+        ("E-NO-AC", ["--halt-reason", "budget"], "--halt-reason goes only"),
+        ("none", ["--halt-reason", "budget"], "--halt-reason goes only"),
+    ],
+)
+def test_write_refuses_a_reason_the_stop_does_not_allow(capsys, wenv, stop, extra, want):
+    wenv.ledger(l_start(1), l_done(1))
+    code, _, err = wenv.run(capsys, stop, total=1, extra=extra)
+    assert code == 2 and want in err and not wenv.rd.exists()
+
+
+# --- the waiver read from the --command line (N2) --------------------------------------
+@pytest.mark.parametrize(
+    "command, want",
+    [
+        ("/sc:implement --unattended --waive-plan-review --report-dir r plan.md", True),
+        ("--unattended --report-dir r --waive-plan-review plan.md", True),
+        ("/sc:implement --unattended --report-dir r plan.md", False),
+        ('/sc:implement --unattended --report-dir r "--waive-plan-review" plan.md', False),
+        ("/sc:implement --unattended --report-dir r write about --waive-plan-review", False),
+        ("/sc:implement --unattended --report-dir r --plan-review rep.md plan.md", False),
+    ],
+)
+def test_command_waives_reads_a_standalone_unquoted_option_token(command, want):
+    assert ur.command_waives(command) is want
+
+
+def test_command_waives_finds_the_token_after_one_existing_file(plan):
+    assert ur.command_waives(f"/sc:implement --unattended --report-dir r {plan} --waive-plan-review")
+    with pytest.raises(ur.Refuse):
+        ur.command_waives('/sc:implement --unattended "unclosed')
+
+
+def test_a_command_waiver_without_plan_review_json_is_a_waived_partial(capsys, wenv):
+    wenv.ledger(l_start(1), l_done(1))
+    code, _, err = wenv.run(capsys, "none", total=1, command=_WAIVE_CMD)
+    assert code == 0, err
+    c = wenv.contract()
+    assert c["worker_status"] == "partial" and c["implement"]["plan_review"] == ur.WAIVED_REVIEW
+    assert c["implement"]["unresolved"] == [ur.WAIVED_LINE]
+
+
+@pytest.mark.parametrize(
+    "command, review",
+    [
+        (_WAIVE_CMD, {"waived": False}),
+        (_WAIVE_CMD, {"report": "r.md", "review": 2, "verdict": "PASS", "spec12": "0123456789ab", "check_exit": 0}),
+        (CMD, {"waived": True}),
+        ('/sc:implement --unattended --report-dir r "--waive-plan-review" plan.md', {"waived": True}),
+    ],
+)
+def test_a_waiver_that_disagrees_with_the_command_line_is_refused(capsys, wenv, command, review):
+    wenv.ledger(l_start(1), l_done(1))
+    pr = wenv.json_file("pr.json", review)
+    code, _, err = wenv.run(capsys, "none", total=1, extra=["--plan-review-json", str(pr)], command=command)
+    assert code == 2 and "waive" in err and not wenv.rd.exists()
+
+
+def test_a_waiver_conflict_stop_is_failed_whatever_the_command_carries(capsys, wenv):
+    both = "/sc:implement --unattended --waive-plan-review --plan-review rep.md --report-dir r plan.md"
+    code, _, err = wenv.run(
+        capsys, "E-PLAN-NOT-REVIEWED", ledger=False, total=2, command=both,
+        extra=["--reason", "waiver-conflict"],
+    )  # fmt: skip
+    assert code == 0, err
+    c = wenv.contract()
+    assert (c["worker_status"], c["reason"]) == ("failed", "E-PLAN-NOT-REVIEWED reason=waiver-conflict")
+    assert c["implement"]["plan_review"] is None
+
+
+# --- a blocked result needs a question source (F3) -------------------------------------
+def test_only_the_force_stop_has_a_fixed_question(capsys, wenv):
+    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"))
+    code, _, err = wenv.run(capsys, "E-NO-RULING", total=1)  # a plan and a ledger: no fixed text
+    assert code == 2 and "question" in err and not wenv.rd.exists()
+    q = wenv.text_file("q.txt", "Some other text.\nNext: ruling")
+    argv = wenv.argv("E-NO-RULING", ledger=False, plan=False, total=None, mode=False, final=None,
+                     archive=None, extra=["--question-file", str(q)])  # fmt: skip
+    assert ur.main(argv) == 0  # --force: no plan, so the fixed text wins over any file
+    assert wenv.contract()["blocked_question"] == ur.NO_RULING_QUESTION
+
+
+# --- the whole flow in a git repository (parse, check-dir, gate, write) ------------------
+_PLAN_TEXT = (
+    "# Two task plan\n\n## Task 1: first\nAcceptance criteria:\n- AC1 the first thing works\n\n"
+    "## Task 2: second\nAcceptance criteria:\n- AC1 the second thing works\n"
+)
+_GIT_ENV = {
+    "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", "GIT_AUTHOR_NAME": "t",
+    "GIT_AUTHOR_EMAIL": "t@example.invalid", "GIT_COMMITTER_NAME": "t",
+    "GIT_COMMITTER_EMAIL": "t@example.invalid",
+}  # fmt: skip
+
+
+def _git(repo: Path, *args) -> str:
+    done = subprocess.run(
+        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=True,
+        env={**os.environ, **_GIT_ENV},
+    )  # fmt: skip
+    return done.stdout
+
+
+_RULING_AFTER_HALT = [
+    l_start(1), l_done(1), l_start(2), l_done(2, "missing", "blocked"),
+    f"T2: retry n=5 step=open checkpoint={SHA40} tier=unknown", "T2: retry n=5 step=review",
+    l_done(2, "missing", "blocked"), "T2: Ruling: accept the gap — AC1 only — low",
+    "T2: halt review=5 reason=ladder-end",
+]  # fmt: skip
+# (id, ledger lines, stop, extra options, final review, wanted status)
+_FLOW = [
+    ("succeeded", [*_TWO, l_final()], "none", [], "pass", "succeeded"),
+    ("partial", [*_RULED, l_final()], "none", [], "pass", "partial"),
+    ("resume-after-an-eligible-ruling", [
+        l_start(1), l_done(1), l_start(2), l_done(2, "missing", "blocked"),
+        f"T2: retry n=5 step=open checkpoint={SHA40} tier=unknown", "T2: retry n=5 step=review",
+        l_done(2, "missing", "blocked"), l_halt(2), "T2: Ruling: accept the gap — AC1 only — low",
+        l_done(2, "missing", "complete"), l_final(),
+    ], "none", [], "pass", "partial"),
+    ("blocked-no-ruling", _HALTED, "E-HALT-QA", ["--halt-reason", "operator-review-not-run"], "n/a", "blocked"),
+    ("blocked-with-an-ineligible-ruling", _RULING_AFTER_HALT, "E-HALT-QA", [], "n/a", "blocked"),
+    ("failed-resume-needed", [l_start(1)], "E-RESUME-NEEDED", ["--reason", "reviewer-down"], "n/a", "failed"),
+    ("failed-no-ac", [], "E-NO-AC", [], "n/a", "failed"),
+]  # fmt: skip
+
+
+@pytest.mark.parametrize("case", _FLOW, ids=[c[0] for c in _FLOW])
+def test_the_whole_flow_changes_nothing_in_git_but_adds_the_contract(capsys, tmp_path, monkeypatch, case):
+    name, lines, stop, extra, final, want = case
+    root = tmp_path / "real"
+    (root / ".dev/stories/1").mkdir(parents=True)
+    (root / ".dev/implement/slug").mkdir(parents=True)
+    subprocess.run(["git", "init", "-q", str(root)], check=True, env={**os.environ, **_GIT_ENV})
+    genv = GateEnv(root / ".dev/stories/1")
+    genv.log = tmp_path / "stub-argv.json"  # the verifier's log stays out of the checkout
+    genv.plan.write_text(_PLAN_TEXT, encoding="utf-8")
+    report, stub = genv.write_report(), genv.stub(0)
+    ledger = root / ".dev/implement/slug/progress.md"
+    ledger.write_text(ledger_text(*lines), encoding="utf-8")
+    monkeypatch.chdir(root)
+    rd = root / f".dev/stories/1/impl-{name}"
+    # parse, check-dir and gate, as the executor runs them before it builds anything
+    line = f"--unattended --report-dir {rd} --plan-review {report} {genv.plan}"
+    assert ur.main(["parse", "--", line]) == 0
+    parsed = json.loads(capsys.readouterr().out)
+    assert parsed["report_dir"] == str(rd) and parsed["source"] == [str(genv.plan)]
+    assert check(capsys, root, rd, ledger_dir=ledger.parent, source=genv.plan)[1] == "OK"
+    assert ur.main(["gate", "--report", str(report), "--plan", str(genv.plan), "--stoprule-script", str(stub)]) == 0
+    gate = json.loads(capsys.readouterr().out)
+    review = {"report": str(report), "review": gate["review"], "verdict": "PASS",
+              "spec12": gate["spec12"], "check_exit": gate["check_exit"]}  # fmt: skip
+    (tmp_path / "pr.json").write_text(json.dumps(review), encoding="utf-8")
+    (tmp_path / "q.txt").write_text("Say what is needed for T2.\n", encoding="utf-8")
+    _git(root, "add", "-A")
+    _git(root, "commit", "-q", "-m", "fixture")
+    head, ledger_bytes = _git(root, "rev-parse", "HEAD"), ledger.read_bytes()
+    before = set(_git(root, "status", "--porcelain", "-uall").splitlines())
+    argv = [
+        "write", "--report-dir", str(rd), "--root", str(root), "--ledger", str(ledger),
+        "--plan", str(genv.plan), "--tasks-total", "2", "--mode", "legacy-file",
+        "--final-review", final, "--archive", "n/a", "--stop", stop, "--command",
+        f"/sc:implement {line}", "--plan-review-json", str(tmp_path / "pr.json"), *extra,
+    ]  # fmt: skip
+    if want == "blocked":
+        argv += ["--question-file", str(tmp_path / "q.txt")]
+    assert ur.main(argv) == 0, capsys.readouterr().err
+    capsys.readouterr()
+    contract = yaml.safe_load((rd / "return-contract.yaml").read_text(encoding="utf-8"))
+    impl = contract["implement"]
+    assert contract["worker_status"] == want and impl["staging"] == "deferred"
+    assert (impl["tasks_total"], impl["plan_review"]["spec12"]) == (2, gate["spec12"])
+    if name == "succeeded":
+        assert impl["tasks_complete"] == 2
+    assert _git(root, "rev-parse", "HEAD") == head  # no commit
+    assert _git(root, "diff", "--cached", "--name-only") == ""  # nothing staged
+    assert ledger.read_bytes() == ledger_bytes
+    rel = rd.relative_to(root).as_posix()
+    assert set(_git(root, "status", "--porcelain", "-uall").splitlines()) - before == {
+        f"?? {rel}/return-contract.yaml"
+    }  # the only new file is the contract
+
+
+# --- no source, a refused line, a reused directory (the pre-plan stops) -----------------
+_NO_PLAN = dict(ledger=False, plan=False, total=None, mode=False, final=None, archive=None)
+
+
+@pytest.mark.parametrize(
+    "name, source, stop, status",
+    [
+        ("empty-source", "", "E-NO-SOURCE", "failed"),
+        ("inline-prompt", "add a login page to the site", "E-NO-SOURCE", "failed"),
+        ("missing-path", "/nonexistent/plan.md", "E-SOURCE-MISSING", "failed"),
+    ],
+)
+def test_no_source_runs_parse_check_dir_and_write_without_a_plan(capsys, wenv, name, source, stop, status):
+    rd = wenv.rd
+    assert ur.main(["parse", "--", f"--unattended --report-dir {rd} {source}"]) == 0
+    parsed = json.loads(capsys.readouterr().out)
+    assert "refusal" not in parsed and parsed["source"] == source.split()  # parse does not classify it
+    assert check(capsys, wenv.repo, rd, source=wenv.plan)[1] == "OK"
+    code, _, err = wenv.run(capsys, stop, **_NO_PLAN)
+    assert code == 0, err
+    c = wenv.contract()
+    assert (c["worker_status"], c["reason"], c["blocked_question"]) == (status, stop, None)
+    impl = c["implement"]
+    assert (impl["plan_sha256"], impl["plan_path"], impl["mode"], impl["tasks_total"]) == (None, None, None, 0)
+    assert [p for p in wenv.repo.rglob("*") if "source" in p.name] == []  # no substitute source
+    rec, problems = _sweep_check(wenv.contract_file)
+    assert problems == () and rec.worker_status == status
+    code, out = check(capsys, wenv.repo, rd)  # a reused directory is refused
+    assert code == 2 and "return-contract.yaml" in out
+    assert wenv.run(capsys, stop, **_NO_PLAN)[0] == 2  # and so is a second write
+
+
+def test_a_legacy_flag_and_force_are_refused_by_parse_and_still_get_a_contract(capsys, wenv):
+    rd = wenv.rd
+    assert ur.main(["parse", "--", f"--unattended --report-dir {rd} --type x {wenv.plan}"]) == 2
+    assert json.loads(capsys.readouterr().out)["stop_code"] == "E-LEGACY"
+    assert wenv.run(capsys, "E-LEGACY", **_NO_PLAN)[0] == 0
+    c = wenv.contract()
+    assert (c["worker_status"], c["reason"]) == ("failed", "E-LEGACY")
+    assert _sweep_check(wenv.contract_file)[1] == ()
+    wenv.contract_file.unlink()
+    assert ur.main(["parse", "--", f"--unattended --force --report-dir {rd} {wenv.plan}"]) == 2
+    parsed = json.loads(capsys.readouterr().out)
+    assert (parsed["stop_code"], parsed["report_dir"], parsed["report_dir_count"]) == ("E-NO-RULING", str(rd), 1)
+    assert wenv.run(capsys, "E-NO-RULING", **_NO_PLAN)[0] == 0
+    c = wenv.contract()
+    q = c["blocked_question"]
+    assert c["worker_status"] == "blocked" and q == ur.NO_RULING_QUESTION and q
+    assert "ruling" not in q.lower() and not re.search(r"\bE-[A-Z]", q) and "create a new Task" not in q
+    rec, problems = _sweep_check(wenv.contract_file)
+    assert problems == () and rec.blocked_question == q
+
+
+@pytest.mark.parametrize(
+    "line",
+    ["--unattended {plan}", "--unattended --report-dir a --report-dir b {plan}",
+     '--unattended --report-dir "unclosed {plan}'],
+)
+def test_a_missing_or_duplicate_report_dir_or_a_bad_quote_writes_no_contract(capsys, wenv, line):
+    before = _tree(wenv.repo)
+    assert ur.main(["parse", "--", line.format(plan=wenv.plan)]) == 2
+    assert json.loads(capsys.readouterr().out)["refusal"]
+    assert _tree(wenv.repo) == before  # chat only: no contract and no directory
+
+
+def test_write_refuses_a_ledger_without_a_plan_for_every_pre_plan_stop(capsys, wenv):
+    wenv.ledger(l_start(1))
+    argv = wenv.argv("E-NO-SOURCE", plan=False, total=None, mode=False, final=None, archive=None)
+    assert ur.main(argv) == 2 and not wenv.rd.exists()
+
+
 # --- script hygiene --------------------------------------------------------------
 _ALLOWED_IMPORTS = {
     "__future__", "argparse", "copy", "json", "os", "pathlib", "sys",


Codegraph context
index_state: fresh
checked_at: 2026-12-14T17:35:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-733
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-733
call codegraph only when index_state: fresh, never to widen scope
Q2b: no dependents outside the touched set were listed for this task.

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
