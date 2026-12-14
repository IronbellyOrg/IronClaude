0b5536250f47716282ac48601677b6ebf82f5ef0
Review one task for spec compliance.

Task brief: ## Task 1: Create unattended_report.py with the parse and check-dir subcommands

Create `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` (stdlib only, `argparse` subcommands, a module docstring that lists the subcommands, the exit codes and the run form `uv run --no-project python "<skill base>/scripts/unattended_report.py" <subcommand>`, as `scripts/archive_workspace.py` does), the new test file `tests/skills/test_implement_unattended_report.py`, and the plugin copy of the script. Requirements UI-01, UI-02, UI-03, UI-05, UI-29 (first two subcommands) and UI-30.

`parse -- "<raw $ARGUMENTS>"` prints one JSON object with the keys `unattended`, `report_dir`, `plan_review`, `plan_only`, `waive_plan_review`, `source`, `rest` and, on refusal, `refusal` (exact text) and `stop_code`, and exits 0 or 2. Tokenize with a scanner that remembers whether a token was quoted: `--unattended` counts only as a standalone unquoted token, and only in the option prefix (before the source starts) or after a single existing file path, as `--resume` is accepted today. Options that keep their current meaning (`--spec`, `--prd`, `--tasklist`, `--resume`, `--ledger`, `--skip-final-review`, `--commit-tasks`) are passed through in `rest`; `--commit-tasks` is not refused here because `SKILL.md` step 5b already refuses it under `--unattended`. Refusals: `--report-dir`, `--plan-review` or `--plan-only` without `--unattended` gives exactly `--report-dir, --plan-review and --plan-only need --unattended`; `--waive-plan-review` without `--unattended` gives exactly `--waive-plan-review needs --unattended` (OD-3, confirmed; C-1; this text is checked first when both kinds of flag appear without `--unattended`); `--waive-plan-review` together with `--plan-review` gives `stop_code` `E-PLAN-NOT-REVIEWED` with `reason=waiver-conflict` (status `failed`, nothing built; OD-3); no `--report-dir`, or the flag twice, gives exactly `unattended mode needs exactly one report directory: --report-dir <dir>, or this command's own directory output flag`; `--force` gives `E-NO-RULING`; the banned tokens `--type`, `--framework`, `--safe`, `--with-tests` and the prefix forms `--type=` and `--framework=` in the option prefix give `E-LEGACY`. `parse` scans the whole line before it returns, so an early refusal (`--force`, a banned flag) still reports the `report_dir` count, which is taken only among the option tokens the issue allows (the option prefix, or after a single existing file path); a line the scanner cannot finish (for example an unbalanced quote) exits 2 with a refusal text and a null `stop_code` and is chat-only (OD-4 items 4 and 5). `parse` does not classify the source (F4): it only counts and returns the option tokens and the raw source tokens in `source`, and looks at whether the first source token is an existing file only to place `--unattended`; `E-SOURCE-MISSING` (a missing path or a directory) and the `E-NO-SOURCE` cases of an empty invocation, two paths and a `.claude/` path come from `SKILL.md` Wave 0 step 3 unchanged, so a missing path stays `E-SOURCE-MISSING` and a stale managed `to-do/<id>/<id>.md` path still resolves to `done/` for a re-run of finished work (UI-27, UI-05); only the inline-prompt case is not step 3's: step 3 would accept leftover text as an inline prompt, so under `--unattended` the Task 7 reference replaces that bullet and stops with `E-NO-SOURCE`, and `parse` does not refuse it (N1). Without `--unattended` the output has `unattended: false` and nothing else changes.

`check-dir --report-dir <d> [--root <d>] [--ledger-dir <d>] [--package <d>] [--source <f>]` prints `OK` or one refusal line and exits 0 or 2. It refuses a directory that is: inside `.git/` or `.codegraph/`; under a `skills/`, `agents/` or `commands/` folder of a `.claude/` folder; outside `<checkout>/.dev/` by realpath; containing `..` or any symlink component; inside `.dev/implement/` or `.dev/tasks/`; an ancestor of at any depth (MF-4), or equal to, the given ledger directory, package or source file; already holding a `return-contract.yaml`; or neither existing-and-writable nor creatable. It accepts `.dev/stories/1/impl-1/`. The directory is used exactly as passed. `--root` is the checkout root and defaults to the working directory, as in `archive_workspace.py`; no git command finds it (MF-5).

