# Merge Log

## Metadata

- Base: Variant B (`blind/variant-B.md`)
- Plan: `refactor-plan.md` (30 changes)
- Output: `../merged-output.md`
- Executor: merge-executor (Step 5)
- Changes applied: 30 of 30 (0 failed, 0 skipped)
- Status: COMPLETE; post-merge validation PASS (one contradiction found and fixed)
- Timestamp: 2026-12-04 (date from the session context; time of day not available)

## Executor adjustments that apply to every change

These are wording or placement adjustments, not strategic changes; each keeps the plan's requirement.

1. **Section order at the end (merge brief overrides the plan outline).** The brief requires a final section "Open follow-up candidates (not part of this change)". The plan's section 17 (follow-ups) therefore moved to the end as section 21, and plan sections 18 to 21 became 17 to 20. Every cross-reference in the "Content to write" blocks was renumbered: plan "section 17" to 21, 18 to 17, 19 to 18, 20 to 19, 21 to 20.
2. **No persona or model names in the body.** Pointers such as "round2-advocate-A.md section 3", "B measured", "B ran", "B confirmed", "(B Round 3)" were rewritten as "measured during the debate" or "the debate confirmed". Debate codes that a reader can look up in section 15 (INV-xxx) or that name an assumption (A-004, A-005, A-006, A-007) were kept. The only remaining model or persona string is the mandated header comment `<!-- Base: Variant B (variant-2-opus-refactorer) -->`, kept verbatim because the brief requires it.
3. **No instruction that reads as `--force` or a new file deletion.** "with `--force` appended" (Change 20) became "with an added force flag (the existing refusal case; no instruction here uses that flag)"; "Its own block loop ... is deleted" (Change 9) became "is removed from the code"; "could later be deleted" (Change 26) became "could later be removed". Two clarifiers were added to test fixtures that remove files or index entries inside the tests' temporary repositories (Change 8: "These removals act on the test's temporary worktree only"; Change 12: the `update-index --force-remove` step "drops the index entry of the test's own temporary nested repository; no file is touched"). `--force-remove` is git's own index flag in a temporary repository, not `--force`.
4. **Line citations.** Every code line the spec cites in `scripts/worktree_cleanup.py` was spot-checked at the current checkout (HEAD 94f406cbd): 155, 272-278, 289, 298, 301-306, 315, 318, 324, 338-348, 488-495, 541-546, 817-831, 1277-1287, 1398, 2316-2320, 2331-2332, 2403, 2414, 2422, 2425-2438, 2446, 2452, 2454, 2459, 2556, 2564, 2576-2581, 2605-2614, 2622, 2649-2651, 2670, 2672-2677, 2683-2693, 2712-2716, 2725, 2727, 2794, 2803, 2850-2851, 2895-2896, 2911-2916, 2934-2949, 2968-2969, 2973-2977, 2993-2996, 3009-3013, 3023-3045, 3122-3128, 3149, 3156, 3177-3182, 3246-3254, 3596-3605, 3840, 3902, 4655-4658, 4826, 4830, 4848. All match the plan's numbers. Test-file line numbers were taken from the plan and not re-read here.
5. **Provenance tags.** Section 10 is a table; an HTML comment cannot sit between table rows, so one tag before the table lists the source of each row.

## Per-change entries

