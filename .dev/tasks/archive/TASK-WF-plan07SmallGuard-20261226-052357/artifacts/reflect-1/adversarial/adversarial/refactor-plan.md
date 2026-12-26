# Refactoring Plan: merged verdict for the review of the rebuilt plan of issue 1766, part 07

## Overview

- Base variant: reviewer-1-card (persona analyzer), `variant-1-original.md`
- Incorporated variant: reviewer-2-card (persona qa), `variant-2-original.md`
- Planned changes: 7. Rejected: 6. Overall risk: Low (the output is a merged list of findings; nothing is executed)
- Output: `merged-verdict.yaml` in this folder, in the shape of the merged verdict of the first review: `.dev/tasks/archive/TASK-WF-plan07SmallGuard-20261226-042844/artifacts/reflect-1/adversarial/merged-verdict.yaml`
- "Plan" below means `.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md`; "source" means `source.md` beside it; "init_lite" means `src/superclaude/cli/init_lite.py`.
- `ID` below means `tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback`. Every fix text that goes into the plan spells it out in full.
- Verdict of the merged list: FAIL (three blocking findings, three Medium, one Note). Convergence 0.92 (12 of 13 diff points by agreement of both advocates, the grade and repair of C-004 by the judge; 9 of 9 probe items settled in Round 3).
- Nobody ran a test, the installer or the proposed helper: every pass and fail prediction in the fixes below comes from reading the code.

## Planned Changes

### Change 1: keep base F1 (with `.claude` itself a link, the scaffold check lets a write into the real folder through) as blocking, with probe items INV-005 and INV-006 in the fix. Finding id B1

- Source: base F1. Not raised by reviewer-2-card.
- Grade after the debate: Blocking (Safety). Affected action: `superclaude init-lite --scaffold` replaces an entry inside the folder the project's `.claude` links to. `blocking_flag_correct: true`.
- Claim: "With `.claude` itself a link to a folder D, a `refs` link straight to `D/skills/x` and a `README.md` there that links outward, both checks pass and `superclaude init-lite --scaffold` replaces the entry inside the real `.claude` folder (when that `README.md` link points at nothing, or with `--force`). The helper of plan lines 81-97 compares each step only with the spelled path `<root>/.claude`. The planned cases also pass a build that drops the old check."
- Citations: plan 78-100; plan 43-49; source 107-138; `src/superclaude/cli/init_lite.py` 206-216 and 229-233.
- Rationale: C-001 (97%) and X-001, conceded by the Variant 2 advocate in both rounds; blind calibration 0.98. The old check resolves the whole target (init_lite line 206) and so follows `README.md` out of D; the helper never compares with D; `os.replace` (line 233) then replaces the link itself. Round 3, both advocates: the plan must say that it departs from the source (INV-005), and the new cases must be fully defined (INV-006). The base card's sentence that the linked-`.claude` case also pins the old check was conceded as wrong; a sixth case pins the old check instead (both advocates, Round 2), and it is kept inside this finding because the base card raised that gap inside its F1.
- recommended_fix:
  - Plan lines 81-88 (the helper): the docstring becomes `"""True when following ``folder`` one link at a time touches ``root/.claude`` or the folder it links to."""`; after `claude = root / ".claude"` add the line `real = claude.resolve()`; the test `if here.is_relative_to(claude):` becomes `if here.is_relative_to(claude) or here.is_relative_to(real):`. Plan line 78: "answers true as soon as a step lies in `<project root>/.claude`" gains "or in the folder `.claude` links to".
  - After plan line 22 add the bullet: "Two departures from the source, found by the review of this plan: the helper `_leads_into_claude` also refuses a step inside the folder `.claude` links to, and the scaffold test has six cases, not four, so the failing-first run shows nine failing and five passing, not seven and five."
  - Plan line 43: "parametrized over four cases" becomes "parametrized over six cases". After plan line 47 add two cases:
    - `Case "linked-claude": the project's `.claude` folder is moved to `tmp_path / "real-claude"` and `.claude` is a link to it. `.dev/superclaude/project-guidance/` is a real folder, `refs` inside it is a link straight to `tmp_path / "real-claude" / "skills" / "x"` (a real folder the test creates), and `README.md` in that folder is a link to `tmp_path / "missing.md"`, which does not exist. In this case the record of the next bullet is taken of `tmp_path / "real-claude"`, not of the `.claude` link.`
    - `Case "claude-md-link": `.dev/superclaude/project-guidance/` is a real folder and `SKILL.md` inside it is a link to the project's `CLAUDE.md`. No `--force`. This case pins the old check `_is_protected_context_path`, which refuses it; the helper does not.`
  - Plan line 48: "It asserts in all four cases" becomes "It asserts in all six cases".
  - Plan line 49: the list `"project-guidance", "refs" and "entry-link"` becomes `"project-guidance", "refs", "entry-link" and "linked-claude"`; the bracket `(in case "refs" and "entry-link", ...)` becomes `(in the cases "refs", "entry-link" and "linked-claude", ...)`; and the line gains: `In case "linked-claude", `real-claude/skills/x/README.md` is still a link. In case "claude-md-link", `refs/README.md` does not exist under `.dev/superclaude/project-guidance` and `CLAUDE.md` holds the same bytes as before.`
  - Counts: plan line 24 "The four cases" becomes "The six cases"; plan line 67 "these seven cases failing: all four cases" becomes "these nine cases failing: all six cases"; plan line 68 "the seven failing cases" becomes "the nine failing cases"; plan lines 109 and 110 "all four cases" become "all six cases".
