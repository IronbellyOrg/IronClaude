# Round 2 rebuttal: advocate for variant 2 (reviewer-2-card, persona qa)

"Plan" = `TASK-WF-plan06UpdateList-20261225-233416.md`, "source" = `source.md`, V1 and V2 = the two review cards. No test, installer or git command was run.

## Response to criticisms

1. **V2 missed the hidden doctor line** (a plain `superclaude doctor` does not name the unreadable file). Conceded in Round 1 and still conceded.
2. **V2's test-filter correction leaves the command to the reviser.** Conceded. V1 gives a usable filter.
3. **V2's "keep the full-file check in Task 5" adds nothing.** Conceded: plan lines 119 and 124 already require it.
4. **V2's coverage-record finding changes no plan text; its 42-row pass raised neither the temporary-home nor the changelog-commit point.** Conceded. The finding is a Note.
5. **V2 raised nothing on the cross mark, the stand-in name or the Task 5 test file.** Conceded for the first two. The third is only a Note (item 7).
6. **Blocking on the unreadable-file test is "arguable" because plan line 99 already requires the failure** (the blind re-grader of my card). Rejected: line 99 is right, but the checks at lines 48 and 104 accept a wrong build. An acceptance check has to change, which the Decision rule names.
7. **The first rebuttal declines my concession on the coordinator branch tests.** It is right and I withdraw the concession. V1's claim that the criterion "cannot fail because of this change" is false (see New evidence). Plan line 126 is literally true and the check works; it only omits that the start-check tests use a stand-in package. Note, not Blocking.

## Updated assessment of the other variant

V1 is the stronger card after its defence: three real blocking defects against V2's two, and a usable fix for each. Its advocate's own corrections are sound (Decision, not Missing, for the unreadable-file test; the coordinator-test finding overstated). V2 keeps the better rule and failure story for the unreadable-file test only.

On the full test run keeping the real home (point E-2) both Round 1 statements graded it Blocking, mine included. I withdraw that: plan line 22 follows the written order the orchestrator reports from the person who approves the plan (not verified by me in a file), and the new tests set their own temporary home or folders.

## New evidence

- **The coordinator test file does run the real `main.py`, twice** (read, not run). The script at `tests/cli/test_coordinator_standing_branch.py:621-648` imports `superclaude.cli.coord_standing`, so `src/superclaude/cli/__init__.py:13` loads `main.py`; the test asserts the process died by SIGKILL (`:670`), so a failed import would fail it. The start check at `:693-699` imports `superclaude.cli.sweep.ledger`; the `repos` fixture commits only `a.txt` and `b.txt` (`:60`) and that test installs no stand-in, so it gets the installed package and asserts `starts` is True (`:700`).
- **The doctor repair uses an existing path.** `doctor.py:223` already returns a `warnings` key for another check, and `main.py:547` skips a detail already printed as a warning, so nothing prints twice.
- **The cross-mark wording is safe.** None of the failures returned by `install_skill.py` (`:33`, `:36`, `:47-51`, `:55-58`, `:68`, `:103`) starts with the mark.
- **The real-`codegraph` point is verified.** `install_codegraph.py:104-115` runs `--version` on a copy found on PATH (or in `~/.local/bin`, which is under the temporary home). Plan line 43 therefore contradicts line 36 ("no real program") on a machine that has it. I raise my grade from Note to Medium.
- **Not verified:** whether the full existing suite writes into the real home. A search of `tests/conftest.py` finds no `HOME` setting. That is about the suite, not this plan, and stays open as unchecked.

## Final positions

"Agree" means agreement with the exact plan change in the first rebuttal (`round2-variant-1.md`).

| Point | Superior / verdict | Final grade | First rebuttal's change |
|---|---|---|---|
| S-001 card shape | V1, slightly | no finding | Agree (none) |
| C-001 Task 2 test filter | V1 (same defect, better fix) | Blocking (Decision) | Agree |
| C-002 unreadable-file test | V2 | Blocking (Decision) | Agree (its `warnings` assertion goes with C-003) |
| C-003 hidden doctor line | V1 | Blocking (Decision) | Agree |
| C-004 coordinator tests | V1 looked, but overstated | Note | Agree, with the path spelled out (below) |
| C-005 cross mark | V1 | Medium | Agree |
| C-006 stand-in name | V1 | Medium | Agree |
| C-007 omitted coverage row | V2 | Note | Agree (none in the plan) |
| X-001 is the doctor change delivered | V1 | counted in C-003 | Agree |
| X-002 Missing or Decision | V2 | counted in C-002 | Agree |
| A-001 two exclusions suffice | QUALIFY: right for new tests; existing tests not run | no separate finding | Agree (none) |
| A-002 only the check is missing | QUALIFY: line 99 also sends the name to `details` only | no separate finding | Agree |
| E-1 same as C-003 | ACCEPT as duplicate | counted in C-003 | Agree |
| E-2 full run keeps the real home | REJECT as a plan defect | Note | Agree, plus the departure named (below) |
| E-3 changelog as own last commit | ACCEPT | Medium | Differ (below) |
| E-4 command written in two pieces | ACCEPT the observation | Note | Agree (none) |
| E-5a list test runs real `codegraph` | ACCEPT | Medium | Agree |
| E-5b "new files where possible" | REJECT | no finding | Agree (none) |

Changes I would make differently:

- **C-004 (optional):** in the proposed sentence, write "its script at `tests/cli/test_coordinator_standing_branch.py:621`". A bare `:621` there reads as a line of `branch.py`, the file named just before.
- **E-2 (optional):** replace "The executor's full run before the commit is not changed by this." with "The executor's full run before the commit is the repository's normal regression run and keeps the normal environment, as the coordinator ordered; this departs from the source's temporary-home rule for every run (`source.md:76`)."
- **E-3:** replace "take in `origin/integration` before the commit and never while a task is open. The Task 6 changelog entry is written last." with "take in `origin/integration` before each commit and never while a task is open. The Task 6 changelog entry is committed on its own, as the last commit, after taking in the newest `origin/integration`." This matches `source.md:81-82`; the first rebuttal keeps "before the commit", which assumes one commit.

Result: three Blocking findings (C-001, C-002, C-003) and four Medium (C-005, C-006, E-3, E-5a).
