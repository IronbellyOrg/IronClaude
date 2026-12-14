# Round 3 statement: advocate for Variant A

## Final position
A now stands for "the package chain on disk is the only routing state". `route` reads `first_review`, the fix-cycle count and the Medium id set from the package and its archived ancestors, which already sit on disk, and not from coordinator memory or from the last scoped card. Changed since Round 2: (1) **no `gate` change in this issue**. I withdraw my X-006 condition, and the gap goes to a follow-up issue. (2) `--fix-cycles` becomes a cross-check against a count taken from the chain (INV-003). (3) The Medium count comes from every review of the current loop, not from the last card (INV-001). (4) I accept the reviser agent edit (INV-013).

## HIGH invariants
**INV-001: CONFIRMED.** The re-review surface is "the hunks changed against BASELINE ... plus the prior blocking findings", and outside it a finding is never blocking (`rules/prompts/document_review_loop_prompts.md:46`). Later counts come from "the re-reviewer card of the cycle before" (`refs/remediation.md:36`). So a first-review Medium finding on text no repair touched drops out of M. Then B=2/M=5 followed by B=0/M=0 routes to `none`, which breaks REQ-1319003.
Resolution: add a new read-only subcommand, `REM medium-ids --package <dir> --review <latest card>`. It prints `{"medium": n, "ids": [...], "unreadable": k}`, and `route --medium` takes its `n` at every later review.
- *Source.* The reports already sit on disk. `place` copies each report it repairs from into `artifacts/prior-findings.md` of the new package (`remediate.py:748`). Walking `supersedes` back through `archive/` (the sibling lookup `mark` already uses, `:656-664`) yields every report of the loop, and `--review` adds the latest card.
- *Where the walk stops.* It stops at the first package that has no `remediation_route` (the loop's start), at a package carrying `reviewed_plan_sha256` (an earlier, finished loop), or at a `regenerate` link. Medium findings from before a regeneration describe text that no longer exists; the regenerate source already lists them as "text the new plan must not repeat" (`refs/remediation.md:80`).
- *Medium ids.* An id is Medium when it is MAJOR with `blocking` false in a findings block, or a row graded `Medium:` (`refs/remediation.md:13`). Ids get the prefix `R<k>:` so the same id in two reports cannot collide. Two lines with the same `anchor` keep the latest report's id. Anything that cannot be parsed raises `unreadable` (INV-010 path).
- *Ids whose anchor a blocker repair changed.* They stay in the brief. The reviser can Read the copy, and the fix map already has the vocabulary: `rejected` with a reason that starts `declined R1:F3: anchor text no longer in the copy (changed in fix cycle 1)` (`document_review_loop_prompts.md:67`). So every brief id gets a fix-map line, and the existing check that the fix-map ids equal the brief ids still holds. A defect that survived the blocker edit sits on a changed hunk, so the later re-review already raised it under a new id, which is in the union. If the fix map applies nothing: run `release`, do no placement and no final review, and leave `medium_pass` unset. The run report lists the declined ids.
- *Tests.* Scenario tests for B=2/M=5 followed by B=0/M=0, which must give `medium` with 5 ids; a regenerate link that cuts the union; and a duplicate anchor.

**INV-002: CONFIRMED.** Today `_cmd_route` takes no package at all (`remediate.py:125-136`). Only `mark` refuses a non-directory (`:626-628`), and `place` writes the contract last (`:758-763`). A brand-new package has no contract until Wave 5 (`SKILL.md:109`), so the check cannot require a contract. Resolution: `_cmd_route` refuses `E-REMEDIATE-SOURCE` unless all of the following hold:
- `--package` resolves to a real directory (no symlink) whose name matches `ID_RE` (`:38`);
- its parent is `.dev/tasks/to-do` (`archive` takes only a `to-do/` path, `refs/remediation.md:48`);
- it holds `<name>.md` as a regular file;
- when a contract exists, its `slug` equals `<name>`.

It also refuses `E-REMEDIATE-CONTRACT` when the contract would read as `first_review` but some `archive/*/return-contract.yaml` names this id in `superseded_by`. This closes the window between `archive` and the link `mark` (`refs/remediation.md:83`), and it catches a path to a replacement that was never linked. Residual risk, stated openly: a well-formed path to a different live package. That needs the same trust in the caller as `mark --package` has today.

## Other findings
- INV-003: MODIFY. The same chain walk counts the `surgical` and `regenerate` links since the loop start; a Medium link does not count, because the pass sits outside the cap. `route` uses that count. The CLI keeps `--fix-cycles` and refuses `E-REMEDIATE-ARGS` when the flag differs from the count. A new `--revise` of a finished package starts at 0, because its digest ends the walk. This needs no new key and no new writer.
- INV-004: ACCEPT. Generalise `_read_regenerations` (`remediate.py:587-608`) into one strict reader: the key appears once and its value comes from a fixed set (`medium_pass: used`; `remediation_route` in `ROUTES`, which gains `medium`), otherwise refuse `E-REMEDIATE-CONTRACT`.
- INV-005: MODIFY. Keep today's rule that the HIGH trigger needs a blocker (`refs/remediation.md:19-21`). The owner added only the zero-blocker trigger at M >= 10. REQ-1319008 lists the existing triggers to limit regeneration to the first review, and adds no new trigger. Add a test row (first review, B=0, H=6, M=0 gives `none`) and name the point in the PR as an owner question.
- INV-007: ACCEPT. `return-contract.md:24` says a regeneration counts as a fix cycle, and the chain test at `test_workflow_remediation.py:1196` changes with it.
- INV-008: MODIFY. The local final-review brief fills the header with `review: final, outside the 3-review cap`. The next blocker re-review fills `{{N}}` (the placeholder at `document_review_loop_prompts.md:49`) from the chain count, N = fix cycle + 1, and not from PRIOR. The prompt file stays unedited (`refs/remediation.md:66`).
- INV-009: ACCEPT. Retry once with the same inputs; only a complete report uses up the final review. A second `incomplete` escalates with one `unresolved` line and no digest.
- INV-010: ACCEPT. `medium-ids` handles both cases: the pass runs on the ids it can read, each id it cannot read gets an `unresolved` line, and duplicates are removed by anchor before the brief is written.
- INV-012: ACCEPT. Section 6 repeats the link flags only when the final package is the regenerated package itself (`refs/remediation.md:83,90`; the overwrite happens at `remediate.py:644-652`).
- INV-013: ACCEPT. Add `pass_kind: blocking|medium` to the Role (`workflow-reviser.md:19`), Method 2 (`:30`) and Output (`:35`), plus its byte-identical plugin twin. The tool allowlist stays `Read, Edit, Grep, Glob`.
- INV-014: ACCEPT. Every listed site gets a "change" or "leave, because ..." row in the wording inventory.
- INV-015: ACCEPT. Item 8 extends to `test_workflow_remediation.py:20-185`, and a byte-equality pin is added for the `remediate.py` plugin twin.
- INV-016: ACCEPT. Ask the owner, in chat, for one scope clearance that lists every file outside the allowed list, before `/sc:implement` runs.
- INV-017 to INV-019 (the gate): **`gate` does not change in this issue.** A22 pins an unreviewed placed package as a pass (`tests/skills/test_plan_gate.py:220-229`). Both proposals key on `supersedes`, which also changes the blocker process, against REQ-1319006. No requirement asks for a gate change. The gap already exists today (`remediate.py:1073`, `:1239`). File a follow-up issue from `~/.claude/ISSUE-BACKLOG.md`. INV-018 is moot.
- INV-020: ACCEPT. Add `FORCED_ROUTES = ("none","surgical","regenerate")` for the argparse `choices` (`remediate.py:1323`) and for validation (`:98`). `ROUTES` gains `medium`. When the mapping changes a forced route, the printed `forced` is false, which matches the existing clamp rule (`refs/remediation.md:31`).
- INV-021: REJECT for this issue. "At most once" across the whole package history is the safe reading of the owner's rule. Narrowing it to one run reopens an owner decision, so it goes in the PR as an owner question.

## Remaining disagreements
1. **C's `review_pending` key.** Its one job was the gate condition. With no gate change, it guards nothing that this issue ships. The evidence: `review_pending` would need a new key in both writers, `place` and `mark` (INV-018), which "`mark` unchanged" rules out.
2. **C-002 (C's `regenerations` veto).** A positive counter only repeats what `remediation_route` already says. The link `mark` writes both in one write (`remediate.py:650-665`). Reading two sources forces a rule for when they disagree. The new `superseded_by` cross-check already covers the window that has no contract.

## Final concessions
1. A's Round 2 gate condition failed A22 and took the liftable code (`remediate.py:1188`). I withdraw it.
2. A's original reviser text left `workflow-reviser.md` untouched, and its Round 2 consensus left INV-001 open. Both were real gaps.
3. `medium-ids` and the chain walk add about 40 lines that no variant had. Smaller option: the coordinator builds the union by hand from the `prior-findings.md` files. That is cheaper to build but cannot be tested, and Wave 4R's rule is "Run the rule with the script, never by hand" (`refs/remediation.md:25`).
4. Whether a first-review report carries anchored Medium ids (A-002) is still unverified. Until it is shown, `unreadable` is the honest fallback.

## Per-point positions
| point | superior variant (A, B, C or none) | confidence | one-line reason |
|---|---|---|---|
| S-002 | A | 70 | One key, `medium_pass: used`, written by `place` in a single write; with no gate change, `review_pending` has no job |
| X-006 | none | 75 | No `gate` change here: A22 pin, REQ-1319006, and a gap that predates this issue; send it to a follow-up issue |
| C-001 | A | 75 | The chain on disk also yields the cycle count and the Medium ids (INV-001, INV-003) |
| A-001 | A | 70 | Coordinator memory falls to zero inputs; `--fix-cycles` becomes a cross-check |
| A-005 | A | 60 | Routing never depends on the final `mark`; the half-finished-run gate gap goes to the follow-up issue, not this one |
