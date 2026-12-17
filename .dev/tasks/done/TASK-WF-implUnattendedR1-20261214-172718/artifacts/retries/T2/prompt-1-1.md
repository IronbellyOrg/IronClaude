3667c33a11f10d6ecacb4dce25d6636022d87173
Review one task for spec compliance.

Task brief: ## Task 2: Add the gate subcommand that verifies the stoprule panel report

Depends on: Task 1

Extend `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py`, `tests/skills/test_implement_unattended_report.py` and the plugin copy of the script. Requirements UI-24, UI-25, UI-26, UI-30(a). Read `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` first: `sha256_text` (line 49), `read_text` (line 132), the sentinel format string (lines 1538 to 1541, `<!-- stoprule v1 review=N/3 spec=<12 hex> rubric=... confirmed=... ledger=... -->`, written before the last line `verdict: PASS` or `verdict: FAIL`), `cmd_check` (line 1600) and `check_evidence` (line 260).

`gate --report <f> --plan <f> [--stoprule-script <f>] [--waive-plan-review]` (`--report` is not needed with the waiver; OD-3, confirmed; C-1) prints JSON `{ok, status, reason, review, spec12, confirmed, check_exit, hint, waived}` and exits 0 when `ok` is true, else 2; `status` is `failed` or `blocked` on refusal. Accept only when all hold: the report is a readable regular file; its last non-empty line is `verdict: PASS`; its last stoprule sentinel has `review=N/3` with N from 1 to 3 and `confirmed=0`; the sentinel `spec=` equals the first 12 hex of the SHA-256 of the plan read as UTF-8 text and re-encoded, computed the way `stoprule.py` hashes (a plan with CRLF line endings hashes like `stoprule.py`); and the verifier, run as a fixed argument list with no shell (exactly `[sys.executable, <script>, "check", "--report", <report>]`, with a timeout and no `--spec`), exits 0. The reason for omitting `--spec`: with `--spec` and a matching spec hash, `check` re-reads every cited evidence file from disk against `--root` (default the current directory), so after the build edits a cited file the same gate would fail on a resume or on a re-run of a finished plan (UI-27); without `--spec` the check still proves that the sealed ledger was not edited, and the report is bound to the plan by the helper's own spec-hash test. The verifier is `~/.claude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` first, else the project `.claude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`; `--stoprule-script` overrides both and exists for tests.

Refusals and their `status` and `reason`: `failed` with `no-report` (flag missing), `unreadable`, `not-stoprule` (no sentinel, or no last-line verdict), `over-cap` (review outside 1 to 3), `plan-changed` (`spec=` mismatch), `tampered` (verifier exit non-zero, or a PASS with `confirmed` above 0, which contradicts the sealed ledger), `verifier-missing` (fail closed, never a pass); `blocked` with `fail-review-1`, `fail-review-2` or `fail-review-3` when the last line is `verdict: FAIL` at that review (no verifier run is needed, because a FAIL cannot open the gate). The check order is: no-report, unreadable, not-stoprule, over-cap, FAIL verdict, plan-changed, verifier-missing, tampered; with the waiver the order is waiver-conflict, then plan-unreadable (OD-3). The only way past the gate besides a passing report is `--waive-plan-review` (OD-3, confirmed; C-1): the gate then skips the report, sentinel and verifier checks and runs no verifier, still requires a readable plan (an unreadable plan gives `failed` with `plan-unreadable`), and prints `ok: true` with `waived: true` (every other result prints `waived: false`); the waiver together with `--report` gives `failed` with `waiver-conflict`. No other option, environment variable, plan field or default passes the gate.

Acceptance criteria:
T2.AC1: Tests with hand-built report fixtures and a stub verifier script (exit 0 or 6) show: one accepting case (`verdict: PASS`, `review=2/3`, `confirmed=0`, matching `spec=`, stub exit 0); one refusing case per reason above, each with the exact `status` and `reason`; `fail-review-3` output names the report's `## Escalation to the user` section in a `hint` field.
T2.AC2: A test proves the verifier is run without `--spec` (the stub records its argument list) and that a finished-plan re-run gives the same gate result when a file cited by the report has been edited after the review and the plan text is unchanged.
T2.AC3: A test proves a plan edited after review gives `plan-changed`, and a CRLF plan produces the same `spec12` as `stoprule.py` computes (import `sha256_text` and `read_text` from the verifier by path in the test; skip that comparison when the file is absent).
T2.AC4: A test proves the helper's sentinel pattern matches the format string in `stoprule.py` (skipped when that file is absent).
T2.AC5: A test proves `gate` has no option that skips it except `--waive-plan-review` (the parser lists exactly `--report`, `--plan`, `--stoprule-script` and `--waive-plan-review`; OD-3) and that a missing verifier gives `verifier-missing`, not a pass.
T2.AC6: (OD-3) Gate cases: the waiver with a readable plan gives `ok: true`, `waived: true` and the stub verifier is never run; the waiver with an unreadable plan fails with `plan-unreadable`; the waiver together with `--report` fails with `waiver-conflict`; no waiver and no `--report` still gives `no-report`.
T2.AC7: A test feeds a report whose findings contain a marker string and asserts the marker is absent from the gate output (counts and the report path only, never finding text).
T2.AC8: The plugin copy of the script is byte-identical to the source script.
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
Start sha: 3667c33a11f10d6ecacb4dce25d6636022d87173
Diff against the start snapshot: diff --git aa/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
index 8675c39bd..d82606e2f 100644
--- aa/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
+++ b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
@@ -19,16 +19,28 @@ Subcommands (stdout and exit codes):
       Print ``OK`` (exit 0) or one refusal line (exit 2): the report directory
       must be usable (see ``check_dir``). ``--root`` is the checkout root and
       defaults to the working directory; nothing else finds it.
