# Independent review 1 of the iteration-clickup design specification

Verdict: FAIL (3 blocking)

Summary: the design is complete in substance (all eight questions answered, R-INV-001 and the re-scan fixes R-1 to R-4 present, no delete, no time-entry write, no token exposure, no write before an approval line, no duplicate path found), but three cross-part contradictions change required behaviour: the result block is defined twice with different keys (B-1), 10.6 still lets a reassign write an exact assignee set (B-2), and DV-C3's rule that a rebuild can keep its approval code is contradicted by the `gen` key inside every bound file and by line 148 (B-3). 8 Medium findings and 6 Notes are recorded; none blocks.

## What I checked

Reviewer: independent (did not write the design). Date: 11 December 2026. Scope: the whole of `design-spec.md` (1,308 lines, read in full, sections 1 to 19), against `brainstorm/merged-requirements.md` (REQ), `seed-brief.md`, `brainstorm/nested/adversarial-1/adversarial/variant-brief.md`, `invariant-resolution.md` (R-INV-001), `merge-rescan.md` (R-1 to R-4) and the files the design cites. No ClickUp call was made; GitHub was read only with `gh api repos/IronbellyOrg/IronClaude/issues/<N>` (GET).

### Check (1): the design check script

`cd D && uv run --no-project python design-checks/check_design_vs_requirements.py "$PWD"` printed (exit 0):

```text
| sections 1 to 19 in order | PASS | ['1', ..., '19'] |
| first line is Status: complete | PASS |  |
| codes: every REQ name is in the design and the design adds none unlisted | PASS | REQ 31 design 31; missing []; unlisted additions [] |
| lib_modules: ... | PASS | REQ 11 design 12; missing []; unlisted additions [] |
| test_files: ... | PASS | REQ 29 design 43; missing []; unlisted additions [] |
| data_files: ... | PASS | REQ 4 design 4; missing []; unlisted additions [] |
| flags: ... | PASS | REQ 14 design 14; missing []; unlisted additions [] |
| steps S0 to S9 all named | PASS |  |
| names 1dfj1yrxh1d, 1dfj1yrxh1e, 1dfj1yrxh1f, 901715162567, CLICKUP_API_TOKEN, clickup_skill, state_root, E-CLK-UNMAPPED-MATCH, test_inv001_fresh_state_root | PASS (each) |  |
| every name of added-by-design.json appears in the design | PASS | [] |
| no em or en dash | PASS |  |
| no placeholder marker | PASS |  |
| Grounding line present | PASS |  |
| departures section has rows | PASS |  |
Result: PASS
```

The script checks names, counts and form only; it cannot see the contradictions below.

### Check (2): diff against REQ where the design claims to match it

- REQ section 8 failure table (REQ lines 497 to 519) and code list (line 522) against design 11.2 and 11.3: every exit code the design calls "REQ's" (line 829) matches (`E-CLK-AUTH` 4, `E-CLK-WRITE-UNKNOWN` 1, `E-CLK-RATE-LIMITED` 3, `E-CLK-PAGE-CAP` 3, `E-CLK-READ` 3, `E-CLK-AMBIGUOUS` 5, `E-CLK-WORKER-STALLED` 4, `E-CLK-PREVIOUS-MISSING` 2, `E-CLK-ITERATION-KEY` 5, `E-CLK-STATE-INVALID` 4, `E-CLK-UNMAPPED-MATCH` 4, `E-CLK-WRITER` 4, `E-CLK-DUPLICATE-FOUND` 1). 31 codes in both.
- REQ section 9 contract block (REQ lines 543 to 562) against design section 3's result block (lines 172 to 184) and the 12.3 block (lines 856 to 875): section 3's `counts` and `waits` lines are byte-equal to REQ lines 557 and 558; 12.3's are not (finding B-1).
- REQ section 5 item-action table (REQ line 385: "the assignee set becomes exactly the new person's id") against design section 8 (line 616) and 10.6 (line 749): 10.6 still carries REQ's wording (finding B-2).
- REQ section 9 planning escalation wording (REQ line 576) against design 12.4 (line 892): consistent, generalised to "the first `waits` entry without its last word".
- REQ section 8 rate-limit row (REQ line 500) against design 11.2 (line 769) and 14 (lines 1043 to 1044): consistent (the helper never retries a write; R-6 of the re-scan is fixed).

