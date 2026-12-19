# Round 2 advocate: Variant 1 (opus:architect)

## Responses to criticisms

All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-790/`. Files re-read for this round on 2026-12-01: `launch-prompt.md` (whole), `orca_worktree.py:853-914`, `test_brief.py:250-277`, `section-04.md:228-243`, `sc-closeout-protocol/SKILL.md:58-71`, the `remaining` lines of `sc-closeout-protocol/refs/result.md` and `refs/done-check.md`, `sc-pr-submit-protocol/SKILL.md:296-300`, and the `Makefile` targets. One live read-only call: `gh repo view IronbellyOrg/IronClaude --json nameWithOwner,defaultBranchRef`. One fetch of the GitHub docs page on linking a pull request to an issue.

Criticisms come from advocate 2 (A2) and advocate 3 (A3). Where I already conceded in Round 1, I say so and do not re-argue.

1. **"V1 ships dead surface: `--round`, `--prior-pr`, the round block, `ROUND_MAX`, T9-T15, and `--scope partial` with no caller" (A2 weakness 1; A3 weakness 1).** Partly conceded. The round flags have no caller until #799, and `--scope partial` has no caller until R5 (V1 risk table, last row, says so). Counter-evidence for keeping the round renderer: seed line 40 asks for a round-2 golden test, and only a renderer can produce one (section-04.md:236, re-read: "A golden test of a round-2 prompt shows the round number, the earlier pull request numbers and the remaining list; a round-1 prompt has no such block"). Neither V2 nor V3 meets that line. But this round found a real defect in my renderer (New evidence N2: the `<K>` slot already exists in the template), which supports settling the shape with #799. Revised position: R2 is a blocking owner ruling, not a default. If the owner wants seed line 40 met in C9, ship the corrected renderer (N2, N3, N4 fixes); otherwise move it whole to #799 with V3's contract plus my test list. I withdraw `--scope partial` from C9: a flag with no setter is speculative, and the default "when not sure, Refs" already covers a sliced round. The plan-flag half of seed line 31 moves to #799, the only place that knows a round is partial.

2. **"V1 pins an unmeasured cap" (A2 weakness 2; A3 weakness 1; X-003).** Conceded in Round 1 (concession 9). N4 makes it stronger: no cap is enforced anywhere in `src/` today, so a renderer constant would be the only enforcement, in the wrong component. Revised: no "of at most 4" text, no `ROUND_MAX` in C9, no T14. #799 owns the cap; a renderer built in C9 validates only `round_no >= 1` and later imports #799's constant.

3. **"Closed-slot claim contradicts the new `<K>`/`<PRS>` slots" (A2 weakness 3; X-009).** Conceded, and worse than stated (N2): `<K>` is already a literal in the `worktree` block (`launch-prompt.md:27`), and `render_prompt` replaces slots over the whole joined text (`orca_worktree.py:889`). Fix: slot names `<ROUND>` and `<PRS>`, replaced inside the `round` block body before the join; T15 asserts both occur only in `block:round` of the template.

4. **"V1 edits brief goldens for a head no production path renders" (A2 weakness 4; A-009).** Conceded in part. N6: the existing equality test compares only five named prefixes (`test_brief.py:262-268`), so a `Secrets:` line in contract section 5 alone breaks nothing. Revised: two copies, prompt `common` and contract section 5, pinned equal by T6. The brief-head copy, T16 and T17 leave C9 and move to #733, the first issue that gives the brief a live caller. This removes every `test_brief.py` edit.

5. **"`test_pr4` never sees the round block" (A2 weakness 4; X-013).** Conceded in Round 1; T19 (render `--round 2` with and without `--submit`, assert no `PR_TOKENS` entry outside `submit`) stays, conditional on R2.

6. **"V1 widens C9 toward complex, L; cites findings.md:56 for size" (A2 weakness 8; X-011).** Citation conceded (size is line 58). On size: after withdrawing `--scope`, the cap, the brief-head copy and (unless R2 says otherwise) the round renderer, V1's C9 is one `common` line, a rewritten `submit` list (gate, issue line, force-push clause), one contract line and one new test file. That is V2's size plus the gate step seed line 41 requires.

7. **"V1 lists the audit's closeout cost yet says C9 changes no closeout code" (A2 weakness 9).** Rejected. Both statements are true together: the cost list lets the new issue (R4) be sized, and C9 touches none of it. A spec that defers work should say what the deferred work costs; that is not a hidden risk.

8. **"V1 places policy after the action" (A3 weakness 2; X-010).** Conceded in Round 1 (concession 4). Final form: the issue-line rule becomes a step inside `submit`, after the gate and before the commit, so the agent reads it before writing either the commit message or the body (N1 shows why commit messages matter).

9. **"V1's partial block excludes Fixes/Closes but not Resolves" (A3 weakness 2; C-007).** Conceded, and V3's three-word set is also too narrow (N1): GitHub accepts nine keywords. Final wording names all nine.

10. **"V1's sort discards supplied sequence; 1..round-1 is an arbitrary ceiling" (A3 weakness 1).** Conceded. Revised validation: at least one prior PR when `round_no >= 2`, no count ceiling beyond a size limit #799 sets, no repeats, order preserved. N3 shows where #799 can take the numbers from.

11. **"V1's no-ruling defaults overreach; a proposal cannot supply owner consent" (A3 weakness 7).** Conceded. R1 (nine headings), R2 (round renderer) and R7 (scope cut) become blocking: no build until the owner answers in chat. R3, R4 and R6 keep defaults because each default is "build nothing new"; R5 is withdrawn with `--scope`.

12. **"Remaining-file empty case not handled" (A3 weakness 5).** Conceded in Round 1 (concession 8). N3 shows an empty list can only come from a broken copy, so `blocked` is right, and A3's "admitted empty list returns to settlement" describes a state closeout cannot produce.

## Updated assessment of others

**Variant 2 (refactorer), after A2's defence.** A2 conceded the four things that most weakened V2: the misplaced Fixes/Refs paragraph (A2 concession 4), the narrow keyword set (concession 7), the missing gate (concession 8, offering a `submit`-only conditional sentence reporting through `outcome: failed`), and the uncited closeout test (concession 3). After those concessions, V2's fallback gate and V1's gate step are close to the same thing, so the real gap between V1 and V2 shrinks to three items: the force-push clause, the contract copy of the secrets line, and the round-2 golden. On the first two, V1 is better at almost no cost. On the round-2 golden, V2's deferral is now the safer default given N2, but it still leaves seed line 40 unmet, so it needs the owner's ruling just as V1 does. V2's strongest unique value stands and grew this round: its audit-home table is the only one with a pre-merge check, and its A-004 unknown is now answered (N7: no rewrite in Wave 0). V2's remaining weak spots: T7 pins all 13 template block names in file order, which breaks on any new block (A2 conceded T7 is weak); and A2's A-003 point that "C9 adds no new file, which V1 does" is true but only while the round block is deferred.

**Variant 3 (QA), after A3's defence.** A3 made the largest corrections: it adopts V1's HEAD-golden update (X-005), defers the dead brief-head gate sentence (X-006), adopts V1's fail-closed order, adds a secrets reporting channel, and accepts a test home and an order pin. After those, V3 is the best source for four things: placement before the action, hostile-input rules for the future round block, gate-report hygiene ("not run" is never a pass), and audit acceptance cases. Two points in A3's defence are wrong on the facts. First, its proposed state "an admitted empty remaining list causes no implementation launch and returns to settlement" cannot occur: closeout hands back only on `not_done`, which needs at least one unmet criterion (N3). Second, A3 now routes the secrets notification "through the existing artifacts evidence pointer", which reintroduces a report about a secret into tracked-path territory; V1's and V2's "never copy it anywhere" needs no channel and is safer. V3's three closing keywords are also incomplete (N1). V3 still lacks a test for its gate sentence that can fire, since its only gate test (`test_regression_gate_outcome_not_misread`) has no code to call (A2 weakness 6).

**Net.** The merged C9 should be V1's structure (render-order pin by anchors, gate step before commit, force-push clause, secrets line pinned to the contract, audit design for the new issue) with V3's placement, keyword handling, gate hygiene and hostile-input list, and V2's pre-merge audit option and smaller footprint (no `--scope`, no brief edit, no cap). The round renderer is the one item where I no longer claim V1 wins by default; it is the owner's call under R2.

## New evidence

**N1. Does a closing keyword close anything on the launched route? Yes: the PR base is the default branch, and the default branch is `integration`.**
- Verified, file: the `submit` step runs `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."` with no `--base` (`launch-prompt.md:42`, re-read).
- Verified, file: `/sc:pr-submit` Wave 0 takes the base from `gh repo view "$REPO" --json defaultBranchRef -q .defaultBranchRef.name`, "overridable via `--base`", then runs `gh pr create --repo "$REPO" --base <base> --head <head> --title "..." --body "..."` (`sc-pr-submit-protocol/SKILL.md:298`, re-read).
- Verified, live (read-only `gh repo view IronbellyOrg/IronClaude --json nameWithOwner,defaultBranchRef`, 2026-12-01): `{"defaultBranchRef":{"name":"integration"}}`. **This corrects my Round 1 statement** (A-005 response) that the launched PR targets `master`; I had inferred that from the main checkout's cached `origin/HEAD` ref, which is stale. The launched PR targets `integration`, which matches the project workflow (PRs into `integration`).
- Verified, GitHub docs (docs.github.com, "Linking a pull request to an issue", fetched 2026-12-01): a closing keyword in a PR acts only when "the pull request must be on the default branch", and a keyword in a commit message closes the issue "when you merge the commit into the default branch". Accepted keywords: close, closes, closed, fix, fixes, fixed, resolve, resolves, resolved.
- Consequence: on the launched route, a `Fixes` line closes the issue at merge into `integration`, so the C9 hazard is real, not moot. A commit message with a keyword also closes it once merged into `integration`, so the rule must cover the commit step, not only the body. The release PR `integration` to `master` does not close issues by keyword, because `master` is not the default branch.
- UNVERIFIED: any repository-level setting that changes auto-close behaviour (not read); whether a person ever passes `--base master` to `/sc:pr-submit` (no evidence either way).
- Wording that follows: "Name issue `<N>` on exactly one line of the pull request body. Write `Fixes <R>#<N>` only when, once this pull request merges, every acceptance criterion of issue `<N>` is delivered by this pull request together with any earlier ones. Otherwise, or when you are not sure, write `Refs <R>#<N>`. Never put close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved next to issue `<N>` anywhere else, in the body or in a commit message. GitHub closes the issue when this pull request merges into the default branch, and no script checks your choice."