+  gate --report <f> --plan <f> [--stoprule-script <f>] [--waive-plan-review]
+      Check that the plan passed the stoprule review panel and print ONE JSON object
+      with the keys ``ok``, ``status`` (``ok``, ``failed`` or ``blocked``), ``reason``,
+      ``review``, ``spec12``, ``confirmed``, ``check_exit``, ``hint`` and ``waived``.
+      Exit 0 when ``ok`` is true, else 2. The output holds counts, codes and the
+      report path only, never finding text. See ``gate`` for the closed list of
+      reasons. ``--stoprule-script`` overrides the verifier lookup (tests only).
 
-This script never runs a program, reads no environment value and writes nothing.
+The only program this script runs is the stoprule verifier (``gate``), as a fixed
+argument list with no shell. It reads no environment value except the home
+directory used to find that verifier, and it writes nothing.
 """
 
 from __future__ import annotations
 
 import argparse
 import copy
+import hashlib
 import json
 import os
+import re
+import subprocess
 import sys
 from pathlib import Path
 
@@ -272,8 +284,145 @@ def check_dir(report_dir, root=None, ledger_dir=None, package=None, source=None)
     return None
 
 
+# --- gate ------------------------------------------------------------------------
+# The sentinel pattern of stoprule.py (SENTINEL_RE); a test checks it against the
+# sentinel stoprule.py itself writes.
+SENTINEL_RE = re.compile(r"^<!-- stoprule v1 (.*) -->$")
+VERIFIER_REL = Path("skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py")
+VERIFIER_TIMEOUT = 120  # seconds
+REVIEW_CAP = 3
+ESCALATION_HEADING = "## Escalation to the user"
+
+
+def spec12(plan) -> str:
+    """The first 12 hex of the SHA-256 of the plan text, as stoprule.py hashes it
+    (read as UTF-8 text, so CRLF becomes LF, then re-encoded)."""
+    text = Path(plan).read_text(encoding="utf-8")
+    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
+
+
+def last_sentinel(text: str):
+    """The fields of the last stoprule sentinel line, or None."""
+    found = None
+    for line in text.splitlines():
+        m = SENTINEL_RE.match(line.strip())
+        if m:
+            found = dict(f.split("=", 1) for f in m.group(1).split() if "=" in f)
+    return found
+
+
+def find_verifier(override=None, home=None, cwd=None):
+    """The stoprule.py to run: the override, else the installed copy, else the
+    project .claude/ copy. None when there is none (the gate then fails closed)."""
+    if override:
+        return Path(override) if Path(override).is_file() else None
+    try:
+        installed = Path(home) if home else Path.home()
+    except RuntimeError:
+        installed = None
+    for base in (installed, Path(cwd) if cwd else Path(".")):
+        if base is not None and (base / ".claude" / VERIFIER_REL).is_file():
+            return base / ".claude" / VERIFIER_REL
+    return None
+
+
+def _result(ok, status, reason, **extra) -> dict:
+    out = {
+        "ok": ok,
+        "status": status,
+        "reason": reason,
+        "review": None,
+        "spec12": None,
+        "confirmed": None,
+        "check_exit": None,
+        "hint": None,
+        "waived": False,
+    }
+    out.update(extra)
+    return out
+
+
+def gate(report, plan, stoprule_script=None, waive=False, home=None, cwd=None) -> dict:
+    """Decide whether the build may start. Without the waiver the plan needs a
+    stoprule report with verdict PASS, no confirmed blocker, review 1 to 3, a spec
+    hash equal to the plan's, and a verifier (run without --spec) that exits 0."""
+
+    def refuse(status, reason, **extra):
+        return _result(False, status, reason, **extra)
+
+    if waive:
+        if report is not None:
+            return refuse("failed", "waiver-conflict")
+        try:
+            return _result(True, "ok", "waived", spec12=spec12(plan), waived=True)
+        except (OSError, UnicodeDecodeError):
+            return refuse("failed", "plan-unreadable")
+    if not report:
+        return refuse("failed", "no-report")
+    try:
+        if not Path(report).is_file():
+            return refuse("failed", "unreadable")
+        text = Path(report).read_text(encoding="utf-8")
+    except (OSError, UnicodeDecodeError):
+        return refuse("failed", "unreadable")
+    lines = [x.strip() for x in text.splitlines() if x.strip()]
+    verdict = lines[-1] if lines else ""
+    fields = last_sentinel(text)
+    review = re.fullmatch(r"([0-9]+)/([0-9]+)", (fields or {}).get("review", ""))
+    confirmed = (fields or {}).get("confirmed", "")
+    if (
+        verdict not in ("verdict: PASS", "verdict: FAIL")
+        or not review
+        or not re.fullmatch(r"[0-9]+", confirmed)
+    ):
+        return refuse("failed", "not-stoprule")
+    n, cap, confirmed = int(review.group(1)), int(review.group(2)), int(confirmed)
+    seen = {"review": n, "confirmed": confirmed}
+    if not 1 <= n <= REVIEW_CAP or cap != REVIEW_CAP:
+        return refuse("failed", "over-cap", **seen)
+    if verdict == "verdict: FAIL":
+        hint = (
+            f"The loop ended with open blocking findings: read the section "
+            f"'{ESCALATION_HEADING}' of {report}; the owner decides, run no fourth review."
+            if n == REVIEW_CAP
+            else "Revise the plan, then run the next review; implement runs none."
+        )
+        return refuse("blocked", f"fail-review-{n}", hint=hint, **seen)
+    try:
+        plan12 = spec12(plan)
+    except (OSError, UnicodeDecodeError):
+        return refuse("failed", "plan-unreadable", **seen)
+    seen["spec12"] = plan12
+    if plan12 != fields.get("spec"):
+        return refuse("failed", "plan-changed", **seen)
+    script = find_verifier(stoprule_script, home, cwd)
+    if script is None:
+        return refuse("failed", "verifier-missing", **seen)
+    if confirmed != 0:
+        return refuse("failed", "tampered", **seen)  # PASS with a blocker: contradicts the ledger
+    # No --spec: with it, the verifier re-reads every file the report cites, so a
+    # resume after the build edited one would fail; the spec hash above binds the plan.
+    argv = [sys.executable, str(script), "check", "--report", str(report)]
+    try:
+        done = subprocess.run(
+            argv,
+            capture_output=True,
+            stdin=subprocess.DEVNULL,
+            timeout=VERIFIER_TIMEOUT,
+            shell=False,
+        )
+    except OSError:
+        return refuse("failed", "verifier-missing", **seen)
+    except subprocess.TimeoutExpired:
+        return refuse("failed", "tampered", **seen)  # no exit code: fail closed
+    seen["check_exit"] = done.returncode
+    if done.returncode != 0:
+        return refuse("failed", "tampered", **seen)
+    return _result(True, "ok", "ok", **seen)
+
+
 # --- command line ----------------------------------------------------------------
