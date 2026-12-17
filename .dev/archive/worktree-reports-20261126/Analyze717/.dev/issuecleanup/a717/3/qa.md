VERDICT: PASS

815: PASS
816: PASS (after one fix cycle; round 1 said FAIL)
817: PASS (after one fix cycle; round 1 said FAIL)

Final verdict is from round 2 (fresh reviewer, `.dev/issuecleanup/a717/3/qa-round2.md`: PASS, no blocking defects). Round 1 text below is kept as history; its two blocking defects were corrected in 816 and 817.

## Round 1 blocking defects (fixed)

### 816 (W8): the S12 scheduling rule rests on a plan the umbrella review calls unverified, and the review's current baseline (PR 729) was missed

- Evidence in the finding: Contradictions bullet 2 ("W8 must land with or after S12, or the schema is changed twice", citing `SPEC.md:217` and `SPEC.md:496`) and Suggested action (4) ("schedule with S12 so the status schema changes once").
- Evidence against, quoted from source:
  - The `#717` closing review ("Backlog review, 2026-11-24"), Dependencies: "S11/S12/S17 are references in #717's older text, not verified current build gates after PR #729 (2026-11-23T01:51:59Z) ... #686/#690 are closed unmerged, not pending predecessors to merge."
  - PR #729 (MERGED 2026-11-23): "Records the owner's decision of 2026-11-21: the merged zero-setup watcher (PR 707) is the design and none of the orchestrator design of issue 655 is adopted."
  - `DECISIONS.md` (tail, the spec-review item): "The spec is not a plan of record until the owner confirms the owner actions in its section 10."
- The cited SPEC lines do exist and say what the finding quotes (`SPEC.md:217` NFR-04, `:496` S12, `:215` NFR-02, `:160`, `:255` FR-44). The defect is treating them as a binding build gate.
- Consequence if corrected: drop S12 from action (4) and from the Contradictions bullet. Replace it with "land the new status key together with any other status change (#814, #820, #811) so the schema changes once". Say that the S12/NFR-04 stage numbers are an unconfirmed plan and not a gate. The priority (P2) and size (M) may stand, but the action text must change.
- Related, same cause: the finding says #774 "reports that the watcher is now live (UNVERIFIED)". The `#717` review states #450 is "CLOSED COMPLETED" and that its closure reports live operation. The finding can state this as sourced. The point is minor, but it strengthens the "no alert path while live" argument.

### 817 (W9): "blocked by #813 and #814" is attributed to the umbrella review, which says the opposite

- Evidence in the finding: Conflicts bullet 2 ("#813 (W5) and #814 (W6): blocked by. The umbrella review says W9 waits for the live test and shadow run (`#717` review, point 5)") and Suggested action (3) ("keep it blocked behind #813 and #814").
- Evidence against: `#717` review point 5 says only "W4/W9 still need captured throttle/call-budget evidence". The Dependencies line says "W4/W9 after measured evidence". Next-step 3 and the Dependencies text say #450's closure "changes the earlier recommendation that [W5/W6] block this rollout". The #817 body says "Do not build before the live capture shows real numbers", which is a measured trigger and not a dependency on issues #813 and #814.
- Consequence if corrected: remove #813 and #814 as blockers. Make the blocker "captured call-budget numbers" (the audit `gh_calls` over live days). Keep #812 as the issue to decide together with, since it has the same capture dependency. This changes the conflict claim and action (3).
- Same S12 issue as 816: Contradictions bullet 2 says the store schema "is pinned at S12 (`SPEC.md:496`, FR-67)". Treat it as an unconfirmed plan, as above. The underlying point still holds: a new store key needs a schema change, and the loader rejects unknown keys.

## Checked and correct (what I verified)

815
- No hit for `GH_TOKEN`, `GITHUB_TOKEN`, `fine-grained`, `ETag`, `If-None` in `src/superclaude/cli/issue_watch/` (grep run).
- `SubprocessRunner.run` (`runner.py`) calls `subprocess.run` with no `env=`. `launch.py` has no env handling (one comment only).
- Runbook lines: section 1.1 at `docs/designs/issue-watcher-setup.md:11-23`; FU-3 row at `:670`; `project_id` FU-3 note at `:105`. Same table in `docs/designs/issue-watcher.md:862`; `:139` is the `PVT_` note.
- `debates/D09/VERDICT.md:69` quote is exact: "The poll stays read-only on GitHub".
- No SPEC, DECISIONS, FOLLOW-UPS or VERDICT row decides the poll credential. The only "environment token" mention is D13 (issue 687, a push), which is unrelated.
- The merged PR list from `git log` matches: #447, #448, #591, #707, #759.
- #722 is OPEN. Its body says a separate agent account must exist "before ... switching the watcher on for real repos". Its own backlog review lists "working claim writes" as a requirement. This supports the finding's concern that a read-only token can break claim writes, and the blocked-by link to #722.
- P3 and simple/S are reasonable. UNVERIFIED items are marked.

