# Merge log (Step 5)

Base: Variant 2 (`variant-2-original.md`). Output: `../merged-card.md` (that is `.../adversarial/merged-card.md`). Plan: `refactor-plan.md`, changes 1 to 9 applied in order.

## Per-change log

| # | Status | Before | After |
|---|---|---|---|
| 1 | applied | Verdict "PASS. No Blocking finding: ... two Medium findings and two Notes." | Verdict "FAIL. One Blocking finding (F1): Task 7 has no "no id left, no read" step." The "No Blocking finding" sentence is removed. |
| 2 | applied | V2 F1: Grade Medium, "Nothing named rests on it, so it is Medium, not Blocking", fix limited to "return None without a read" | F1: `Blocking (Decision)`, label `HIGH`; Location and V2 Evidence kept; the "nothing named rests" sentence replaced by the both-advocates reason (plan lines 25 and 84, a detecting gate does not lower the grade); V1 F2 evidence (`scripts/worktree_cleanup.py:533-549`, `:603-606`, `test_archive.py:1841-1849`) appended; fix replaced by the INV-001 wording plus the control test "a staged new binary only is saved". V2's "it cannot ship" sentence and its verify clause for `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` are kept. |
| 3 | applied | V1 F1 was `Blocking (Decision)` with label MEDIUM and a proposal to add a total-length check | F2: Grade `Medium`, label `MEDIUM`; V1 evidence (plan:79, MR:94-98) kept; 256-character statement, INV-005 largest counts and "no security effect" added; fix is the cap-not-exact-DNS wording. The total-length proposal is dropped. |
| 4 | applied | V2 F2 (Task 2 packed fixture, no skip clause), Medium, label LOW | F3: Medium, label LOW kept; extended with INV-010 (Task 3 index-only fixture, unverified `rev-list --indexed-objects` naming, no skip clause); fix adds the skip bullet to Task 2 and Task 3. |
| 5 | applied | No such finding | F4: INV-013, Grade `Medium (follow-up, not a defect of the plan; an unverified safety claim stays open for verification)`, label `HIGH`, Tag `Grounded` (code lines) and `[INFERRED]` (git split behaviour); states pre-existing, outside scope (Task 6 keeps `_new_blob_ids`), unconfirmed against real git; fix is one real-git run then a follow-up issue. |
| 6 | applied | V2 F3 and F4 | Kept as F5 (notes-and-output rule) and F6 (requirement-id traceability), Note, text unchanged. |
| 7 | applied | No such findings | F7 (INV-006), F8 (INV-004), F9 (INV-002 residual a, INV-009 residual b): Note, label `LOW`, evidence copied from the probe rows. See "Decisions where the inputs were silent" below. |
| 8 | applied | Coverage adjudication with 18 rows and the checked list; INF-063 row cited F3 and INF-071 row cited F2 | Same 18 rows and same checked list; INF-063 now points to F5, INF-071 to F3. V1's five adjudications (INF-008, 028, 030, 040, 042) agree with V2's rows, so nothing was added except one closing line saying they agree. |
| 9 | applied | Header `persona: qa`, `model_class: opus`, `model: claude-gw-tier1a[1m]`; self-reported confidence 0.80 and calibrated trailer | Header `persona: merged (analyzer + qa)`, `model_class: haiku + opus`, plus `merged_from: reviewer-1 (haiku, analyzer, C 0.79), reviewer-2 (opus, qa, C 0.87); judge class sonnet`. Confidence sections removed. |

## Decisions where the inputs were silent (no claim added)

- The `model:` header line of V2 was dropped, because the merged card has two source models and the plan sets only `persona:` and `model_class:`.
- V2's trailing DONE/NEXT table was dropped because it states "Verdict PASS: two Medium findings (F1, F2), two Notes (F3, F4)", which contradicts the merged card. V2's "Not checked:" line was kept under the checked list.
- F7 to F9 have no "Recommended fix" in the probe rows, so the line says "None stated in the probe row(s); recorded as a Note only". F7 to F9 Tag is `Grounded`, taken from the probe header "every claim below comes from a file read in this probe"; F9 keeps the probe's "UNVERIFIED by run" for the bytes claim.
- F9 has two Locations because it merges two probe rows (INV-002, INV-009) as the plan directs.
- Variant 1 absolute paths were converted to repo-relative paths (prefix `/home/coder/workspaces/worktrees/IronClaude/issue-1168/` stripped).

## Post-merge validation

(a) Heading hierarchy: PASS. Headings are `## Verdict`, `## Findings`, `### F1` to `### F9`, `## Coverage adjudication`. No level is skipped (the base has no H1, same as both variants). The bold "What I checked and found correct" line sits after F9 as in the base.

(b) Six fields per finding: PASS. A line count over the merged card shows F1 to F9 each have exactly one `Grade:`, `Label:`, `Location:`, `Evidence:`, `Tag:` and `Recommended fix:` line, plus a `Source:` line.

(c) Citations: PASS with a notation note. 30 distinct `file:line` tokens in the merged card were checked against the concatenated inputs. 24 match verbatim (by path or by basename). Six did not match as a literal string only because the probe writes them in shorthand; each is present in `invariant-probe.md` in that shorthand:
- `.dev/brainstorms/.../merged-requirements.md:236` is probe INV-006 "MR `:236`".
- `.dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:44` is probe INV-006 and INV-009 "plan `:44`".
- `.dev/tasks/to-do/.../TASK-WF-designSpec-20261204-170618.md:61` is probe INV-004 "plan `:61`".
- `.dev/tasks/to-do/.../TASK-WF-designSpec-20261204-170618.md:92` is probe INV-013 "plan `:92`".
- `merged-requirements.md:508` is probe INV-010 "MR `:508`".
- `scripts/worktree_cleanup.py:3010-3013` is probe INV-013 "`:3010-3013`".
No citation is missing from the inputs. Bare `:NNN` shorthand inside the F7 to F9 evidence (for example "MR :247") is copied as the probe wrote it. Not verified against the live repo: this step checks provenance in the inputs only.

(d) No new contradiction: PASS. Verdict is FAIL; exactly one Blocking finding (F1, label HIGH); F2, F3, F4 are Medium (labels MEDIUM, LOW, HIGH, kept as the plan sets them); F5 to F9 are Note. The Coverage adjudication references (F5 for INF-063, F3 for INF-071) match the renumbered findings. One thing to watch, not a contradiction: F4 has label HIGH with grade Medium, as the plan directs (the label is information, the grade is by consequence).