-def main(argv=None) -> int:
+def build_parser() -> argparse.ArgumentParser:
     ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
     sub = ap.add_subparsers(dest="cmd", required=True)
     p = sub.add_parser("parse", help="scan the raw argument line (put it after --)")
@@ -284,11 +433,24 @@ def main(argv=None) -> int:
     c.add_argument("--ledger-dir")
     c.add_argument("--package")
     c.add_argument("--source")
-    a = ap.parse_args(argv)
+    g = sub.add_parser("gate", help="check the stoprule panel report of the plan")
+    g.add_argument("--report")
+    g.add_argument("--plan", required=True)
+    g.add_argument("--stoprule-script", help="verifier to run (tests only)")
+    g.add_argument("--waive-plan-review", action="store_true")
+    return ap
+
+
+def main(argv=None) -> int:
+    a = build_parser().parse_args(argv)
     if a.cmd == "parse":
         out, code = parse_line(" ".join(a.raw))
         print(json.dumps(out))
         return code
+    if a.cmd == "gate":
+        out = gate(a.report, a.plan, a.stoprule_script, a.waive_plan_review)
+        print(json.dumps(out))
+        return 0 if out["ok"] else 2
     reason = check_dir(a.report_dir, a.root, a.ledger_dir, a.package, a.source)
     if reason is None:
         print("OK")

diff --git aa/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py b/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
index 8675c39bd..d82606e2f 100644
--- aa/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
+++ b/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
@@ -19,16 +19,28 @@ Subcommands (stdout and exit codes):
       Print ``OK`` (exit 0) or one refusal line (exit 2): the report directory
       must be usable (see ``check_dir``). ``--root`` is the checkout root and
       defaults to the working directory; nothing else finds it.
+  gate --report <f> --plan <f> [--stoprule-script <f>] [--waive-plan-review]
+      Check that the plan passed the stoprule review panel and print ONE JSON object
+      with the keys ``ok``, ``status`` (``ok``, ``failed`` or ``blocked``), ``reason``,
+      ``review``, ``spec12``, ``confirmed``, ``check_exit``, ``hint`` and ``waived``.
+      Exit 0 when ``ok`` is true, else 2. The output holds counts, codes and the
+      report path only, never finding text. See ``gate`` for the closed list of
+      reasons. ``--stoprule-script`` overrides the verifier lookup (tests only).
 
