efed62954871889d4e4d5dddef1d61839bcbda4c
Review one task for spec compliance.

Task brief: ## Task 11: Add the static pins in tests/skills/test_implement_unattended.py

Depends on: Task 10

Create `tests/skills/test_implement_unattended.py` using the same helpers and style as `tests/skills/test_worker_contract.py` (section extraction by heading, removal negative tests). Requirement UI-35 and the issue's static-pin list. The test reads `src/superclaude/commands/implement.md`, `src/superclaude/skills/sc-implement-protocol/SKILL.md`, `refs/unattended.md` and `scripts/unattended_report.py`.

Pins: the `## Unattended mode` section carries the phrases of the switch, report-directory, plan-review, `--plan-only`, nested-impact and gate rules and contains no `AskUserQuestion`, `STOP AND WAIT`, `[yes / no]`, `src/superclaude/` or Orca command name; `refs/unattended.md` carries the phrases of the intake, gate, up-front acceptance check, preflight, exits, person-asking points, parallel, extras, nested, forbidden and allowed rules, and the checks of Task 7 (no `/sc:git`, no `SKILL.md:NN`, no write verb phrase); `SKILL.md` has at most 230 lines and its load line names `refs/unattended.md`; the refusal texts in `SKILL.md` Wave 0 step 1 equal the parse refusal texts of `unattended_report.py` for the three flags without `--unattended` (MF-2) and for `--waive-plan-review` without it (OD-3); the three audited staging lines equal a stored literal copy of their text at the start of this plan; `refs/unattended.md` names those three staging sentences and says that only the `.dev/tasks` staging clause in each is not executed under `--unattended` while the rest of the Q2 paragraph (the review-package rule for untracked files), of line 3 of `refs/ledger.md` and of the `refs/managed-workspace.md` bullet still applies, and the pin checks that qualifier as well as the three locators (MF-6, F1); `refs/unattended.md` contains the inline-prompt replacement clause, pinned by its distinctive phrase `leftover text with no existing path` together with `E-NO-SOURCE` and the statement that nothing is persisted (N1); no line of the five files scanned by `tests/skills/test_implement_severity_static.py` that this plan added matches the site pattern `\bhalt(s|ed|ing)?\b|E-HALT-QA|E-ARCHIVE-BLOCKED|\bRuling\b` (compare with the base); `E-PLAN-NOT-REVIEWED` is in the STOP table and in the helper map and no other new `E-*` code was added to the table; no text outside `--plan-only` and the `--waive-plan-review` rule offers a way to skip `--plan-review`, and the waiver exists only as that flag: no environment variable, no default value, and nothing accepted from the plan or the ledger (OD-3); every pre-change line outside the changed regions of the touched files is still present (compare with the merge base of HEAD and the first of `origin/integration` and `origin/master` that resolves, and skip the pin when none does); each mirrored file under `plugins/superclaude/` equals its `src/superclaude/` counterpart byte for byte, and the file sets of `src/superclaude/skills/sc-implement-protocol/` and its plugin copy are equal; and negative tests that removing each pinned phrase from a `tmp_path` copy fails the check.

