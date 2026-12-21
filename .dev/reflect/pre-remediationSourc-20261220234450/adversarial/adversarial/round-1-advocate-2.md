### Variant 2 Advocate (sonnet:qa) — Round 1

**Position summary**

Variant 2 is right that the scope contradiction blocks and that the lint/type gap is real. But I checked its "blocking" grade on the lint gap against the repository and it is over-graded. Variant 1 has stronger grounding and repairs. I argue Variant 2's strengths where they hold and concede the rest.

**Steelman of Variant 1**

Variant 1 read the real files: `fsm.py`, `conflicts.py`, `SKILL.md`, `conflict-mechanical.md`, five test files and the fixtures. It confirmed the plan's line anchors, so its "the plan's facts are true" verdict carries weight. It names the two unlisted test files and gives repairs. It finds a defect Variant 2 never saw: a fenced line starting `ls-remote` fails `test_allowed_tools_cover_every_program`. It also grades by consequence, putting only the scope contradiction at blocking. That is the stricter reading of the grading rule.

**Strengths claimed (Variant 2)**

1. F2 is a real blocker. `source.md:32` limits the change to the listed Files. Task 2 (plan line 41) edits `test_conflicts_core.py` and Task 4 (plan line 68) edits `test_conflict_sync_protocol.py`. Neither is in `source.md:11-22`. The cited lines are correct.
2. `REPORT.md:100` lists `test_conflicts_core.py` only as a test that must keep passing, so the wider report does not authorize the new test. Its reasoning that usefulness does not authorize widening the file list is sound.
3. F1 is a real gap. `source.md:33` requires "No new lint or type errors introduced". `grep` finds no lint, ruff or mypy step anywhere in the plan.
4. F3 is accurate. `coverage-matrix.yaml:13-35` has no row for `source.md:48-50` or `:57`. Its Note grade is correct, because the plan carries both at lines 23 and 114-116.

**Weaknesses identified in Variant 1**

1. F3 (missing REQ ids) is graded Major. Task 6 and Task 7 deliver both criteria in substance (plan lines 96-97). That makes it a traceability Note or Medium at most.
2. F5 is graded Minor but is close to a Note. The existing driver already parses the fake gh JSON (`test_merge_guard_scenarios.py:127-130`), so an executor handles it.
3. F2 is graded non-blocking, which is arguably light. Following the plan's literal text for the fenced block makes the Task 4 acceptance test fail. That said, Task 4 can be repaired mid-run by adding `git`.
4. It missed the coverage-matrix gap, which is Variant 2's F3.

**Concessions (my own weaknesses)**

- **Grade inconsistency:** F1 is graded blocking, yet my own Deviations table marks F1 and F2 as MEDIUM.
- **Weak basis for blocking on F1:** Adding a `make lint` line to a task changes no named decision, required behaviour or deliverable. The `sc-implement-protocol` skill (`SKILL.md:155`) already runs "lint/typecheck/tests if present" as Q6, though `SKILL.md:13` says these are "extras, never the verdict". F1 is a real Medium, not blocking.
- **No repository reads:** I read only the plan and spec. Every cited line anchor is unchecked, and I missed C-004 and C-005.
- **F2 gives no repair and names no files.**
- **Empty `refs` on F1 and F2:** The matrix itself lists REQ-1153001 and REQ-1153002 as unmapped (`coverage-matrix.yaml:9`), and I missed that.
- **Self-report mismatch (X-002):** The card says "OpenAI ChatGPT" while the pinned model is haiku.
- **Unverified numbers:** The "25 units, 23 covered" count is unverified.

**Shared assumptions**

- **A-002: QUALIFY.** A plan-level lint line is good practice, because the source lists it as an acceptance bullet and Q6 is explicitly non-verdict. That makes its absence a Medium defect. It is not blocking, because nothing named rests on it and Q6 detects lint anyway. I did not verify the `--submit` regression gate the diff analysis mentions.
- **A-003: ACCEPT.** The plan's frontmatter names `./source.md` as its source (plan line 5), and `source.md:32` states the limit. `REPORT.md` lines 93 and 100 do not widen it, since `test_conflicts_core.py` appears there only as must-keep-passing. Choosing between "move the tests" and "widen Files" is the owner's decision, not the reviewer's.

**Point verdicts**

- **C-001:** Variant 1 is better supported (it names the files and gives a repair). Both grade it blocking correctly. 85%.
- **C-002 / X-001:** Variant 1 (non-blocking) is better supported. 72%.
- **C-003:** Variant 1 reports a real, verified absence. Its Major grade is high, but Variant 2 omits it. 75%.
- **C-004:** Variant 1. I verified the test at `test_conflict_sync_protocol.py:724-746`, the allowed set at line 40, and that `NEW_REFS` includes the mechanical ref. The observation file confirms `git` was left out of the quoted line (`live-merged-pr-observation.txt:9`). 90%.
- **C-005:** Variant 1 is correct. The fake gh prints all of `view.json` (`test_set_draft_state.py:41-46`). The value is low. 70%.
- **C-006:** Variant 2. The matrix lacks both rows, and the Note grade is right. 80%.

Not checked: the `--submit` regression gate, or `test_merge_guard_scenarios.py` beyond the grep hits.
