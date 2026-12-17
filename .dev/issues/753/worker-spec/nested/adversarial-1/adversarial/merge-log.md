# Merge Log (issue 753)

## Metadata

- Date: 2026-12-03
- Base: `blind/variant-A.md` (418 lines), copied to the output before any change.
- Plan: `refactor-plan.md`, 21 planned changes (G1 to G5, N1 to N14, I1 to I11), auto-approved.
- Sources used for incorporated text: `blind/variant-B.md`, `blind/variant-C.md`, `invariant-probe.md`, `debate-transcript.md`, `round2-advocate-A.md`, `round2-advocate-B.md`, `round2-advocate-C.md`, `base-selection.md` (section Selected Base). Every input was read in pieces of at most 150 lines.
- Code read (read only) to check citations: `src/superclaude/cli/issue_watch/` (`cycle.py`, `github.py`, `generate.py`, `predicates.py`, `cli.py`, `first_run.py`, `audit.py`, `dispatch.py`) and `src/superclaude/cli/issue_pipeline/` (`release.py`, `approval_record.py`, `cli.py`, `claim_status.py`, `stage_predicates.py`), plus `docs/designs/issue-watcher-setup.md` and `docs/designs/issue-watcher.md`. HEAD `c3b20c856`.
- Output: `.dev/issues/753/worker-spec/nested/adversarial-1/merged-output.md` in the issue-753 worktree (860 lines).
- Blind mode: no model or vendor name in the output or this log. The package directory is written `src/superclaude/` throughout (defined in the output header), as variant B did, so that no product name appears.
- Structural additions required by the merge instructions (not plan rows): frontmatter block; merged header; section 10 "Decisions for the owner"; section 11 "Unverified facts (rollout gates)"; Appendix A (this one is plan change N8).

## Changes Applied