Acceptance criteria:
T1.AC1: `uv run pytest tests/skills/test_implement_unattended_report.py -q` passes with a table-driven `parse` test covering: flags first with a path; the flag after one existing file; `--unattended` inside quotes ignored; each of the three flags without `--unattended`; a duplicate and a missing `--report-dir` (exact WC-4 text); a missing path and an inline prompt under `--unattended`, for which `parse` returns the raw source tokens and no refusal (F4); `--force`, and `--force` followed by one `--report-dir`, which still reports `report_dir` (OD-4); an unbalanced quote (exit 2, null `stop_code`; OD-4); each banned legacy token and both prefix forms; and the waiver flag alone, with and without `--unattended`, and with `--plan-review` (exact texts and `waiver-conflict`; OD-3).
T1.AC2: The same file has one `check-dir` case per refusal listed above and one accepting case, each in a `tmp_path` git repository, including a symlinked path component and a directory that already holds `return-contract.yaml`, plus one nested-containment refusal case (MF-4): report directory `.dev/stories/` for a source at `.dev/stories/1/plan.md`.
T1.AC3: (MF-5) A `check-dir` test runs from a linked-worktree layout (a `.git` file, not a directory) with `--root` given, and gives the same accept and refuse results as in a normal clone.
T1.AC4: The script contains no `git` or `gh` call and no write verb phrase, and imports only the standard library (a test checks the script's import lines against an allowlist).
T1.AC5: `plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` is byte-identical to the source script (`cmp` exits 0).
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
Start sha: 0b5536250f47716282ac48601677b6ebf82f5ef0
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
new file mode 100644
index 000000000..8675c39bd
--- /dev/null
+++ b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
@@ -0,0 +1,301 @@
+#!/usr/bin/env python3
+"""Helper for the unattended mode of /sc:implement (stdlib only).
+
+Run form (``<skill base>`` is the directory the loaded skill announces):
+
+  uv run --no-project python "<skill base>/scripts/unattended_report.py" <subcommand>
+
+Subcommands (stdout and exit codes):
+
+  parse -- "<raw $ARGUMENTS>"
+      Scan the raw argument line once and print ONE JSON object with the keys
+      ``unattended``, ``report_dir`` (the directory when the flag appears exactly
+      once, else null), ``report_dir_count``, ``plan_review``, ``plan_only``,
+      ``waive_plan_review``, ``source`` (the raw source tokens, not classified)
+      and ``rest`` (the pass-through option tokens). On a refusal the object also
+      has ``refusal`` (the exact text), ``stop_code`` (an E-* code, or null for a
+      chat-only refusal) and ``reason`` (or null). Exit 0, or 2 on a refusal.
+  check-dir --report-dir <d> [--root <d>] [--ledger-dir <d>] [--package <d>] [--source <f>]
+      Print ``OK`` (exit 0) or one refusal line (exit 2): the report directory
+      must be usable (see ``check_dir``). ``--root`` is the checkout root and
+      defaults to the working directory; nothing else finds it.
+
+This script never runs a program, reads no environment value and writes nothing.
+"""
+
+from __future__ import annotations
+
+import argparse
+import copy
+import json
+import os
+import sys
+from pathlib import Path
+
+WC4_TEXT = (
+    "unattended mode needs exactly one report directory: --report-dir <dir>, "
+    "or this command's own directory output flag"
+)
+FLAGS_TEXT = "--report-dir, --plan-review and --plan-only need --unattended"
+WAIVE_TEXT = "--waive-plan-review needs --unattended"
+LEGACY_TEXT = "Removed flags: --type/--framework/--safe/--with-tests. Pass a spec path."
+NO_RULING_TEXT = (
+    "--force is refused: the protocol never continues past a non-compliant "
+    "verdict without a recorded Ruling"
+)
+WAIVER_CONFLICT_TEXT = (
+    "--waive-plan-review and --plan-review cannot be given together"
+)
+DUP_REVIEW_TEXT = "--plan-review may be given only once"
+
+BANNED = ("--type", "--framework", "--safe", "--with-tests")
+BANNED_PREFIXES = ("--type=", "--framework=")
+VALUE_OPTS = ("--spec", "--prd", "--tasklist", "--ledger")
+FLAG_OPTS = ("--resume", "--skip-final-review", "--commit-tasks")
+
+
+# --- parse -----------------------------------------------------------------------
+def tokenize(line: str) -> list[tuple[str, bool]]:
+    """Split on whitespace; a token that starts with a quote runs to the matching
+    quote and is marked quoted. A quote inside a word is literal (an apostrophe in
+    prose). Raises ValueError when a quote at a token start never closes."""
+    toks: list[tuple[str, bool]] = []
+    i, n = 0, len(line)
+    while i < n:
+        if line[i].isspace():
+            i += 1
+            continue
+        buf: list[str] = []
+        quoted = False
+        if line[i] in "\"'":
+            end = line.find(line[i], i + 1)
+            if end < 0:
+                raise ValueError("unbalanced quote")
+            buf.append(line[i + 1 : end])
+            quoted = True
+            i = end + 1
+        while i < n and not line[i].isspace():
+            buf.append(line[i])
+            i += 1
+        toks.append(("".join(buf), quoted))
+    return toks
+
+
+def _is_opt(tok: tuple[str, bool]) -> bool:
+    return not tok[1] and tok[0].startswith("--")
+
+
+def _new_state() -> dict:
+    return {
+        "unattended": False,
+        "plan_only": False,
+        "waive": False,
+        "report_dirs": [],
+        "plan_reviews": [],
+        "stop": None,  # first (code, text, reason) in walk order
+        "rest": [],
+    }
+
+
+def _value(toks, i):
+    """The value token after option i, or None when there is none."""
+    if i + 1 < len(toks) and not _is_opt(toks[i + 1]):
+        return toks[i + 1][0]
+    return None
+
+
+def _consume(toks, i, st, tail: bool) -> int:
+    """Apply the option at toks[i]; return the next index, or -1 when it is not an
+    option the tail may hold (the tail accepts only the known options)."""
+    text = toks[i][0]
+    if text == "--unattended":
+        st["unattended"] = True
+        return i + 1
+    if text == "--plan-only":
+        st["plan_only"] = True
+        return i + 1
+    if text == "--waive-plan-review":
+        st["waive"] = True
+        return i + 1
+    if text in ("--report-dir", "--plan-review"):
+        val = _value(toks, i)
+        st["report_dirs" if text == "--report-dir" else "plan_reviews"].append(val)
+        return i + (1 if val is None else 2)
+    if text == "--force":
+        if st["stop"] is None:
+            st["stop"] = ("E-NO-RULING", NO_RULING_TEXT, None)
+        return i + 1
+    if text in FLAG_OPTS:
+        st["rest"].append(text)
+        return i + 1
+    if text in VALUE_OPTS:
+        val = _value(toks, i)
+        st["rest"] += [text] if val is None else [text, val]
+        return i + (1 if val is None else 2)
+    if not tail and (text in BANNED or text.startswith(BANNED_PREFIXES)):
+        if st["stop"] is None:
+            st["stop"] = ("E-LEGACY", LEGACY_TEXT, None)
+        return i + 1
+    if tail:
+        return -1
+    st["rest"].append(text)  # unknown option in the prefix: pass it through
+    return i + 1
+
+
+def parse_line(raw: str) -> tuple[dict, int]:
+    out: dict = {
+        "unattended": False,
+        "report_dir": None,
+        "report_dir_count": 0,
+        "plan_review": None,
+        "plan_only": False,
+        "waive_plan_review": False,
+        "source": [],
+        "rest": [],
+    }
+
+    def refuse(text, code=None, reason=None):
+        out.update(refusal=text, stop_code=code, reason=reason)
+        return out, 2
+
+    try:
+        toks = tokenize(raw)
+    except ValueError as exc:
+        return refuse(f"cannot read the argument line: {exc}")
+    st = _new_state()
+    i = 0
+    while i < len(toks) and _is_opt(toks[i]):
+        i = _consume(toks, i, st, tail=False)
+    source = toks[i:]
+    # After a single existing file the rest may be options, as --resume is today;
+    # one stray word makes the whole remainder text and none of it counts.
+    if source and os.path.isfile(source[0][0]):
+        trial = copy.deepcopy(st)
+        j = 1
+        while j < len(source) and _is_opt(source[j]):
+            j = _consume(source, j, trial, tail=True)
+            if j < 0:
+                break
+        if j == len(source):
+            st, source = trial, source[:1]
+    dirs, reviews = st["report_dirs"], st["plan_reviews"]
+    out.update(
+        unattended=st["unattended"],
+        report_dir=dirs[0] if len(dirs) == 1 else None,
+        report_dir_count=len(dirs),
+        plan_review=reviews[0] if len(reviews) == 1 else None,
+        plan_only=st["plan_only"],
+        waive_plan_review=st["waive"],
+        source=[t[0] for t in source],
+        rest=st["rest"],
+    )
+    if not st["unattended"]:
+        if st["waive"]:
+            return refuse(WAIVE_TEXT)
+        if dirs or reviews or st["plan_only"]:
+            return refuse(FLAGS_TEXT)
+        return out, 0
+    if st["stop"] is not None:
+        code, text, reason = st["stop"]
+        return refuse(text, code, reason)
+    if st["waive"] and reviews:
+        return refuse(
+            WAIVER_CONFLICT_TEXT, "E-PLAN-NOT-REVIEWED", "waiver-conflict"
+        )
+    if len(dirs) != 1 or dirs[0] is None:
+        return refuse(WC4_TEXT)
+    if len(reviews) > 1:
+        return refuse(DUP_REVIEW_TEXT)
+    return out, 0
+
+
+# --- check-dir -------------------------------------------------------------------
+def _rel_to(path: Path, base: Path):
+    try:
+        return path.relative_to(base)
+    except ValueError:
+        return None
+
+
+def check_dir(report_dir, root=None, ledger_dir=None, package=None, source=None):
+    """Return None when the report directory is usable, else the reason it is not."""
+    raw = str(report_dir)
+    if not raw.strip():
+        return "the directory name is empty"
+    if ".." in Path(raw).parts:
+        return "the path contains .."
+    root_abs = Path(os.path.abspath(root if root else "."))
+    root_real = Path(os.path.realpath(root_abs))
+    abs_dir = Path(os.path.abspath(raw))
+    base = root_abs
+    rel = _rel_to(abs_dir, root_abs)
+    if rel is None:
+        base, rel = root_real, _rel_to(abs_dir, root_real)
+    if rel is None:
+        return "it is outside <checkout>/.dev/"
+    parts = rel.parts
+    if any(p in (".git", ".codegraph") for p in parts):
+        return "it is inside .git/ or .codegraph/"
+    for a, b in zip(parts, parts[1:]):
+        if a == ".claude" and b in ("skills", "agents", "commands"):
+            return "it is under a skills/, agents/ or commands/ folder of a .claude/ folder"
+    if len(parts) < 2 or parts[0] != ".dev":
+        return "it is outside <checkout>/.dev/"
+    if parts[1] in ("implement", "tasks"):
+        return "it is inside .dev/implement/ or .dev/tasks/"
+    cur = base
+    for p in parts:
+        cur = cur / p
+        if os.path.islink(cur):
+            return f"a path component is a symlink: {cur}"
+    dir_real = Path(os.path.realpath(abs_dir))
+    if _rel_to(dir_real, root_real / ".dev") is None or dir_real == root_real / ".dev":
+        return "its real path is outside <checkout>/.dev/"
+    for label, other in (
+        ("ledger directory", ledger_dir),
+        ("package", package),
+        ("source file", source),
+    ):
+        if other is not None and Path(os.path.realpath(other)).is_relative_to(dir_real):
+            return f"it contains, or is, the {label}: {other}"
+    if os.path.lexists(abs_dir / "return-contract.yaml"):
+        return "it already holds a return-contract.yaml"
+    if os.path.lexists(abs_dir):
+        usable = os.path.isdir(abs_dir) and os.access(abs_dir, os.W_OK | os.X_OK)
+    else:
+        near = abs_dir.parent
+        while not os.path.lexists(near):
+            near = near.parent
+        usable = os.path.isdir(near) and os.access(near, os.W_OK | os.X_OK)
+    if not usable:
+        return "it is neither an existing writable directory nor creatable"
+    return None
+
+
+# --- command line ----------------------------------------------------------------
+def main(argv=None) -> int:
+    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
+    sub = ap.add_subparsers(dest="cmd", required=True)
+    p = sub.add_parser("parse", help="scan the raw argument line (put it after --)")
+    p.add_argument("raw", nargs="*")
+    c = sub.add_parser("check-dir", help="check the report directory")
+    c.add_argument("--report-dir", required=True)
+    c.add_argument("--root", default=None, help="checkout root (default: cwd)")
+    c.add_argument("--ledger-dir")
+    c.add_argument("--package")
+    c.add_argument("--source")
+    a = ap.parse_args(argv)
+    if a.cmd == "parse":
+        out, code = parse_line(" ".join(a.raw))
+        print(json.dumps(out))
+        return code
+    reason = check_dir(a.report_dir, a.root, a.ledger_dir, a.package, a.source)
+    if reason is None:
+        print("OK")
+        return 0
+    print(f"unusable report directory: {reason}")
+    return 2
+
+
+if __name__ == "__main__":
+    sys.exit(main())

diff --git a/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py b/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
new file mode 100644
index 000000000..8675c39bd
--- /dev/null
+++ b/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
@@ -0,0 +1,301 @@
+#!/usr/bin/env python3
+"""Helper for the unattended mode of /sc:implement (stdlib only).
+
+Run form (``<skill base>`` is the directory the loaded skill announces):
+
+  uv run --no-project python "<skill base>/scripts/unattended_report.py" <subcommand>
+
+Subcommands (stdout and exit codes):
+
+  parse -- "<raw $ARGUMENTS>"
+      Scan the raw argument line once and print ONE JSON object with the keys
+      ``unattended``, ``report_dir`` (the directory when the flag appears exactly
+      once, else null), ``report_dir_count``, ``plan_review``, ``plan_only``,
+      ``waive_plan_review``, ``source`` (the raw source tokens, not classified)
+      and ``rest`` (the pass-through option tokens). On a refusal the object also
+      has ``refusal`` (the exact text), ``stop_code`` (an E-* code, or null for a
+      chat-only refusal) and ``reason`` (or null). Exit 0, or 2 on a refusal.
+  check-dir --report-dir <d> [--root <d>] [--ledger-dir <d>] [--package <d>] [--source <f>]
+      Print ``OK`` (exit 0) or one refusal line (exit 2): the report directory
+      must be usable (see ``check_dir``). ``--root`` is the checkout root and
+      defaults to the working directory; nothing else finds it.
+
+This script never runs a program, reads no environment value and writes nothing.
+"""
+
+from __future__ import annotations
+
+import argparse
+import copy
+import json
+import os
+import sys
+from pathlib import Path
+
+WC4_TEXT = (
+    "unattended mode needs exactly one report directory: --report-dir <dir>, "
+    "or this command's own directory output flag"
+)
+FLAGS_TEXT = "--report-dir, --plan-review and --plan-only need --unattended"
+WAIVE_TEXT = "--waive-plan-review needs --unattended"
+LEGACY_TEXT = "Removed flags: --type/--framework/--safe/--with-tests. Pass a spec path."
+NO_RULING_TEXT = (
+    "--force is refused: the protocol never continues past a non-compliant "
+    "verdict without a recorded Ruling"
+)
+WAIVER_CONFLICT_TEXT = (
+    "--waive-plan-review and --plan-review cannot be given together"
+)
+DUP_REVIEW_TEXT = "--plan-review may be given only once"
+
+BANNED = ("--type", "--framework", "--safe", "--with-tests")
+BANNED_PREFIXES = ("--type=", "--framework=")
+VALUE_OPTS = ("--spec", "--prd", "--tasklist", "--ledger")
+FLAG_OPTS = ("--resume", "--skip-final-review", "--commit-tasks")
+
+
+# --- parse -----------------------------------------------------------------------
+def tokenize(line: str) -> list[tuple[str, bool]]:
+    """Split on whitespace; a token that starts with a quote runs to the matching
+    quote and is marked quoted. A quote inside a word is literal (an apostrophe in
+    prose). Raises ValueError when a quote at a token start never closes."""
+    toks: list[tuple[str, bool]] = []
+    i, n = 0, len(line)
+    while i < n:
+        if line[i].isspace():
+            i += 1
+            continue
+        buf: list[str] = []
+        quoted = False
+        if line[i] in "\"'":
+            end = line.find(line[i], i + 1)
+            if end < 0:
+                raise ValueError("unbalanced quote")
+            buf.append(line[i + 1 : end])
+            quoted = True
+            i = end + 1
+        while i < n and not line[i].isspace():
+            buf.append(line[i])
+            i += 1
+        toks.append(("".join(buf), quoted))
+    return toks
+
+
+def _is_opt(tok: tuple[str, bool]) -> bool:
+    return not tok[1] and tok[0].startswith("--")
+
+
+def _new_state() -> dict:
+    return {
+        "unattended": False,
+        "plan_only": False,
+        "waive": False,
+        "report_dirs": [],
+        "plan_reviews": [],
+        "stop": None,  # first (code, text, reason) in walk order
+        "rest": [],
+    }
+
+
+def _value(toks, i):
+    """The value token after option i, or None when there is none."""
+    if i + 1 < len(toks) and not _is_opt(toks[i + 1]):
+        return toks[i + 1][0]
+    return None
+
+
+def _consume(toks, i, st, tail: bool) -> int:
+    """Apply the option at toks[i]; return the next index, or -1 when it is not an
+    option the tail may hold (the tail accepts only the known options)."""
+    text = toks[i][0]
+    if text == "--unattended":
+        st["unattended"] = True
+        return i + 1
+    if text == "--plan-only":
+        st["plan_only"] = True
+        return i + 1
+    if text == "--waive-plan-review":
+        st["waive"] = True
+        return i + 1
+    if text in ("--report-dir", "--plan-review"):
+        val = _value(toks, i)
+        st["report_dirs" if text == "--report-dir" else "plan_reviews"].append(val)
+        return i + (1 if val is None else 2)
+    if text == "--force":
+        if st["stop"] is None:
+            st["stop"] = ("E-NO-RULING", NO_RULING_TEXT, None)
+        return i + 1
+    if text in FLAG_OPTS:
+        st["rest"].append(text)
+        return i + 1
+    if text in VALUE_OPTS:
+        val = _value(toks, i)
+        st["rest"] += [text] if val is None else [text, val]
+        return i + (1 if val is None else 2)
+    if not tail and (text in BANNED or text.startswith(BANNED_PREFIXES)):
+        if st["stop"] is None:
+            st["stop"] = ("E-LEGACY", LEGACY_TEXT, None)
+        return i + 1
+    if tail:
+        return -1
+    st["rest"].append(text)  # unknown option in the prefix: pass it through
+    return i + 1
+
+
+def parse_line(raw: str) -> tuple[dict, int]:
+    out: dict = {
+        "unattended": False,
+        "report_dir": None,
+        "report_dir_count": 0,
+        "plan_review": None,
+        "plan_only": False,
+        "waive_plan_review": False,
+        "source": [],
+        "rest": [],
+    }
+
+    def refuse(text, code=None, reason=None):
+        out.update(refusal=text, stop_code=code, reason=reason)
+        return out, 2
+
+    try:
+        toks = tokenize(raw)
+    except ValueError as exc:
+        return refuse(f"cannot read the argument line: {exc}")
+    st = _new_state()
+    i = 0
+    while i < len(toks) and _is_opt(toks[i]):
+        i = _consume(toks, i, st, tail=False)
+    source = toks[i:]
+    # After a single existing file the rest may be options, as --resume is today;
+    # one stray word makes the whole remainder text and none of it counts.
+    if source and os.path.isfile(source[0][0]):
+        trial = copy.deepcopy(st)
+        j = 1
+        while j < len(source) and _is_opt(source[j]):
+            j = _consume(source, j, trial, tail=True)
+            if j < 0:
+                break
+        if j == len(source):
+            st, source = trial, source[:1]
+    dirs, reviews = st["report_dirs"], st["plan_reviews"]
+    out.update(
+        unattended=st["unattended"],
+        report_dir=dirs[0] if len(dirs) == 1 else None,
+        report_dir_count=len(dirs),
+        plan_review=reviews[0] if len(reviews) == 1 else None,
+        plan_only=st["plan_only"],
+        waive_plan_review=st["waive"],
+        source=[t[0] for t in source],
+        rest=st["rest"],
+    )
+    if not st["unattended"]:
+        if st["waive"]:
+            return refuse(WAIVE_TEXT)
+        if dirs or reviews or st["plan_only"]:
+            return refuse(FLAGS_TEXT)
+        return out, 0
+    if st["stop"] is not None:
+        code, text, reason = st["stop"]
+        return refuse(text, code, reason)
+    if st["waive"] and reviews:
+        return refuse(
+            WAIVER_CONFLICT_TEXT, "E-PLAN-NOT-REVIEWED", "waiver-conflict"
+        )
+    if len(dirs) != 1 or dirs[0] is None:
+        return refuse(WC4_TEXT)
+    if len(reviews) > 1:
+        return refuse(DUP_REVIEW_TEXT)
+    return out, 0
+
+
+# --- check-dir -------------------------------------------------------------------
+def _rel_to(path: Path, base: Path):
+    try:
+        return path.relative_to(base)
+    except ValueError:
+        return None
+
+
+def check_dir(report_dir, root=None, ledger_dir=None, package=None, source=None):
+    """Return None when the report directory is usable, else the reason it is not."""
+    raw = str(report_dir)
+    if not raw.strip():
+        return "the directory name is empty"
+    if ".." in Path(raw).parts:
+        return "the path contains .."
+    root_abs = Path(os.path.abspath(root if root else "."))
+    root_real = Path(os.path.realpath(root_abs))
+    abs_dir = Path(os.path.abspath(raw))
+    base = root_abs
+    rel = _rel_to(abs_dir, root_abs)
+    if rel is None:
+        base, rel = root_real, _rel_to(abs_dir, root_real)
+    if rel is None:
+        return "it is outside <checkout>/.dev/"
+    parts = rel.parts
+    if any(p in (".git", ".codegraph") for p in parts):
+        return "it is inside .git/ or .codegraph/"
+    for a, b in zip(parts, parts[1:]):
+        if a == ".claude" and b in ("skills", "agents", "commands"):
+            return "it is under a skills/, agents/ or commands/ folder of a .claude/ folder"
+    if len(parts) < 2 or parts[0] != ".dev":
+        return "it is outside <checkout>/.dev/"
+    if parts[1] in ("implement", "tasks"):
+        return "it is inside .dev/implement/ or .dev/tasks/"
+    cur = base
+    for p in parts:
+        cur = cur / p
+        if os.path.islink(cur):
+            return f"a path component is a symlink: {cur}"
+    dir_real = Path(os.path.realpath(abs_dir))
+    if _rel_to(dir_real, root_real / ".dev") is None or dir_real == root_real / ".dev":
+        return "its real path is outside <checkout>/.dev/"
+    for label, other in (
+        ("ledger directory", ledger_dir),
+        ("package", package),
+        ("source file", source),
+    ):
+        if other is not None and Path(os.path.realpath(other)).is_relative_to(dir_real):
+            return f"it contains, or is, the {label}: {other}"
+    if os.path.lexists(abs_dir / "return-contract.yaml"):
+        return "it already holds a return-contract.yaml"
+    if os.path.lexists(abs_dir):
+        usable = os.path.isdir(abs_dir) and os.access(abs_dir, os.W_OK | os.X_OK)
+    else:
+        near = abs_dir.parent
+        while not os.path.lexists(near):
+            near = near.parent
+        usable = os.path.isdir(near) and os.access(near, os.W_OK | os.X_OK)
+    if not usable:
+        return "it is neither an existing writable directory nor creatable"
+    return None
+
+
+# --- command line ----------------------------------------------------------------
+def main(argv=None) -> int:
+    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
+    sub = ap.add_subparsers(dest="cmd", required=True)
+    p = sub.add_parser("parse", help="scan the raw argument line (put it after --)")
+    p.add_argument("raw", nargs="*")
+    c = sub.add_parser("check-dir", help="check the report directory")
+    c.add_argument("--report-dir", required=True)
+    c.add_argument("--root", default=None, help="checkout root (default: cwd)")
+    c.add_argument("--ledger-dir")
+    c.add_argument("--package")
+    c.add_argument("--source")
+    a = ap.parse_args(argv)
+    if a.cmd == "parse":
+        out, code = parse_line(" ".join(a.raw))
+        print(json.dumps(out))
+        return code
+    reason = check_dir(a.report_dir, a.root, a.ledger_dir, a.package, a.source)
+    if reason is None:
+        print("OK")
+        return 0
+    print(f"unusable report directory: {reason}")
+    return 2
+
+
+if __name__ == "__main__":
+    sys.exit(main())

diff --git a/tests/skills/test_implement_unattended_report.py b/tests/skills/test_implement_unattended_report.py
new file mode 100644
index 000000000..6accd1656
--- /dev/null
+++ b/tests/skills/test_implement_unattended_report.py
@@ -0,0 +1,451 @@
+"""Tests for scripts/unattended_report.py, the helper of /sc:implement --unattended.
+
+This file covers the first two subcommands: ``parse`` (the executable argument grammar)
+and ``check-dir`` (the report-directory check), plus the script's own hygiene (stdlib
+imports only, no git or gh call, byte-identical plugin copy).
+"""
+
+from __future__ import annotations
+
+import ast
+import importlib.util
+import json
+import os
+import re
+import subprocess
+import sys
+from pathlib import Path
+
+import pytest
+
+_REPO = Path(__file__).resolve().parents[2]
+_REL = "skills/sc-implement-protocol/scripts/unattended_report.py"
+_SCRIPT = _REPO / "src/superclaude" / _REL
+_PLUGIN = _REPO / "plugins/superclaude" / _REL
+
+_spec = importlib.util.spec_from_file_location("unattended_report_t", _SCRIPT)
+ur = importlib.util.module_from_spec(_spec)
+_spec.loader.exec_module(ur)
+
+WC4 = (
+    "unattended mode needs exactly one report directory: --report-dir <dir>, "
+    "or this command's own directory output flag"
+)
+FLAGS = "--report-dir, --plan-review and --plan-only need --unattended"
+WAIVE = "--waive-plan-review needs --unattended"
+
+
+def run_parse(capsys, raw: str):
+    code = ur.main(["parse", "--", raw])
+    return code, json.loads(capsys.readouterr().out)
+
+
+@pytest.fixture()
+def plan(tmp_path, monkeypatch):
+    """An existing plan file; the working directory is its folder."""
+    p = tmp_path / "plan.md"
+    p.write_text("# plan\n", encoding="utf-8")
+    monkeypatch.chdir(tmp_path)
+    return str(p)
+
+
+# --- parse -----------------------------------------------------------------------
+def test_flags_first_with_a_path(capsys, plan):
+    code, out = run_parse(
+        capsys, f"--unattended --report-dir .dev/r --plan-review rep.md {plan}"
+    )
+    assert code == 0 and "refusal" not in out
+    assert out["unattended"] is True
+    assert out["report_dir"] == ".dev/r" and out["report_dir_count"] == 1
+    assert out["plan_review"] == "rep.md"
+    assert out["plan_only"] is False and out["waive_plan_review"] is False
+    assert out["source"] == [plan] and out["rest"] == []
+
+
+def test_flag_after_one_existing_file(capsys, plan):
+    code, out = run_parse(
+        capsys, f"{plan} --unattended --resume --report-dir .dev/r --plan-review r.md"
+    )
+    assert code == 0
+    assert out["unattended"] is True and out["report_dir"] == ".dev/r"
+    assert out["source"] == [plan] and out["rest"] == ["--resume"]
+
+
+def test_flag_after_text_or_missing_file_does_not_count(capsys, plan):
+    for raw in (
+        "fix the bug --unattended",
+        "nofile.md --unattended",
+        f"{plan} extra --unattended",
+        f"{plan} --unattended extra",
+    ):
+        code, out = run_parse(capsys, raw)
+        assert code == 0 and out["unattended"] is False, raw
+
+
+def test_unattended_inside_quotes_is_ignored(capsys, plan):
+    for raw in (
+        f'"--unattended" {plan}',
+        f"'--unattended' {plan}",
+        f'fix "--unattended" thing',
+        f'"run with --unattended now" {plan}',
+    ):
+        code, out = run_parse(capsys, raw)
+        assert code == 0 and out["unattended"] is False and "refusal" not in out, raw
+    # an ignored quoted switch leaves --report-dir without a switch: refused
+    code, out = run_parse(capsys, f'--report-dir d "--unattended" {plan}')
+    assert code == 2 and out["refusal"] == FLAGS and out["stop_code"] is None
+
+
+@pytest.mark.parametrize(
+    "flag", ["--report-dir .dev/r", "--plan-review rep.md", "--plan-only"]
+)
+def test_three_flags_without_unattended_are_refused(capsys, plan, flag):
+    for raw in (f"{flag} {plan}", f"{plan} {flag}"):
+        code, out = run_parse(capsys, raw)
+        assert code == 2, raw
+        assert out["refusal"] == FLAGS and out["stop_code"] is None
+        assert out["unattended"] is False
+
+
+def test_report_dir_duplicate_and_missing_use_the_exact_wc4_text(capsys, plan):
+    for raw in (
+        f"--unattended {plan}",
+        f"--unattended --report-dir a --report-dir b {plan}",
+        f"--unattended --report-dir --plan-only {plan}",  # a flag is not a value
+    ):
+        code, out = run_parse(capsys, raw)
+        assert code == 2 and out["refusal"] == WC4 and out["stop_code"] is None, raw
+    code, out = run_parse(capsys, f"--unattended {plan} --report-dir a --report-dir b")
+    assert code == 2 and out["refusal"] == WC4 and out["report_dir_count"] == 2
+
+
+def test_missing_path_and_inline_prompt_are_not_classified_by_parse(capsys, plan):
+    code, out = run_parse(capsys, "--unattended --report-dir .dev/r nofile.md")
+    assert code == 0 and "refusal" not in out and out["source"] == ["nofile.md"]
+    code, out = run_parse(capsys, "--unattended --report-dir .dev/r fix the bug")
+    assert code == 0 and "refusal" not in out
+    assert out["source"] == ["fix", "the", "bug"]
+    code, out = run_parse(capsys, "--unattended --report-dir .dev/r a b.md")
+    assert code == 0 and out["source"] == ["a", "b.md"]
+    code, out = run_parse(capsys, "--unattended --report-dir .dev/r")
+    assert code == 0 and out["source"] == []
+
+
+def test_force_is_e_no_ruling_and_still_reports_the_report_dir(capsys, plan):
+    code, out = run_parse(capsys, f"--unattended --force --report-dir .dev/r {plan}")
+    assert code == 2 and out["stop_code"] == "E-NO-RULING"
+    assert out["report_dir"] == ".dev/r" and out["report_dir_count"] == 1
+    code, out = run_parse(capsys, f"--unattended --report-dir .dev/r --force {plan}")
+    assert out["stop_code"] == "E-NO-RULING" and out["report_dir"] == ".dev/r"
+    code, out = run_parse(capsys, f"--unattended --force {plan}")
+    assert code == 2 and out["stop_code"] == "E-NO-RULING"
+    assert out["report_dir"] is None and out["report_dir_count"] == 0
+    # attended: parse leaves --force to the protocol's own step
+    code, out = run_parse(capsys, f"--force {plan}")
+    assert code == 0 and out["unattended"] is False and "refusal" not in out
+
+
+def test_unbalanced_quote_is_a_chat_only_refusal(capsys, plan):
+    code, out = run_parse(capsys, '--unattended --report-dir "d plan.md')
+    assert code == 2 and out["stop_code"] is None
+    assert "unbalanced quote" in out["refusal"]
+    # an apostrophe inside a word is prose, not a quote
+    code, out = run_parse(capsys, "fix the user's bug")
+    assert code == 0 and out["source"] == ["fix", "the", "user's", "bug"]
+
+
+@pytest.mark.parametrize(
+    "token",
+    ["--type", "--framework", "--safe", "--with-tests", "--type=x", "--framework=y"],
+)
+def test_banned_legacy_tokens_in_the_option_prefix(capsys, plan, token):
+    arg = token if "=" in token else f"{token} x"
+    code, out = run_parse(capsys, f"--unattended --report-dir .dev/r {arg} {plan}")
+    assert code == 2 and out["stop_code"] == "E-LEGACY"
+    assert out["refusal"].startswith("Removed flags:")
+    assert out["report_dir"] == ".dev/r"
+    # after the source starts a banned token is prompt text
+    code, out = run_parse(capsys, f"--unattended --report-dir .dev/r {plan} {arg}")
+    assert code == 0 and "refusal" not in out and out["unattended"] is True
+    code, out = run_parse(capsys, f"document the {token} migration")
+    assert code == 0 and "refusal" not in out
+    # without the switch the protocol's own E-LEGACY step handles it
+    code, out = run_parse(capsys, f"{token} x {plan}")
+    assert code == 0 and "refusal" not in out and out["unattended"] is False
+
+
+def test_pass_through_options_keep_their_meaning(capsys, plan):
+    code, out = run_parse(
+        capsys,
+        "--unattended --report-dir .dev/r --commit-tasks --skip-final-review "
+        f"--ledger .dev/implement/x/progress.md --spec {plan}",
+    )
+    assert code == 0 and "refusal" not in out
+    assert out["rest"] == [
+        "--commit-tasks",
+        "--skip-final-review",
+        "--ledger",
+        ".dev/implement/x/progress.md",
+        "--spec",
+        plan,
+    ]
+    assert out["source"] == []
+
+
+def test_waive_plan_review(capsys, plan):
+    code, out = run_parse(
+        capsys, f"--unattended --report-dir .dev/r --waive-plan-review {plan}"
+    )
+    assert code == 0 and out["waive_plan_review"] is True and "refusal" not in out
+    code, out = run_parse(capsys, f"--waive-plan-review {plan}")
+    assert code == 2 and out["refusal"] == WAIVE and out["stop_code"] is None
+    # the waiver text is checked first when both kinds of flag lack --unattended
+    code, out = run_parse(capsys, f"--report-dir .dev/r --waive-plan-review {plan}")
+    assert code == 2 and out["refusal"] == WAIVE
+    code, out = run_parse(
+        capsys,
+        f"--unattended --report-dir .dev/r --waive-plan-review --plan-review r.md {plan}",
+    )
+    assert code == 2 and out["stop_code"] == "E-PLAN-NOT-REVIEWED"
+    assert out["reason"] == "waiver-conflict" and out["report_dir"] == ".dev/r"
+
+
+def test_plan_only_needs_no_plan_review(capsys, plan):
+    code, out = run_parse(capsys, f"--unattended --report-dir .dev/r --plan-only {plan}")
+    assert code == 0 and out["plan_only"] is True and out["plan_review"] is None
+
+
+def test_plan_review_given_twice_is_refused(capsys, plan):
+    code, out = run_parse(
+        capsys, f"--unattended --report-dir d --plan-review a --plan-review b {plan}"
+    )
+    assert code == 2 and out["stop_code"] is None and "once" in out["refusal"]
+
+
+def test_plain_attended_line_changes_nothing(capsys, plan):
+    code, out = run_parse(capsys, f"--resume {plan}")
+    assert code == 0 and out["unattended"] is False and "refusal" not in out
+    assert out["rest"] == ["--resume"] and out["source"] == [plan]
+    code, out = run_parse(capsys, "")
+    assert code == 0 and out["source"] == [] and out["unattended"] is False
+
+
+def test_command_line_form(plan):
+    cmd = [sys.executable, "-B", str(_SCRIPT), "parse", "--"]
+    ok = subprocess.run(
+        [*cmd, f"--unattended --report-dir .dev/r {plan}"],
+        capture_output=True,
+        text=True,
+    )
+    assert ok.returncode == 0 and json.loads(ok.stdout)["report_dir"] == ".dev/r"
+    bad = subprocess.run([*cmd, f"--report-dir x {plan}"], capture_output=True, text=True)
+    assert bad.returncode == 2 and json.loads(bad.stdout)["refusal"] == FLAGS
+
+
+# --- check-dir -------------------------------------------------------------------
+@pytest.fixture(params=["clone", "linked-worktree"])
+def repo(request, tmp_path):
+    """A checkout root: ``.git`` is a directory (clone) or a file (linked worktree)."""
+    root = tmp_path / "checkout"
+    (root / ".dev/stories/1").mkdir(parents=True)
+    (root / ".dev/stories/1/plan.md").write_text("plan\n", encoding="utf-8")
+    (root / ".dev/implement/slug").mkdir(parents=True)
+    (root / ".dev/tasks/to-do/TASK-WF-x-20260101-000000").mkdir(parents=True)
+    if request.param == "clone":
+        (root / ".git").mkdir()
+    else:
+        (root / ".git").write_text("gitdir: /elsewhere/.git/worktrees/w\n")
+    return root
+
+
+def check(capsys, repo, report_dir, **kw):
+    argv = ["check-dir", "--report-dir", str(report_dir), "--root", str(repo)]
+    for key, val in kw.items():
+        argv += [f"--{key.replace('_', '-')}", str(val)]
+    code = ur.main(argv)
+    return code, capsys.readouterr().out.strip()
+
+
+def test_check_dir_accepts_a_new_story_directory(capsys, repo):
+    code, out = check(
+        capsys,
+        repo,
+        repo / ".dev/stories/1/impl-1",
+        source=repo / ".dev/stories/1/plan.md",
+        ledger_dir=repo / ".dev/implement/slug",
+        package=repo / ".dev/tasks/to-do/TASK-WF-x-20260101-000000",
+    )
+    assert (code, out) == (0, "OK")
+
+
+def test_check_dir_accepts_an_existing_directory_and_a_relative_one(
+    capsys, repo, monkeypatch
+):
+    (repo / ".dev/stories/1/impl-2").mkdir()
+    assert check(capsys, repo, repo / ".dev/stories/1/impl-2") == (0, "OK")
+    monkeypatch.chdir(repo)
+    code = ur.main(["check-dir", "--report-dir", ".dev/stories/1/impl-3"])
+    assert (code, capsys.readouterr().out.strip()) == (0, "OK")  # --root is the cwd
+
+
+def _refusals(repo):
+    d = repo / ".dev"
+    (d / "real").mkdir()
+    (d / "link").symlink_to(d / "real")
+    (d / "blocker").write_text("a file\n", encoding="utf-8")
+    (d / "stories/2").mkdir()
+    (d / "stories/2/return-contract.yaml").write_text("x\n", encoding="utf-8")
+    (repo / ".claude/skills").mkdir(parents=True)
+    pkg = d / "tasks/to-do/TASK-WF-x-20260101-000000"
+    # (id, report dir, extra check-dir arguments)
+    return [
+        ("git", repo / ".git/x", {}),
+        ("codegraph", repo / ".codegraph/x", {}),
+        ("claude-skills", repo / ".claude/skills/x", {}),
+        ("claude-agents-nested", d / ".claude/agents/x", {}),
+        ("claude-commands", repo / ".claude/commands/x", {}),
+        ("outside-dev", repo / "out/x", {}),
+        ("outside-checkout", repo.parent / "elsewhere/x", {}),
+        ("dev-itself", d, {}),
+        ("dotdot", f"{d}/stories/../stories/x", {}),
+        ("symlink-middle", d / "link/x", {}),
+        ("symlink-last", d / "link", {}),
+        ("implement", d / "implement/x", {}),
+        ("tasks", d / "tasks/x", {}),
+        ("tasks-package", pkg / "artifacts/x", {}),
+        ("holds-contract", d / "stories/2", {}),
+        ("not-creatable", d / "blocker/x", {}),
+        ("is-a-file", d / "blocker", {}),
+        (
+            "ancestor-of-source",
+            d / "stories",
+            {"source": d / "stories/1/plan.md"},
+        ),
+        ("equal-to-ledger-dir", d / "stories/led", {"ledger_dir": d / "stories/led"}),
+        (
+            "ancestor-of-ledger-dir-deep",
+            d / "stories",
+            {"ledger_dir": d / "stories/1/a/b/c"},
+        ),
+        ("equal-to-package", d / "stories/1", {"package": d / "stories/1"}),
+        ("ancestor-of-package", d / "stories", {"package": d / "stories/1/pkg"}),
+    ]
+
+
+_IDS = [
+    "git", "codegraph", "claude-skills", "claude-agents-nested", "claude-commands",
+    "outside-dev", "outside-checkout", "dev-itself", "dotdot", "symlink-middle",
+    "symlink-last", "implement", "tasks", "tasks-package", "holds-contract",
+    "not-creatable", "is-a-file", "ancestor-of-source", "equal-to-ledger-dir",
+    "ancestor-of-ledger-dir-deep", "equal-to-package", "ancestor-of-package",
+]
+
+
+_WHY = {
+    "git": ".git/", "codegraph": ".git/", "claude-skills": ".claude/",
+    "claude-agents-nested": ".claude/", "claude-commands": ".claude/",
+    "outside-dev": "outside", "outside-checkout": "outside", "dev-itself": "outside",
+    "dotdot": "..", "symlink-middle": "symlink", "symlink-last": "symlink",
+    "implement": ".dev/implement/", "tasks": ".dev/implement/",
+    "tasks-package": ".dev/implement/", "holds-contract": "return-contract.yaml",
+    "not-creatable": "creatable", "is-a-file": "creatable",
+    "ancestor-of-source": "source file", "equal-to-ledger-dir": "ledger directory",
+    "ancestor-of-ledger-dir-deep": "ledger directory", "equal-to-package": "package",
+    "ancestor-of-package": "package",
+}  # fmt: skip
+
+
+@pytest.mark.parametrize("case", _IDS)
+def test_check_dir_refusals(capsys, repo, case):
+    by_id = {c[0]: c for c in _refusals(repo)}
+    _, report_dir, extra = by_id[case]
+    code, out = check(capsys, repo, report_dir, **extra)
+    assert code == 2, out
+    assert out.startswith("unusable report directory: ") and "\n" not in out
+    assert _WHY[case] in out  # refused by the rule the case is about
+
+
+def test_check_dir_refusal_table_is_complete(repo):
+    assert [c[0] for c in _refusals(repo)] == _IDS
+
+
+def test_check_dir_nested_containment(capsys, repo):
+    """MF-4: .dev/stories/ holds the source .dev/stories/1/plan.md at depth 2."""
+    code, out = check(capsys, repo, repo / ".dev/stories", source=repo / ".dev/stories/1/plan.md")
+    assert code == 2 and "source file" in out
+    # the same directory is fine when the source is somewhere else
+    other = repo / ".dev/other/plan.md"
+    other.parent.mkdir()
+    other.write_text("p\n", encoding="utf-8")
+    assert check(capsys, repo, repo / ".dev/stories", source=other) == (0, "OK")
+
+
+def test_check_dir_uses_the_given_root_not_the_working_directory(
+    capsys, repo, tmp_path, monkeypatch
+):
+    monkeypatch.chdir(tmp_path)  # not inside the checkout
+    assert check(capsys, repo, repo / ".dev/stories/1/impl-1") == (0, "OK")
+    code, out = check(capsys, repo, repo / "out/x")
+    assert code == 2 and "outside" in out
+
+
+@pytest.mark.skipif(os.geteuid() == 0, reason="root can write anywhere")
+def test_check_dir_refuses_an_unwritable_directory(capsys, repo):
+    locked = repo / ".dev/stories/locked"
+    locked.mkdir()
+    locked.chmod(0o500)
+    try:
+        code, _ = check(capsys, repo, locked)
+        code2, _ = check(capsys, repo, locked / "inner")
+    finally:
+        locked.chmod(0o700)
+    assert code == 2 and code2 == 2
+
+
+# --- script hygiene --------------------------------------------------------------
+_ALLOWED_IMPORTS = {
+    "__future__", "argparse", "copy", "json", "os", "pathlib", "sys",
+    "hashlib", "importlib", "re", "subprocess", "tempfile",
+}  # fmt: skip
+
+
+def _imports(tree: ast.AST) -> set[str]:
+    found: set[str] = set()
+    for node in ast.walk(tree):
+        if isinstance(node, ast.Import):
+            found |= {a.name.split(".")[0] for a in node.names}
+        elif isinstance(node, ast.ImportFrom) and node.level == 0:
+            found.add((node.module or "").split(".")[0])
+    return found
+
+
+def test_script_imports_only_the_standard_library():
+    assert _ALLOWED_IMPORTS <= sys.stdlib_module_names
+    assert _imports(ast.parse(_SCRIPT.read_text(encoding="utf-8"))) <= _ALLOWED_IMPORTS
+
+
+_WRITE_VERB = re.compile(  # the audit pattern of tests/skills/test_worker_contract.py
+    r"\b(?:git(?:\s+-C\s+\S+)?\s+(?:add|commit|push|merge|stash|update-ref|worktree\s+(?:add|remove))"
+    r"|gh\s+(?:pr|api))(?![\w-])"
+)
+
+
+def test_script_has_no_git_or_gh_call_and_no_write_verb_phrase():
+    text = _SCRIPT.read_text(encoding="utf-8")
+    assert not _WRITE_VERB.search(text)
+    assert not re.search(r"\bgh\b", text)
+    # "git" appears only as the directory name .git
+    assert not re.search(r"(?<![.\w])git\b", text)
+    assert not re.search(r"os\.system|os\.popen|\bPopen\b", text)
+
+
+def test_script_docstring_lists_subcommands_and_the_run_form():
+    doc = ast.get_docstring(ast.parse(_SCRIPT.read_text(encoding="utf-8")))
+    assert 'uv run --no-project python "<skill base>/scripts/unattended_report.py"' in doc
+    for name in ("parse", "check-dir"):
+        assert f"  {name} " in doc or f"  {name}\n" in doc
+    assert "exit" in doc.lower()
+
+
+def test_plugin_copy_is_byte_identical():
+    assert _PLUGIN.read_bytes() == _SCRIPT.read_bytes()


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