-This script never runs a program, reads no environment value and writes nothing.
+The only program this script runs is the stoprule verifier (``gate``), as a fixed
+argument list with no shell. It reads no environment value except the home
+directory used to find that verifier, and it writes nothing.
 """
 
 from __future__ import annotations
 
 import argparse
 import copy
+import hashlib
 import json
 import os
+import re
+import subprocess
 import sys
 from pathlib import Path
 
@@ -272,8 +284,145 @@ def check_dir(report_dir, root=None, ledger_dir=None, package=None, source=None)
     return None
 
 
+# --- gate ------------------------------------------------------------------------
+# The sentinel pattern of stoprule.py (SENTINEL_RE); a test checks it against the
+# sentinel stoprule.py itself writes.
+SENTINEL_RE = re.compile(r"^<!-- stoprule v1 (.*) -->$")
+VERIFIER_REL = Path("skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py")
+VERIFIER_TIMEOUT = 120  # seconds
+REVIEW_CAP = 3
+ESCALATION_HEADING = "## Escalation to the user"
+
+
+def spec12(plan) -> str:
+    """The first 12 hex of the SHA-256 of the plan text, as stoprule.py hashes it
+    (read as UTF-8 text, so CRLF becomes LF, then re-encoded)."""
+    text = Path(plan).read_text(encoding="utf-8")
+    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
+
+
+def last_sentinel(text: str):
+    """The fields of the last stoprule sentinel line, or None."""
+    found = None
+    for line in text.splitlines():
+        m = SENTINEL_RE.match(line.strip())
+        if m:
+            found = dict(f.split("=", 1) for f in m.group(1).split() if "=" in f)
+    return found
+
+
+def find_verifier(override=None, home=None, cwd=None):
+    """The stoprule.py to run: the override, else the installed copy, else the
+    project .claude/ copy. None when there is none (the gate then fails closed)."""
+    if override:
+        return Path(override) if Path(override).is_file() else None
+    try:
+        installed = Path(home) if home else Path.home()
+    except RuntimeError:
+        installed = None
+    for base in (installed, Path(cwd) if cwd else Path(".")):
+        if base is not None and (base / ".claude" / VERIFIER_REL).is_file():
+            return base / ".claude" / VERIFIER_REL
+    return None
+
+
+def _result(ok, status, reason, **extra) -> dict:
+    out = {
+        "ok": ok,
+        "status": status,
+        "reason": reason,
+        "review": None,
+        "spec12": None,
+        "confirmed": None,
+        "check_exit": None,
+        "hint": None,
+        "waived": False,
+    }
+    out.update(extra)
+    return out
+
+
+def gate(report, plan, stoprule_script=None, waive=False, home=None, cwd=None) -> dict:
+    """Decide whether the build may start. Without the waiver the plan needs a
+    stoprule report with verdict PASS, no confirmed blocker, review 1 to 3, a spec
+    hash equal to the plan's, and a verifier (run without --spec) that exits 0."""
+
+    def refuse(status, reason, **extra):
+        return _result(False, status, reason, **extra)
+
+    if waive:
+        if report is not None:
+            return refuse("failed", "waiver-conflict")
+        try:
+            return _result(True, "ok", "waived", spec12=spec12(plan), waived=True)
+        except (OSError, UnicodeDecodeError):
+            return refuse("failed", "plan-unreadable")
+    if not report:
+        return refuse("failed", "no-report")
+    try:
+        if not Path(report).is_file():
+            return refuse("failed", "unreadable")
+        text = Path(report).read_text(encoding="utf-8")
+    except (OSError, UnicodeDecodeError):
+        return refuse("failed", "unreadable")
+    lines = [x.strip() for x in text.splitlines() if x.strip()]
+    verdict = lines[-1] if lines else ""
+    fields = last_sentinel(text)
+    review = re.fullmatch(r"([0-9]+)/([0-9]+)", (fields or {}).get("review", ""))
+    confirmed = (fields or {}).get("confirmed", "")
+    if (
+        verdict not in ("verdict: PASS", "verdict: FAIL")
+        or not review
+        or not re.fullmatch(r"[0-9]+", confirmed)
+    ):
+        return refuse("failed", "not-stoprule")
+    n, cap, confirmed = int(review.group(1)), int(review.group(2)), int(confirmed)
+    seen = {"review": n, "confirmed": confirmed}
+    if not 1 <= n <= REVIEW_CAP or cap != REVIEW_CAP:
+        return refuse("failed", "over-cap", **seen)
+    if verdict == "verdict: FAIL":
+        hint = (
+            f"The loop ended with open blocking findings: read the section "
+            f"'{ESCALATION_HEADING}' of {report}; the owner decides, run no fourth review."
+            if n == REVIEW_CAP
+            else "Revise the plan, then run the next review; implement runs none."
+        )
+        return refuse("blocked", f"fail-review-{n}", hint=hint, **seen)
+    try:
+        plan12 = spec12(plan)
+    except (OSError, UnicodeDecodeError):
+        return refuse("failed", "plan-unreadable", **seen)
+    seen["spec12"] = plan12
+    if plan12 != fields.get("spec"):
+        return refuse("failed", "plan-changed", **seen)
+    script = find_verifier(stoprule_script, home, cwd)
+    if script is None:
+        return refuse("failed", "verifier-missing", **seen)
+    if confirmed != 0:
+        return refuse("failed", "tampered", **seen)  # PASS with a blocker: contradicts the ledger
+    # No --spec: with it, the verifier re-reads every file the report cites, so a
+    # resume after the build edited one would fail; the spec hash above binds the plan.
+    argv = [sys.executable, str(script), "check", "--report", str(report)]
+    try:
+        done = subprocess.run(
+            argv,
+            capture_output=True,
+            stdin=subprocess.DEVNULL,
+            timeout=VERIFIER_TIMEOUT,
+            shell=False,
+        )
+    except OSError:
+        return refuse("failed", "verifier-missing", **seen)
+    except subprocess.TimeoutExpired:
+        return refuse("failed", "tampered", **seen)  # no exit code: fail closed
+    seen["check_exit"] = done.returncode
+    if done.returncode != 0:
+        return refuse("failed", "tampered", **seen)
+    return _result(True, "ok", "ok", **seen)
+
+
 # --- command line ----------------------------------------------------------------
