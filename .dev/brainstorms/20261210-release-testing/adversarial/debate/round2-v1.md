# Round 2: Variant 1 Advocate (rebuttal)

**Response to criticisms**

1. Staging check tests the wrong reference (V2 w12, V3 w1; X-008). Conceded. D2.2 must test staging against the chosen commit, as V3 Decision 4 does, so step 10 cannot fail after a merge.
2. `agent-worker` rows rest on an unverified path (V2 w9; X-001). Conceded. My UNVERIFIED list missed it, and V2 s3 cites that a claim runs stage commands only. The skill session runs and posts every agent row; claim stays optional for others.
3. Record trusts `authorAssociation` and never recomputes (V2 w10, V3 w2; X-004). Conceded. I keep D8.5's same-login limit, but add a live head read, a tree check and a recompute, and UNKNOWN on any read failure.
4. `issue-watch:trigger` on agent rows (V2 w11; C-015). Conceded. D3.6 was speculative ("if the label exists"); drop the label entirely.
5. Parent title carries `X.Y.Z` (V2 w13; X-009). Conceded in part: title uses `<sha7>`, and the version is a body field only when a bump exists.
6. A5 and A8 are narrow (V2 w14; U-002, U-003). Conceded in part: drop the concurrent-install half of A5; keep interrupted install as `yes`, and keep A8 as `no`. D4.4 already says both are first drafts.
7. The lock is narrower than claimed (V3 w8; A-009). Conceded. `promote.sh check` must also refuse on an open parent marker and on any existing `promote-*` branch before pushing.
8. Reruns read only the parent's list (V3 w9; C-012). Conceded in part: add the `parent-link` comment on the promotion PR. I still reject V3's local journal `created.tsv`; it is a second source of truth (D1.2).
9. Every rerun repeats 15 `every` rows after a docs-only fix (V3 w11; C-031). Conceded. Give the `every` rows a code-set glob (V3 s6) and keep my cap of 3 (D6.3) and V2's head-bound rows (CI green and tree check on the new head) always rerunning.
10. Full suite waivable (V3 w12; C-027). Not conceded: R6:152 shows 9 to 13 load-sensitive failures in 6.0.0 (cited in V1 Q1), and D5.4 binds a waiver to one commit with a reason. A never-waived load-sensitive row blocks releases with no exit (V2 w5 makes the same point against V3).
11. No script command for the poster (V3 w13; X-001). Conceded: moot after item 2; `file-tests.sh` gets a `result` subcommand that checks the `RESULT` line before posting.
12. Waivers pile up (V2 strength 12; U-010). Conceded: add V2's cap of 2 per candidate.

**Updated assessment of Variants 2 and 3**

1. V2's Section 0 and R13 are real wins and cheap; I take both. Its single-writer rule fixes a hole I left open.
2. V2 cannot be implemented as written: three internal contradictions (X-002, X-003, X-007) and a waiver rule that lifts 77.8 to 100.0 (X-011). Its 14 files and 4 scripts are over the ceiling and the hazards fit as notes in each install row.
3. V3 is right on X-008, X-012, the lock (A-009), and on closing the parent only at the tag (X-005); its own verdict word INCOMPLETE is a clear idea.
4. V3 is too heavy: 1,500 script lines, five flags, seven states, a local journal, an unkeyed digest that stops accidents only. I still vote against `--dry-run`, `--full`, `--extra` and the digest.
5. I now think V3's blocked-by on a failed row is feasible (see New evidence), and cheaper than my "never write any" rule.

**New evidence**

- Closeout's real size: `find` shows 13 files in `sc-closeout-protocol`: SKILL.md (127 lines), 3 refs, 3 files in `scripts/` (`settle.sh` 1338 lines, `branch-landed.sh` 237, `deny-names.txt` 12 data lines), 4 templates, LICENSE, PROVENANCE. So "3 scripts" counts a data file; V2's fourth script is a genuine breach with a written reason, V1 and V3 are inside.
- `gh issue edit --help` lists `--parent`, `--remove-parent`, `--add-sub-issue`, `--add-blocked-by`; `gh issue create --help` lists `--parent` and `--type`. So V1's repair line (`gh issue edit <S> --parent <P>`) and V3's `--add-blocked-by` use flags that exist in the installed `gh`. Help text proves the flag, not the server behaviour, so the scratch rehearsal (P6) is still needed.

**Revised votes**