- Risk: Low for the review output. For the build: the helper is still untested code on a safety path; the six cases are its only check. Predicted, not run: "linked-claude" fails on today's code and with the helper as printed, and passes with the repaired helper; "claude-md-link" fails today (exit code 0, `refs/README.md` written) and fails for a build that drops the old check.

### Change 2: keep base F2 (the by-hand acceptance line cannot pass) as blocking. Finding id B2

- Source: base F2. Not raised by reviewer-2-card.
- Grade after the debate: Blocking (Decision): the acceptance line at plan line 111 ("the same listings before and after ... for the seeded home") cannot be met by the command of plan line 106. `blocking_flag_correct: true`.
- Claim: "The by-hand run of plan line 106 starts a second `uv run` under the seeded home, so `uv` creates its cache folder there and the before and after listings of the seeded home, which plan line 111 requires to be equal, differ."
- Citations: plan 26; plan 106-111; source 69-74.
- Rationale: C-002 (90%), conceded by the Variant 2 advocate; blind calibration 0.78. On this machine `uv cache dir` follows the home folder and no override is set. Not run.
- recommended_fix: Plan line 106: replace "`uv run superclaude init-lite --context-optimized --scaffold --project-root <that project>` is run through `superclaude evidence capture --kind command`." with "`superclaude init-lite --context-optimized --scaffold --project-root <that project>` is run through `superclaude evidence capture --kind command`. The command follows the prefix directly, whose own `uv run` supplies the program; there is no second `uv run`, which would create `uv`'s cache folder in the seeded home."
- Risk: Low.

### Change 3: add reviewer-2-card F1 (the dependents run starts real outside programs) as blocking, with probe items INV-001, INV-002, INV-003 and INV-009 in the fix. Finding id B3

- Source: reviewer-2-card F1. Not raised by the base card.
- Grade after the debate: Blocking (Safety). Affected action: the test command of plan line 149 and the full test run of plan line 29 run `ID`, which runs the real installer with only the codegraph step replaced. `blocking_flag_correct: true`.
- Claim: "The dependents run of plan line 149, and every other pytest run that collects `tests/cli/test_install_failures.py`, runs a test that calls the real installer with only the codegraph step replaced; its browser step starts `npx ... playwright install chromium` and its Orca step can start `orca`, against the source's rule that no test uses the network. The temporary home does not prevent it, and plan lines 26 and 29 do not put the full run under the temporary home at all."
- Citations: plan 149; plan 26; plan 29; source 61-62; `tests/cli/test_install_failures.py` 117-139; `src/superclaude/cli/install_user_setup.py` 618-643 and 706-717.
- Rationale: C-006 (93%) and A-003; the Variant 1 advocate raised its own grade for it to Blocking in Round 2; blind calibration 0.95. `npx` is at `/usr/local/bin/npx` on this machine and `/opt/google/chrome/chrome` is absent, so the download path is reachable. Round 3, both advocates: the rule must cover every pytest run on this machine (INV-001), a run must prove the test was left out (INV-002), the full run needs the temporary home (INV-003), and the pull request must say the test was left out locally (INV-009). Text: the second advocate's, the stricter one.
- recommended_fix:
  - Plan line 26: "Each pytest command a task of this plan names is started as" becomes "Each pytest run on this machine is started as".
  - Plan line 29: replace the first two sentences ("While building, run only the affected test files. The full test run happens once, ... not to a task.") with: "While building, run only the test files a task names. The full test run happens once, before the first commit, on a tree that holds commit 704c96b49 (the repair of the nine session-settings tests), and belongs to the executor's regression gate, not to a task. Every pytest run on this machine, whoever starts it (a task, the executor's own checks, a reviewer, the full run), starts with the command prefix above and passes `--deselect ID`, because that test runs the real installer with only the codegraph step replaced and so starts real outside programs; `make test` and a bare `uv run pytest` are not used. The full run is `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest --deselect ID`. Before it, the same command with `--collect-only -q` added reports `1 deselected`; if it does not, the full run is not started. A test that fails only under the temporary home is reported to the coordinator; neither the prefix nor the `--deselect` is dropped to get a pass. The criteria below leave the `--deselect` out as they leave the prefix out, except the one that spells it." (`ID` written in full in both places.)
  - Plan line 149 becomes: "The dependents keep working, without an edit to those files: `uv run pytest tests/unit/test_cli_install.py tests/cli/test_install_failures.py tests/cli/test_update_command.py -q --deselect ID` passes and its result line says `1 deselected`. The same command with `--collect-only` is run first and reports `1 deselected` (`src/superclaude/cli/main.py:209`, `:240`, `:409`, `:430` only print the message)." (`ID` written in full.)
  - Plan line 32: append "Also say that `ID` was left out of every local run because it starts real outside programs, and that the CI test job (the automatic checks on the pull request) is expected to run it." (`ID` written in full.)