816
- `cycle.py:1233-1234`: `if self.stop_reason is None and self._exit() == 0: doc = record.set_last_completed(doc, now)  # step 14`. So a cycle with exit 3 to 7, or any stop reason, does not move `last_completed_cycle_at`. Dry runs go through `_commit_shadow` and never set it. The claim holds.
- `HEALTH_AGE_S = 900` (`cycle.py:45`). `status_report` sets `healthy = age is not None and age <= HEALTH_AGE_S`. `cli.py` ends with `sys.exit(0 if report["healthy"] else _EXIT_UNHEALTHY)`, and `_EXIT_UNHEALTHY = 1`, `_EXIT_STORE = 6`. So `status` already exits 1 after about three failing cycles, a little past 15 minutes. The finding's "about 15 minutes" is fair.
- "audit accepted for the fixed signature and not read" is in the `status_report` docstring (`cycle.py:1400-1422`). `AuditLog` has `append` and `rotate_if_needed` and no reader. `slo_numbers` (`cycle.py:1497`) has no caller anywhere in `src/` (grep). The runbook sentences at `:547`, `:557`, `:671` are accurate.
- #811, #814, #820, #774, #777, #813, #823 all exist and are OPEN (issue list). #811 asks for a configurable interval, which conflicts with a fixed `HEALTH_AGE_S`. #820 itself says "the review needs a reader first (maybe a status field)", which confirms the overlap. #814 asks for a script over `audit.jsonl`, which confirms the shared-reducer overlap.
- P2 and medium/M are reasonable apart from the S12 text noted above. The headings and UNVERIFIED marks are fine.

817
- No `ETag` code in `issue_watch/`. `CALL_CAP = 35` and `RESERVED_CALLS = 4` are at `github.py:49-53`. `CallBudget.spend` increments before the call is made (`github.py:667`: `if budget is not None and not budget.spend(reserved)`). So a call that returns 304 is still counted, and `gh_calls` falls only if a call is skipped. The claim that the "Done when" cannot rely on `gh_calls` falling is correct and the main value of this file.
- `argv_discover` uses `gh issue list --json`, which is GraphQL. Events and comments are REST (`gh api --method GET repos/...`). Edits, Project items and approval events use `gh api graphql`. The scope split is correct. GraphQL has no ETag support. The finding marks the `gh api` 304 behaviour as UNVERIFIED.
- `docs/designs/issue-watcher-setup.md:672` and `issue-watcher.md:864` carry the FU-5 row. `gh_calls` is in the audit line schema (`audit.py:166`, `:189`).
- #812 exists, is OPEN, and has the same "captured real replies" dependency, so the overlap claim is right. P3 and complex/L are reasonable.

Headings: all three files have exactly Relevancy, Value, Contradictions, Conflicts with other open issues, Recommended priority, Recommended complexity and size, Suggested action, in that order. There are no template placeholders. Unverified items are marked in each file.

## Notes (non-blocking)

- Line numbers are approximate in a few places but point inside the right code:
  - 815 `github.py:250` and `:256` fall inside `argv_user` and `argv_discover`. By my count the `def` lines are 248 and 253.
  - 816 and 815 cite `docs/designs/issue-watcher-setup.md:545` for "sends no alerts". That line is the section heading; the sentence is at `:547`.
  - 816 cites `cycle.py:1465` for the health return and `:1400-1422` for the docstring. Both are close enough.
- 815 and 816 do not mention PR #729 (R38, the merged watcher is the design) or that #450 closed as completed. Neither changes the W7 or W8 action beyond the 816 point above. A single sentence in each would orient the reader.
- 816 point (3), "a new exit must differ from 1 and 6", is sound. The reference to #813's restart test expecting `status` not to exit 6 was not checked, because #813's body was not read. I did not read #813, #818, #823 or #774 bodies (GitHub rate limit; the shared budget was spent after about 13 calls). I confirmed only that they exist, are OPEN, and have the titles the findings imply. The #818 and #823 overlap claims in 815 are UNVERIFIED by me. They are plausible, because #823's title is the runbook update and #818's is permissions of launched sessions (FU-6).
- Issues #815, #816 and #817 have no comments and carry only the `enhancement` label, so no existing backlog review contradicts the priority or size values.
- I did not verify GitHub's statement that a 304 does not count against the primary rate limit. The finding marks it UNVERIFIED, which is correct.
