# Codegraph evaluation for `/sc:auggie-review` (issue 1793, deliverable 2)

## In plain words

Background: codegraph is the local index that knows which function calls which. This record asks whether three uses of it would make the code review command `/sc:auggie-review` better than it is after deliverable 1 (pull request 1872, merged as `e3eef690b`). The cases, the scoring and the adoption rule were written down and hashed before anything was measured.

What each answer does: No answer needed. The record reports a result: none of the three uses qualifies, so no feature is added, no model run was needed, and the review's existing impact call is kept as it is.

Risks: the measurement is small, one throwaway repository of five files and one real file of 1440 lines. It shows that the three uses do not earn their place on these frozen cases; it does not show how the index behaves on a large code base. One real limit was found and is recorded in section 5: a caller that calls a function under a second name is known to the index, but the rule for confirming a call line cannot confirm it.

## 1. The question, the candidates and the baseline (FR-2.1)

Question: do any of three candidates improve the review that deliverable 1 leaves behind, including its existing impact call (Wave 1 step 9 of `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, lines 201 to 203)?

The three candidates:

- Proven callers outside the diff: the reviewer asks codegraph who calls a changed function, confirms each call line, and may then report a defect at a call line that the diff does not touch.
- File outlines: for a long file the reviewer reads the outline (the list of functions with their start lines) first, to choose what to read.
- The impact list used to choose what to read: the list of dependents that `codegraph_impact` gives for a changed function.

Baseline: the review command at commit `e3eef690b` (the merge of pull request 1872).

## 2. The frozen file is older than the first result (FR-2.2)

- Frozen file: `.dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/t1-frozen-cases.md`. It holds the cases, the expected findings, the scoring, the candidate inputs and the adoption rule.
- Its sha256: `b50d0b26febaa90c84e2c032f3109f707918f533b5587ff09fbbb462dc64bc46`, taken at 2026-12-25T19:58:20Z (`t1-frozen-cases.sha256`).
- Time of the first result: the first query on an index was answered after 2026-12-25T20:00:19Z (the end of the second index build) and no later than 20:00:34Z. The two throwaway copies were made at 20:00:06Z. All of these are later than the hash.
- The hash was re-computed at 20:00:06Z, 20:02:17Z and 20:05:32Z and was the same each time.
- The hash above is the second one taken. An independent check of the frozen file found that one line of Part C gave the number 245 beside text that is on line 244 of the real file. That one line was corrected and the file was hashed again at 19:58:20Z, before any copy was made. The check is recorded in `artifacts/retries/T1/review-1.md` of the plan folder, and the line before and after the correction, with the time of the new hash, in `artifacts/retries/T1/probe-1-1.md`.
- "The same repository" (FR-2.2): the fault case and the control case come from one repository and one base commit. Because an index describes one working tree, each case was measured in its own copy of the repository with its branch checked out. Both copies have the same base commit, `cb5e29bdabae56c36c800c2768cf245a6dcca0f1`.

## 3. Callers: the numbers (FR-2.3)

Source: `artifacts/t2-callers-comparison.md`. Both copies had a `fresh` index, built by codegraph 1.6.2 after the branch commit.

Fault case: the changed function is `compute_discount`. It has 4 true callers, 2 of them broken by the change: `order_total` (direct) and `invoice_lines` (through the second name `discount_for`). Control case: the changed function is `shipping_cost`. It has 2 true callers, none broken.

| Case | Source | True callers found (broken among them) | True callers missed | Rows or lines of no true caller |
|---|---|---|---|---|
| Fault | callers query | 4 (2) | 0 | 2 |
| Fault | impact list | 4 (2) | 0 | 2 |
| Fault | `git grep` | 3 (1) | 1: `invoice_lines` | 3 |
| Fault | the review's existing impact call, `dependents[]` | 3 (1) | 1: `invoice_lines` | 1 |
| Control | callers query | 2 (0) | 0 | 2 |
| Control | impact list | 2 (0) | 0 | 2 |
| Control | `git grep` | 2 (0) | 0 | 3 |

No source returned nothing in either case.

The state of each true caller under the callers query, after the call-line check (steps CS1 to CS4 of `~/.claude/CODEGRAPH.md` section 5):

| True caller | Case | State |
|---|---|---|
| `order_total` (broken) | Fault | returned and confirmed |
| `invoice_lines` (broken, second name) | Fault | returned but rejected |
| `require_usable_code` | Fault | returned and confirmed |
| `is_valid_code` | Fault | returned and confirmed |
| `shipping_quote` | Control | returned and confirmed |
| `invoice_shipping_line` | Control | returned and confirmed |

The review's existing impact call on the fault case: `status` `success`, `degraded` `[graph:unresolved]`, `readiness.index_state` `fresh`, `readiness.worktree_root` the fault copy, and `compute_discount` in `symbols[]`. By the frozen rule the result counts. Its `dependents[]` names `order_total`, `require_usable_code` and `is_valid_code`, and not `invoice_lines`.

## 4. Outlines: the numbers (FR-2.3)

Source: `artifacts/t3-outline-comparison.md`. File `src/superclaude/pr_submit/fsm.py`, 1440 lines, frozen line 244 inside `evaluate_push_decision` (lines 221 to 252). The index of the checkout was `fresh`.

| Way | Lines of query or search output | Lines read | Lines in front of the reader | Range picked | Holds lines 221 to 252 |
|---|---|---|---|---|---|
| Outline | 75 | 34 | 109 | 221 to 254 | yes |
| Today's (one Grep, then the surrounding function) | 49 | 34 | 83 | 221 to 254 | yes |
| Whole file | 0 | 1440 | 1440 | 1 to 1440 | yes |

- Saving of the outline way against today's way: -31.3 percent. It puts 26 more lines in front of the reader.
- Saving of the outline way against the whole-file read: 92.4 percent.
- The 20 percent rule of FR-2.5 is applied to today's way, because that is what deliverable 1 prescribes.
- Both ways picked the same range and that range holds the whole function, so by the frozen rule no check and no finding is lost. No reviewer pass was run on this file.

## 5. The limit of the call-line check

The call-line check searches the caller's lines for the name of the called function followed by a bracket. A caller that calls through a second name (here `from shopcart.pricing import compute_discount as discount_for`, then `discount_for(...)`) has no such line, so steps CS1 to CS4 cannot confirm it. The rule that FR-2.5 would build for the callers candidate keeps a finding outside the diff only when the call line was confirmed by those steps. That rule could therefore never keep a finding on a caller through a second name, whatever a model run showed. This holds whatever the result of this evaluation is. It is also why the existing impact call leaves that caller out of its list.

## 6. Model runs (FR-2.4)

Not needed, and none was run.

Reason, from the trigger line of `artifacts/t2-callers-comparison.md`: the callers query found no true caller that both the impact list and `git grep` missed, in either case. The closest caller is `invoice_lines` (returned but rejected): `git grep` missed it, but the impact list found it. FR-2.4 allows model runs "only if the callers query shows a true caller that the other two sources miss", and that did not happen.

Because no run is needed, no start check was made, no size is asked for and no go was requested from the coordinator.

## 7. The adoption table (FR-2.5)

| Candidate | Measured benefit | False findings on the control case | Result |
|---|---|---|---|
| Callers outside the diff | None measured. The callers query found the same true callers as the impact list in both cases (4 of 4 and 2 of 2) and none that both other sources missed, so the frozen trigger for model runs was not met. Whether a review finds one more correct defect with it was not measured. | not measured, no model run | `no-build` |
| File outlines | -31.3 percent against today's way (109 lines against 83); 92.4 percent against the whole-file read. Both ranges hold the whole of `evaluate_push_decision`, so nothing is lost. | not applicable: no reviewer pass was run on the outline case | `no-build`: the saving against today's way is below 20 percent |
| Impact list | Never adopted as a second query. The existing impact call of Wave 1 step 9 counts by the frozen rule and already names 3 of the 4 true callers of the fault case (`order_total`, `require_usable_code`, `is_valid_code`). It does not name `invoice_lines`. | not measured, no model run | `no-build`, no change: the review already puts the names and files of that existing result into the review notes as context (`SKILL.md` line 203), so there is nothing further to reuse |

No candidate qualifies. By FR-2.5 this record is the deliverable and no feature is added.

## 8. The decision of FR-2.6

Decision: `keep`. The impact call of Wave 1 step 9 is still made when `checkout_is_reviewed` is `no`.

Reason:

- For a local diff the value is not known when the call is made. `SKILL.md` line 207 says that for a local diff or a snapshot the value is `yes` unless the comparison of Wave 3 failed, and Wave 3 comes after Wave 1. A skip could therefore only apply to a pull request, where the value is known in Wave 1. A skip would add a second path for one of the two modes.
- The `degraded` list of the call is copied to the audit log in every case (`SKILL.md` line 203). A skip would also drop that list, so the audit log of a pull request review would no longer say in what state the index was.
- What a skip would save was not measured. This evaluation found no cost that would justify a second path and a changed test.
- When the value is `no`, the dependents are already ignored and the audit log already says so (`SKILL.md` line 207). Nothing wrong reaches the review.

## 9. The fallback

Any index state other than `fresh`, or a checkout that is not the reviewed version, means the review uses Grep, Glob and Read, and the review still runs. A missing, stale or unusable index does not stop the review. An empty answer from codegraph is not proof and is never reported as "no callers".

## 10. What is built

No candidate qualifies, so this record is the deliverable and no feature is added.

Separately from the adoption table, requirements FR-2.7 to FR-2.9 ask for static checks that pin when codegraph rows may be used, the fallback in every other state, and the unchanged tool lists. Those checks, and the one reworded sentence of `SKILL.md` they rest on, are part of this deliverable. They add no codegraph use.

## 11. Not measured

- No model was run, so nothing here says whether a reviewer with the callers addition finds more defects or more false findings.
- One repository of five Python files and one real file were measured. Larger code, other languages and calls through objects were not.
- The whole-file line count is the file's length; the file was not read in full again for the count.
