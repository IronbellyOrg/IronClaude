---
round: 2
role: advocate (rebuttal)
variant: 1 (opus architect)
written: 2026-12-01
---

# Round 2: Variant 1 rebuttal and build scope

## 1. Rebuttals (steelman first)

- **V2 advocate: `AC-<n>` reads better, and tagging criteria rows as inferred keeps every definition (C-003, C-004, A-008).** Steelman: in the plan `AC-2` is easier to read than a long number, and `coverage_pct` keeps its parsed-only meaning. This is only half right.
  - The definitions do not survive V2's own merged design. It gives inferred rows exact `AC-n` matching, but `coverage-mapping.md:104-106` says inferred rows "never carry an ID token, so the exact and fuzzy passes cannot apply". That is a change to how inferred rows are matched.
  - `coverage_pct` stays null for every issue plan, because no row is parsed (`coverage-mapping.md:68-69`).
  - The readability cost of `REQ-899001` is small. It is 6 digits, and it sits on the same line as the criterion text it names.
- **V2 advocate: four contract fields (C-005).** Steelman: a reader sees both whether the block was valid and how well it was covered. This is wrong on placement.
  - No consumer in §9.3 reads coverage numbers in a way that decides anything (`SKILL.md:980-988`).
  - Criteria coverage over 2 to 5 rows is the volatile number that V2 itself refused to gate on (V2 §4, option C row).
  - The repo already records audit facts in `tier_decision.yaml` without a contract bump: "additive audit keys of this artifact, not contract fields; `contract_version` stays 1.9.0" (`SKILL.md:458`).
- **V3 advocate: carry the block on every route now, including workflow Wave 0 and troubleshoot (C-008, C-010).** Steelman: a carry rule must hold wherever outputs are produced, not only on two suggested chain rows. This is wrong as a requirement for this change.
  - A lost block falls back to today's behaviour, and the audit key shows it as `absent`. Nothing is wrong silently.
  - The summary routes need no carry. The simple feature row and the watcher's plan stage both plan straight from the summary (`chains.md:11`, `worker-brief.txt:28`). The watcher's spec rows end at `/sc:design` (`worker-brief.txt:22-26`).
  - Editing workflow Wave 0 means editing the file issue 898 is changing now.
  - No variant has verified which file troubleshoot hands to workflow (`chains.md:15-16`).
- **V3 advocate: a quote-only fallback and an "Other issue text" section keep obligations (C-011).** Steelman: prose outside the headings can carry real duties. But Pass 2 already reads the full spec (`SKILL.md:278`), and the summary already paraphrases that prose. Copying the body only adds Pass 2 rows, which V3 §9 concedes.
- **V3 advocate: an explicit active-plan transition when the issue body changes (C-012).** Steelman: a plan must never silently follow a moving issue. But a re-claim is "allowed and idempotent" (`claim.md:43`), and each plan keeps a byte-exact snapshot of its source (`input-parse.md:43`). An approved plan therefore never changes. The `body_sha256` value shows which revision it reviewed, so no new transition is needed.
- **V3 advocate: hashes prove neither authorship nor the live revision.** Agreed; I am not rebutting this.

## 2. Concessions