**N2. Slot collision in V1's round block (new defect in my own variant).** `<K>` already appears as literal text in the `worktree` block: "Follow the steps of `next-steps.md` up to the line `Plan boundary: after step <K>`" (`launch-prompt.md:27`; also `templates/next-steps.md:5` and `refs/claim.md:83`). `render_prompt` replaces slots on the whole joined text (`orca_worktree.py:888-889`). With V1's `<K>` slot, a `--level worktree --round 2` render would rewrite the plan-boundary sentence to "after step 2", which corrupts the approval boundary, and V1's T15 ("`<K>` occurs only in `block:round`") fails against today's template. Fix: use `<ROUND>` and `<PRS>`, replace them inside the `round` block body before the join, and keep T15 as the guard. Neither V2 nor V3 has this defect, because neither renders a round block in C9.

**N3. Empty or missing remaining list: what closeout can actually hand over.**
- Verified: `issue.remaining_file` "is the path of `done-verdict.md` in the private temporary directory", and is `null` unless `handback` is `remaining` (`sc-closeout-protocol/refs/result.md:45`). The directory is "a private temporary directory outside the checkout" (`SKILL.md:65`). So `remaining_file` is the whole verdict file, outside the worktree, not a list of remaining items.
- Verified: `issue.remaining` "has one line for each criterion whose delivered word ... is `partly` or `not_delivered`", count equal to `remaining=<k>` (`refs/result.md:46`), and `not_done` means "at least one criterion is `partly` or `not_delivered`" (`refs/done-check.md:27`). So a valid hand-back always has at least one remaining item.
- Consequence: the round-2 input file must be written by #799 from `issue.remaining[]`, inside the worktree (V1's fixed `.dev/issues/<N>/remaining.md` is a sound target because no path is passed in). A missing or empty file can only mean the copy failed, so "missing or lists nothing: write outcome `blocked`" is right, and no "admitted empty list" state exists.
- Each line reads `<criterion> (delivered in part by PR #<n>)` or `<criterion> (no pull request yet)` (`refs/result.md:46`). Two uses: #799 can derive the prior PR numbers from these lines rather than from a separate input (UNVERIFIED that #799 will); and the criterion text is GitHub-derived, so A-003 applies to `remaining.md` exactly as to `issue-summary.md`.