| Point | Round 1 vote | Round 2 vote | Why (max 20 words) |
|---|---|---|---|
| C-002 | V1 | MERGE(V1 model-run rows, V2 hazard notes in each install row) | No fourth script; the three known hazards go into the row's Test plan so each run avoids them. |
| C-004 | V1 | MERGE(V1 `promote-<sha7>` bookmark name, V3 titles keyed by parent issue number) | A title tied to the parent issue stays stable; the bookmark name only needs the sha. |
| C-006 | MERGE(V1 post-merge checks, V3 pre-checks) | MERGE(V3 pre-checks: fork remote, merge-commit setting, sha on daily, `Tests` green on sha; V1 post-merge `M^1`, `M^2`, no `M^3`, tree checks) | Pre-checks stop a bad merge; post-merge checks prove the one that happened. |
| C-007 | MERGE(V1 zero approvals, V2 script reads checks) | V2 | Zero approvals with `Tests` advisory and the script reading results; a required check is unverified on the free plan. |
| C-010 | V1 | MERGE(V1 close old open sub-issues as not planned, V3 close parent only after flow-back merged) | Closing the parent early drops the one candidate guard; the flow-back must land first. |
| C-011 | V2 | MERGE(V1 read-back and `gh issue edit --parent` repair, V2 `orphan` print) | `gh issue edit --help` lists `--parent`, so V1's repair line is real; V2's printed token makes failures visible. |
| C-012 | MERGE(V1 parent list, V3 PR marker comment) | MERGE(V1 parent list read, V2 row marker, V3 `parent-link` comment on promotion PR) | Three reads cover search lag without a local journal. |
| C-014 | V1 | MERGE(V1 no links between rows, V3 failed row blocked-by its bug) | `--add-blocked-by` exists in `gh issue edit --help`; a failed row stays unclaimable until its fix merges. |
| C-016 | V1 | MERGE(V1 title marker, unassigned, open human rows in result block; V3 states same-login limit) | V3 is honest that nothing stops the shared login claiming; V2's pasted evidence is a small addition. |
| C-017 | MERGE(V2 one poster, V1 optional claim) | V2 | The claim path is unverified (`WORKER-CONTRACT.md:431`); one poster, the skill session, is auditable. |
| C-018 | V1 | MERGE(V1 family layout at 27 rows, V2 R13 added) | R13 scans what the skill posts; A5 loses its concurrent half so the count stays near 27. |
| C-025 | V1 | MERGE(V1 three-part rule with blocking parts first, V3 INCOMPLETE as its own verdict word) | A missing required row is not a failed row; a third word says which, and both still block. |
| C-029 | V1 | MERGE(V1 first-line RESULT line, V3 `criteria n/N` equals checkbox count and `exit` for script rows) | The form check stops a half-done row passing; cheap in the `result` subcommand. |
| C-031 | V1 | MERGE(V3 glob rule with a code set for `every` rows, V1 cap of 3 rounds, V2 head-bound rows always rerun) | A docs-only fix should not rerun the full suite; the loop still needs a stop and CI on the new head. |
| C-037 | V1 | MERGE(V3 `check` reads live head itself, V2 UNKNOWN on read failure, V1 one-line exit code contract) | `release` cannot pass a wrong head and a failed read never counts as ok. |
| C-038 | MERGE(V1 author check, V2 recompute) | MERGE(V2 author equals parent author, live head, tree and recompute) | Recompute from the row comments closes the gap V1 left; a digest only catches accidents. |
| C-039 | MERGE(V1 parent open until tag, V2 429 after rehearsal) | MERGE(V1 parent open until tag, V2 429 closes after one scratch rehearsal) | The one candidate guard holds until `release`; 429 should not close on an untried skill. |
| C-040 | V1 | MERGE(V1 list of files brief 4 must edit, V2 C tests the tag URL and may read the record) | Brief 4 needs the exact file list; reading the record lets C skip scenarios already run. |
| S-001 | MERGE(V2 data-limit paragraph only) | MERGE(V2 data-limit paragraph only) | Unchanged; one paragraph saying weights and 90 are judgment. |
| S-005 | V1 | MERGE(V1 ids and `blocks` values, V2 why column in the spec only) | Traceability for each row is the brief's rule; keep it out of the parsed catalogue. |
| X-003 | V1 | MERGE(V3 glob rule with code set, V1 cap of 3, V2 head-bound rows always rerun) | Same as C-031: V3 has no cap, V2 miscounts its list, my rule reran too much. |
| X-004 | MERGE(V1 one-line contract, V2 recompute) | MERGE(V3 reads live head, V2 author, tree and recompute with UNKNOWN on failure, V1 one-line exit contract) | One command, no head argument, fails closed. |
| X-005 | MERGE(V1 parent rule, V2 429 rehearsal) | MERGE(V1 parent closed at tag by `release`, V2 429 closes after a scratch rehearsal) | V3 closing at go lifts its own guard (X-005); V3's own concession 3 agrees. |
| X-006 | V1 | MERGE(V1 no links between rows, V3 failed row blocked-by its bug) | Same as C-014; the flag exists and E-BLOCKED already stops a claim (`refs/claim.md:46` as cited in D3.5). |
| X-010 | V1 | MERGE(V1 12 files and 3 scripts, V2 hazard list as notes, V3 model-run install rows) | Closeout has 13 files with a data file under `scripts/`; V2's fourth script is a real breach. |
| C-015 | V2 | V2 | Changed vote earlier in Round 1; now also concede V1's D3.6 label rule is dropped. |