-def main(argv=None) -> int:
+def build_parser() -> argparse.ArgumentParser:
     ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
     sub = ap.add_subparsers(dest="cmd", required=True)
     p = sub.add_parser("parse", help="scan the raw argument line (put it after --)")
@@ -284,11 +433,24 @@ def main(argv=None) -> int:
     c.add_argument("--ledger-dir")
     c.add_argument("--package")
     c.add_argument("--source")
-    a = ap.parse_args(argv)
+    g = sub.add_parser("gate", help="check the stoprule panel report of the plan")
+    g.add_argument("--report")
+    g.add_argument("--plan", required=True)
+    g.add_argument("--stoprule-script", help="verifier to run (tests only)")
+    g.add_argument("--waive-plan-review", action="store_true")
+    return ap
+
+
+def main(argv=None) -> int:
+    a = build_parser().parse_args(argv)
     if a.cmd == "parse":
         out, code = parse_line(" ".join(a.raw))
         print(json.dumps(out))
         return code
+    if a.cmd == "gate":
+        out = gate(a.report, a.plan, a.stoprule_script, a.waive_plan_review)
+        print(json.dumps(out))
+        return 0 if out["ok"] else 2
     reason = check_dir(a.report_dir, a.root, a.ledger_dir, a.package, a.source)
     if reason is None:
         print("OK")

diff --git aa/tests/skills/test_implement_unattended_report.py b/tests/skills/test_implement_unattended_report.py
index ff2bfdc00..c0fe78ff3 100644
--- aa/tests/skills/test_implement_unattended_report.py
+++ b/tests/skills/test_implement_unattended_report.py
@@ -1,13 +1,15 @@
 """Tests for scripts/unattended_report.py, the helper of /sc:implement --unattended.
 
-This file covers the first two subcommands: ``parse`` (the executable argument grammar)
-and ``check-dir`` (the report-directory check), plus the script's own hygiene (stdlib
-imports only, no git or gh call, byte-identical plugin copy).
+This file covers the first three subcommands: ``parse`` (the executable argument
+grammar), ``check-dir`` (the report-directory check) and ``gate`` (the stoprule panel
+report check), plus the script's own hygiene (stdlib imports only, no git or gh call,
+byte-identical plugin copy).
 """
 
 from __future__ import annotations
 
 import ast
+import hashlib
 import importlib.util
 import json
 import os
@@ -402,6 +404,361 @@ def test_check_dir_refuses_an_unwritable_directory(capsys, repo):
     assert code == 2 and code2 == 2
 
 