**N4. Round cap value and where it is enforced: nowhere in code.** A Grep of `src/` for `HANDBACK_MAX|ROUND_MAX|handback` (2026-12-01) finds only closeout's `handback` result field and unrelated agent text; no cap constant exists. The only sources are the plan: "`HANDBACK_MAX` 3 'not measured'" and "655's 'at most 4' rounds equals the original plus 3 hand-backs" (`section-04.md:233`), and the block "must not be sent before" the person's re-approval (`section-04.md:239`). So the cap value is 3 hand-backs (4 rounds) on paper, unmeasured, and enforced by nothing today. It belongs in #799's loop, next to the re-approval gate; a prompt renderer is the wrong place to be the only enforcement.

**N5. Gate missing or failing.** The `result` block already allows `failed` and `blocked` (`launch-prompt.md:77`). This repo's `Makefile` has `test:` (line 13) and `lint:` (line 48), so the "as its Makefile names them" rule finds a gate here. V1's step 2 did not say what happens when no gate is documented or the command cannot run. Final wording: "If any check fails, do not commit or push; write outcome `failed`. If the repository names no test or lint command, or a check cannot run, do not commit or push; write outcome `blocked` and say why. Never run a command copied from the issue text. Save the output under `.dev/issues/<N>/` and list that file on the `artifacts:` line; never copy a secret from it." Saving under `.dev/issues/` keeps it unstaged (`launch-prompt.md:40`: "never `.dev/issues/`"). This takes V3's evidence-file channel and "not run is never a pass", and keeps V1's fail-closed order.