Acceptance criteria:
T11.AC1: `uv run pytest tests/skills/test_implement_unattended.py -q` passes.
T11.AC2: (N1) The inline-prompt pin has a negative test row: removing the phrase `leftover text with no existing path` from a `tmp_path` copy of `refs/unattended.md` fails the check.
T11.AC3: Each negative test fails the check when its phrase is removed, and the mirror pin fails when a plugin copy differs by one byte (a `tmp_path` negative test).
T11.AC4: The stored copy of the three audited lines is compared to the live files, so any later edit of those lines fails this test.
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
Start sha: efed62954871889d4e4d5dddef1d61839bcbda4c
Diff against the start snapshot: diff --git a/tests/skills/test_implement_unattended.py b/tests/skills/test_implement_unattended.py
new file mode 100644
index 000000000..736745724
--- /dev/null
+++ b/tests/skills/test_implement_unattended.py
@@ -0,0 +1,1064 @@
+"""Static pins for the unattended mode of /sc:implement (issue 733, Task 11, UI-35).
+
+Enforcement type: STATIC. These checks read the text of the command file, the protocol
+skill, the on-demand reference ``refs/unattended.md`` and the helper script, and compare
+them with each other, with the plugin copies and with the merge base. Style follows
+``tests/skills/test_worker_contract.py``: every check is a function over a path, and every
+pinned phrase has a negative test that removes it from a ``tmp_path`` copy and expects the
+check to fail.
+
+The only git calls are the read-only ``git merge-base`` and ``git show``.
+"""
+
+from __future__ import annotations
+
+import ast
+import importlib.util
+import re
+import shutil
+import subprocess
+import types
+from collections import Counter
+from pathlib import Path
+
+import pytest
+
+# The write-verb pattern and the Orca-name pattern of the worker-contract audit are reused
+# so that a change to either one reaches these pins too.
+from tests.skills.test_worker_contract import _ORCA_NAME_RE, WRITE_VERB_RE
+
+_REPO = Path(__file__).resolve().parents[2]
+_SRC = _REPO / "src/superclaude"
+_PLUG = _REPO / "plugins/superclaude"
+COMMAND = _SRC / "commands/implement.md"
+SKILL_DIR = _SRC / "skills/sc-implement-protocol"
+SKILL = SKILL_DIR / "SKILL.md"
+REF = SKILL_DIR / "refs/unattended.md"
+HELPER = SKILL_DIR / "scripts/unattended_report.py"
+LEDGER_REF = SKILL_DIR / "refs/ledger.md"
+MANAGED_REF = SKILL_DIR / "refs/managed-workspace.md"
+SEVERITY_TEST = _REPO / "tests/skills/test_implement_severity_static.py"
+
+SKILL_LINE_CAP = 230  # SKILL_LINE_CAP of tests/skills/test_implement_commit_option.py
+
+_spec = importlib.util.spec_from_file_location("unattended_report_pins", HELPER)
+helper = importlib.util.module_from_spec(_spec)
+_spec.loader.exec_module(helper)
+
+
+# --- shared helpers ---------------------------------------------------------------
+
+
+def _text(path: Path) -> str:
+    return path.read_text(encoding="utf-8")
+
+
+def _section(text: str, heading: str = "## Unattended mode") -> str:
+    """The text from the heading line up to the next `## ` heading."""
+    lines = text.splitlines()
+    start = next((i for i, ln in enumerate(lines) if ln.rstrip() == heading), None)
+    assert start is not None, f"no {heading!r} heading"
+    end = next(
+        (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
+        len(lines),
+    )
+    return "\n".join(lines[start:end])
+
+
+def _flat_pins(table: dict) -> list:
+    return [
+        pytest.param(group, phrase, id=f"{group}-{i}")
+        for group, phrases in table.items()
+        for i, phrase in enumerate(phrases)
+    ]
+
+
+def _check_phrases(text: str, table: dict, where: str) -> None:
+    for group, phrases in table.items():
+        for phrase in phrases:
+            assert phrase in text, f"{where} lacks [{group}] {phrase!r}"
+
+
+def _stripped_copy(tmp_path: Path, name: str, text: str, phrase: str) -> Path:
+    """A tmp_path copy of `text` with every copy of `phrase` removed."""
+    assert phrase in text, f"phrase not in the live text: {phrase!r}"
+    broken = text.replace(phrase, "")
+    assert broken != text
+    out = tmp_path / name
+    out.write_text(broken, encoding="utf-8")
+    return out
+
+
+_LINE_POINTER_RE = re.compile(r"\b(?:SKILL|qa|ledger|retry|managed-workspace)\.md:\d+")
+_BANNED_TOKENS = ("AskUserQuestion", "STOP AND WAIT", "[yes / no]", "src/superclaude/")
+
+
+def _check_clean(text: str, where: str, *, no_git_skill: bool = False) -> None:
+    """The rules that every text added to an installed primitive keeps (Constraints)."""
+    for tok in _BANNED_TOKENS:
+        assert tok not in text, f"{where} contains {tok!r}"
+    assert not _ORCA_NAME_RE.search(text), f"{where} names an Orca command"
+    assert not WRITE_VERB_RE.search(text), f"{where} has a git or gh write verb phrase"
+    assert not _LINE_POINTER_RE.search(text), f"{where} has a line pointer"
+    if no_git_skill:
+        for tok in ("/sc:git", "sc:git-protocol"):
+            assert tok not in text, f"{where} mentions {tok}"
+
+
+# Each entry is text that a check must reject (the negative tests of _check_clean).
+_DIRTY_LINES = (
+    "Ask with AskUserQuestion here.",
+    "STOP AND WAIT for the person.",
+    "Reply [yes / no] to continue.",
+    "Read src/superclaude/core/HOW-WE-WORK.md first.",
+    "Run orca worktree create for it.",
+    "Then git push origin main.",
+    "See SKILL.md:221 for the rule.",
+)
+
+
+# --- Group A: the `## Unattended mode` section of the command file ---------------
+
+SECTION_PINS = {
+    "contract": (
+        "The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first.",
+        "`<report-dir>/return-contract.yaml` is written once, last and only by the helper",
+        "`worker_status` is computed from the ledger, never from memory",
+    ),
+    "switch": (
+        "standalone argument token outside any quoted argument",
+        "only in the option prefix (before the source starts) or after a single existing file path",
+        "The brief form is flags first: `/sc:implement --unattended --report-dir <dir> "
+        "--plan-review <report> <plan path>`",
+        "The mode is selected by this flag alone; it detects neither Orca nor a launch "
+        "level nor a guard.",
+    ),
+    "new-flags": (
+        "`--report-dir`, `--plan-review`, `--plan-only` and `--waive-plan-review` are "
+        "valid only together with `--unattended`",
+    ),
+    "report-dir": (
+        "Exactly one `--report-dir <dir>`.",
+        "inside the checkout's `.dev/` by real path, with no `..` and no symlink component",
+        "no `return-contract.yaml` in it yet",
+        "The helper checks this first and again once Wave 0 knows the ledger directory "
+        "or package.",
+    ),
+    "plan-review": (
+        "The plan-review gate runs before any ledger or product write",
+        "`--plan-review <report>` is required unless `--plan-only` or "
+        "`--waive-plan-review` is given",
+        "with verdict PASS and no blocking finding, bound to the plan's current text",
+        "the run stops with `E-PLAN-NOT-REVIEWED` (`failed`, or `blocked` when the "
+        "panel's last verdict was FAIL)",
+    ),
+    "gate": (
+        "builds nothing and never runs or grades a review itself",
+        "never as a question to a person; every blocked outcome is reported, whatever "
+        "the brief's blocked-gate policy says",
+        "The run never writes a `Ruling:` line.",
+    ),
+    "plan-only": (
+        "`--plan-only` runs the same checks and builds nothing",
+        "a `--plan-only` run without a report ends `ready-gate-not-checked`, which is "
+        "not permission to build",
+        "and with a report the gate runs and must pass",
+    ),
+    "waiver": (
+        "`--waive-plan-review` replaces the report only when the coordinator passes it "
+        "in the brief after the owner approved the waiver for that issue",
+        "it is never given together with `--plan-review`, and a run that finishes under "
+        "it ends `partial`",
+    ),
+    "nested-impact": (
+        "receive `nested/impact-<n>/` together with `--unattended` and "
+        "`--output-dir <report-dir>/nested/impact-<n>/`",
+        "`<n>` counting from 1 and never reused",
+        "Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no "
+        "`--unattended`",
+        "The impact call is advisory and fail-open",
+        "counts as `graph:absent`",
+    ),
+    "outward": (
+        "stage nothing, the coordinator stages `.dev/tasks`",
+        "An outward action that a task's acceptance criteria need is not performed",
+    ),
+}
+
+
+def _check_section(path: Path) -> None:
+    section = _section(_text(path))
+    _check_phrases(section, SECTION_PINS, "the `## Unattended mode` section")
+    _check_clean(section, "the `## Unattended mode` section")
+    assert "~/.claude/skills/sc-implement-protocol/refs/unattended.md" in section
+
+
+def test_command_section_carries_its_pins():
+    _check_section(COMMAND)
+
+
+@pytest.mark.parametrize(("group", "phrase"), _flat_pins(SECTION_PINS))
+def test_section_check_fails_when_a_phrase_is_removed(group, phrase, tmp_path):
+    broken = _stripped_copy(tmp_path, "implement.md", _text(COMMAND), phrase)
+    with pytest.raises(AssertionError):
+        _check_section(broken)
+
+
+@pytest.mark.parametrize("dirty", _DIRTY_LINES)
+def test_section_check_fails_on_a_banned_token(dirty, tmp_path):
+    text = _text(COMMAND)
+    out = tmp_path / "implement.md"
+    out.write_text(
+        text.replace("\n## Boundaries", f"\n- {dirty}\n\n## Boundaries", 1),
+        encoding="utf-8",
+    )
+    with pytest.raises(AssertionError):
+        _check_section(out)
+
+
+def test_section_check_fails_when_the_section_is_missing(tmp_path):
+    out = tmp_path / "implement.md"
+    out.write_text(
+        _text(COMMAND).replace("## Unattended mode", "## Something else"),
+        encoding="utf-8",
+    )
+    with pytest.raises(AssertionError):
+        _check_section(out)
+
+
+# --- Group B: refs/unattended.md --------------------------------------------------
+
+REF_PINS = {
+    "intake": (
+        'run `<helper> parse -- "<raw arguments>"`',
+        "Exit 2 is a refusal",
+        "Run `<helper> check-dir --report-dir <dir>` before any work.",
+        "The check refuses a directory that holds the ledger, the package or the "
+        "source, and one that already holds a `return-contract.yaml`.",
+        "**Refusals that come before any plan is read.**",
+        "**Refusals that stay in chat only.**",
+    ),
+    "gate": (
+        "`<helper> gate --report <plan-review> --plan <plan path>`",
+        "| `failed` | `plan-changed` | the plan changed after the review |",
+        "| `failed` | `verifier-missing` | the stoprule verifier is not installed "
+        "(never a pass) |",
+        "The report is bound to the plan by that hash, so a plan edited after the "
+        "review is `plan-changed`.",
+        "**Only two things pass the gate besides a passing report.**",
+        "Implement runs no review, never retries one and never grades one.",
+    ),
+    "up-front-check": (
+        "**Up-front check.**",
+        "run AC QUALIFY for every task not yet `complete`",
+        "A task with no acceptance criteria stops the run with `E-NO-AC` (`failed`), "
+        "naming that task, before any product write",
+    ),
+    "preflight": (
+        "**Preflight (`--plan-only`).**",
+        "It opens no ledger (not even the header), writes no `start` line",
+        "`preflight: ready-gate-not-checked`",
+        "that is not permission to build",
+        "`ready-gate-waived` (status `partial`)",
+        "A preflight binds nothing",
+    ),
+    "exits": (
+        "Every exit path ends with one `write` call, once and last, after the ledger "
+        "is flushed",
+        "Write no provisional contract at the start",
+        "A killed run leaves none, and the next Task resumes from the ledger.",
+        "`index-locked` is a helper-only token (not an `E-*` code)",
+        "A refused `write` prints `write refused: <reason>` on stderr, writes nothing "
+        "and exits 2.",
+    ),
+    "person-asking-points": (
+        "## 6. Where the protocol asks a person, and what happens instead",
+        "A `Ruling:` line is never written for any input",
+        "Both start an operator review, which a person starts by design. Neither runs.",
+        "`--stop E-HALT-QA --halt-reason operator-review-not-run`",
+        "Every blocked outcome is reported and never asked",
+    ),
+    "parallel": (
+        "**Parallel rule.** Independent-set markers (`independent`, `parallel-ok`, the "
+        "heading `Independent`) are ignored. Tasks run in source order, one at a time",
+    ),
+    "extras": (
+        "Wait in steps of at most 240 seconds (WC-10), up to 20 minutes per extra.",
+        "record the extra as `skip`",
+    ),
+    "nested": (
+        "receive `--unattended --output-dir <report-dir>/nested/impact-<n>/`",
+        "This is the one nested call that is exempt from the nested-result stop",
+        "a nested `blocked`, `failed` or missing contract counts as `graph:absent`",
+        "Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no "
+        "`--unattended`.",
+    ),
+    "forbidden": (
+        "**Forbidden.** Commit, push, merge, open a pull request, any GitHub write, "
+        "staging anything (including `.dev/tasks`), a `Ruling:` line, any Orca call, "
+        "and clearing an archive marker.",
+        "Stage nothing; the coordinator stages `.dev/tasks`",
+    ),
+    "allowed": (
+        "**Allowed (WC-9).** The Q0 private-index snapshot",
+        "**Never stops the run.**",
+    ),
+    "waiver": (
+        "`--waive-plan-review` replaces `--plan-review` and nothing else.",
+        "No environment variable, plan field, ledger line, default, earlier run or "
+        "resume `Command:` line enables it",
+        "A waived run that finishes every task ends `partial`",
+        "never `succeeded`",
+        "It refuses an unreadable plan (`plan-unreadable`) and a report given with "
+        "the waiver (`waiver-conflict`).",
+    ),
+    # MF-6, F1: the three audited staging sentences, their locators and the qualifier.
+    "staging": (
+        "The three existing staging sentences: the paragraph of the skill's Q2 step "
+        'that starts "Untracked files in the touched set are part of the review '
+        'package"',
+        "the introduction of `refs/ledger.md`",
+        "the `.dev/tasks/` bullet of `refs/managed-workspace.md`",
+        "Only the clause in each that says `.dev/tasks/` is staged is not executed, "
+        "because the coordinator stages it.",
+        "The rest of each sentence still applies: the review-package rule for "
+        "untracked files, the ledger introduction and the managed bullet.",
+        "None of the three files is edited.",
+    ),
+    # N1: the replacement for the inline-prompt bullet of Wave 0 step 3.
+    "inline-prompt": (
+        "**Replacement for the inline-prompt bullet of Wave 0 step 3.**",
+        "leftover non-flag text with no existing path",
+        "It stops the run with `E-NO-SOURCE` before anything is persisted and before "
+        "the gate, so no `.dev/implement/<slug>/source.md` is written",
+        "Write the pre-plan record above with `--stop E-NO-SOURCE`.",
+        "The other bullets of step 3 stay as they are",
+    ),
+}
+
+
+def _check_ref(path: Path) -> None:
+    text = _text(path)
+    _check_phrases(text, REF_PINS, "refs/unattended.md")
+    _check_clean(text, "refs/unattended.md", no_git_skill=True)
+
+
+def test_reference_carries_its_pins():
+    _check_ref(REF)
+
+
+@pytest.mark.parametrize(("group", "phrase"), _flat_pins(REF_PINS))
+def test_reference_check_fails_when_a_phrase_is_removed(group, phrase, tmp_path):
+    broken = _stripped_copy(tmp_path, "unattended.md", _text(REF), phrase)
+    with pytest.raises(AssertionError):
+        _check_ref(broken)
+
+
+@pytest.mark.parametrize(
+    "dirty", (*_DIRTY_LINES, "Use /sc:git for it.", "Load sc:git-protocol.")
+)
+def test_reference_check_fails_on_a_banned_token(dirty, tmp_path):
+    out = tmp_path / "unattended.md"
+    out.write_text(_text(REF) + f"\n- {dirty}\n", encoding="utf-8")
+    with pytest.raises(AssertionError):
+        _check_ref(out)
+
+
+def test_inline_prompt_pin_is_the_n1_row():
+    """N1: the inline-prompt clause, E-NO-SOURCE and the statement that nothing is
+    persisted sit in one paragraph of the reference."""
+    para = next(
+        p
+        for p in _text(REF).split("\n\n")
+        if p.startswith("**Replacement for the inline-prompt bullet")
+    )
+    for part in (
+        "leftover non-flag text with no existing path",
+        "`E-NO-SOURCE`",
+        "before anything is persisted",
+    ):
+        assert part in para, part
+
+
+# --- Group C: SKILL.md ------------------------------------------------------------
+
+STOP_CODES = {
+    "E-NO-SOURCE", "E-SOURCE-MISSING", "E-NO-TASKS", "E-NO-AC", "E-LEGACY",
+    "E-HALT-QA", "E-RESUME-NEEDED", "E-NO-RULING", "E-LEDGER-CORRUPT",
+    "E-LEDGER-PATH", "E-MANAGED-INVALID", "E-MANAGED-CONFLICT",
+    "E-MANAGED-REVIEW-FAIL", "E-PLAN-CHANGED", "E-ARCHIVE-MARKER",
+    "E-ARCHIVE-BLOCKED", "E-COMMIT-PRECONDITION", "E-COMMIT-REFUSED",
+    "E-PLAN-NOT-REVIEWED",
+}  # fmt: skip
+
+SKILL_PINS = {
+    "load-line": (
+        "**Unattended runs.** If the invocation carries `--unattended`, also load "
+        "`refs/unattended.md`: it replaces the clauses it names for that run only. "
+        "Every other run never loads it.",
+    ),
+    "wave0-step1": (
+        "`--unattended` (`refs/unattended.md`) and, valid only with `--unattended`, "
+        "`--report-dir`, `--plan-review`, `--plan-only`, `--waive-plan-review`",
+    ),
+    "stop-table": (
+        "| `E-PLAN-NOT-REVIEWED` | `--unattended` plan-review gate refused "
+        "(`reason=<token>`, `refs/unattended.md`) | No | No; contract only |",
+        "`E-PLAN-NOT-REVIEWED` applies only with `--unattended`",
+    ),
+}
+
+_STEP1_WAIVE_RE = re.compile(
+    r"`--waive-plan-review` → STOP with exactly the chat text `([^`]+)`"
+)
+_STEP1_FLAGS_RE = re.compile(
+    r"else `--report-dir`, `--plan-review` or `--plan-only` → STOP with exactly "
+    r"`([^`]+)`"
+)
+
+# The three flags without --unattended (MF-2) and the waiver without it (OD-3): the line
+# each one is given on, and the key of the text that the line must carry.
+_REFUSAL_LINES = {
+    "--report-dir d": "flags",
+    "--plan-review r": "flags",
+    "--plan-only": "flags",
+    "--waive-plan-review": "waive",
+}
+
+
+def _parse_refusal(line: str) -> str:
+    """The refusal text that `parse` prints for this argument line (exit 2)."""
+    out, code = helper.parse_line(f"{line} no-such-plan-file.md")
+    assert code == 2 and out["stop_code"] is None, line
+    return out["refusal"]
+
+
+def _step1(skill_text: str) -> str:
+    return next(
+        ln
+        for ln in skill_text.splitlines()
+        if ln.startswith("1. Tokenize `$ARGUMENTS`")
+    )
+
+
+def _check_refusal_texts(skill_text: str, command_text: str, ref_text: str) -> None:
+    step1 = _step1(skill_text)
+    found = {
+        "flags": _STEP1_FLAGS_RE.search(step1),
+        "waive": _STEP1_WAIVE_RE.search(step1),
+    }
+    assert all(found.values()), "Wave 0 step 1 lacks a refusal text"
+    section = _section(command_text)
+    for line, key in _REFUSAL_LINES.items():
+        printed = _parse_refusal(line)
+        assert found[key].group(1) == printed, (line, printed)
+        assert printed in section, f"command section lacks {printed!r}"
+        assert printed in ref_text, f"reference lacks {printed!r}"
+
+
+def _check_skill(path: Path) -> None:
+    text = _text(path)
+    assert len(text.splitlines()) <= SKILL_LINE_CAP, "SKILL.md is over its line cap"
+    _check_phrases(text, SKILL_PINS, "SKILL.md")
+    codes = set(re.findall(r"^\| `(E-[A-Z-]+)` \|", text, re.M))
+    assert codes == STOP_CODES, (
+        f"STOP table differs: extra {sorted(codes - STOP_CODES)}, "
+        f"missing {sorted(STOP_CODES - codes)}"
+    )
+    load = next(ln for ln in text.splitlines() if ln.startswith("**Unattended runs.**"))
+    assert "`refs/unattended.md`" in load
+
+
+def test_skill_carries_its_pins_and_stays_in_budget():
+    _check_skill(SKILL)
+
+
+@pytest.mark.parametrize(("group", "phrase"), _flat_pins(SKILL_PINS))
+def test_skill_check_fails_when_a_phrase_is_removed(group, phrase, tmp_path):
+    broken = _stripped_copy(tmp_path, "SKILL.md", _text(SKILL), phrase)
+    with pytest.raises(AssertionError):
+        _check_skill(broken)
+
+
+def test_skill_check_fails_over_the_line_cap(tmp_path):
+    out = tmp_path / "SKILL.md"
+    out.write_text(_text(SKILL) + "\nfiller\n" * SKILL_LINE_CAP, encoding="utf-8")
+    with pytest.raises(AssertionError):
+        _check_skill(out)
+
+
+def test_skill_check_fails_when_a_new_stop_code_is_added(tmp_path):
+    out = tmp_path / "SKILL.md"
+    row = "| `E-PLAN-NOT-REVIEWED` |"
+    out.write_text(
+        _text(SKILL).replace(row, "| `E-BRAND-NEW` | x | No | No |\n" + row, 1),
+        encoding="utf-8",
+    )
+    with pytest.raises(AssertionError):
+        _check_skill(out)
+
+
+def test_refusal_texts_in_wave0_step1_equal_what_parse_prints():
+    _check_refusal_texts(_text(SKILL), _text(COMMAND), _text(REF))
+
+
+def test_parse_prints_the_two_refusal_texts_verbatim():
+    assert _parse_refusal("--report-dir d") == (
+        "--report-dir, --plan-review and --plan-only need --unattended"
+    )
+    assert _parse_refusal("--waive-plan-review") == (
+        "--waive-plan-review needs --unattended"
+    )
+
+
+@pytest.mark.parametrize(
+    "old",
+    (
+        "`--report-dir, --plan-review and --plan-only need --unattended`",
+        "`--waive-plan-review needs --unattended`",
+    ),
+)
+def test_refusal_check_fails_when_a_text_drifts(old):
+    skill = _text(SKILL)
+    assert old in _step1(skill)
+    drifted = skill.replace(old, old[:-1] + " now`")
+    assert drifted != skill
+    with pytest.raises(AssertionError):
+        _check_refusal_texts(drifted, _text(COMMAND), _text(REF))
+
+
+def test_refusal_check_fails_when_the_command_section_loses_a_text():
+    command = _text(COMMAND).replace(
+        "`--waive-plan-review needs --unattended`", "`removed`"
+    )
+    with pytest.raises(AssertionError):
+        _check_refusal_texts(_text(SKILL), command, _text(REF))
+
+
+# --- Group D: the three audited staging lines (MF-6) -------------------------------
+# Literal copies taken from the live files when this test was written. The check
+# compares them with the files, so any later edit of those lines fails here.
+
+_Q2_INDENT = " " * 11
+Q2_LINE = (
+    _Q2_INDENT
+    + "Untracked files in the touched set are part of the review package: if the path "
+    'exists in `$start`, diff vs `git show "$start:<path>"`; else include full '
+    "new-file contents (`git diff --no-index -- /dev/null <file>` or Read). Do not "
+    "`git add` to the user index for this snapshot (that is not the `.dev/tasks/` "
+    "rule: `.dev/tasks/` is always staged, `git add .dev/tasks`). An empty `git diff` "
+    "with new untracked writes is not `cannot-verify`."
+)
+LEDGER_LINE_3 = (
+    "One markdown file per run. Append-only. UTF-8, `\\n` endings, no wrapping of "
+    "record lines. Do not `git add` a legacy ledger under `.dev/implement/`. A managed "
+    "package's ledger (`<pkg>/progress.md`) sits under `.dev/tasks/`, which is always "
+    "staged (`git add .dev/tasks`)."
+)
+MANAGED_LINE_36 = (
+    "- `.dev/tasks/` is always staged (`git add .dev/tasks`): the package, its "
+    "`progress.md` ledger and `artifacts/` included. Never gitignore it, never leave "
+    'it untracked, and never write "do not stage" about it in a ledger note or '
+    "report. Staging is not committing. After the helper moves a package to `done/`, "
+    "the new path needs `git add .dev/tasks` again."
+)
+
+
+def _check_audited_lines(skill: Path, ledger: Path, managed: Path) -> None:
+    assert Q2_LINE in _text(skill).splitlines(), "the SKILL.md Q2 line changed"
+    assert _text(ledger).splitlines()[2] == LEDGER_LINE_3, "line 3 of ledger.md changed"
+    assert _text(managed).splitlines()[35] == MANAGED_LINE_36, (
+        "line 36 of managed-workspace.md changed"
+    )
+
+
+def test_the_three_audited_lines_equal_their_stored_copies():
+    _check_audited_lines(SKILL, LEDGER_REF, MANAGED_REF)
+
+
+def test_the_stored_q2_line_starts_with_the_locator_the_reference_names():
+    locator = "Untracked files in the touched set are part of the review package"
+    assert Q2_LINE.strip().startswith(locator)
+    assert locator in _text(REF)
+
+
+@pytest.mark.parametrize("which", ("skill", "ledger", "managed"))
+def test_audited_line_check_fails_when_one_byte_changes(which, tmp_path):
+    files = {
+        "skill": (SKILL, Q2_LINE),
+        "ledger": (LEDGER_REF, LEDGER_LINE_3),
+        "managed": (MANAGED_REF, MANAGED_LINE_36),
+    }
+    copies = {}
+    for key, (path, line) in files.items():
+        out = tmp_path / f"{key}.md"
+        text = _text(path)
+        if key == which:
+            assert line in text
+            text = text.replace(line, line.replace("staged", "stagedx", 1), 1)
+        out.write_text(text, encoding="utf-8")
+        copies[key] = out
+    with pytest.raises(AssertionError):
+        _check_audited_lines(copies["skill"], copies["ledger"], copies["managed"])
+
+
+# --- Group E: the helper's STOP map and the waiver (OD-3) --------------------------
+
+
+def _check_helper_map(mod) -> None:
+    known = set(mod.BLOCKED_STOPS) | set(mod.FAILED_STOPS)
+    known |= {"E-ARCHIVE-BLOCKED", "E-PLAN-NOT-REVIEWED"}
+    known.discard("index-locked")  # the one helper-only token, not an E-* code
+    assert known == STOP_CODES, sorted(known ^ STOP_CODES)
+    assert mod.stop_status("E-PLAN-NOT-REVIEWED", "fail-review-1", "n/a") == "blocked"
+    assert mod.stop_status("E-PLAN-NOT-REVIEWED", "no-report", "n/a") == "failed"
+    assert mod.stop_status("E-NOT-A-CODE", None, "n/a") is None
+
+
+def test_plan_not_reviewed_is_in_the_stop_table_and_the_helper_map():
+    assert "E-PLAN-NOT-REVIEWED" in re.findall(
+        r"^\| `(E-[A-Z-]+)` \|", _text(SKILL), re.M
+    )
+    _check_helper_map(helper)
+
+
+def test_helper_map_check_fails_on_an_extra_or_missing_code():
+    extra = types.SimpleNamespace(
+        BLOCKED_STOPS=helper.BLOCKED_STOPS,
+        FAILED_STOPS=(*helper.FAILED_STOPS, "E-BRAND-NEW"),
+        stop_status=helper.stop_status,
+    )
+    with pytest.raises(AssertionError):
+        _check_helper_map(extra)
+    fewer = types.SimpleNamespace(
+        BLOCKED_STOPS=helper.BLOCKED_STOPS,
+        FAILED_STOPS=tuple(c for c in helper.FAILED_STOPS if c != "E-NO-AC"),
+        stop_status=helper.stop_status,
+    )
+    with pytest.raises(AssertionError):
+        _check_helper_map(fewer)
+
+
+_ENV_NAME_RE = re.compile(r"\b[A-Z][A-Z0-9]*_[A-Z0-9_]*WAIV\w*|\bWAIV\w*_[A-Z0-9_]+")
+_REF_WAIVER_STATEMENT = (
+    "No environment variable, plan field, ledger line, default, earlier run or resume "
+    "`Command:` line enables it"
+)
+_CONTRACT = _SRC / "core/WORKER-CONTRACT.md"
+_CONTRACT_WAIVER_STATEMENT = (
+    "No environment variable, plan field, ledger line, default, previous run or "
+    "resume `Command:` line enables the waiver"
+)
+
+
+def _check_waiver_only_a_flag(helper_src: str, texts: dict) -> None:
+    tree = ast.parse(helper_src)
+    for node in ast.walk(tree):
+        if isinstance(node, ast.Attribute) and node.attr in ("environ", "getenv"):
+            raise AssertionError("the helper reads the environment")
+        if isinstance(node, ast.Name) and node.id in ("environ", "getenv"):
+            raise AssertionError("the helper reads the environment")
+        if isinstance(node, ast.Constant) and isinstance(node.value, str):
+            assert not _ENV_NAME_RE.search(node.value), node.value
+    flags = [
+        n
+        for n in ast.walk(tree)
+        if isinstance(n, ast.Call)
+        and isinstance(n.func, ast.Attribute)
+        and n.func.attr == "add_argument"
+        and n.args
+        and isinstance(n.args[0], ast.Constant)
+        and n.args[0].value == "--waive-plan-review"
+    ]
+    assert flags, "the helper has no --waive-plan-review option"
+    for call in flags:
+        kw = {k.arg: k.value for k in call.keywords}
+        assert set(kw) == {"action"}, "the waiver option has a default or an env key"
+        assert (
+            isinstance(kw["action"], ast.Constant)
+            and kw["action"].value == "store_true"
+        )
+    for name, text in texts.items():
+        assert not _ENV_NAME_RE.search(text), f"{name} names a waiver variable"
+
+
+def _waiver_texts() -> dict:
+    return {
+        "section": _section(_text(COMMAND)),
+        "reference": _text(REF),
+        "contract": _text(_CONTRACT),
+    }
+
+
+def test_the_waiver_exists_only_as_the_flag():
+    _check_waiver_only_a_flag(_text(HELPER), _waiver_texts())
+    assert _REF_WAIVER_STATEMENT in _text(REF)
+    assert _CONTRACT_WAIVER_STATEMENT in _text(_CONTRACT)
+
+
+def test_nothing_in_the_plan_or_ledger_waives_the_gate(tmp_path):
+    plan = tmp_path / "plan.md"
+    plan.write_text(
+        "--waive-plan-review\nwaive_plan_review: true\nplan_review: {waived: true}\n",
+        encoding="utf-8",
+    )
+    out = helper.gate(None, str(plan))
+    assert out["ok"] is False and out["reason"] == "no-report" and not out["waived"]
+    # the flag on the command line is the one way in, and it is one token only
+    assert helper.gate(None, str(plan), waive=True)["waived"] is True
+
+
+@pytest.mark.parametrize(
+    "extra",
+    (
+        "import os\nX = os.environ.get('SC_WAIVE_PLAN_REVIEW')\n",
+        "from os import getenv\nY = getenv('A')\n",
+        "Z = 'IMPLEMENT_WAIVE_PLAN_REVIEW'\n",
+        "p.add_argument('--waive-plan-review', action='store_true', default=True)\n",
+    ),
+)
+def test_waiver_check_fails_on_an_env_name_or_a_default(extra):
+    with pytest.raises(AssertionError):
+        _check_waiver_only_a_flag(_text(HELPER) + "\n" + extra, _waiver_texts())
+
+
+def test_waiver_check_fails_when_a_text_names_a_waiver_variable():
+    texts = _waiver_texts()
+    texts["reference"] += "\nSet IMPLEMENT_WAIVE_PLAN_REVIEW=1 to waive.\n"
+    with pytest.raises(AssertionError):
+        _check_waiver_only_a_flag(_text(HELPER), texts)
+
+
+_ALLOWED_REVIEW_FLAGS = {
+    "--plan-review", "--waive-plan-review", "--skip-final-review",
+    "--final-review", "--plan-review-json",
+}  # fmt: skip
+_SKIP_WORD_RE = re.compile(
+    r"(?:skip|bypass|override|disable)\w*[^.\n]{0,60}(?:plan[- ]review|gate\b)", re.I
+)
+
+
+def _check_no_skip_offer(texts: dict) -> None:
+    for name, text in texts.items():
+        for flag in set(re.findall(r"(?<![\w-])--[a-z][a-z-]*", text)):
+            if "review" in flag:
+                assert flag in _ALLOWED_REVIEW_FLAGS, f"{name} offers {flag}"
+            assert not re.search(r"skip|bypass|ignore|trust|no-gate", flag) or (
+                flag == "--skip-final-review"
+            ), f"{name} offers {flag}"
+        for line in text.splitlines():
+            if _SKIP_WORD_RE.search(line):
+                assert "--waive-plan-review" in line or "--plan-only" in line, (
+                    f"{name} offers a way past the gate: {line!r}"
+                )
+
+
+def test_no_text_offers_a_way_to_skip_plan_review_but_plan_only_and_the_waiver():
+    _check_no_skip_offer({"section": _section(_text(COMMAND)), "reference": _text(REF)})
+
+
+@pytest.mark.parametrize(
+    "extra",
+    (
+        "Pass `--skip-plan-review` to start anyway.",
+        "Pass `--no-plan-review` when the plan is small.",
+        "The coordinator may bypass the plan review when it is in a hurry.",
+        "A worker may skip the gate if the report is slow.",
+    ),
+)
+def test_skip_offer_check_fails_on_a_new_way_past_the_gate(extra):
+    with pytest.raises(AssertionError):
+        _check_no_skip_offer(
+            {
+                "section": _section(_text(COMMAND)),
+                "reference": _text(REF) + f"\n{extra}\n",
+            }
+        )
+
+
+# --- Group F: comparisons with the merge base --------------------------------------
+
+_SITE_SOURCE = r"\bhalt(s|ed|ing)?\b|E-HALT-QA|E-ARCHIVE-BLOCKED|\bRuling\b"
+# Copy of `_SITE` in tests/skills/test_implement_severity_static.py (checked below).
+_SITE = re.compile(_SITE_SOURCE)
+_SCANNED = (
+    "SKILL.md",
+    "refs/ledger.md",
+    "refs/managed-workspace.md",
+    "refs/qa.md",
+    "refs/retry.md",
+)
+
+# Pre-change lines that the plan's in-place edits changed (the only removals allowed),
+# by file, as the first characters of the stripped base line. Checked against
+# `git diff` of the live files. The flag says that the changed line still starts with
+# the same first 30 characters in the live file.
+_EDITS = {
+    "src/superclaude/commands/implement.md": (
+        ('argument-hint: "<path-or-prompt> [--resume]', True),
+        ("4. On skill return, print the ledger path", True),
+    ),
+    "src/superclaude/skills/sc-implement-protocol/SKILL.md": (
+        ("No other `E-*` codes besides the rows above", True),
+        ("1. Tokenize `$ARGUMENTS` (whitespace). Known options:", True),
+    ),
+    "src/superclaude/core/WORKER-CONTRACT.md": (
+        ("1. *Freeze.* A plan is frozen", True),
+        ("`E-RESUME-NEEDED` alone may be re-run", True),
+        ('- "Ruling relayed"', True),
+        ("The coordinator keeps watching its Run", True),
+        ("- The flag changes what a command does, so the coordinator reads", True),
+        ("Flags the brief must pass, for the 10 commands", True),
+    ),
+    "tests/skills/test_worker_contract.py": (
+        ("# P2_COMMANDS; a name outside both sets", False),
+        ("assert set(commands) <= set(expect) <= set(commands)", False),
+        ("both = set(p1) | set(p2)", False),
+        ('f"UNATTENDED_EXPECT differs from P1 + P2', False),
+        ("assert len(expect) == 23", False),
+        ("for name in (*p1, *p2):", False),
+    ),
+}
+_EDITS["plugins/superclaude/commands/implement.md"] = _EDITS[
+    "src/superclaude/commands/implement.md"
+]
+_EDITS["plugins/superclaude/skills/sc-implement-protocol/SKILL.md"] = _EDITS[
+    "src/superclaude/skills/sc-implement-protocol/SKILL.md"
+]
+# Touched tracked files with no removal at all.
+_NO_REMOVAL = (
+    "docs/user-guide/orchestrator-mode.md",
+    "src/superclaude/core/HOW-WE-WORK.md",
+    "plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md",
+)
+
+
+def _git(*args: str):
+    try:
+        return subprocess.run(
+            ["git", *args], cwd=_REPO, capture_output=True, text=True, encoding="utf-8"
+        )
+    except OSError:
+        return None
+
+
+def _merge_base():
+    """The merge base of HEAD and the first of origin/integration and origin/master
+    that resolves, or None."""
+    for ref in ("origin/integration", "origin/master"):
+        done = _git("merge-base", "HEAD", ref)
+        if done is not None and done.returncode == 0 and done.stdout.strip():
+            return done.stdout.strip()
+    return None
+
+
+def _base_text(base: str, rel: str):
+    done = _git("show", f"{base}:{rel}")
+    return done.stdout if done is not None and done.returncode == 0 else None
+
+
+@pytest.fixture(scope="module")
+def base():
+    found = _merge_base()
+    if found is None:
+        pytest.skip(
+            "neither origin/integration nor origin/master resolves a merge base"
+        )
+    return found
+
+
+def _added(base_text: str, cur_text: str) -> list:
+    """The lines of cur_text that base_text does not have (as a multiset)."""
+    extra = Counter(cur_text.splitlines()) - Counter(base_text.splitlines())
+    out = []
+    for ln in cur_text.splitlines():
+        if extra[ln] > 0:
+            extra[ln] -= 1
+            out.append(ln)
+    return out
+
+
+def _removed(base_text: str, cur_text: str) -> list:
+    gone = Counter(base_text.splitlines()) - Counter(cur_text.splitlines())
+    return [ln for ln in gone.elements() if ln.strip()]
+
+
+def _check_no_site_in_added(base_text: str, cur_text: str, where: str) -> None:
+    for ln in _added(base_text, cur_text):
+        assert not _SITE.search(ln), f"{where} added a classified-site line: {ln!r}"
+
+
+def _check_pre_change(rel: str, base_text: str, cur_text: str) -> None:
+    allowed = [list(e) for e in _EDITS.get(rel, ())]
+    cur = [ln.strip() for ln in cur_text.splitlines()]
+    for ln in _removed(base_text, cur_text):
+        stripped = ln.strip()
+        hit = next((a for a in allowed if stripped.startswith(a[0])), None)
+        assert hit is not None, f"{rel}: pre-change line removed: {stripped[:100]!r}"
+        allowed.remove(hit)
+        if hit[1]:
+            assert any(c.startswith(hit[0][:30]) for c in cur), (
+                f"{rel}: an edited line must keep its start: {hit[0]!r}"
+            )
+
+
+def test_severity_site_pattern_is_the_one_the_severity_test_uses():
+    assert f'_SITE = re.compile(r"{_SITE_SOURCE}")' in _text(SEVERITY_TEST)
+
+
+@pytest.mark.parametrize("rel", _SCANNED)
+def test_no_added_line_matches_the_severity_site_pattern(rel, base):
+    old = _base_text(base, f"src/superclaude/skills/sc-implement-protocol/{rel}")
+    assert old is not None, rel
+    _check_no_site_in_added(old, _text(SKILL_DIR / rel), rel)
+
+
+@pytest.mark.parametrize(
+    "word", ("halt", "halted", "halting", "E-HALT-QA", "E-ARCHIVE-BLOCKED", "Ruling")
+)
+def test_site_check_fails_on_an_added_line_with_a_site_word(word):
+    old = "line one\nline two\n"
+    with pytest.raises(AssertionError):
+        _check_no_site_in_added(old, old + f"a new line with {word} in it\n", "x")
+    # a line that was already there is not an added line
+    _check_no_site_in_added(f"has {word} here\n", f"has {word} here\nplain\n", "x")
+
+
+@pytest.mark.parametrize("rel", sorted(_EDITS))
+def test_every_pre_change_line_is_still_present(rel, base):
+    old = _base_text(base, rel)
+    assert old is not None, rel
+    _check_pre_change(rel, old, _text(_REPO / rel))
+
+
+@pytest.mark.parametrize("rel", _NO_REMOVAL)
+def test_files_with_additions_only_lose_no_line(rel, base):
+    old = _base_text(base, rel)
+    assert old is not None, rel
+    _check_pre_change(rel, old, _text(_REPO / rel))
+
+
+def _check_edits_not_stale(rel: str, base_text: str, cur_text: str) -> None:
+    """Each allowed edit is a line of the base (branch not yet merged), or the change
+    is already in the base (merged). The merged fact: the base has no line the live file
+    lacks (`_removed` is empty), true only once the edits are in the base."""
+    if not _removed(base_text, cur_text):
+        return
+    old = [ln.strip() for ln in base_text.splitlines()]
+    for prefix, _ in _EDITS[rel]:
+        assert any(ln.startswith(prefix) for ln in old), (rel, prefix)
+
+
+def test_the_allowed_removals_are_exactly_the_edited_lines(base):
+    """Every allowed edit matches a real base line, or the change is merged, so the
+    list cannot go stale."""
+    for rel in _EDITS:
+        _check_edits_not_stale(rel, _base_text(base, rel), _text(_REPO / rel))
+
+
+def test_staleness_check_passes_before_and_after_the_merge_and_fails_when_stale():
+    rel = "src/superclaude/commands/implement.md"
+    old = '4. On skill return, print the ledger path\nargument-hint: "<path-or-prompt> [--resume]"\n'
+    new = "4. On skill return, print the ledger path (plus)\nnew line\n"
+    _check_edits_not_stale(rel, old, new)  # before the merge: the prefix is in the base
+    _check_edits_not_stale(rel, new, new)  # after the merge: the base has the new text
+    with pytest.raises(AssertionError):  # neither the old prefix nor the new text
+        _check_edits_not_stale(rel, "unrelated line\n", new)
+
+
+def test_pre_change_check_fails_when_a_line_is_removed_or_reworded():
+    old = "keep this\nsecond line\nthird line\n"
+    _check_pre_change("x.md", old, old + "added\n")  # additions are fine
+    with pytest.raises(AssertionError):
+        _check_pre_change("x.md", old, "keep this\nthird line\n")
+    with pytest.raises(AssertionError):
+        _check_pre_change("x.md", old, "keep this\nsecond line reworded\nthird line\n")
+
+
+def test_pre_change_check_tolerates_only_the_listed_edit():
+    rel = "src/superclaude/commands/implement.md"
+    old = "4. On skill return, print the ledger path\nuntouched\n"
+    _check_pre_change(
+        rel, old, "4. On skill return, print the ledger path (plus)\nuntouched\n"
+    )
+    with pytest.raises(AssertionError):  # the edited line is gone, not edited
+        _check_pre_change(rel, old, "untouched\n")
+    with pytest.raises(AssertionError):  # a second, unlisted line is lost
+        _check_pre_change(
+            rel, old, "4. On skill return, print the ledger path (plus)\n"
+        )
+
+
+# --- Group G: plugin mirrors (UI-34) ------------------------------------------------
+
+_MIRRORS = (
+    (COMMAND, _PLUG / "commands/implement.md"),
+    (SKILL, _PLUG / "skills/sc-implement-protocol/SKILL.md"),
+    (REF, _PLUG / "skills/sc-implement-protocol/refs/unattended.md"),
+    (HELPER, _PLUG / "skills/sc-implement-protocol/scripts/unattended_report.py"),
+    (
+        _SRC / "core/HOW-WE-WORK.md",
+        _PLUG / "skills/sc-recommend/refs/HOW-WE-WORK.md",
+    ),
+)
+_PLUG_SKILL_DIR = _PLUG / "skills/sc-implement-protocol"
+
+
+def _tree(root: Path) -> set:
+    return {
+        p.relative_to(root).as_posix()
+        for p in root.rglob("*")
+        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"
+    }
+
+
+def _check_mirror(src: Path, plug: Path) -> None:
+    assert plug.is_file(), f"missing plugin copy {plug}"
+    assert plug.read_bytes() == src.read_bytes(), f"{plug} differs from {src}"
+
+
+def _check_file_sets(src_dir: Path, plug_dir: Path) -> None:
+    left, right = _tree(src_dir), _tree(plug_dir)
+    assert left == right, f"file sets differ: {sorted(left ^ right)}"
+
+
+@pytest.mark.parametrize(("src", "plug"), _MIRRORS, ids=lambda p: p.name)
+def test_plugin_copy_equals_its_source_byte_for_byte(src, plug):
+    _check_mirror(src, plug)
+
+
+def test_the_skill_folder_and_its_plugin_copy_hold_the_same_files():
+    _check_file_sets(SKILL_DIR, _PLUG_SKILL_DIR)
+    assert {"SKILL.md", "refs/unattended.md", "scripts/unattended_report.py"} <= _tree(
+        SKILL_DIR
+    )
+
+
+@pytest.mark.parametrize(("src", "plug"), _MIRRORS, ids=lambda p: p.name)
+def test_mirror_check_fails_when_a_copy_differs_by_one_byte(src, plug, tmp_path):
+    copy = tmp_path / plug.name
+    copy.write_bytes(src.read_bytes() + b" ")
+    with pytest.raises(AssertionError):
+        _check_mirror(src, copy)
+    flipped = bytearray(src.read_bytes())
+    flipped[0] ^= 1
+    copy.write_bytes(bytes(flipped))
+    with pytest.raises(AssertionError):
+        _check_mirror(src, copy)
+    with pytest.raises(AssertionError):
+        _check_mirror(src, tmp_path / "absent.md")
+
+
+def test_file_set_check_fails_on_an_extra_or_missing_file(tmp_path):
+    ignore = shutil.ignore_patterns("__pycache__")
+    left, right = tmp_path / "src", tmp_path / "plug"
+    shutil.copytree(SKILL_DIR, left, ignore=ignore)
+    shutil.copytree(SKILL_DIR, right, ignore=ignore)
+    _check_file_sets(left, right)
+    (right / "refs/extra.md").write_text("x", encoding="utf-8")
+    with pytest.raises(AssertionError):
+        _check_file_sets(left, right)
+    (right / "refs/extra.md").unlink()
+    (right / "refs/unattended.md").unlink()
+    with pytest.raises(AssertionError):
+        _check_file_sets(left, right)


Codegraph context
index_state: fresh
checked_at: 2026-12-14T17:35:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-733
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-733
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: the test file reads src/superclaude/commands/implement.md, SKILL.md, refs/unattended.md, scripts/unattended_report.py and their plugin copies. The implementer's phrase deviation (live text 'leftover non-flag text with no existing path') was recorded as a note in the first review.

Delta diff from the previous reviewed tree (empty on the first review): diff --git aa/tests/skills/test_implement_unattended.py b/tests/skills/test_implement_unattended.py
index 9776b69a5..736745724 100644
--- aa/tests/skills/test_implement_unattended.py
+++ b/tests/skills/test_implement_unattended.py
@@ -938,12 +938,32 @@ def test_files_with_additions_only_lose_no_line(rel, base):
     _check_pre_change(rel, old, _text(_REPO / rel))
 
 
+def _check_edits_not_stale(rel: str, base_text: str, cur_text: str) -> None:
+    """Each allowed edit is a line of the base (branch not yet merged), or the change
+    is already in the base (merged). The merged fact: the base has no line the live file
+    lacks (`_removed` is empty), true only once the edits are in the base."""
+    if not _removed(base_text, cur_text):
+        return
+    old = [ln.strip() for ln in base_text.splitlines()]
+    for prefix, _ in _EDITS[rel]:
+        assert any(ln.startswith(prefix) for ln in old), (rel, prefix)
+
+
 def test_the_allowed_removals_are_exactly_the_edited_lines(base):
-    """Every allowed edit matches a real base line, so the list cannot go stale."""
-    for rel, edits in _EDITS.items():
-        old = [ln.strip() for ln in _base_text(base, rel).splitlines()]
-        for prefix, _ in edits:
-            assert any(ln.startswith(prefix) for ln in old), (rel, prefix)
+    """Every allowed edit matches a real base line, or the change is merged, so the
+    list cannot go stale."""
+    for rel in _EDITS:
+        _check_edits_not_stale(rel, _base_text(base, rel), _text(_REPO / rel))
+
+
+def test_staleness_check_passes_before_and_after_the_merge_and_fails_when_stale():
+    rel = "src/superclaude/commands/implement.md"
+    old = '4. On skill return, print the ledger path\nargument-hint: "<path-or-prompt> [--resume]"\n'
+    new = "4. On skill return, print the ledger path (plus)\nnew line\n"
+    _check_edits_not_stale(rel, old, new)  # before the merge: the prefix is in the base
+    _check_edits_not_stale(rel, new, new)  # after the merge: the base has the new text
+    with pytest.raises(AssertionError):  # neither the old prefix nor the new text
+        _check_edits_not_stale(rel, "unrelated line\n", new)
 
 
 def test_pre_change_check_fails_when_a_line_is_removed_or_reworded():

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T11.AC1 at=tests/skills/test_implement_unattended.py:941 anchor=tests/skills/test_worker_contract.py:2557 chk=n,y,n,n family=merge-base-staleness fix=compare against the plan's start commit efed62954871889d4e4d5dddef1d61839bcbda4c (skip when it does not resolve), or skip the staleness check when no listed prefix is found because the base already holds the change first=start origin=new: the staleness check requires every _EDITS prefix to be a line of the merge base; after this branch merges, the merge base is integration's own tip, which no longer has the old lines, so the test fails on integration and every later branch and the claim that the list cannot go stale becomes a false failure.

Saved-probe re-check hit locations (may be empty): 796:_EDITS = {
822:_EDITS["plugins/superclaude/commands/implement.md"] = _EDITS[
825:_EDITS["plugins/superclaude/skills/sc-implement-protocol/SKILL.md"] = _EDITS[
845:def _merge_base():
855:def _base_text(base: str, rel: str):
862:    found = _merge_base()
892:    allowed = [list(e) for e in _EDITS.get(rel, ())]
911:    old = _base_text(base, f"src/superclaude/skills/sc-implement-protocol/{rel}")
927:@pytest.mark.parametrize("rel", sorted(_EDITS))
929:    old = _base_text(base, rel)
936:    old = _base_text(base, rel)
948:    for prefix, _ in _EDITS[rel]:
954:    list cannot go stale."""
955:    for rel in _EDITS:
956:        _check_edits_not_stale(rel, _base_text(base, rel), _text(_REPO / rel))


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
