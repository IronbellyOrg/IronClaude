# Invariant probe (Round 2.5), second review

Keys: P = `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md`; S = its `source.md`; R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`. Every cited line was Read for this probe.

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: `finalize` renames "the `pending` folder", but the router has two pending roots (`dataset/pending/`, `local/pending/`), and the transcript interval file always sits in `local/pending/`, even when every in-scope repository is public. The plan also names conflicting callers: P:48 says Task 6 and Task 8, P:95 says Task 6 does not finalize. Which roots move, and whether the interval file (an identifier input) moves with the snapshot, is undefined. That decides where Tasks 8, 9 and 11 find their inputs.
STATUS: UNADDRESSED (C-003 covers only the Task 11 input)
SEVERITY: MEDIUM
EVIDENCE: P:48 "renames the `pending` folder to the snapshot identifier (Task 6 and Task 8 call it)"; P:95 "This task builds records only; Task 8 ... finalizes the first snapshot"; P:109 "`.dev/estimation/local/pending/transcript-intervals.jsonl`"; P:23 IronClaude is PUBLIC.

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: Task 13 uses "the latest snapshot", but after Task 11 two snapshot folders exist, both named by a hash, and no output file holds a run timestamp. No stored field orders them. If Task 13 picks the first one, `baseline-arm0.md` and the proposal (which copies numbers from it and names one identifier) describe different snapshots.
STATUS: UNADDRESSED (C-010 covers Task 9, not the snapshot Task 13 picks)
SEVERITY: MEDIUM
EVIDENCE: P:181 "using the latest snapshot"; P:155 "the first snapshot is kept"; P:95 "no run timestamp in any output file"; P:196 "names the snapshot identifier it was built from".

ID: INV-003
CATEGORY: guard_conditions
ASSUMPTION: The population guard treats the Task 3 survey count and the Task 4 acquisition, taken hours later, as one moment. Neither stores its read time, and nothing re-runs the survey. If acquisition takes the claimed issues from the survey (the C-007 reading), the guard can never disagree, and an issue claimed and closed between the two tasks is silently rejected as unclaimed. If acquisition finds the claims itself, normal repository activity fails the live build of Task 6.
STATUS: UNADDRESSED (C-007 is about where "claimed" comes from, not the time gap)
SEVERITY: HIGH
EVIDENCE: P:60 survey counts `claim_issues_closed`; P:71 "For each in-scope repository ... acquire read-only: closed issues"; P:84 "differs from the `claim_issues_closed` count of the survey"; P:101 live run.

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: The scope rule says O-15 stays open, yet it fixes the population as every repository with a claim comment. The class key has no repository part, so the tables pool repositories. If Clay picks "IronClaude only" (the first option), every pooled figure changes, and no task gives a per-repository split that would show the effect.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:64 "those with at least one claim comment ... (owner decision O-15 stays open)"; R:643 O-15 "IronClaude only; others named by Clay", recommendation "none"; P:143 class key "issue type plus recorded complexity word".

ID: INV-005
CATEGORY: count_divergence
ASSUMPTION: The quantile rule is called "nearest-rank", but `floor((n-1)p)` is the "lower" rule. At p75 the two differ for n = 2, 3, 6, 7 and 10. For n=3 the formula picks the 2nd value (the median), while nearest-rank (`ceil(np)`) picks the 3rd (the maximum). These small n are the thin classes. `policy.json` stores the label, so a P1 reader that implements true nearest-rank will not reproduce the P0 tables. Both the label and the formula come from R:76. P:35 also lists p25/p50/p75 as fixed rules, but P:26 lists the range quantile as owned by Clay (O-6).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:35 "p25, p50 and p75 with nearest-rank computation"; P:143 "by the nearest-rank rule `element floor((n-1)p)`"; R:76 same; R:634 O-6 recommendation "none".

ID: INV-006
CATEGORY: collection_boundaries
ASSUMPTION: The registry covers one repository, but the plan expects a population that can span several repositories. A record from another repository has no registry, so either `subsystems` is null (S:65) or IronClaude's prefixes are applied to that repository's paths. Then P:160 and the dataset-wide test of P:159 either fail on that repository's paths or need an exemption the plan never gives. It is UNVERIFIED whether another repository has claims; transcript folders exist for <non-public repository> issue 5 and <non-public repository> issues 533 and 536.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:155 "a draft for the repository `IronbellyOrg/IronClaude`"; P:160 "every record of the new snapshot carries `subsystems`"; S:65 "or null with no registry"; P:112 "two repositories that share an issue number".

ID: INV-007
CATEGORY: interaction_effects
ASSUMPTION: The plan assumes Task 8 can be re-run. But the identifier has no code-version input, so a re-run after a QA failure or a code fix produces the same identifier, and `finalize` refuses a folder that already exists. The executor's revert does not clear that folder: it skips `.dev/` paths that are missing from `files=`, and it never deletes ignored paths, so `local/` stays as the first attempt left it. P:125 cannot be met on a retry without a deletion that no task authorizes. For the same reason, two different `dataset.jsonl` files can share one identifier.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:51 "refuses to overwrite an existing identifier folder"; P:95 identifier inputs; P:23 `local/` ignored; `/home/coder/.claude/skills/sc-implement-protocol/refs/retry.md:211` "every other `.dev/` path that is not named in the `files=` field"; retry.md:214 "never deleted".

ID: INV-008
CATEGORY: interaction_effects
ASSUMPTION: The files the tools create on the side, and this review's own writes under `.dev/reflect/`, do not make the scope check fail.
STATUS: ADDRESSED. `.pytest_cache/`, `.venv/` and `uv.lock` are ignored by git, so `--exclude-standard` hides them, and Task 1 ignores `local/`. At review time the `.claude` ignored list prints nothing, so its baseline starts empty. `.dev/reflect/` is an allowed prefix, and this review's folders exist before Task 1, so they fall inside the baseline.
SEVERITY: LOW
EVIDENCE: .gitignore:48 ".pytest_cache/"; .gitignore:56 ".venv/"; .gitignore:169 "uv.lock"; P:192 allows ".dev/reflect/".

ID: INV-009
CATEGORY: sufficiency_challenge
ASSUMPTION: The fix for C-002 extends the checks to every module that calls `gh`. As written these checks are text searches of named modules. They pass without checking anything when the calls go through a shared helper, or when the arguments are a split list (`["gh","api",path,"--method","GET"]`). `gh search issues` and `gh repo list` are not `gh api repos/...` calls, so the GET rule never reaches them. The fix works only if the test covers every `tools/*.py` by glob and checks the argument lists at runtime through the recorded-response harness.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:52 "every `gh api repos/...` call in the module"; P:75 "a test greps `acquire.py`"; P:22 exceptions.

ID: INV-010
CATEGORY: sufficiency_challenge
ASSUMPTION: The fix for C-004 saves the policy hash in Task 1 and compares it at build time. That stops every build after any later correction to `policy.json`, and no step re-freezes the policy (a new hash and a new snapshot, with the reason recorded). One correction is already forced: P:26 and P:40 put the Task 13 acceptance fields into the policy with illustrations, which conflicts with P:181 (C-005). Without a re-freeze rule the fix either blocks that correction or invites a quiet re-save of the hash, which removes the proof.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: P:37 three baseline files only; P:99 refuses only when the policy "is missing"; P:181 "no illustration chosen"; R:637 "none".

ID: INV-011
CATEGORY: sufficiency_challenge
ASSUMPTION: The fix for C-005 relaxes the acceptance line of Task 1. But the same requirement sits in a Constraint that binds every task: P:26 names "acceptance margin, confusion cap, minimum evaluable coverage", each "stored ... as an object that holds its illustration value". Correcting P:40 alone leaves P:26 forcing an invented value, which contradicts P:181 and R:625.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: P:26 "an object that holds its illustration value next to `"owner_value": true`"; P:40 "no owner value is null"; R:625 "No value is proposed where the sources proposed none".

ID: INV-012
CATEGORY: sufficiency_challenge
ASSUMPTION: The fix for C-006 accepts folder names of the form `issue-<N>-<words>`. If it is written as a prefix match, `issue-72` also matches `issue-721`, and the dataset spans every closed issue, so both numbers exist. The fix must keep the number boundary, as the branch rule already does (`issue-<N>-`). The P:112 tests have no folder with extra words and no prefix collision, so a wrong fix still passes. On this host, 18 of the 53 issue transcript folders have extra words (11 of them for issue 655).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:109 "a path component of `cwd` is `issue-<N>`" against "contains `issue-<N>-`"; P:112 test list; `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-655-pr-b-b1/` (directory).

ID: INV-013
CATEGORY: sufficiency_challenge
ASSUMPTION: The fix for X-001 plants a path that the classifier does not account for. The classifier lists every unmatched path by construction, so the test can fail only if it checks that, for each pull request, mapped plus ignored plus unmapped paths equal the acquired paths. Even with that check, a pull request flagged `files_truncated` passes FR-11 with paths that were never acquired, and the per-claim path shares leave those paths out.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:155 "lists unmatched paths as `unmapped:<top folder>`"; P:159 "a planted unmapped path makes it fail"; P:71 "gets the quality flag `files_truncated`"; P:161 "the share of paths that were mapped, ignored or unmapped".