- Risk: Low for the review output. For the build: the coordinator's order names one full test run; this repair leaves one test out of it. The full run under the temporary-home prefix was done for parts 03 and 06 (`.dev/issues/1766/gate-1801-record.md`, `.dev/issues/1766/gate-part06-record.md`); only the run with that one test left out is untried (corrected after the evidence validator). The approval request for the plan must name the left-out test.

### Change 4: keep base F3 (the advice words of the new note are untested), lowered to Medium, with probe item INV-008 in the fix. Finding id M1

- Source: base F3. Not raised by reviewer-2-card.
- Grade after the debate: Medium (the base card said Blocking (Missing); `blocking_flag_correct: false`). Plan lines 139-140 require the advice words; only their test is missing.
- Claim: "No test checks the advice words of the new agent and template note. A build that prints only the count and the names passes every test, although plan line 139 and the source require the note of the core installer."
- Citations: plan 61; plan 139; source 27; `src/superclaude/cli/install_core.py` 117-121.
- Rationale: C-003 (90%); lowered by both advocates and the blind calibrator (0.90, medium). Round 3, both advocates: asserting two short phrases still passes a note that drops "run with --force or" (INV-008), so the whole bracket is asserted.
- recommended_fix:
  - Plan line 61: inside the checks made when `row.kept_note`, add the assertion ``"(run with --force or `superclaude update` to refresh; a differing file is saved as <name>.bak.<time> first):" in message``.
  - Plan line 139: replace "one line that starts `⚠️  <n> kept agent(s) differ from this version and were NOT updated (run with --force or` and ends with the same hint about `superclaude update` and `<name>.bak.<time>`" with "one line that starts `⚠️  <n> kept agent(s) differ from this version and were NOT updated` and ends with the bracket of the core note word for word: ``(run with --force or `superclaude update` to refresh; a differing file is saved as <name>.bak.<time> first):``".
- Risk: Low.

### Change 5: keep base F4 (the Goal and the changelog claim more than the check covers) as Medium, with probe item INV-004 in the fix. Finding id M2