### Check D: facts against real files (spot checks, each read this session)

Every statement below was read at the cited line; all hold unless a finding says otherwise.

| # | Design statement (design line) | Read | Result |
|---|---|---|---|
| 1 | `clickup_claim.py` line 236 adds the claiming user (84, 107, 774) | line 236 `{"assignees": {"add": [user_id]}}` | holds |
| 2 | outer catch, no traceback, lines 239 to 242 / 241 and 242 (287, 789, 1005) | lines 239 to 242 | holds |
| 3 | `API` 73, `DEFAULT_MAX_PAGES` 74, `FIRST_PAGE` 75, `TIMEOUT_SECONDS` 76, `_REPO` 77, `ClickUpError` 80 (1039, 1065) | lines 73 to 80 | holds |
| 4 | token only in the `Authorization` header, line 109 (955) | line 109 | holds |
| 5 | `GET /user` at line 176 (669, 787, 949) | line 176 | holds |
| 6 | `match_rule`, lines 148 to 160, URL not followed by a digit (519, 660) | lines 148 to 160 | holds |
| 7 | page-cap stop lines 203 to 206; page loop 184 to 206; empty body 127 and 128; `_retry_after` 97 to 101; `skipped` 164 to 166; `ambiguous` 212 to 220; env vars 12 to 15; `pk_` line 9 | each range | holds |
| 8 | `~/.claude/WORKER-CONTRACT.md` lines 11, 20, 22, 24, 26, 34, 35, 60, 62, 63, 73 (31, 92, 163 to 166, 712, 844, 877) | each line | holds; `src/superclaude/core/WORKER-CONTRACT.md` line 24 is the never-as-worker list |
| 9 | Iteration 3 receipt: list on line 2, bare numbers on lines 19 and 28, due `2026-12-06`, parent with no assignee and no `issues`, key `parent_clickup_id` (44, 556) | whole file (33 lines) | holds |
| 10 | Iteration 4 receipt: 17 entries `1dfj1yrzvp2` to `1dfj1yrzvpj`, 5 `story` with `parent: null` and `issues: []`, 12 `subtask`, 129 issues, `source` an object (557) | `jq` over the file | holds |
| 11 | Iteration 4 preview json lines 6, 7, 9, 10, 20, 21 (925 to 928) | lines 1 to 22 | holds |
| 12 | Iteration 3 `stories.json`: 58 stories, Ryan 23, Clay 21, Leandro 12, `swill-ib` 2; Iteration 4: 129, Clay 60, Ryan 45, William 24, 22 carry "carried over from Iteration 3" (628) | `jq` group counts | holds |
| 13 | 14 stories of the Iteration 3 `stories.json` are in Iteration 4 (Leandro 8, Ryan 5, Clay 1); 3 from omitted files; 5 note-only stories 757, 770, 930, 1102, 1142 (647) | `jq` intersection of both files | holds |
| 14 | 15 story files omitted from Iteration 3 `stories.json`; `552.md`, `coder-544.md`, `infradocs-26.md`, `ironops-3.md`, `ironops-5.md` exist (559, 651) | `ls` (73 files, 58 listed) | holds |
| 15 | receipt task ids of the worked example: 733, 376, 552 on `1dfj1yrzvp7`; 825, 603, 465 on `1dfj1yrzvp8`; 618, 313 on `1dfj1yrzvpf`; Coder 552 on `1dfj1yrzvp4`; IronOps 3, 5 and InfraDocs 26 on `1dfj1yrzvpa` (632 to 647) | `jq` over the receipt | holds |
| 16 | `.dev/iterations/iteration-4/README.md` line 3: 7 to 20 December, Leandro left 4 December, planning run in IronFlow `.dev/research/release-planning-20261127/` (366, 559, 649) | line 3 | holds |
| 17 | `1797760800000` ms is 2026-12-20 10:00 UTC (945) | `date -u -d @1797760800` | holds |
| 18 | `tests/skills/test_worker_contract.py` lines 89 and 90, 978, 1577; `test_how_we_work_routing_table.py` line 27; `test_routing_refresh.py` line 37 (1147, 1187) | each line | holds |
| 19 | `test_coordinator_command.py` lines 50, 62, 71, 83, 94; `test_coordinator_protocol.py` lines 29, 30, 47, 183, 269 (and `MAX_ALLOWED_ROWS = 12`, line 49); `test_clickup_claim.py` lines 3 to 5, 101, 561; `test_turn_end_marker.py` lines 25, 26 (`WINDOW_AFTER = 8`); `test_frontmatter_delimiters.py` line 14 | each line | holds |
| 20 | `coordinator.md` 75 lines, lines 20 to 22, 57 to 63, 67; `sc-closeout-protocol/SKILL.md` 127 lines; `sweep.md` line 9; `sc-issue-protocol/SKILL.md` line 102; `sc-workflow-protocol/SKILL.md` line 4 lists both Agent and Task | `wc -l`, each line | holds |
| 21 | `HOW-WE-WORK.md` rows 296 to 305 (`/sc:issue` 302, `/sc:pm` 303, closeout's "never a worker" 297); `CHANGELOG.md` line 5; `Makefile` lines 13, 48, 109, 166; `cli/issue_watch/defaults.py` line 48 (64 KB); `install_skills.py` lines 169 to 171; `contributing-code.md` line 7 | each line | holds |
| 22 | PLAN-DESIGN lines 35, 52, 60, 67, 93, 99, 132, 157, 160, 166 (plan approval at wave 10), 175, 183, 225, 231, 233 (a `clickup_skill` change marks wave 13 only), 247 to 250, 265, 388, 393, 395, 430, 437 to 446 (no `lib/worker.py`, so DV-D3 holds), 439, 454, 456, 469, 471, 473, 475, 482, 484, 490, 492, 502, 581, 591, 718, 723, 727, 730, 747, 749 to 758, 778, 806 (no `Skill` test, so DV-C2 holds), 808, 809, 851, 865, 867 (I-3 builds the wave-13 call), 873, 1065 | each line | holds |
| 23 | `/tmp/it4-clickup-push.py` lines 8, 10 and 11, 17 to 19, 23, 24, 35 to 37 (41, 42, 43, 412, 496, 507, 1063) | whole file (38 lines) | holds |
| 24 | `/tmp/it4-clickup-build.py` lines 8 to 12, 13, 19, 99 to 104, 106 to 108, 114 and 115, 121, 130, 133 and 134, 145, 151 (43, 47, 924, 1071) | each line | holds (line 129 is the issue-count line, not an acceptance line; Note N-5) |
| 25 | named repository files exist: `tests/hooks/test_estimate_agent_guard.py`, `tests/cli/test_verify_sync_hooks.py`, `tests/agents/test_agent_frontmatter_policy.py`, `tests/skills/test_model_alias_policy.py`, `tests/cli/test_install_hooks.py`, `docs/designs/sc-closeout.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `docs/user-guide/commands.md`, the developer guide, `epics/E4B-swill-ib.md`; `plugins/superclaude/skills/` has 7 folders; no `iterplan` agent and no `iter` command or skill exists | `ls` | holds |
| 26 | `ic-skill-rules-and-models.md` rows R1 to R24 at lines 13 to 36; `merge-fix-log.md` follow-ups at lines 138 to 142 | each range | holds |
| 27 | worked-example GitHub states (628 to 645): 446 completed 2026-12-01, 540 completed 2026-11-30, 699 not_planned 2026-11-27, 825 completed 2026-12-09, 733 open, 552 open | `gh api repos/IronbellyOrg/IronClaude/issues/<N>` (GET) | holds |

### Checks A to I (summary; the findings below give the detail)

- **A. Cross-part contradictions.** Codes and exits: the S0 to S9 rows of section 6, the 31-row table of 11.3 and the 12.3 outcome table agree on every exit code; step lists differ only in form (Notes). File names and schema keys: B-1, B-3 and M-3. Flags: section 3, section 14 and the command test of section 16 agree. Counts: 3 approval lines, 10 steps, 31 codes, 1 driver, 9 library modules, 5 increments agree everywhere. Intake test: section 6, 12.1 and PLAN-DESIGN lines 160, 166, 751, 873 agree. Item key, recovery line and task id forms agree in sections 2, 5, 7, 8. Closing order (comment, then status, parents last) agrees in D12, 8, 9, 10.6 and the tests. Digest recipe against the schemas: B-3. `state_root` rule: sections 5.1, 7, 11.2, 13.2, 13.6 and 19 agree.
- **B. The 29 departures.** Each was traced to the section it concerns. Reflected everywhere: DV-A1 (except a Note), A3, A4, A5, B1, B2, B4, B5, B8, B9, C2, C5, C6, C7, D2 to D8. Still stated in REQ's wording somewhere: DV-C1 and DV-C4 (section 3, B-1), DV-B3 (10.6, B-2), DV-A2 (section 6 S9 row, M-2), DV-B6 (5.4 event table, M-3), DV-D1 (section 6 S3 row, 11.2, 11.3, M-4); DV-C3 contradicts the design's own schema (B-3); DV-B7's stated reason is contradicted by S0 step 5 (M-5).
- **C. R-INV-001 and R-1 to R-4.** Present and consistent: `state_root` required with no default (lines 81, 315, 937, 968), the pre-create search in `derive` and `apply --push` refusing with `E-CLK-UNMAPPED-MATCH` exit 4 before the first POST (lines 458, 462, 522, 786, 823), `test_inv001_fresh_state_root.py` with all five cases (line 1132), C-2 builds it (line 1209). R-1 fixed: S0 step 5 settles the key before step 6 makes the run folder (line 467), the `--plan-run` form accepts the `iteration-key` ruling (line 147, intake verb flags line 1009), `next` is the same `--plan-run` command (lines 885, 897). R-2 fixed: missing previous mapping is `E-CLK-PREVIOUS-MISSING`, unreadable is `E-CLK-STATE-INVALID` for that iteration only (lines 467, 783, 785, 1144). R-3 fixed: C-0 writes are create, comment, status to closed and one `assignees.rem` try, time logged by a person by hand (line 1207). R-4 fixed: `duplicates` in the mapping, the `duplicate` event, `close-duplicate` rows under the rollover line, the search counts duplicates as mapped (lines 394, 402, 518, 522, 1131). Residual gaps are Medium (M-5, M-7).
- **E. The eight questions.** Each is answered in substance, and the table at lines 1223 to 1232 points at the right sections (checked against the seed brief, lines 19 to 26).
- **F. Safety.** No `DELETE` and no time-entry path (D8, lines 510, 1041, 1058, tests at 1123 and 1129); token read only in `lib/clickup_api.py`, never printed (lines 955, 1061, test at 1128); no ClickUp write before an approval line (`--plan-run` reaches only S0 to S4 and S9, line 469; `E-CLK-NOT-APPROVED` and the digest recheck before any call, lines 719, 752; the transport allow-list, line 1042; M-8 on the reconcile's wording); no duplicate path found (shared journal, `writer.lock`, reconcile, pre-create search, `unknown` never resent); comment then status everywhere; C-0 writes limited to the owner's yes (line 1207; M-6 on how the code enforces it). One safety-relevant wording defect: B-2.
- **G. Worked example.** The 14 table rows follow the rules and the files (rows 13 to 15 and 27 of the spot-check table); outcomes depending on later GitHub state are marked UNVERIFIED. The summary paragraph overstates (M-1).
- **H. Tests.** A duplicate on re-run (`test_reconcile_resume.py` duplicate witness, `test_inv001_fresh_state_root.py`), a printed token (`test_token_never_leaks.py`) and a deleted task (`test_no_delete_no_time.py`, `test_clickup_api.py`) each have a failing case. DV-B3 has none (part of B-2).
- **I. Readability.** Plain English, no em or en dash (script), terms mostly glossed on first use. A leftover assembly instruction remains at lines 11 to 25 (Note N-1).

### Confidence gate

- Checklist items: (1), (2), A, B, C, D, E, F, G, H, I = 11.
- Confidence: Verified: 11/11 | Unverifiable: 0 | Unchecked: 0 | Confidence: 100.0%
- Tool engagement: Read: 18 | Grep: 5 | Glob: 1 | Bash: 23 (of which 10 single read-only `gh api` GET calls; the rest are bounded read-only batch scripts under `/tmp`, cleaned up) | tavily_search: 0 | tavily_extract: 0 | web_search_fallback: 0 | web_fetch_fallback: 0


## Blocking findings

### B-1. Decision: the result block is defined twice with different keys and a different closed `waits` list

- Grade reason: Decision. The closed `waits` vocabulary and the `counts` keys are a required behaviour that `templates/build/result.md`, `data/vocabulary.json` (line 268: it holds "`outcome` and `waits` values") and the acceptance check `test_iteration_clickup_return_contract.py` ("the WC-4 worker fields and the `iteration_clickup_return` keys", line 1122) rest on. Departures DV-C1 and DV-C4 are not reflected in section 3, which still states REQ's wording (REQ lines 557 and 558, byte-equal).
- Quotes (fresh Read):
  - line 170: "**The result block of the command**, printed at the end of every run (rendered from `templates/build/result.md` ...)"
  - line 179: "`counts: {create: 0, unchanged: 0, close: 0, comment: 0, reassign: 0, leave: 0, handmade: 0, unknown: 0}`"
  - line 180: "`waits: [\"preview approval\"]     # closed list: preview approval | push approval | rollover approval | hand-made approval`"
  - line 870: "`counts: {create: 0, unchanged: 0, update: 0, close: 0, ...}`"
  - line 871: "`# closed list: preview approval | push approval | rollover approval | hand-made approval | iteration-key ruling`"
  - line 877: "The same block without the worker fields is the result block every run prints last (`templates/build/result.md`, pinned by `tests/skills/test_iteration_clickup_return_contract.py`)."
- Consequence: a builder who takes section 3 (part A) as the template has no `iteration-key ruling` word in the closed list, so the `E-CLK-ITERATION-KEY` row of 12.3 (line 885, DV-C1: `waits: iteration-key ruling`) cannot be written and the planning skill gets no escalation for that wait, and `counts.update` (DV-C4) is missing; a builder who takes 12.3 contradicts section 3. The test pins one of the two.
- Minimal fix: replace lines 179 and 180 with lines 870 and 871 word for word.

### B-2. Decision, with a safety consequence: 10.6 still says a reassign writes "the exact assignee set"

- Grade reason: Decision (the required behaviour of the `reassign` write and the scope of what the rollover line lets S7 write); DV-B3 is not reflected in 10.6, which keeps REQ line 385's wording. Following 10.6 removes an assignee that another tool added, which the skill's own boundary forbids (Safety: acting outside the declared scope).
- Quotes (fresh Read):
  - line 749 (10.6, "What each line lets the run write", column "Writes, and only these"): "the exact assignee set for `reassign`"
  - line 107 (DV-B3): "this design adds the new person and removes only the previous person's id, leaving any other assignee in place and listed; why: ... an exact set would remove it."
  - line 616: "`assignees.add` the new person's id and `assignees.rem` the previous person's id only"
  - line 62 (Will Not): "Change a hand-made task without a named approval, or remove an assignee another tool added."
  - REQ line 385: "the assignee set becomes exactly the new person's id (`add` the new, `rem` the old), read back as a set"
- Consequence: an assignee that `/sc:issue --claim` added before the preview (`clickup_claim.py` line 236, read) is in `seen.assignee_ids`, so it is not drift; an "exact set" write removes it. The transport allow-list (line 1042) admits any `PUT /task/<id>` on the row's task, so it does not stop this, and no test catches it: `test_rollover_rules.py` (line 1135) and `test_drift.py` (line 1139) have no case where a third assignee present at preview survives a reassign (the drift case covers only an assignee added after the preview).
- Minimal fix: line 749, replace "the exact assignee set for `reassign`" with "for `reassign`, `assignees.add` of the new person's id and `assignees.rem` of the previous person's id only, every other assignee left in place (DV-B3)"; add to the cases of `test_rollover_rules.py`: "a `reassign` of an item whose assignees at preview are the previous person and one added by `/sc:issue --claim` sends `add` of the new id and `rem` of the previous id only, and the read-back still holds the claim's assignee".

### B-3. Decision: DV-C3's reason is false under the design's own schemas, and the design states two opposite rules for codes after `--refresh`

- Grade reason: Decision. DV-C3 is a named departure whose stated reason is false, and the rule it sets (an approval survives a rebuild that finds nothing new) is contradicted by line 148; whether an approval still holds after a `--refresh` is a required behaviour that 10.4 and `test_approvals.py` ("a resume under unchanged files needs no new line", line 1137) rest on.
- Quotes (fresh Read):
  - line 116 (DV-C3): "a rebuild gets new codes when a bound file differs and the same code when the bound files are byte-identical ... why: the digest recipe of REQ 7 (kind, run id, machine file, owner-file hashes) holds nothing that changes on its own, so a `--refresh` that finds nothing new rebuilds the same files and the same code"
  - line 721 (10.4): "A rebuild that produces byte-identical bound files gives the same digest and the same code, and an approval of it still holds"
  - line 148: "`--refresh` takes fresh live snapshots and builds a new preview generation (new codes) before anything else."
  - line 412 (`preview.json`): "`v`, `run`, `gen`, `list_id`, ..."; line 418 (`changes.json`): "`v`, `run`, `gen`, and `rows[]`"; line 424 (`handmade.json`): "`v`, `run`, `gen`, and `tasks[]`"
  - line 436 (`state.json`): "`gen` (the preview generation, from 1, raised by `--refresh` and by a ruling that rebuilds the preview)"
  - line 702 (10.2 step 1): the machine file "is parsed and kept as a value" in the projection.
- Consequence: `gen` is inside every bound machine file and every `--refresh` raises it, so a `--refresh` can never rebuild byte-identical bound files; the example DV-C3 gives cannot happen, and a builder must choose between line 148 (every `--refresh` voids every approval) and lines 116 and 721 (an approval survives a refresh that finds nothing new). The two builds behave differently for the owner.
- Minimal fix: drop `gen` from the three machine files (lines 412, 418 and 424; it stays in `state.json` and in the journal's action ids `<gen>:<row id>`), say in 10.5 that nothing that changes per generation is printed outside an owner file's approval-lines block, and change line 148's "(new codes)" to "(new codes for each bound file that differs, 10.4)". (The other consistent fix, keeping `gen` in the files, needs DV-C3 and line 721 rewritten to say a `--refresh` or a ruling always gives new codes.)

## Medium findings (follow-up candidates)

Real defects in substance that no named decision, acceptance check or stop code rests on. None blocks.

- **M-1. The worked example's summary paragraph is not derivable by the rules.** Line 647: "No outcome here is `rolled-over-unchanged`, because Leandro left and William's two stories are not in Iteration 4" and "the 112 Iteration 4 stories that no Iteration 3 source holds are `newly-planned`". Section 8 reviews the union of both plans (line 565), and Ryan's 706, 725, 753, 774, 777 and Clay's 611 are in both `stories.json` files under the same person (`jq` intersection). Read on 11 December 2026: IronClaude 725, 777 and 611 are open (rule 9, `rolled-over-unchanged`), and 706 is closed as completed on 8 December (rule 6, `done`). Rule 11 needs "open", so the 112 are `newly-planned` only where GitHub shows them open, which was not read and is not marked UNVERIFIED. The 14-row table itself is right (spot checks 13 to 15 and 27), and C-1's acceptance (line 1208) names "the rows of section 8's worked example", so nothing named rests on the sentence. Fix: replace it with "Ryan's and Clay's carried stories that GitHub shows open (for example IronClaude 725, 777 and 611 on 11 December 2026) are `rolled-over-unchanged` by rule 9 and change nothing in ClickUp (no old item); 706, closed as completed on 8 December, is `done`; each of the 112 stories only in Iteration 4 gets its outcome from its live state (rules 6 to 8 and 11), UNVERIFIED here."
- **M-2. DV-A2 is not reflected in the S9 row or the step-end rule.** Line 465 (S9 Writes): "`record.md` first line `Status: complete`", unconditionally; line 101 and line 252 say `finish` flips it only when the outcome is `complete`. Line 358: "a class A file whose first line is still `Status: incomplete` after its step, means that step has not ended", so every run that ends at the preview wait would read as S9 not ended. Fix: line 465, "`record.md` first line `Status: complete` only when the outcome is `complete` (DV-A2)"; line 358, add "except `record.md`, whose first line flips only on outcome `complete`".
- **M-3. Section 5's schema and file tables miss items that sections 7 and 15 add.** The journal event table (lines 382 to 394) has no `torn` event, which DV-B6 (line 110) and line 500 require ("a `torn` event recording the fragment's byte offset and length"), while `test_mapping_journal.py` refuses "an unknown schema word" (line 1130). Sections 5.1 and 5.2 ("Every file") omit `texts-stub.md` (line 1087), `prompts/clickup-text-r2.md` (line 1089) and `guard/<worker id>.log` (line 1103), the last written by the guard hook, not a verb, against line 358 ("Each file has exactly one writer verb, except `record.md` and `state.json`"). Fix: add a `torn` row (keys `offset`, `length`) to the 5.4 table and the three files, with their writers, to 5.1 and 5.2, naming the guard log as a third exception to the one-writer rule.
- **M-4. DV-D1's added causes of `E-CLK-WORKER-STALLED` are missing from sections 6 and 11.** Line 459 (S3 row): "`E-CLK-WORKER-STALLED` (preflight refused, or the replacement worker also failed)"; line 781 (11.2) and line 818 (11.3: "the text worker failed twice, or the guard preflight refused") give REQ's narrower causes; section 15 (lines 1101 to 1103) and `test_texts.py` (line 1138) add `install-changed`, `foreign-change` and `guard-not-run`. `data/error-codes.json`'s `meaning` is built from 11.3. Fix: add "or `texts --check` found an installed file changed, a foreign change or no guard log line (section 15)" to lines 459, 781 and 818.
- **M-5. S0 writes before its writer check, and a receipt import's key wait leaves a run folder.** Line 467: "**S0 in order**, so that nothing is written by a run that should have stopped earlier", yet step 5 appends to `<state_root>/iterations.jsonl` (a `new` line, or the `iteration-key` ruling) and step 6 makes the run folder before step 7's `GET /user` writer check; DV-B7's reason (line 111: "an import writes the team's journals and index, which a run about to stop with `E-CLK-WRITER` must not do") applies to step 5's index write too. Separately, a receipt import at step 10 can raise "the same `E-CLK-ITERATION-KEY` wait" (line 550) after the run folder exists, while line 784 says the wait "makes no run folder and no index line" and line 885 gives `report_path` null. The key is deterministic and the folder is harmless, so nothing is lost. Fix: run `GET /user` and the writer check before step 5 (they need only the team file and the token), and add to line 784 "(a wait raised by a receipt import at step 10 leaves that start's run folder, and `report_path` names its `result.md`)".
- **M-6. C-0's write mechanism is unstated.** C-0 builds `scripts/lib/clickup_api.py` and its probe creates, comments on, closes and tries `assignees.rem` on a scratch task (line 1207), but line 1041 says "C-1 ships `METHODS = (\"GET\",)`; C-2 adds `POST`; C-3 adds `PUT`", and the allow-list rule (line 1042) names only `apply`. The design does not say what `METHODS` holds in C-0 or which allow-list confines the `probe` verb to the scratch list the owner named, so the owner's C-0 yes is bounded in words, not by the transport. Fix: state that C-0's `METHODS` holds `GET`, `POST` and `PUT`, that `probe` passes `allow()` only the create on `--scratch-list` and, after it, the `PUT` and comment `POST` on that one task id, and reword line 1041 so each increment widens what its verbs pass to `allow()` rather than `METHODS`.
- **M-7. A `writer.lock` left with a null run id has no recovery path.** Line 1304 records it as open ("`--resume <run id> --take-over` cannot name its run"). A crash inside S0 step 5 leaves `<state_root>/writer.lock` with `run: null`; every writing verb of the whole team then stops with `E-CLK-RUN-LOCKED`, the lock "is never removed because it is old" (line 319), and the design describes no other way out. This is failure handling (brief question 6) but loses no data and creates no duplicate. Fix: adopt the section 19 recommendation now (accept `--take-over` on a `--plan-run` start for a `writer.lock` whose `run` is null, recorded with the quoted words) and add that case to `test_state_root.py`.
- **M-8. The reconcile's resend step is not confined to `apply --push`.** Line 514: the reconcile is "run by `derive` and again at the start of `apply --push`", and "steps 1, 4 and 5 [apply] only to the run's own iteration, because only its approval can send"; step 1 (line 516): "the item is created once more under the same approval". Read literally, a `derive` inside a `--plan-run` start runs step 1, a create; only the transport's allow-list (line 1042: "any other write raises `ClickUpError(\"not_allowed\")`") would stop it, and the design never says that `derive` sets no allow-list. No write can happen as the transport is specified, so nothing is lost. Fix: line 514, add "and step 1 only inside `apply --push`; `derive` lists such an item as 'sent at the push'".

## Notes

Defects of form only; nothing a reader or a program uses changes if they are corrected.

- **N-1.** Lines 11 to 25 are an assembly instruction left in the assembled file ("The assembly puts this block above section 1 in place of this paragraph"); the block was not applied, and its title and review-state lines differ from lines 3 and 7. Delete lines 11 to 25 or apply them.
- **N-2.** DV-A1's `-2`, `-3` suffix (line 317) is missing from the run id's form at line 303 and in 10.1 (line 683: "`<run id>` is the run's id (`icu-<iteration key>-<yyyymmdd-hhmm>`, section 5)"); the approval-line parser must accept the suffix.
- **N-3.** Step lists of codes differ in form between section 6 and 11.3: the S0 row (line 456) lacks `E-CLK-RATE-LIMITED`, which 11.3 (line 815) gives at S0; the S2 row (line 458) lacks `E-CLK-IMPORT-UNMATCHED` (11.3 line 813 and the verb table line 1013 give S2); the S7 row's "as S6 but `E-CLK-UNMAPPED-MATCH`" (line 463) inherits `E-CLK-AMBIGUOUS` and `E-CLK-PAGE-CAP`, which 11.3 limits to other steps, while `get_comments` can raise `page_cap` at S7 and S8 (line 1061) and 11.3 (line 814) omits those steps.
- **N-4.** Line 518, "`close-duplicate` rows ... offered for them even when the rollover review itself is not built", is ambiguous: in C-2 neither the rollover line nor `PUT` exists yet (line 1210), so such a row cannot be applied before C-3. R-4's fix still holds, because the push is no longer refused once the other task is journaled `duplicate`.
- **N-5.** Line 1071 cites build script "lines 129 and 130" for the feature acceptance lines; line 129 is the issue-count sentence, line 130 holds the two acceptance lines.
- **N-6.** Line 667 says the hand-made line's digest covers `handmade.json` "together with `handmade.md`"; 10.2 (line 703) also binds `preview.md` for every kind. True but incomplete.
- **Cross-references in "What I checked".** The Medium items referred to there: schema and file tables M-3; C-0 enforcement M-6; R-1 residuals M-5 and M-7; the `--plan-run` write boundary M-8.