+# --- gate ------------------------------------------------------------------------
+_STOPRULE = (
+    _REPO / "src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py"
+)
+needs_stoprule = pytest.mark.skipif(
+    not _STOPRULE.is_file(), reason="stoprule.py is absent"
+)
+MARKER = "MARKER-9F3A-FINDING-TEXT"
+
+
+def _load_stoprule():
+    spec = importlib.util.spec_from_file_location("stoprule_t", _STOPRULE)
+    mod = importlib.util.module_from_spec(spec)
+    spec.loader.exec_module(mod)
+    return mod
+
+
+def sentinel_line(review, spec, confirmed):
+    return (
+        f"<!-- stoprule v1 review={review} spec={spec} rubric=0123456789ab "
+        f"confirmed={confirmed} late=0 minor=0 unconfirmed=0 reason=none "
+        "pre_audit=PASS brief=PASS grader_model=m ratchet=off ledger=0123456789ab -->"
+    )
+
+
+class GateEnv:
+    """A plan, a hand-built stoprule report and a stub verifier in one folder."""
+
+    def __init__(self, root: Path):
+        self.root = root
+        self.plan = root / "plan.md"
+        self.plan.write_text("# plan\nline two\n", encoding="utf-8")
+        self.report = root / "review.md"
+        self.log = root / "stub-argv.json"
+
+    @property
+    def spec12(self) -> str:
+        text = self.plan.read_text(encoding="utf-8")
+        return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
+
+    def write_report(
+        self,
+        verdict="PASS",
+        review="2/3",
+        confirmed=0,
+        spec=None,
+        body="",
+        sentinel=True,
+        last=None,
+    ):
+        parts = ["# Review report\n", body]
+        if sentinel:
+            parts.append(sentinel_line(review, spec or self.spec12, confirmed))
+        parts.append(last if last is not None else f"verdict: {verdict}")
+        self.report.write_text("\n".join(parts) + "\n", encoding="utf-8")
+        return self.report
+
+    def stub(self, code=0, echo=False) -> Path:
+        """A verifier that logs its argument list. It exits 6 when it is given --spec,
+        so a gate that passed --spec would not be accepted."""
+        body = [
+            "import json, sys",
+            f"open({str(self.log)!r}, 'w').write(json.dumps(sys.argv[1:]))",
+        ]
+        if echo:  # a verifier that prints the report: the gate must not repeat it
+            body += [
+                "text = open(sys.argv[sys.argv.index('--report') + 1]).read()",
+                "print(text); print(text, file=sys.stderr)",
+            ]
+        body.append(f"sys.exit(6 if '--spec' in sys.argv else {code})")
+        path = self.root / "stub.py"
+        path.write_text("\n".join(body) + "\n", encoding="utf-8")
+        return path
+
+    def argv(self, report=None, stub=None, waive=False):
+        argv = ["gate", "--plan", str(self.plan)]
+        if report is not None:
+            argv += ["--report", str(report)]
+        if stub is not None:
+            argv += ["--stoprule-script", str(stub)]
+        return argv + (["--waive-plan-review"] if waive else [])
+
+
+@pytest.fixture()
+def genv(tmp_path):
+    return GateEnv(tmp_path)
+
+
+def run_gate(capsys, argv):
+    code = ur.main(argv)
+    return code, json.loads(capsys.readouterr().out)
+
+
+_KEYS = {
+    "ok", "status", "reason", "review", "spec12", "confirmed", "check_exit", "hint",
+    "waived",
+}  # fmt: skip
+
+
+def test_gate_accepts_a_passing_report(capsys, genv):
+    report = genv.write_report(body=f"finding {MARKER}\n")
+    code, out = run_gate(capsys, genv.argv(report, genv.stub(0)))
+    assert code == 0 and set(out) == _KEYS
+    assert out["ok"] is True and out["status"] == "ok" and out["waived"] is False
+    assert out["review"] == 2 and out["confirmed"] == 0 and out["check_exit"] == 0
+    assert out["spec12"] == genv.spec12 and out["hint"] is None
+    # the verifier ran as: <script> check --report <report>, and nothing else
+    assert json.loads(genv.log.read_text()) == ["check", "--report", str(report)]
+
+
+def _fail(n, confirmed=2):
+    return {"verdict": "FAIL", "review": f"{n}/3", "confirmed": confirmed}
+
+
+# (id, report: kwargs | None | "missing" | "dir", stub: exit code | "absent",
+#  plan present, expected status, expected reason, verifier runs)
+_REFUSALS = [
+    ("no-report", None, 0, True, "failed", "no-report", False),
+    ("unreadable", "missing", 0, True, "failed", "unreadable", False),
+    ("report-is-a-directory", "dir", 0, True, "failed", "unreadable", False),
+    ("no-sentinel", {"sentinel": False}, 0, True, "failed", "not-stoprule", False),
+    ("no-verdict-line", {"last": "the end"}, 0, True, "failed", "not-stoprule", False),
+    ("unknown-verdict", {"last": "verdict: MAYBE"}, 0, True, "failed", "not-stoprule", False),
+    ("over-cap-4", {"review": "4/3"}, 0, True, "failed", "over-cap", False),
+    ("over-cap-0", {"review": "0/3"}, 0, True, "failed", "over-cap", False),
+    ("over-cap-other-cap", {"review": "2/5"}, 0, True, "failed", "over-cap", False),
+    ("fail-review-1", _fail(1), 0, True, "blocked", "fail-review-1", False),
+    ("fail-review-2", _fail(2), 0, True, "blocked", "fail-review-2", False),
+    ("fail-review-3", _fail(3), 0, True, "blocked", "fail-review-3", False),
+    ("plan-changed", {"spec": "0" * 12}, 0, True, "failed", "plan-changed", False),
+    ("plan-unreadable", {}, 0, False, "failed", "plan-unreadable", False),
+    ("verifier-missing", {}, "absent", True, "failed", "verifier-missing", False),
+    ("verifier-exit-6", {}, 6, True, "failed", "tampered", True),
+    ("pass-with-a-blocker", {"confirmed": 1}, 0, True, "failed", "tampered", False),
+]  # fmt: skip
+
+
+@pytest.mark.parametrize("case", [c[0] for c in _REFUSALS])
+def test_gate_refusals(capsys, genv, case):
+    _, report, stub, plan_ok, status, reason, runs = next(
+        c for c in _REFUSALS if c[0] == case
+    )
+    if isinstance(report, dict):
+        arg = genv.write_report(body=f"finding {MARKER}\n", **report)
+    else:
+        arg = {None: None, "missing": genv.root / "nope.md", "dir": genv.root}[report]
+    if not plan_ok:
+        genv.plan.unlink()
+    stub_arg = genv.root / "no-such-stub.py" if stub == "absent" else genv.stub(stub)
+    code, out = run_gate(capsys, genv.argv(arg, stub_arg))
+    assert code == 2 and set(out) == _KEYS
+    assert (out["ok"], out["status"], out["reason"]) == (False, status, reason)
+    assert out["waived"] is False
+    assert genv.log.exists() is runs  # no verifier run when an earlier check refuses
+    assert MARKER not in json.dumps(out)
+
+
+def test_gate_refusal_table_is_complete():
+    assert {c[5] for c in _REFUSALS} >= {
+        "no-report", "unreadable", "not-stoprule", "over-cap", "plan-changed",
+        "tampered", "verifier-missing", "fail-review-1", "fail-review-2",
+        "fail-review-3", "plan-unreadable",
+    }  # fmt: skip
+
+
+def test_gate_fail_review_3_names_the_escalation_section(capsys, genv):
+    report = genv.write_report(body=f"finding {MARKER}\n", **_fail(3))
+    code, out = run_gate(capsys, genv.argv(report, genv.stub(0)))
+    assert code == 2 and out["reason"] == "fail-review-3"
+    assert "## Escalation to the user" in out["hint"] and str(report) in out["hint"]
+    assert (out["review"], out["confirmed"]) == (3, 2)
+    code, out = run_gate(capsys, genv.argv(genv.write_report(**_fail(1)), genv.stub(0)))
+    assert out["reason"] == "fail-review-1" and "Escalation" not in out["hint"]
+
+
+def test_gate_check_order(capsys, genv):
+    """Each case breaks two checks: the earlier one in the order must win."""
+    cases = [
+        ({"review": "4/3", "verdict": "FAIL"}, "over-cap"),
+        ({"verdict": "FAIL", "review": "2/3", "spec": "0" * 12}, "fail-review-2"),
+        ({"spec": "0" * 12}, "plan-changed"),  # also verifier-missing below
+        ({"sentinel": False, "last": "verdict: FAIL"}, "not-stoprule"),
+    ]
+    for kw, want in cases:
+        report = genv.write_report(**kw)
+        _, out = run_gate(capsys, genv.argv(report, genv.root / "absent.py"))
+        assert out["reason"] == want, kw
+    report = genv.write_report(confirmed=1)  # verifier-missing comes before tampered
+    _, out = run_gate(capsys, genv.argv(report, genv.root / "absent.py"))
+    assert out["reason"] == "verifier-missing"
+
+
+def test_gate_reads_the_last_sentinel(capsys, genv):
+    early = sentinel_line("1/3", genv.spec12, 0)
+    report = genv.write_report(review="4/3", body=early + "\n")
+    _, out = run_gate(capsys, genv.argv(report, genv.stub(0)))
+    assert out["reason"] == "over-cap"
+
+
+def test_gate_runs_the_verifier_without_spec_and_survives_an_edited_cited_file(
+    capsys, genv
+):
+    cited = genv.root / "cited.py"
+    cited.write_text("def f():\n    return 1\n", encoding="utf-8")
+    report = genv.write_report(body="evidence: cited.py line 1\n")
+    stub = genv.stub(0)
+    first = run_gate(capsys, genv.argv(report, stub))
+    assert json.loads(genv.log.read_text()) == ["check", "--report", str(report)]
+    genv.log.unlink()
+    cited.write_text("def f():\n    return 2  # edited after the review\n", encoding="utf-8")
+    again = run_gate(capsys, genv.argv(report, stub))  # re-run of a finished plan
+    assert first == again and first[0] == 0
+    assert "--spec" not in json.loads(genv.log.read_text())
+
+
+def test_gate_refuses_a_plan_edited_after_review(capsys, genv):
+    report = genv.write_report()
+    assert run_gate(capsys, genv.argv(report, genv.stub(0)))[0] == 0
+    genv.plan.write_text("# plan\nline two, edited\n", encoding="utf-8")
+    code, out = run_gate(capsys, genv.argv(report, genv.stub(0)))
+    assert code == 2 and (out["status"], out["reason"]) == ("failed", "plan-changed")
+    assert out["spec12"] == genv.spec12 and out["spec12"] != "0" * 12
+
+
+def test_gate_hashes_a_crlf_plan_like_the_verifier(capsys, genv):
+    genv.plan.write_bytes(b"# plan\r\nline two\r\n")
+    lf = hashlib.sha256(b"# plan\nline two\n").hexdigest()[:12]
+    assert ur.spec12(genv.plan) == lf == genv.spec12
+    report = genv.write_report()
+    assert run_gate(capsys, genv.argv(report, genv.stub(0)))[0] == 0
+
+
+@needs_stoprule
+def test_gate_hash_equals_the_verifiers_hash_for_a_crlf_plan(tmp_path):
+    sr = _load_stoprule()
+    plan = tmp_path / "crlf.md"
+    plan.write_bytes("# plan\r\nsome text é\r\nend\r\n".encode("utf-8"))
+    assert ur.spec12(plan) == sr.sha256_text(sr.read_text(plan))[:12]
+
+
+@needs_stoprule
+def test_gate_sentinel_pattern_matches_what_stoprule_writes(capsys, genv):
+    sr = _load_stoprule()
+    assert ur.SENTINEL_RE.pattern == sr.SENTINEL_RE.pattern
+    plan_text = genv.plan.read_text(encoding="utf-8")
+    begin = {
+        "k": "begin", "review": 2, "cap": 3, "spec_sha": sr.sha256_text(plan_text),
+        "rubric_sha": sr.sha256_text("rubric"),
+    }  # fmt: skip
+    vrec = {
+        "k": "verdict", "value": "PASS", "reason": "none", "pre_audit": "PASS",
+        "counts": {"confirmed": 0, "late": 0, "minor": 0, "unconfirmed": 0},
+        "brief": "PASS", "grader_model": "m", "ratchet": "off",
+    }  # fmt: skip
+    head = f"# Review\n\n{sr.FENCE_OPEN}\n{sr.dump(begin)}\n{sr.dump(vrec)}\n{sr.FENCE_CLOSE}\n\n"
+    text = head + sr.render_tail(sr.load_ledger(head), head)  # the verifier's own tail
+    fields = ur.last_sentinel(text)
+    assert fields["review"] == "2/3" and fields["confirmed"] == "0"
+    assert fields["spec"] == sr.sha256_text(plan_text)[:12] == genv.spec12
+    genv.report.write_text(text, encoding="utf-8")
+    code, out = run_gate(capsys, genv.argv(genv.report, genv.stub(0)))
+    assert code == 0 and out["review"] == 2 and out["spec12"] == genv.spec12
+
+
+def test_gate_has_no_option_that_skips_it_but_the_waiver(capsys):
+    with pytest.raises(SystemExit) as exc:
+        ur.main(["gate", "--help"])
+    assert exc.value.code == 0
+    options = set(re.findall(r"--[a-z][a-z-]*", capsys.readouterr().out)) - {"--help"}
+    assert options == {"--report", "--plan", "--stoprule-script", "--waive-plan-review"}
+
+
+def test_gate_missing_verifier_is_not_a_pass(capsys, genv):
+    report = genv.write_report()
+    code, out = run_gate(capsys, genv.argv(report, genv.root / "gone.py"))
+    assert code == 2 and out["ok"] is False and out["reason"] == "verifier-missing"
+
+
+def test_find_verifier_prefers_the_installed_copy_then_the_project_copy(tmp_path):
+    rel = ur.VERIFIER_REL
+    home, proj = tmp_path / "home", tmp_path / "proj"
+    for base in (home, proj):
+        (base / ".claude" / rel).parent.mkdir(parents=True)
+        (base / ".claude" / rel).write_text("# verifier\n", encoding="utf-8")
+    assert ur.find_verifier(None, home, proj) == home / ".claude" / rel
+    (home / ".claude" / rel).unlink()
+    assert ur.find_verifier(None, home, proj) == proj / ".claude" / rel
+    (proj / ".claude" / rel).unlink()
+    assert ur.find_verifier(None, home, proj) is None
+    own = tmp_path / "own.py"
+    own.write_text("# own\n", encoding="utf-8")
+    assert ur.find_verifier(own, home, proj) == own
+    assert ur.find_verifier(tmp_path / "none.py", home, proj) is None  # no fallback
+
+
+def test_gate_waiver_with_a_readable_plan_runs_no_verifier(capsys, genv):
+    code, out = run_gate(capsys, genv.argv(stub=genv.stub(0), waive=True))
+    assert code == 0 and set(out) == _KEYS
+    assert (out["ok"], out["waived"], out["status"]) == (True, True, "ok")
+    assert out["spec12"] == genv.spec12 and out["check_exit"] is None
+    assert not genv.log.exists()
+
+
+def test_gate_waiver_failures(capsys, genv):
+    report = genv.write_report()
+    code, out = run_gate(capsys, genv.argv(report, genv.stub(0), waive=True))
+    assert code == 2 and (out["status"], out["reason"]) == ("failed", "waiver-conflict")
+    assert out["waived"] is False and not genv.log.exists()
+    genv.plan.unlink()
+    code, out = run_gate(capsys, genv.argv(waive=True))
+    assert code == 2 and (out["status"], out["reason"]) == ("failed", "plan-unreadable")
+    assert out["waived"] is False
+    # the conflict is checked before the plan is read
+    _, out = run_gate(capsys, genv.argv(report, waive=True))
+    assert out["reason"] == "waiver-conflict"
+
+
+def test_gate_without_the_waiver_and_without_a_report_still_refuses(capsys, genv):
+    code, out = run_gate(capsys, genv.argv())
+    assert code == 2 and out["reason"] == "no-report" and out["waived"] is False
+
+
+def test_gate_output_never_carries_finding_text(capsys, genv):
+    body = f"| C1 | confirmed | {MARKER} |\n"
+    for kw in ({}, _fail(3), _fail(1)):
+        report = genv.write_report(body=body, **kw)
+        for echo, code in ((False, 0), (True, 6)):  # a verifier that prints the report
+            _, out = run_gate(capsys, genv.argv(report, genv.stub(code, echo)))
+            assert MARKER not in json.dumps(out)
+    # the real command line: stdout and stderr stay free of the text as well
+    report = genv.write_report(body=body)
+    done = subprocess.run(
+        [sys.executable, "-B", str(_SCRIPT), *genv.argv(report, genv.stub(6, True))],
+        capture_output=True,
+        text=True,
+    )
+    assert done.returncode == 2 and MARKER not in done.stdout + done.stderr
+
+
+def test_gate_command_line_form(genv):
+    cmd = [sys.executable, "-B", str(_SCRIPT)]
+    ok = subprocess.run(
+        [*cmd, *genv.argv(genv.write_report(), genv.stub(0))],
+        capture_output=True,
+        text=True,
+    )
+    assert ok.returncode == 0 and json.loads(ok.stdout)["ok"] is True
+    bad = subprocess.run(
+        [*cmd, *genv.argv(genv.write_report(**_fail(2)), genv.stub(0))],
+        capture_output=True,
+        text=True,
+    )
+    assert bad.returncode == 2 and json.loads(bad.stdout)["status"] == "blocked"
+
+
 # --- script hygiene --------------------------------------------------------------
 _ALLOWED_IMPORTS = {
     "__future__", "argparse", "copy", "json", "os", "pathlib", "sys",
@@ -442,7 +799,7 @@ def test_script_has_no_git_or_gh_call_and_no_write_verb_phrase():
 def test_script_docstring_lists_subcommands_and_the_run_form():
     doc = ast.get_docstring(ast.parse(_SCRIPT.read_text(encoding="utf-8")))
     assert 'uv run --no-project python "<skill base>/scripts/unattended_report.py"' in doc
-    for name in ("parse", "check-dir"):
+    for name in ("parse", "check-dir", "gate"):
         assert f"  {name} " in doc or f"  {name}\n" in doc
     assert "exit" in doc.lower()
 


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
