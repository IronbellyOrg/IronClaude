# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe)
- Convergence achieved: 100% after Round 2 (94.3% after Round 1: 33 of 35 points)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (V1 opus:architect, V2 sonnet:analyzer, V3 haiku:backend)
- Debate points: 35 (S-001 to S-004, C-001 to C-020, X-001 to X-006, and the promoted shared assumptions A-001, A-004, A-005, A-007, A-008)
- Omissions: none. Every advocate answered each of A-001, A-004, A-005, A-007 and A-008 in Round 1 (ACCEPT, REJECT or QUALIFY).
- Corrections made during the debate: S-001 of the diff analysis (Variant 1 had placeholders in Risks, Owner decisions needed and Assumptions) was stale; Variant 1's file was completed after the orchestrator's first read, and all three advocates confirmed it. S-001 is therefore scored "none".
- Process note: Round 2 advocate 2 was first started before advocate 1's rebuttal was complete (it held only placeholders). That run was stopped before it wrote anything, and advocate 2 was started again after advocate 1 finished, so the Round 2 order is sequential as the protocol requires.

## Round 1: Advocate Statements

The full statements are on disk, one file per advocate (each has a position summary, steelman of both opponents, strengths, weaknesses, concessions, answers on the shared assumptions and a position table for all 30 points):

- Variant 1 (opus:architect): `adversarial/adversarial/debate-round1-advocate-1.md`
- Variant 2 (sonnet:analyzer): `adversarial/adversarial/debate-round1-advocate-2.md`
- Variant 3 (haiku:backend): `adversarial/adversarial/debate-round1-advocate-3.md`

Main outcomes of Round 1:

- Fact checks by two advocates and the orchestrator: the GitHub default branch is `integration`; pull request 947 (closing issue 926) merged into `integration`; issue 926 is CLOSED and none of its comments carries a closeout marker; 13 of the last 40 merged pull requests carry a closing reference. So issues closed by their own merge are the normal case, and the design must record them.
- Variant 2 conceded its done-marker-only gate; Variant 1 conceded its added line in `closeout.md` (100-line pin), its cache and its `--precedent` flag; Variant 3 conceded that it cannot name issue 926, and later its agent-file edits.

## Round 2: Rebuttals

Sequential order: Variant 1, then Variant 2, then Variant 3.