| # | Status | Target in the output | What was done | Provenance tag |
|---|---|---|---|---|
| G1 | applied | FR-001, AC-001.2, 4.3, Q4, 6.1, 6.4, NFR-004, R-1, R-8, section 9, T-ROLE-2, T-FAIL-4 | Decision moved to the required `role_name` (exact `maintain` or `admin`); booleans are a consistency check only where present; an absent optional key is no information; a missing `role_name` is a malformed row. Follow-on edits: custom roles are now denied (6.4, R-8, a section 9 bullet), and the "missing booleans deny" line of NFR-004 was corrected (post-merge contradiction fix) | base modified (G1) |
| G2 | applied | FR-003 row 3, FR-017, Q5 | Union kept; row 3 note points to the report and to Q5; FR-017 makes the ids-without-role report a Must in `check-config` and the first run, with an `unknown` state; Q5 marked DECISION-NEEDED with the stricter alternative | base modified (G2) |
| G3 | applied | FR-018, NFR-004, T-FAIL-3 | A rate-limited or failed roster read makes the snapshot unreadable, the cycle continues, static ids keep working, `next_permitted_at` is not set by the role read; the wait is reported in the warning line | base modified (G3) |
| G4 | applied | FR-005 | "the G1 read" renamed to "the account read of the login step" (`cycle.py:814`, stored at `cycle.py:826`). No other "G1 read" or "G1 path" remains (FR-018's "G1 path" was removed by G3) | base modified (G4) |
| G5 | applied | FR-002 (new classification block, AC-002.4, AC-002.5), 6.5, 4.3 fallback trigger, T-FAIL-2 | The role-read function classifies its own failures, never goes through `_val`, and detects a plain 403 or 404 as `cannot_list` itself; AC-002.4 no longer relies on `scope_missing` | base modified (G5) |
| N1 | applied | FR-001 "Evidence binding" block, AC-001.5, AC-001.6, `ApproverSnapshot` fields in 4.2 | Repository, host, read time and numeric id binding; null `user` and a different id deny in the fallback | incorporated from variant C, FR-004 and section 4.1 (N1) |
| N2 | applied | FR-014 (two bullets), AC-014.3, T-GEN-3 | Generator never overwrites or deletes an existing file; an empty static list does not stop role-based operation | incorporated from variant C, FR-006 (N2) |
| N3 | applied | FR-008 (activation paragraph, AC-008.3), FR-019 (AC-019.2), FR-020 (new), T-ACT-1 to T-ACT-4 | Installing code changes nothing until the owner sets `approver_roles` to `"on"`; the config file is the existing record of the acknowledgment | incorporated from variant C, FR-006 and section 6; variant B, OQ-6 (N3) |
| N4 | applied | FR-013 (three bullets), AC-013.3, AC-013.4, T-REPLAY-2, T-REPLAY-3 | Demotion invalidates an old approval at re-evaluation; failure before authorization consumes nothing; running work is not reset | incorporated from variant C, FR-005 and section 5 (N4) |
| N5 | applied | FR-017 (effective-authority bullet) | Warnings describe effective authority; `unknown` is never an all-clear; shared-login wording | incorporated from variant C, section 6 (N5) |
| N6 | applied | FR-002 (HTTP outcome table, rate-limit header line), FR-018 (wait from `rate_limit_wait`) | 401, plain 403, 404, rate-limited 403 or 429, timeout and 5xx, redirect and 304, each mapped to the existing kind vocabulary | incorporated from variant C, section 4.3 (N6) |
| N7 | applied | FR-017 (transition report bullet), AC-017.3, Q5 default | Gains and losses between `"off"` and `"on"`; an incomplete report is not a basis for activation | incorporated from variant B, OQ-5 and OQ-6 (N7) |
| N8 | applied | Appendix A (E1 to E47), pointer at the end of section 1.1 | B's 30 evidence rows with B's flag, paths rewritten; 17 rows added for code facts the merge cites; a "re-read at merge" column | incorporated from variant B, section 4 (N8) |
| N9 | applied | FR-015 (rewritten), FR-008 (channel reason), AC-008.2, AC-015.1 to AC-015.2, T-FAIL-1, T-PIPE-1 | No new skip or channel reason; verdict words become the detail fields `approver_source` and `approver_detail`; read failures use `role_read_kind` from the existing vocabulary. One new warning reason, `approver_roles_unreadable`, is kept because the closed table needs a reason for the cycle warning line (I6); it is not a coarse refusal reason. The FR-008 change was made under N9 for consistency (the plan names only FR-015) | base modified (N9), incorporating variant B's NFR-007 and FR-012 |
| N10 | applied | FR-005 (form A and form B), FR-003 note, Q1, section 10 Q1, 6.3, T-LAUNCH-4 | Two opt-in forms for the owner: hand-listing, or `approval_launch_account_allowed` (default false) | incorporated from variant B, OQ-1 (N10) |
| N11 | applied | AC-002.6 (rename or reuse), FR-011 (verb deadline), AC-011.3 | Numeric-id decision and fallback id check; one 60 s total deadline for a verb's role read | incorporated from variant B, F8 and F12 (N11) |
| N12 | applied | 6.1 fail-closed matrix (F1 to F13) | B's F1 to F12 adapted to the roster read; F13 added for `cannot_list` (G5) | incorporated from variant B, section 6 (N12) |
| N13 | applied | section 7: T-ISO-1 to T-ISO-3, T-REPLAY-1 to T-REPLAY-3 | Same id in two repositories, two hosts, credential change, crash between read and commit, duplicate replay | incorporated from variant C, section 8 (N13) |
| N14 | applied | 4.3 (fallback bullets), 4.2 (`actor_role` row), NFR-001 (fallback cost), Q4, T-FB-1 | Per-actor fallback, triggered only by `cannot_list`, cap from measurement and off until measured, full identity checks | incorporated from variant C, section 4.3 and FR-007 (N14) |
| I1 | applied | FR-021 (new), FR-003 note, FR-013 bullet, 4.1 sentence, 4.2 row, R-10, section 10 D-1, T-REL-1 | Stored plan rows re-judged at release by the same function with `approver_roles` `"on"`; refused rows stay on disk; one new release reason. Choice made in the merge: "at least one evidence actor allowed now" releases the row; `"off"` leaves release unchanged | new requirement from INV-002 and INV-014 (I1) |
| I2 | applied (with G2) | Q5, FR-017, section 10 Q5 | The missing home for "confirmed" (INV-003) is stated with its code citations; union plus report is the default; the stricter rule needs a schema change | base modified (G2, I2) |
| I3 | applied | FR-014 (rewritten bullets), FR-022 (new), R-9, section 10 D-2, T-GEN-2, T-EMPTY | Empty file valid only with `approver_roles` `"on"`; `check-config` warns `no_approver_evidence`; empty static plus unreadable roster approves nobody | new requirement from INV-010 (I3) |
| I4 | applied (with N3) | FR-020, FR-003 note, R-11, T-ACT rows | Key `approver_roles` (`off` default, `on`), `_TOP_KEYS` change, deploy-code-first order, rollback by `off`. Choice made in the merge: the FR-004 exclusion fix applies under both values (stated as the one deliberate exception to "off keeps today's behaviour"); the generator writes `"on"` into new configs, which start disabled | key shape from INV-019 (I4) |
| I5 | applied | FR-023 (new), 4.2 row, R-12, T-CHK-1, T-CHK-2 | One roster read in `check-config` with three report states; activation gated on `readable`; extra warning when `owner_account_id` is unset with `"on"` (added to support I7) | new requirement from INV-022 and A-001 (I5) |
| I6 | applied | FR-015 (cycle-level bullet), AC-015.3 | One warning line per cycle with the read kind, written even with no candidate | new text from INV-020 (I6) |
| I7 | applied | FR-005 (verb block, AC-005.4, AC-005.5), FR-003 note, 6.3, T-LAUNCH-3 | At a verb the launch account is `owner_account_id`; the verb's own token counts only when equal; unset key gives `launch_account: unknown`. The plan's "or the watcher's account" is covered by `owner_account_id` because no other record of the watcher's account was found in the code read | new text from INV-007 (I7) |
| I8 | applied | NFR-001 (explicit cap bullet and AC), T-COST-2 | At most `2 x PAGE_CAP` list calls plus the measured fallback cap, within the deadline; never the per-issue pool | new text from INV-012 (I8) |
| I9 | applied | FR-024 (new), T-STAT-1 | Verbs report read time, role state, read kind, launch-account state and a fixed note that they may disagree with the next cycle | new requirement from INV-018 (I9) |
| I10 | applied | 6.4 (retroactive bullet), section 9 bullet | Promotion makes older approvals count; accepted, bounded by `approval_before_init` and trigger order | new text from INV-001 (I10) |
| I11 | applied | FR-017 (wording bullet), AC-014.1 | `approvers_file entries` becomes `approvers_file static_ids` with the role-rule and roster lines; the launch-account warning keeps its token and names its path | new text from INV-011 (I11) |

## Post-Merge Validation

### Heading hierarchy

- Checked with a script over every heading outside code blocks: no level gap (H1 title, H2 sections 1 to 11 and Appendix A, H3 requirements and questions). PASS.

### Internal references

- FR: every `FR-0nn` mentioned resolves to a heading FR-001 to FR-024. PASS.
- AC: 72 AC ids defined, no duplicate, every referenced AC id defined. PASS. NFR-001 keeps the base's unnumbered "AC:" lines.
- NFR: NFR-001 to NFR-006 resolve. The one mention of "NFR-007" is inside a provenance comment and names variant B's own numbering, stated as such. PASS with note.
- Q: Q1 to Q6 resolve in section 5; section 10 restates Q1, Q2, Q3 and Q5 and adds D-1 and D-2; every Q and D mention resolves. PASS.
- Sections: every "section N" mention (1.1, 3, 4, 4.1 to 4.5, 5, 6, 6.4, 6.5, 7, 8, 9, 10, 11) resolves. PASS.
- Test ids: every T-id named in text has a row in section 7. U-1 to U-9 and E1 to E47 resolve. PASS.
- Plan change ids (G, N, I) appear only inside provenance comments, not in requirement text (two leftovers, in R-8 and E47, were removed). PASS.

### Contradiction re-scan

Checked pairs: FR-003 precedence against FR-005 (launch account), Q5 (static file), FR-020 (activation key), FR-021 (release) and FR-022 (empty file); FR-018 against NFR-004; FR-001 against FR-002, NFR-004, Q4 and the tests.

- FR-003 versus FR-005: row 3 (static allow) is checked before row 4 (launch account), so opt-in form A works through the file; form B skips row 4; exclusion (row 2) beats both. Consistent.
- FR-003 versus Q5: row 3 is the union, which is Q5's recommended default; the stricter rule is only an owner alternative. Consistent.
- FR-003 versus FR-022: an empty static list plus an unreadable roster approves nobody (rows 3 and 5); the empty file is valid only with `"on"`, and with `"off"` FR-020 keeps today's refusal. Consistent.
- FR-020 versus FR-004: "off keeps today's behaviour" has one stated exception (the mover-exclusion fix). Recorded as a deliberate exception, not a contradiction.
- Found and fixed during the re-scan:
  1. FR-005's first sentence still named the verbs' `gh.user` account as the launch account, against I7. Rewritten to cover the watcher only and point to the verb block.
  2. NFR-004 said "missing booleans deny", against G1. Corrected.
  3. AC-001.2 said a missing `role_name` is "not a holder" while AC-002.3 said "unreadable". Settled on unreadable (FR-001 text and AC-001.2 updated).
  4. Q4's recommendation still said "per-row boolean checks". Corrected to `role_name`.
  5. T-ROLE-2 and T-FAIL-4 still tested the boolean rule. Updated.
  6. 6.3 described the launch-account set without saying it is the watcher's. Scoped to the watcher.
  7. FR-013 said release re-judging always applies; FR-021 applies it only with `"on"`. FR-013 now says so.
- Remaining tensions, recorded, not changed (outside the plan):
  - The debate's C-003 and X-002 winner was "static ids without a role grant nothing until confirmed"; the plan (G2, I2) keeps the union as the default because INV-003 shows no home for "confirmed". The merged text states this in Q5 and section 10.
  - FR-023 makes `check-config` perform one GitHub read; today it reads only local files. It still writes nothing.
  - FR-015 (Must) puts `approver_source` on every decision line, while FR-016 stays a Should for the `stage-status` channel object. FR-015 says it extends FR-016.

### File:line citations added by the merge

Every file:line the merge added was read in this checkout (HEAD `c3b20c856`) on 2026-12-03:

- `issue_watch/cycle.py`: 59-72, 223-227, 323-326, 376-386, 443 (inside 427-446), 609, 637-642, 743-748, 814, 826-828, 901-911, 994 (inside 984-995), 1086-1090, 1261-1274, 1344-1358.
- `issue_watch/github.py`: 45, 48, 51, 54, 406-412, 497-508, 555-568, 574-600, 626-633, 741-765, 768-775.
- `issue_watch/generate.py`: 117-126, 172-179, 185-189, 211-214, 233-252, 267-276 (273).
- `issue_watch/predicates.py`: 101-128, 274-282, 279-280, 289-290, 382-384, 395-405.
- `issue_watch/cli.py`: 226-247 (236); `issue_watch/first_run.py`: 242-245; `issue_watch/audit.py`: 28, 119-123.
- `issue_pipeline/release.py`: 48-62; `issue_pipeline/approval_record.py`: 43, 45, 313-334; `issue_pipeline/cli.py`: 36, 313-337, 512-529, 556-560, 573-583, 744-765; `issue_pipeline/claim_status.py`: 51-60, 118-119, 129-137; `issue_pipeline/stage_predicates.py`: 29-31, 58-69, 131-139, 178-180, 205-210.
- `docs/designs/issue-watcher-setup.md`: 107-109, 763, 768, 772, 802; `docs/designs/issue-watcher.md`: 681, 886, 980.
- Partly read, and marked so in Appendix A: `cycle.py:323-386` (E5) and `github.py:729-765` (E18). E26 (test bodies) was not re-read.
- Citations kept unchanged from the base were not re-read, except where listed above.

### Other checks

- No em dash or en dash in the output: PASS (0 matches).
- No AI model or vendor name in the output: PASS (0 matches after the package path was written `src/superclaude/`).
- Frontmatter holds title, issue 753, source brainstorm artifacts, `adversarial_status: partial`, `convergence: 0.79`, `base_variant: A`, and `unaddressed_invariants` (INV-002, INV-003, INV-005, INV-010, INV-019, INV-022) with the note that the merge adds untested requirements for them. PASS.
- Base numbering kept (FR-001 to FR-019, NFR-001 to NFR-006, Q1 to Q6, R-1 to R-9, AC ids); new FRs are FR-020 to FR-024 as instructed; the FR-003 precedence list, the 4.2 component table and the "consequence of the other choice" format are kept. PASS.

## Summary

- Planned: 21. Applied: 21 (I2 applied together with G2, I4 together with N3). Partly applied: 0. Skipped: 0.
- New requirements: FR-020 (activation key), FR-021 (release re-check), FR-022 (empty static list), FR-023 (`check-config` roster read), FR-024 (verb evidence report), each with acceptance criteria and test rows.
- New sections: frontmatter, 10 (Decisions for the owner: Q1, Q2, Q3, Q5, D-1, D-2), 11 (Unverified facts U-1 to U-9 as rollout gates), Appendix A (evidence table E1 to E47).
- Merge choices not spelled out in the plan, flagged for review: release needs at least one allowed evidence actor (I1); the FR-004 exclusion fix applies with `approver_roles` `"off"` (I4); the generator writes `"on"` into new configs (I4 with I3); the plan route keeps its channel reasons and gains a detail field (N9); one new warning reason is kept for the cycle-level line (N9 with I6); the fallback stays off until its cap is measured (N14); `owner_account_id` is the verbs' only launch-account source (I7).