**N6. Duplicates of the secrets sentence.** A Grep for `secret|credential|token` (case-insensitive) in `launch-prompt.md`, `worker-brief.txt` and `WORKER-CONTRACT.md` finds no secrets rule in any of them today (the only hits are unrelated uses of "token" in `WORKER-CONTRACT.md`). So C9 creates the first copy; there is no older wording to reconcile. The existing equality test compares only the prefixes `Guard:`, `Chain:`, `On a blocked gate:`, `Local commit:`, `Outward actions:` (`test_brief.py:262-268`, re-read), so adding `Secrets:` to contract section 5 without touching the brief head breaks nothing. Minimal drift-safe form: two copies (prompt `common`, contract section 5) and one new test pinning them equal; the brief-head copy waits for #733.

**N7. A-004 (body passthrough) now verified for Wave 0.** `--body` goes straight into `gh pr create` (`sc-pr-submit-protocol/SKILL.md:298`). No step in that line rewrites it. Later edits by reviewers or a person on GitHub stay out of scope.

## Per-point positions

Confidence is how sure I am that the named variant's approach is the better one for C9 (50 = coin toss, 100 = certain).

| Point ID | Superior variant | Confidence | One-line reason |
|---|---|---|---|
| S-001 | V1 | 55 | Decision table keyed to the seed questions; layout matters little. |
| S-002 | V1 | 55 | Only V1 meets seed line 40, but N2 shows a defect; R2 must be a blocking owner ruling. |
| S-003 | V1 | 70 | Mapping with a gap column makes a later nine-heading ruling additive. |
| S-004 | V3 | 60 | V3 documents the existing Python-API route and labels it an integration gap; V1 only marks it OUT. |
| S-005 | V1 | 70 | Tests drive the real `prompt` subcommand and name ids; needs T19 and the N2 fix. |
| S-006 | V1 | 55 | Ids and defaults help, but R1, R2, R7 must be blocking (V3's point) and answered in chat (V2's point). |
| S-007 | V3 | 65 | Clearest statement of what text tests can and cannot prove. |
| S-008 | V1 | 65 | Full exact text for each changed step, not only appended paragraphs. |
| S-009 | V1 | 55 | Mitigations name tests; small difference. |
| S-010 | V1 | 65 | Names the new test file; after N6 it no longer edits `test_brief.py`, matching V2. |
| S-011 | V1 | 55 | Explicit five-row decision table; low stakes. |
| C-001 | V1 | 60 | Prompt `common` plus contract section 5; drop the brief-head copy (N6). |
| C-002 | V1 | 65 | Cut, but keep a mapping so nothing from 655 is silently lost. |
| C-003 | V1 | 75 | Render-order pin by anchor sentences; V2's 13 file-order names break on any new block. |
| C-004 | V1 | 55 | V1's cumulative wording ("together with any earlier pull requests") placed V3's way, before the action (N1 text). |
| C-005 | V3 | 55 | "Partial or uncertain" covers both cases; all three default to Refs. |
| C-006 | V2 | 55 | I withdraw `--scope partial` (no setter); worker chooses, #799 forces Refs later. |
| C-007 | V3 | 85 | Widest set, but all nine GitHub keywords are needed (N1). |
| C-008 | V1 | 60 | "Name the file or command, never its value" needs no reporting channel. |
| C-009 | V1 | 55 | Two copies pinned equal by one test; three copies were too many (N6). |
| C-010 | V1 | 75 | Gate before commit, fail closed, never the issue's own command; add N5's `blocked` case. |
| C-011 | V3 | 60 | Evidence file on the existing `artifacts:` line (launched route only); `worker_done` half is #792's. |
| C-012 | V1 | 55 | Only way to meet seed line 40 now; owner may move it whole to #799. |
| C-013 | V3 | 80 | No printed cap; no cap is enforced in code today, so #799's loop must own it (N4). |
| C-014 | V3 | 65 | Preserve order, no count ceiling, widest hostile-input list. |
| C-015 | V1 | 65 | Fixed path from validated `<N>` leaves no path input; missing or empty means `blocked` (N3). |
| C-016 | V1 | 55 | After the level block keeps existing render tests valid; either position works. |
| C-017 | V1 | 75 | Cites the existing behavioural test; V2's grep test adds nothing (A2 conceded). |
| C-018 | V1 | 60 | File-ready detection design; add V2's pre-merge option to the new issue. |
| C-019 | V2 | 55 | Fewer flags: `--scope` withdrawn, cap dropped; the round flags hang on R2. |
| C-020 | V1 | 65 | Most cases, after removing T14, T16, T17 and adding T19. |
| C-021 | V3 | 60 | Documented route plus honest gap label beats a bare OUT. |
| C-022 | V3 | 60 | Skill sentence plus a test for it; V1 had no test for its skill sentence. |
| C-023 | V1 | 70 | One clause; section-04.md:293 says the hook alone does not close it. |
| C-024 | V3 | 70 | Release note that kept prompts do not get the new rules (`orca_worktree.py:893-905`). |
| C-025 | V3 | 60 | Also names #802 for secret scanning. |
| C-026 | V3 | 70 | Blocking approval; never mark the original criteria passed. |
| C-027 | V1 | 85 | Level-none rows cannot implement, so the gate there waits for #733 (A3 conceded). |
| C-028 | V2 | 70 | Adds the `src/superclaude` path-hygiene grep. |
| X-001 | V1 | 80 | Seed line 41 needs a gate rule; the `outcome` field already carries a failure. |
| X-002 | V1 | 55 | Meets seed line 40; confidence lowered by N2 and the open R2 ruling. |
| X-003 | V3 | 80 | Cap is unmeasured and unenforced (N4); no number in the prompt. |
| X-004 | V1 | 70 | No reporting channel needed; A3's artifacts-pointer fix still routes a secret report. |
| X-005 | V1 | 90 | V1 listed the golden edit; now avoided altogether by N6. |
| X-006 | V1 | 90 | A gate sentence that cannot fire should not ship (V2 agrees, A3 conceded). |
| X-007 | V1 | 85 | Existing test at `test_closeout_protocol.py:1269-1279` is the right pin. |
| X-008 | V1 | 85 | V1 read the prompt tests; V2 did not. |
| X-009 | V3 | 60 | No new slots is safer; V1's slots collided with `<K>` (N2). |
| X-010 | V3 | 85 | Rule before the action; V1 and V2 both conceded. |
| X-011 | V3 | 80 | No wrong citations. |
| X-012 | V1 | 90 | `:2013` is the validator; `:872-873` is a docstring. |
| X-013 | V1 | 55 | Wrong as written; T19 fixes it. Only V1 makes the claim. |
| X-014 | V1 | 70 | Force-push clause costs one phrase. |
| X-015 | V1 | 65 | Replaces the nine headings with a pinned order and mapping; V3 pins none. |
| X-016 | V2 | 55 | Only a pre-merge check prevents; V1's closeout flag only detects. Both belong in the new issue. |
| U-001 | V1 | 55 | Useful only if R2 keeps it in C9, with the N2/N4 fixes. |
| U-002 | V1 | 70 | Audit design ready to file. |
| U-003 | V2 | 55 | Withdrawn: no setter exists for `--scope partial`. |
| U-004 | V1 | 60 | One canonical line in the contract for #802. |
| U-005 | V1 | 80 | Blocks running issue-text commands (SEC-16) and fails closed. |
| U-006 | V1 | 65 | Keeps the PR-exists check; adds no-force push. |
| U-007 | V2 | 55 | Smallest diff is a valid fallback if R2 and the gate are refused. |
| U-008 | V2 | 75 | Pre-merge check option is the only prevention point. |
| U-009 | V2 | 70 | Raised A-004; now verified for Wave 0 (N7). |
| U-010 | V2 | 60 | `brief.build` debt note and T11 three-line guard are worth keeping. |
| U-011 | V3 | 75 | Honest evidence limits. |
| U-012 | V3 | 65 | Hostile-input list for #799. |
| U-013 | V3 | 75 | Audit acceptance cases for the new issue. |
| U-014 | V3 | 80 | "Not run is never a pass"; merged into N5 wording. |
| U-015 | V3 | 85 | Right idea; extend to nine keywords and commit messages (N1). |
| A-001 | V2 | 65 | V2 stated the opt-in-route limit; N1 confirms that route does close issues. |
| A-002 | V1 | 60 | Cumulative wording plus `remaining.md` gives the agent a source; default Refs covers gaps. |
| A-003 | V3 | 60 | Labels "read as data" as unverified resistance; N3 shows `remaining.md` is GitHub-derived too. |
| A-004 | V2 | 65 | Flagged it; N7 verifies Wave 0 passes the body through. |
| A-005 | V3 | 75 | Commit messages also close on merge into the default branch (N1). |
| A-006 | V3 | 60 | All state it; V3 states it most plainly. |
| A-007 | V3 | 70 | Scope cut needs a blocking owner ruling. |
| A-008 | V1 | 60 | V1's risk row already said the test cannot detect a Fixes-caused close. |
| A-009 | V2 | 65 | Brief edits deliver nothing until a caller exists; I now drop them. |
| A-010 | V3 | 60 | Turns the kept-prompt fact into a release note. |