- Variant 1: `adversarial/adversarial/debate-round2-advocate-1.md` (12 merged decisions)
- Variant 2: `adversarial/adversarial/debate-round2-advocate-2.md` (12 merged decisions, a measured scan cost, the session transcript as the record of Agent calls)
- Variant 3: `adversarial/adversarial/debate-round2-advocate-3.md` (accept, qualify or reject of Variant 1's 12 decisions, plus failure isolation, repeat safety and operational limits)

Main outcomes of Round 2:

- C-003 (eligibility proof) and C-010 (how to measure the saving) went from a three-way split to one merged rule each.
- All three drop: a cache, the `--precedent` flag, V1's skip of the Wave 2 validation worker, V3's combined flag-and-body worker and its three agent-file edits, V3's closeout-hosted Python parser, V3's verdict-file section, V3's 1000-file cap.
- All three adopt: V1's writer step (d2) that also covers already closed issues; V1's read-only derived entry for a named older issue with exactly one merged closing pull request; V3's key, conflict, read-back and `unavailable` rules; V3's author rule (association plus `perm_lookup`); V2's reader placement in the issue skill with a bash and `jq` writer; V2's line-budget fix for `closeout.md`.
- Open minority views kept for the merge to settle: kinds data file (V1 amended keeps it; V2 and V3 reject it); whether the standard-depth validation worker counts as part of the saving (V3's note on `refs/create.md:49-57`); whether to scan from `REGISTRY_EPOCH` with a `since` cursor (V3: not until the inclusion rule is verified).

## Scoring Matrix

Winner after Round 2. "merged" means the three advocates adopted a rule that takes parts of more than one variant (named in the merged-requirements file).

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 | none | 90% | All three variants are complete once V1 finished writing; the diff row was stale. |
| S-002 | V2 | 75% | Table with a REQ column maps one to one to tests (2 of 3 advocates). |
| S-003 | V1 | 90% | "Fails without the feature because" column makes REQ-1456007 checkable. |
| S-004 | V2 | 70% | Repo-relative paths survive worktree retirement. |
| C-001 | V1 | 75% | Step (d2) label matches its position; V2's "(c2)" does not. |
| C-002 | V1 | 95% | `cmd_issue` returns `already_closed` before any marker; only V1 records merge-closed issues in one run; V2 and V3 conceded. |
| C-003 | merged V1+V2+V3 | 90% | Proof (a) to (f) of the Round 2 rules plus V3's stale-marker guard. |
| C-004 | V2 | 95% | One marked comment, no cache; V1 dropped its cache. |
| C-005 | V3 | 90% | Complete scan or `unavailable`, never `none`; 30 s and 120 s limits; measured scan about 19 s. |
| C-006 | V1 | 95% | Derived read-only entry for a named older issue (926); V2 and V3 conceded. |
| C-007 | merged V2+V3 | 90% | `git ls-tree` regular-file mode on the base ref plus a check of the local path. |
| C-008 | V2 | 90% | Skip only the missing-flag worker; V1 and V3 conceded. |
| C-009 | V2 | 85% | Marked summary block replaced on a re-claim. |
| C-010 | merged | 90% | CI counter and route tests are not acceptance; acceptance is two real runs counted from the session's own Agent-call record. |
| C-011 | V2 | 95% | `closeout.md` is pinned at exactly 100 lines; merge text into an existing bullet. |
| C-012 | V2 | 80% | Mirror is a byte copy pinned by test; `make build-plugin`. |
| C-013 | V2 | 95% | No agent file edits; V3 withdrew its three. |
| C-014 | V2 | 65% | Free bounded `kind` slug plus read-time word scoring; V1 (amended) dissents and keeps a kinds file. |
| C-015 | V3 | 95% | Key (repo, issue, pr), `already_present`, `conflict`, read-back, no blind retry. |
| C-016 | merged V2+V1+V3 | 85% | V2 JSON, V1 `mode` and `area`, V3 full identity, 100-file cap with `files_truncated`, 48 KiB cap. |
| C-017 | V3 | 95% | Association then `perm_lookup`, as `scan_marker` does. |
| C-018 | V2 | 95% | Phrase only, no `--precedent` flag. |
| C-019 | V2 | 85% | 35.6 percent is a ceiling; the measured saving is exactly one fewer non-judge worker. |
| C-020 | V2 | 90% | Only V2 priced the workers a precedent can reach. |
| X-001 | V1 | 95% | Merge-closed issues are the normal case. |
| X-002 | V2 | 95% | No new line in `closeout.md`. |
| X-003 | V2 | 95% | Reader in the issue skill; writer stays bash plus `jq` (`PROVENANCE.md:75`). |
| X-004 | merged | 90% | See C-010. |
| X-005 | V1 | 95% | Named older issue works through the derived entry. |
| X-006 | merged V2+V3 | 90% | See C-007. |
| A-001 | QUALIFY | 90% | A second comment breaks no rule, but it is a new kind of write that must be declared in the closeout boundaries and put to the owner. |
| A-004 | QUALIFY | 85% | One entry per pull request; the reader unions valid entries of one issue, each file tagged by its PR; other merged PRs listed by number only. |
| A-005 | QUALIFY | 85% | Coverage depends on closeout runs; merge-closed issues are recorded and named older issues are derived. |
| A-007 | REJECT | 95% | Association alone is not enough; also `perm_lookup`. |
| A-008 | REJECT | 95% | Default branch is `integration`, not `master`. |

Tally of the 30 S, C and X points: V1 6, V2 14, V3 3, merged 6, none 1.

## Convergence Assessment

- Points resolved: 35 of 35 after Round 2 (33 of 35 after Round 1; C-003 and C-010 were split)
- Alignment: 100%
- Threshold: 75%
- Taxonomy coverage: L1 surface (S-001 to S-004, C-012, C-018 to C-020), L2 structural (C-004, C-006, C-008, C-013, C-014, C-016, X-003, X-004 and others) and L3 state mechanics (C-002, C-003, C-005, C-007, C-015, C-017, X-001, X-006 and others) all covered; no forced round needed.
- Status: CONVERGED on diff points; invariant gate (Round 2.5) result is recorded below.
- Unresolved points: none by score; minority view C-014 (kinds data file) is recorded for the merge.

## Round 2.5: Invariant Probe

Fault-finder result: `adversarial/adversarial/invariant-probe.md` (15 findings: 2 ADDRESSED, 13 UNADDRESSED; UNADDRESSED by severity HIGH 4, MEDIUM 9, LOW 0).

Gate result: CONVERGENCE BLOCKED BY INVARIANTS (4 HIGH-severity UNADDRESSED items: INV-004, INV-006, INV-013, INV-014). The diff-point agreement of 100% does not count while these stand. Depth `standard` has no Round 3, so the items are not debated again; the refactoring plan resolves each one as a merge-time requirement with source evidence the orchestrator checked itself (read-only):

- INV-004 (model words refused by `text_refused`): confirmed. `deny-names.txt` lists `claude`, `anthropic`, `opus`, `sonnet`, `haiku`, `fable`, `gpt`, `openai`, `gemini`, `llama`, `mistral`, matched as whole words after path tokens are stripped (`settle.sh` 226-235), and `SKILL.md` line 52 says the agent and the model are never named. So an entry summary can never hold a model name and matching must not depend on the summary.
- INV-006 (flag fill saves one spawn only if no validation worker replaces it): confirmed at `create.md` lines 49 to 54: a missing flag runs a chooser (`issue-worker-t2` at quick, `issue-worker-t1` at standard, `issue-worker-t1` with `/sc:analyze` at deep); only "all flags given" runs a validation (standard) or a variant debate (deep).
- INV-013 (REQ-1456004 as written is not met; the body appendix is one line in V2 and four lines in V1; no corpus replay exists): the criterion needs an owner amendment; the appendix and the acceptance pair are fixed in the merge.
- INV-014 (claim: the summary file does not exist after Wave 1): confirmed at `claim.md` line 69, the Wave 4 worker "always writes `<D>/issue-summary.md`", so a block written earlier would be overwritten; the result goes to `<D>/precedent.md`, is an input of the Wave 4 accuracy worker, and the marked block is appended after Wave 4.

Medium findings INV-001, INV-002, INV-005, INV-007, INV-009, INV-010, INV-011, INV-012 and INV-015 do not block convergence and are carried into the merged requirements as additions (warning list in the refactoring plan).
