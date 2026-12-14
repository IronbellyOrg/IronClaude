# Round 3 statement: advocate for Variant B

## Final position
B now stands for the smallest change that keeps all routing state on disk and lets nothing unreviewed ship. I adopt A's chain walk and its `medium-ids` subcommand for INV-001. I add two simplifications. (1) An id whose anchor text is no longer in the plan is filtered out before the brief, by a mechanical check; the reviser does not decline it. (2) `route` works out the fix-cycle count from the chain and drops `--fix-cycles`, where A keeps the flag as a cross-check. Changed since Round 2: I **withdraw B's X-006 gate condition**, so `gate` stays unchanged in this issue. I give up the claim that B is the smallest variant (S-006). I accept the reviser agent edit (INV-013). And a final review that cannot complete now rolls back with the existing `release` and `restore` commands instead of escalating.

## HIGH invariants
**INV-001: CONFIRMED.** The re-review surface is "the hunks changed against BASELINE ... plus the prior blocking findings", and outside it a finding is "never blocking" (`src/superclaude/rules/prompts/document_review_loop_prompts.md:46`). Later counts come from "the re-reviewer card of the cycle before" (`refs/remediation.md:36`). So with a first review of B=2/M=5 and a re-review of B=0/M=0, the 5 Medium findings on text no repair touched drop out of the count. The owner's words are "medium issues present in the task list" (`.dev/issues/1319/issue.json`, the "Decisions" quote). Resolution:
- *Source of ids:* A's `REM medium-ids --package <dir> --review <latest card>`. It reads the live package's `artifacts/prior-findings.md`, then each archived ancestor's copy, reached through `supersedes`. `place` copies the report it repaired from into that file (`remediate.py:748`), and `mark` already resolves ancestors under `archive/` (`:656`). It adds the latest card and prefixes each id `R<k>:`. When two lines share an anchor, the line from the latest report wins. It stops at the loop start, at a package that carries `reviewed_plan_sha256`, or at a `regenerate` link.
- *Ids whose anchor a blocker repair changed (my change to A):* `anchor` is "copied exactly from the candidate", 12 to 200 characters (`document_review_loop_prompts.md:61`). So `medium-ids` keeps an id only when its `anchor` (and its `anchor2`, if present) occurs verbatim in the live `<id>.md`. It prints `{"medium": n, "ids": [...], "stale": [...], "unreadable": k}`.
  - A stale id is no longer "present in the task list", so it never enters the brief.
  - The reviser spends no turn declining it, and the existing check that fix-map ids equal brief ids stays exact.
  - A defect that survived the edit sits on a changed hunk, so the later card already re-raised it under a new id (A's own argument).
- *Count and fix map:* `route --medium` takes `n`, the number of ids that are still present. A result of `n = 0` routes to `none`. The fix map carries only the ids in the brief. The run report names each stale id as "anchor changed by fix cycle k".
- *Tests:* B=2/M=5 then B=0/M=0 gives `medium` with 5 ids. The same case with one anchor rewritten by a blocker repair gives 4 ids and 1 stale. Also: a regenerate link cuts the walk, and a duplicate anchor keeps one id.

**INV-002: CONFIRMED.** `_cmd_route` takes no package today (`remediate.py:125-136`). The consensus's "no contract means first review" reads any wrong directory as a first review. Resolution: `_cmd_route` refuses with `E-REMEDIATE-SOURCE` unless all of these hold:
- `--package` is a real directory (`_real_dir`, `:157`) whose name matches `ID_RE` (`:38`);
- its resolved parent is `tasks/to-do`, checked the way `mark` finds `tasks_dir` (`:656`), with no `--root`;
- it holds `<name>.md` as a regular file. A brand-new package has its plan from Wave 3, before Wave 4 routes it, so this check needs no contract (`SKILL.md:109`).

A mistyped path fails one of the three. Correction to A: A's "contract `slug` equals `<name>`" must read "**when a `slug` key exists**". `place` writes a contract with no `slug` at all (`remediate.py:758-763`), so A's literal check would refuse every placed package. I keep A's `superseded_by` scan of `archive/*/return-contract.yaml` (refusal `E-REMEDIATE-CONTRACT`). It is the only evidence on disk that a link `mark` was skipped.

## Other findings
- INV-003: MODIFY (beyond A). Use the same ancestor walk, counting `surgical` and `regenerate` links back to the loop start; `medium` links do not count. `route` uses that count and **drops `--fix-cycles`**, then prints it as `"fix_cycles": n` for the final `mark --fix-cycles`. A flag that can only disagree with the disk adds an input to forget and a refusal to test. The refusal of `first_review` together with `fix_cycles > 0` can no longer happen, so it is deleted. A's cross-check is an acceptable fallback; the difference is small.
- INV-004: ACCEPT. This was B's own Round 2 proposal: generalise `_read_regenerations` (`remediate.py:587-608`) into one strict reader. Each key may appear once, with a value from a fixed set. An empty `remediation_route:` is refused instead of being read as "later".
- INV-005: MODIFY as A. Keep `B == 0 → no HIGH trigger` (`refs/remediation.md:19`). Add the test row first review B=0/H=6/M=0 → `none`, and name it as an owner question in the PR.
- INV-007: ACCEPT. Change `return-contract.md:24` and the chain test that writes `fix_cycles=0` (`test_workflow_remediation.py:1196`).
- INV-008: ACCEPT A. The final review's local brief writes `review: final, outside the 3-review cap`. The next blocker re-review gets `{{N}}` = the chain fix-cycle count + 1. The prompt file stays unedited.
- INV-009: MODIFY. Retry once with the same inputs. If the second attempt is also `incomplete`, run `release` on the Medium package, then `restore` the reviewed package from before the pass. This works because `release` accepts a leaf that holds only `PLACE_FILES` (`remediate.py:48-56,775-790`) and `restore` undoes `archive` (`:549`). Then record one `unresolved` line and end the run. A's escalate path leaves unreviewed text in `to-do/`, and an unchanged `gate` passes it (A22, `tests/skills/test_plan_gate.py:220-229`). Rollback reuses two existing commands and adds no code.
- INV-010: ACCEPT. `medium-ids` runs on the ids it can read; each unreadable id gets an `unresolved` line; duplicates are removed by anchor.
- INV-012: ACCEPT. Section 6 repeats the link flags only when the final package is the regenerated package itself (`refs/remediation.md:83,90`).
- INV-013: ACCEPT. Add `pass_kind: blocking|medium` to the Role, Method 2 and Output of the reviser (`src/superclaude/agents/workflow-reviser.md:19,30,35`), plus its byte-identical twin. The tools stay `Read, Edit, Grep, Glob`.
- INV-014: ACCEPT. Each listed site gets a "change" or "leave, because ..." row.
- INV-015: ACCEPT. Item 8 extends to `test_workflow_remediation.py:20-185`. Add a byte-equality pin for the `remediate.py` plugin twin.
- INV-016: ACCEPT. One scope clearance from the owner in chat, listing every file outside the allowed list, before `/sc:implement` runs.
- INV-017 to INV-019 (the gate): **`gate` does not change in this issue.** A22 expects an unreviewed placed package to pass (`test_plan_gate.py:220-229`). Both proposals key on `supersedes`, so they change the blocker process too, against REQ-1319006. No REQ asks for a gate change. The gap already exists for surgical packages today. File a follow-up from `~/.claude/ISSUE-BACKLOG.md`. INV-018 is moot. INV-009's rollback keeps the Medium pass from widening the gap.
- INV-020: ACCEPT. Add `FORCED_ROUTES = ("none","surgical","regenerate")` for argparse (`remediate.py:1323`) and validation (`:98`); `medium` joins `ROUTES`. A changed forced route prints `forced` false (`refs/remediation.md:31`).
- INV-021: REJECT for this issue. "At most once" per package history is the safe reading. Narrowing it is an owner question for the PR.

## Remaining disagreements
1. **Stale anchors (vs A).** Filter them before the brief instead of having the reviser decline them. Evidence: anchors are exact copies (`document_review_loop_prompts.md:61`), so the check is deterministic; the owner's words are "present in the task list"; and the fix-map equality check stays exact.
2. **`--fix-cycles` (vs A).** Derive the count and delete the flag instead of cross-checking it. One source, with no refusal path to test.
3. **Incomplete final review (vs A).** Roll back with `release` + `restore` instead of escalating. With `gate` unchanged, escalating ships unreviewed text that A22 passes.
4. **C's `review_pending` key.** I agree with A: with no gate change it guards nothing, and it would need `mark` to change.

## Final concessions
1. B's Round 2 gate condition fails A22 and used the liftable `E-PLAN-REVIEW-FAIL` code (`remediate.py:1188`). Withdrawn.
2. B's Medium step changed only the brief and missed the reviser's own text (INV-013). B's skip-and-record covered only "no id readable", not partial readability (INV-010).
3. B is no longer the smallest variant. The walk and `medium-ids` add about 40 to 50 lines (my estimate) to every variant alike.
4. Whether a first-review report carries anchored Medium ids (A-002) is still unverified. `unreadable` remains the fallback.

## Per-point positions
| point | superior variant (A, B, C or none) | confidence | one-line reason |
|---|---|---|---|
| S-002 | B | 65 | One key `medium_pass: used`, written by `place` in its single contract write and read by the strict reader; A matches it |
| X-006 | none | 80 | No `gate` change here: A22 pin, REQ-1319006, a gap that predates this issue; follow-up issue; rollback covers the Medium pass |
| S-001 | A | 65 | Required, validated `--package`; fix cycles derived from the chain, `--fix-cycles` dropped from `route` |
| S-006 | none | 55 | Once the walk is added, every variant pays the same extra lines; B is no longer clearly smaller |
| A-001 | A | 70 | `route` takes no input held in coordinator memory; counts and ids all come from disk |
| A-005 | A | 60 | Routing never depends on the final `mark`; the rollback on an incomplete final review replaces the gate condition |