- **X-001.** The flag still fires on typical summaries. The gain is coverage quality, not Tier 1.
- **ID form.** I take V3's regex-native `REQ-` IDs. I drop `AC-<k>`, Pass 1b, and Variant 1's fuzzy deduplication on the spec side; the existing span rule (`coverage-mapping.md:38-42`) is enough.
- **Script location moves to the issue skill.** In Round 1 I argued "the format owner owns the tool" because reflect read the block as rows. With `REQ-` IDs, reflect's matching no longer depends on the block at all. The required calls (claim's render, the chain's append) then stay inside the issue skill, and reflect keeps a single optional call that fails open. One optional cross-skill call beats two required ones.
- **The pinned matcher becomes a separate issue,** as V3 said. V2 admits the pin shifts past numbers (20 to 25 matches on #926).
- **The free-form quote fallback is dropped,** as V2 said.
- **Baseline counts.** I accept the counts both advocates cite from `measurements.md` (193 distinct runs, 157 `parsed-sparse`, 181 at Tier 2). I did not read that file.

## 3. Build-scope positions

**Q-a. ID form: `REQ-<N><3-digit ordinal>`; drop `AC-<k>`.**
- I ran `ID_REGEX` (`coverage-mapping.md:211`) on test strings. It matches `- REQ-899001: text` and both IDs in `Covers: REQ-899001, REQ-899003`. It ignores `xREQ-899001`. In `REQ-899001-003` it takes only `REQ-899001`, and range expansion does not apply because the right side is not larger (`SKILL.md:278`).
- Collisions: the only `\bREQ-\d{4,}\b` hits in the worktree are debate notes and one research note (`.dev/tasks/to-do/TASK-RESEARCH-review-panel-unify-20261113-155942/research/03-clustering.md:196`, `REQ-0001`). There are none in `src/` or `tests/`. Specs do carry their own `REQ-NNN` families, though (5,722 hits in `.dev`).
- So `append` must refuse, with a WARN, when any `REQ-<N>ddd` token appears outside the block. This also catches IDs that brainstorm or design copied out of the summary.
- A fixed 3-digit ordinal keeps the split between issue number and ordinal unambiguous, and the renderer rejects more than 999 items.
- Known limit: an ID-shaped token inside an item's text becomes an extra parsed row. My regex run on `retry R-1` returned `['REQ-899001', 'R-1']`, and a real issue body already contains `ruling R-1` (`issue-848/.dev/issues/606/issue-body.md:162`). The renderer WARNs; it does not rewrite the text.

**Q-b. Reflect-side code: hash check only; drop the pinned matcher.**
- Keep: one sentence in Step 1B.0 runs `verify` with the one script, fails open, and writes the result into the report header and `tier_decision.yaml`. That keeps reflect's "loud-never-silent" stance (`SKILL.md:284`) for a damaged or missing block.
- Drop: any change to matching, Pass 1, Pass 2 or the rubric.
- Smaller option named: change nothing in reflect and run `verify` offline during the re-measure. I keep the hash check because REPORT.md is where a person would notice the problem.

**Q-c. Contract: no change and no bump.**
- Add `criteria_status` (verified, empty, invalid, absent, unchecked) and `criteria_count` as audit keys of `tier_decision.yaml` (precedent `SKILL.md:458`), plus one header line in REPORT.md.
- Drop the four-field set, the 1.10.0 bump, and the churn it brings in `panel_lint.py:34,187` and `test_panel_contract_lint.py:110,112,226-229`.
- What a reader could not see without these keys: the coverage matrix shows `REQ-<N>` rows, but it cannot tell "the issue had no criteria" (`empty`) from "the carry step was dropped" (`absent`), and it cannot show a reworded item (`invalid`).

**Q-d. Carry: one deterministic append after `/sc:design`; drop the brainstorm and design protocol edits.**
- The rows at `chains.md:12-13` gain `--output <brainstorm dir>/design-spec.md` and one `uv run` step that appends from `.dev/issues/<N>/criteria.md`.
- Tests stay green. `--output` exists (`design.md:23`), so the flag test passes (`test_issue_protocol.py:839-850`). `_COMMAND_SPAN` reads only `/sc:` and `/task` spans (`:111`), so the `uv run` step is not flag-checked. The 6-row count is unchanged (`:855`).
- The full-level stage chain "spec, plan, implement" (`chains.md:34`) needs the same line in claim Wave 5 step 2. UNVERIFIED: the exact place to put it.

**Q-e. Is the hash needed? Keep it, but it is not load-bearing for matching.**
- Matching uses the ID token and ignores the text.
- The one failure only the hash catches: a reworded item with the same count, made after the scripted write and before workflow's byte-exact snapshot. That could be a person editing the summary or design doc, or a re-claim where the model worker copies the old block in paraphrase and then the render fails, which is non-fatal.
- The count catches a dropped or added line. The snapshot covers everything after workflow copies its source.
- The hash does not catch staleness (`body_sha256` only records the revision) or IDs leaking outside the block (the `append` refusal in Q-a covers that).
- Cost: one attribute in the marker and one function.

## 4. Pieces of the merged design

| Piece | Keep/Drop | Reason |
|---|---|---|
| One script `sc-issue-protocol/scripts/issue_criteria.py` (`extract`, `render`/`append`, `verify`) | Keep | One grammar implementation, in the skill that writes the block. |
| Heading rules: starts with "acceptance", "done when", "definition of done", "expected behavior", bold lines | Keep | Covers 139 of 145 open issues with no model involved (V1 Q1). |
| Marker with `body_sha256`, `items`, `items_sha256` | Keep | Cheap; catches same-count rewording (Q-e). |
| `REQ-<N><ddd>` IDs, plus `append` refusing on IDs outside the block | Keep | No parser change (Q-a). |
| `AC-<k>`, Pass 1b, fuzzy spec-side deduplication | Drop | They redefine "parsed" and can delete real rows. |
| Reflect `verify` call writing audit keys and a header line, fail-open | Keep | Loud on a damaged or missing block; no contract change. |
| Contract fields and the 1.10.0 bump | Drop | No consumer reads them; audit keys are enough (`SKILL.md:458`). |
| Pinned matcher | Drop here | Separate issue; it shifts past numbers. |
| Test pinning the `ID_REGEX` line and the guard text | Keep | The issue asks for this test first. |
| Template citation rule `Covers: REQ-...` (plus plugin mirror) | Keep | Makes exact matching the main path. |
| `--output` and one append step on the medium and complex rows | Keep | `design.md:26`; one hop from the canonical file. |
| Brainstorm and design protocol edits; workflow Wave 0 and Wave 2 edits | Drop | No gain; Wave 0 and Wave 2 sit in issue 898's file. |
| Free-form quote fallback; whole-body JSON; "Other issue text" | Drop | Pass 2 already reads the summary; more rows. |
| Revision stop or active-plan transition | Drop | Byte-exact snapshots already freeze plans (`input-parse.md:43`). |
| Bugs: extract `Expected Behavior` | Keep | 9 open bugs; simple bugs never reach reflect. |
| Troubleshoot-to-workflow carry | Follow-up | Source file unverified (`chains.md:15-16`). |
| One linked follow-up to 923 (depth mapping including `worker-brief.txt:28`, row 4, `S_scope`/`composite_score`) | Keep | One evaluator, no second rule. |
| Evals: verified, tampered, no-block invariance, citation rate | Keep | They prove behaviour, not only text. |

Confidence across these positions: about 70 percent. The weakest are Q-b (against the "nothing" option, about 60 percent) and the stage-chain placement (UNVERIFIED).