- Source: base F4. Not raised by reviewer-2-card.
- Grade after the debate: Medium (the base card's findings block said MINOR; the judge settled Medium, both advocates accepted in Round 3). `blocking_flag_correct: true` (not blocking).
- Claim: "The Goal, the Constraints and the changelog bullet say the command refuses when the way to a scaffold file passes through `.claude/`. The helper walks only the file's folder (`target.parent`), so a scaffold file that is itself a link through `.claude/` to an outside place is not refused. Nothing is written into `.claude/`; only the claim is too wide."
- Citations: plan 15; plan 23; plan 100; plan 161.
- Rationale: C-004 (70%, settled by the judge): keep `target.parent`, because source line 109 prescribes that call and passing `target` would newly refuse a user's own link that harms nothing; narrow the sentences. Round 3 (INV-004): plan line 23 has the same wide wording and is copied into the pull request; the letter-case limit goes wherever the limit is stated; "a protected path" is spelled out for a user.
- recommended_fix:
  - Plan line 23, first two sentences become: "Limit of the scaffold check, stated wherever the check is described: it follows the way to each scaffold file's folder one link at a time and refuses when a step lies in the project's `.claude/` folder or in the folder `.claude` links to; it also refuses a scaffold file that finally points at `CLAUDE.md`, `.mcp.json` or a file under `.claude/`. Not checked: a link that points straight at a folder outside `.claude/`, which a link inside `.claude/` also points to; and, on a disk that ignores letter case, a link that spells `.claude` in other letter case (not tried)."
  - Plan line 15 (Goal): "when the way to a scaffold file passes through the project's `.claude/` folder, link by link" becomes "when the way to a scaffold file's folder passes through the project's `.claude/` folder (or the folder it links to), link by link, or the file finally points at `CLAUDE.md`, `.mcp.json` or a file under `.claude/`"; after the last sentence add "On a disk that ignores letter case, a link that spells `.claude` in other letter case was not tried and may not be refused."
  - Plan line 161 (changelog bullet): "when the way to a scaffold file passes through the project's `.claude/` folder by a link" becomes "when the way to a scaffold file's folder passes through the project's `.claude/` folder (or the folder it links to) by a link, or the file finally points at `CLAUDE.md`, `.mcp.json` or a file under `.claude/`"; after the last sentence add the same letter-case sentence.
- Risk: Low.

### Change 6: keep base F5 (after a rollback of the pinned version the cleanup can delete the newer folder in the same run) as Medium, with the repair changed. Finding id M3

- Source: base F5 (the base card's advisory correctness gap). Not raised by reviewer-2-card.
- Grade after the debate: Medium. `blocking_flag_correct: true` (not blocking).
- Claim: "When the pinned version is set back to an older folder the receipt lists, while `current` points at a newer one, the reuse path leaves `fresh` as it is, so the cleanup of the same run can delete the newer folder. The download path would keep it one more run."
- Citations: plan 123; source 147; `src/superclaude/cli/install_codegraph.py` 368-404.
- Rationale: C-005 (90%) and X-002. The base card's own repair ("set `fresh` true whenever a link moves") breaks the fourth call of the plan's reuse test (plan line 54), conceded by its advocate. Both advocates: no code change, because source line 147 prescribes the rule; record the limit.
- recommended_fix: After plan line 125 add the bullet: "Known limit, not changed here: when the pinned version is set back to an older listed folder while `current` points at a newer one, `fresh` is left as it is, so the cleanup of the same run can delete the newer folder."
- Risk: Low.

### Change 7: record probe item INV-007 (a sentence about link loops proposed in the debate was too broad) as a Note. Finding id N1

- Source: probe item INV-007.
- Grade: Note. No change to the plan: the sentence was a proposal of the debate and is not added; plan line 104 already states the known behaviour of a link loop.
- Claim: "A sentence proposed in the debate said the helper refuses a link loop after 40 links. The helper receives the file's folder, so it never sees a loop at `SKILL.md` or `README.md` itself. The sentence is not added to the plan."
- Citations: plan 104; plan 100.
- recommended_fix: none.

## Changes Not Being Made

- R1: pass `target` instead of `target.parent` to the helper (the Variant 1 advocate's repair for C-004). Rejected by the judge: source line 109 prescribes the call, and it would newly refuse a user's own link that harms nothing.
- R2: narrow `PATH` so that `npx` is not found (a repair proposed for C-006). Rejected: `npx` is in `/usr/local/bin`, and a `PATH` without that folder also loses `pytest`'s own needs; replaced by `--deselect`.
- R3: set `fresh` true whenever a link moves (the base card's repair for F5). Rejected: it breaks the fourth call of the reuse test of plan line 54; conceded by the Variant 1 advocate.
- R4: the base card's sentence that the linked-`.claude` case also pins the old check. Rejected: with the repaired helper that case is refused by the helper alone; the case "claude-md-link" pins the old check.
- R5: the base card's grade Blocking (Missing) for F3. Rejected: lowered to Medium by both advocates and the blind calibrator.
- R6: reviewer-2-card F2 (the coverage record of this review omits source clauses) as a finding. Rejected: it concerns the review's own record; the plan carries those clauses (C-007, both advocates). Also S-001, E-3 and E-4 of the diff analysis: no finding.

## Probe items

- INV-001, INV-002, INV-003, INV-009: settled in Round 3, in finding B3.
- INV-005, INV-006: settled in Round 3, in finding B1.
- INV-004: settled in Round 3, in finding M2.
- INV-008: settled in Round 3, in finding M1.
- INV-007: settled in Round 3, finding N1.

## Owed to the coordinator's follow-up list (not findings on the plan)

- The existing test `ID` starts real outside programs in every full run, including the runs of parts 01 to 06; it should replace the user-setup step, as other tests do. The rest of the suite was not searched for other such tests.
- The temporary file in `_atomic_write` (init_lite lines 230-232) is not checked for a planted link.
- The `fresh` gap after a rollback (finding M3) stays open as a known limit.