| Change | Status | Before (base) / after (merged) | Provenance tag used | Validation note |
|---|---|---|---|---|
| 1 | applied | Title and one-line baseline; scope "the three test files under tests/worktree_cleanup/" / status line, baseline, scope adds one test in `tests/commands/test_worktrees_command.py` | Base (original, modified) | "section 21" renumbered to 20 (UNVERIFIED). |
| 2 | applied | Bullets claiming "no new git read shape" and "no existing test changes" / one new and one changed shape, three named test exceptions, `shortcut:` rule | Base (original, modified); Variant A, Section 1 | "section 19" renumbered to 18. Wording later extended by the contradiction fix (see validation check 3). |
| 3 | applied | F1-F9 / F1 last sentence replaced, F3, F4, F6, F9 replaced, F8 extended, F2, F5, F7 verbatim, F10-F16 added | Base (original, modified); Debate INV-xxx | F3's file pointer to a debate round replaced by "measured during the debate (round 3)". |
| 4 | applied | 7-row decision table / 9 rows (gap 1 widened, binary sections, gap 2 both-narrowly, gap 4 registration and `--root`, untracked `.dev` row) | Base (original, modified) | "section 17" renumbered to 21. |
| 5 | applied | R1.1-R1.5, `_hunk_text`, old boundary rule / R1.1-R1.8, `_hunk_lines`, `_DOC_HOST_EXEMPTION`, `_URL_CONTEXT_BYTES_RE`, `_URL_CUT_TAIL_RE`, `_HUNK_TAIL_CUT`, `_context_has_url_password`, comment reword at 2433 | Base (original, modified); Debate C-001, INV-007; Variant C, Section gap 1 | Regex copied verbatim from the plan. R1.5's debate code "(A-001, all three QUALIFY)" dropped; the requirement text is unchanged. |
| 6 | applied | One-paragraph false-positive policy / policy plus measured cost (87 lines, 0.13%) and the cut-tail note | Base (original, modified); Variant A cost method; Debate INV-008 | Pointer to debate files replaced by "measured in debate round 2 and reproduced independently". |
| 7 | applied | Two tests / red tests with preconditions, header-tail and cut tests, measuring test, controls, 24-probe table, INV-007 guards | Base (original, modified); Variant C; Debate C-001, INV-001, INV-007 | Probe table: 24 rows counted. |
| 8 | applied | (none) / new section 5: R5.1-R5.4, `_index_blob_ids`, `_old_binary_hit`, tests | Debate INV-003 | "section 19" renumbered to 18; "B measured" rewritten; temporary-worktree clarifier added (adjustment 3). |
| 9 | applied | Direct `_scan_stream(full)` call / `file_has_secret(path, *, urls=True)` keeping the link branch; `first_secret` `shortcut:` comment; three tests | Base (original, modified); Variant C, Section gap 2; Debate C-003, INV-002 | "is deleted" changed to "is removed from the code". |
| 10 | applied | Row 6 (JWT only residual) / row 6 naming the JWT and private-key header, `shortcut:` comment, both-scanner assertion | Base (original, modified); Debate C-008, INV-015 | Placed in the section 10 table. |
| 11 | applied | Whole-name tree check / `_secret_name_part`, parser contract, R3.1-R3.4 | Base (original, modified); Debate A-003, INV-004, X-005 | "section 17" renumbered to 21; "B confirmed" rewritten. |
| 12 | applied | Synthetic `Case(replies=...)` tree test / packed variant, no-git parser tests, parity test, propagation test | Base (original, modified); Variant A, Section 5; Variant C; Debate INV-013 | `--force-remove` clarifier added (adjustment 3); "C Round 3" label dropped from the propagation test name line. |
| 13 | applied | Full-path index check, no registration / per-part check, R4.3 registration, newline and clean tests, handler extension | Base (original, modified); Variant A, Sections 6 and 8; Variant C; Debate INV-004, INV-012 | none |
| 14 | applied | (none) / new section 9: `--root` on `_LOCAL_PATHS_TAIL`, orphan-root test and control | Debate INV-006 | none |
| 15 | applied | Rows 5 and 7 / row 5 with controls and `objects/` order; row 7 with the `_unread_git_data` sentence | Base (original, modified); Variant A, Section 7; Variant C | Row-level tag in the table comment. |
| 16 | applied | Row 8 with the overstated "new read shape" reason / fail-closed reason, `_c_unquote` as follow-up | Base (original, modified); Variant C; Debate C-009 | "section 17" renumbered to 21. |
| 17 | applied | Hook-based 9a and 9b, bind-only 9c / reply interception with count and fired asserts; `_reason_of` helper and inert-callable control | Variant A, Section 7; Variant C; Debate C-010, INV-018 | none |
| 18 | applied | Rows 10 and 11 citing 3856 / citing 3840, extra coverage and the 1277-1279 detail | Base (original, modified) | 3840 verified in code. |
| 19 | applied | Row 12 (docs only, no test, imprecise wording) / sentence S in both places, guide test | Variant A wording; Variant C test; Debate C-011, X-006 | none |
| 20 | applied | "New git read shapes: none" and the generic-list pin / one new nested shape, one changed shape, exact runner list edits | Base (original, modified); Variant A, Section 8; Variant C; Debate X-004, INV-006 | "--force appended" reworded (adjustment 3). |
| 21 | applied | (none) / new section 12 test policy | Variant C | none |
| 22 | applied | 10 commits, commit 6 labelled refactor / 13 commits, item 6 commit labelled `fix`, new effort shape | Base (original, modified); Debate S-003 | Parenthetical "(This is B's commit 6 ...)" rewritten to state why it is a `fix` without naming the variant. |
| 23 | applied | 9 risk rows / 21 rows | Base (original, modified); Variant A, Section 10; Variant C; Debate INV-xxx | "section 17" to 21 and "section 21" to 20; "(B Round 3)" and "B ran" rewritten. |
| 24 | applied | (none) / section 15, 23 INV rows | Debate INV-001 to INV-023 | Section numbers in the Where column renumbered (21 for follow-ups, 20 for UNVERIFIED). 23 rows counted. |
| 25 | applied | (none) / section 16 accepted residuals | Debate INV-002, INV-005, INV-008, INV-015 | none |
| 26 | applied | B section 13 (three bullets) / five candidates, "tokens on context lines" moved to R1.5 | Base (original, modified); Variant A; Debate S-004, C-009, INV-002 | Placed last as section 21 per the brief (adjustment 1); "deleted" changed to "removed". |
| 27 | applied | (none) / section 17 traceability | Variant C, Section "Traceability" | Placed as section 17 (plan's 18). |
| 28 | applied | (none) / section 18 regression-risk table | Variant C, Section "Regression risk" | Placed as section 18 (plan's 19). |
| 29 | applied | Criteria 4 and 5 false after the debate / corrected criteria 1-7 | Base (original, modified); Variant C, Section "Done means" | Placed as section 19; "section 19" in criterion 4 renumbered to 18. |
| 30 | applied | One closing UNVERIFIED sentence / section 20 list of 10 items | Base (original, modified) | Placed as section 20 (plan's 21). |

## Post-Merge Validation

Run with `grep` and `awk` over `../merged-output.md` (521 lines before the fix, 1 line longer after) and by reading.

### 1. Structural integrity: PASS

- The file starts with YAML frontmatter (title, issue 1168, status, base, source, generated, adversarial convergence 100%, invariant probe resolved), then the three provenance header comments, then one H1.
- Headings: one H1 and 21 H2 (sections 1 to 21, numbered without gaps). No H3 or deeper, so no level is skipped and no subsection is orphaned; subsections use bold labels. The `#` lines inside the fenced Python block are code comments, not headings.
- Every H2 is followed by a `<!-- Source: ... -->` tag (awk check printed no missing tag); 27 source tags in total; every change number 1 to 30 appears in at least one tag.
- No `TODO` placeholder remains.

### 2. Internal references: PASS (0 broken)

- "section N" references: 111 matches in total, of which 10 are inside provenance comments and name a section of a source variant (not internal). The remaining 101 internal references point at sections 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 18, 20 and 21; all exist. The renumbered targets were each read in context: 18 is the regression table, 20 is UNVERIFIED, 21 is the follow-up list. Resolved 101, broken 0.
- Requirement IDs: 22 referenced (R1.1-R1.8, R2.1-R2.2, R3.1-R3.4, R4.1-R4.3, R5.1-R5.4, R9.1), 22 defined; broken 0.
- F-numbers: F1-F16 referenced and defined; broken 0.
- INV IDs: INV-001 to INV-023 referenced; the section 15 table has 23 rows; broken 0.
- "see ...": one match (F8, "cannot see the reason"), plain prose, not a reference.

### 3. Contradiction re-scan: one found and fixed; PASS after the fix

Searched for each leftover the brief named and for other new conflicts:

| Pattern searched | Result |
|---|---|
| "no new git read shape" | Only inside two provenance comments (lines 26 and 307) that say it was replaced. No body text. |
| "the generic table accepts it everywhere" / "everywhere" | No match. F4 and section 11 say the generic table accepts the read "in any folder" only today or without the nested entry, which is true. |
| A folder named `secrets` accepted, `name + "/_"` | No match. F6, R3.1, the parser test and section 8 all refuse a `secrets` part. |
| `first_secret` widened to URLs | No. R2.2 keeps it token-only; the only `urls=True` near it is the `shortcut:` comment describing a future follow-up. |
| Commit 6 (item 6) called a refactor | No. Commit 8 is labelled `fix` and says why. |
| Old exemption boundary ("must end at a `:`, `/`", "cannot be dodged") | No match. |
| "No existing test changes", "no allowlist entry is needed", "has no such hole", `_hunk_text`, 3856, "section 13" | No match. |
| `--force`, `branch -D`, delet* | Line 33 and acceptance 6 forbid them; other hits are test fixtures in temporary repositories (`os.remove`, `git rm`, `update-index --force-remove`) each marked as such, and "deletes no file" notes. No instruction requires `--force`, `git branch -D` or a new file deletion. |
| Model or persona names (opus, sonnet, haiku, architect, refactorer, advocate, persona) | Only the mandated header comment on line 13. |

**Found:** line 31 (section 1, guiding rules) said existing tests keep their outcomes "with three named exceptions", while acceptance criterion 4 (section 19) and section 18 also list edits of `test_a_failing_scan_command_refuses_the_save` and `test_nested_scans_run_only_through_the_registered_nested_shapes`. **Fixed** in the merged spec: line 31 now adds that these two tests are extended without changing what they already assert. No other new contradiction was found.

Noted, not changed (carried verbatim from the plan, not a contradiction): section 13 says "Gaps come first (commits 1 to 10)" although commit 8 is item 6; it is the prerequisite of gap 2 (commit 9). The effort shape's "6 edited ones" is an estimate.

## Summary

| Planned | Applied | Failed | Skipped |
|---|---|---|---|
| 30 | 30 | 0 | 0 |

Validation: structural integrity PASS; internal references PASS (101 section references, 22 requirement IDs, 16 F-numbers, 23 INV IDs, 0 broken); contradiction re-scan PASS after one fix (line 31 guiding rule aligned with section 18 and acceptance criterion 4).
