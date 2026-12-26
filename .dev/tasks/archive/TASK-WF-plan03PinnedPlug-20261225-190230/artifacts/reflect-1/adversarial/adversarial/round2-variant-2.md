model_observed: claude-sonnet-5-6
## Response to criticisms

The criticisms of Variant 2 (the coverage card, my side) mostly stand. I concede:

- It offers no fixes.
- Its table says "Drift, Medium" for findings its text calls blocking.
- Its fifth finding is about the review's own requirements table, not the plan.
- It missed the two out-of-date documents and the question of which commit Claude Code records.
- It wrongly counted the notice test as part of the filter defect.
- The broken opt-out test is a "Decision" problem, not a "Missing" one.
- Its count of four blockers is two too high.

## C-002 decision (isolating the home folder before the code is loaded)

**Medium. I withdraw "Blocking (Decision)".**

The Variant 1 evidence holds:

- The settings merge (installer lines 243-307) reads no environment variable.
- Lines 533 and 599 only pass the environment to program calls that the tests replace.
- The browser test setup clears both folder overrides that lines 563-566 read (test lines 1122-1123).
- The one existing test that runs the whole setup without a home argument replaces all six steps (test lines 627-660).

Correcting plan line 23 would change how commands are started. No result, acceptance check or product behaviour would change, and no planned run reaches the real home, so it is not a Safety finding either. It is still a real defect: a forgotten replacement would have no backstop.

## X-001 and C-001 decision (the fresh-install check, source check 4)

**Strongest case for blocking.** Source line 66 names the check. It is the only one that shows Claude Code accepts the new plugin entry. The coordinator's instruction is wording for the pull request, not a waiver, and "until then" means the check is still owed. Plan lines 166 and 169 put a settings merge where source line 90 asks for "the result of the by-hand check".

**Strongest case for Medium.** This work may not run it. The plan names it, says it was not run and why, and does so on the approver's instruction. The pull request cannot close the sub-issue, and only the coordinator, who knows the check is unrun, can.

**Mine: Medium.** This changes my Round 1 grade because of two facts I did not have then: the deferral was instructed, and merging cannot close the sub-issue. The source names the check and where to run it, not who or when. What is missing is a written closing condition and a runner. It would be blocking if the plan claimed the settings merge satisfied check 4, or if the pull request closed 1801.

## Check of the seven fixes

1. **Accept** (also switch off the new plugin in the opt-out test, and widen the cited lines to `:282-323`).
2. **Accept.** The filter drops only the new browser test. The other browser tests were not selected anyway.
3. **Wrong position.** Items (a) and (b) on line 34 are one sentence, so inserting after (a) breaks it. Append at the end of line 34:
   > Under the same heading, also say that the by-hand result is a run of the settings merge only and is not acceptance check 4, and that sub-issue 1801 is not ready to close until check 4 has been run on a throwaway workspace other than this machine and its result is posted on the sub-issue. Name the sub-issue only with a "Refs" line. Ask the coordinator who runs check 4.

   Also change line 166 to: "Then save this build's evidence (closing the sub-issue also needs acceptance check 4, see Constraints):".
4. **Too weak.** "Already installed" can be missing because another default plugin failed (lines 519-520), and the success message lists every wanted plugin, not what ran (line 558). Use:
   > That person also records the `gitCommitSha` held for `understand-anything@ironclaude` in the workspace's `~/.claude/plugins/installed_plugins.json`, runs `superclaude install` a second time and records the plugin step's whole message. Expected: the pinned commit and "already installed".
5. **Command looks sound; scope wording needs tightening.** `tests/conftest.py` reads no home folder, and the test file reads `HOME` only from the environments it is handed. "Each by-hand command" would also catch Task 1's git reads. On line 23 use:
   > Every pytest run this work makes, and the Task 6 by-hand command, starts with a temporary home and no folder overrides: `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest ...` (`python ...` for the by-hand command).

   On line 169, replace "one `uv run python` command" with "one command, started as the Constraints section says but with `HOME` set to that folder,". I have not tried the full suite under an empty home.
6. **Line list is incomplete.** The reference document also says the check can raise at lines 367, 1284, 1328, 1519, 1624, 1705 and 2007. Drop its line numbers:
   > Say that `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (in several sections, including limitation L32 and owner question C3) and `docs/designs/issue-watcher.md` (lines 106 and 640) still say the installer's Orca check raises on some odd replies, that this work does not change them, and that it makes the change question C3 asks about.

   Leaving the documents unedited agrees with plan lines 19 and 199.
7. **Accept.** Both test files exist and match plan line 31 and source line 87.

## Per-point final positions

- **S-001** (verdict line): Variant 2; Note.
- **S-002** (labels and fixes): Variant 1; Note.
- **C-001** (fresh-install check): QUALIFY, the gap is real; Medium.
- **C-002** (home-folder isolation): QUALIFY, the gap is real; Medium.
- **C-003** (review method): QUALIFY, both methods found things; not a finding.
- **X-001** (is the check blocking): Variant 1; not blocking.
- **X-002** (extent of the filter defect): Variant 1; Blocking (Decision: Task 3's acceptance check).
- **A-001** (the opt-out test will fail): ACCEPT; Blocking (Decision: source acceptance check 3).

## New evidence

- The Variant 1 advocate says plan line 79 forbids other line changes in the test file. It limits Task 2 only. The command-line fix is still the simpler one.
- Plan line 166 calls the settings-merge log "evidence for closing the issue" and never mentions check 4. Fix 3 as first written would have left that in place.

Not checked: I ran nothing, including the proposed commands, so the test failures and the command's behaviour come from reading the code.
