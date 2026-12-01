# Invariant probe (Round 2.5): raw findings

Keys: P = `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md`; S = `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md`; R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`; C = `consensus-after-round2.md` (this folder). Checked 2026-11-29: HEAD = `origin/integration` = merge base = `44e87731900b`.

## Sufficiency challenges (one or more per Blocking fix)

ID: INV-001
CATEGORY: sufficiency_challenge
ASSUMPTION: C-001's fix (save the untracked list in Task 1, compare in Task 14) alone makes the P:189 scope check correct. Three falsifiers: (a) `git diff --name-only origin/integration` is a two-dot diff against a moving ref; remote-tracking refs are shared by every worktree of the clone, so any `git fetch` between Task 1 and Task 14 adds every upstream `src/` or `docs/` change to the list (false FAIL); (b) an untracked list cannot see a modified tracked file, so reflect's Wave 5 write to a tracked `docs/memory/reflect/deviation-patterns-{slug}.md` still fails P:189, which refutes the Round 2 claim that the baseline also covers C-018 (graded Note on that premise); (c) `.claude/` is gitignored, so the check's `.claude/` prong can never fire.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: P:189 "`git diff --name-only` against `origin/integration`"; CLAUDE.md:73 "`git fetch origin && git log HEAD..origin/integration`"; C:9 "save the pre-existing untracked list in Task 1"; round2-advocate-2.md:20 "A baseline of pre-existing changes ... also covers this case"; `~/.claude/skills/sc-reflect-protocol/SKILL.md:582` "Write docs/memory/reflect/deviation-patterns-{slug}.md ... (tracked file"; `git ls-files docs/memory/reflect` lists 19 tracked files, including `deviation-patterns-IronClaude.md`; .gitignore:127 ".claude/*".

ID: INV-002
CATEGORY: sufficiency_challenge
ASSUMPTION: C-002's fix (a rebuild-twice, byte-identical test for the table) makes FR-9 hold. Falsifier: active-hour rows come from a live scan of `~/.claude/projects` that is neither stored under `raw/` nor hashed, and Claude Code deletes transcripts after `cleanupPeriodDays`. A fixture test passes twice in a row, but rebuilding the approved snapshot after retention runs gives different (null) active hours. C-011 (graded Medium) is therefore a precondition of a Blocking fix.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: R:540 "from the same stored query text, raw JSON and policies"; P:91 hash inputs are policy and source hashes; P:104 "scans `~/.claude/projects/*/*.jsonl`"; `src/superclaude/skills/ccsession-tag/README.md:240-241` "deletes a conversation ... last changed more than `cleanupPeriodDays` days ago. The default is 30"; C:19.

ID: INV-003
CATEGORY: sufficiency_challenge
ASSUMPTION: a proposal version line plus a recording place (C-003) lets the approval name what Clay approved. Falsifier: the approval names the snapshot identifier, which does not change when the files under it change (INV-010), and no task forbids editing `proposal.md` after approval without a new version. "Snapshot X, proposal v1" can then match two different tables.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: R:615 "the approval names the snapshot and the proposal version"; P:91 identifier from "the policy hash joined with the source hashes"; P:188 "names the snapshot identifier it was built from".

ID: INV-004
CATEGORY: sufficiency_challenge
ASSUMPTION: acquiring first commits and wiring watcher, worker and transcript events (C-004) lets Task 5 set the earliest-event start. Falsifier: tasks run in document order (A-003 ACCEPT); Task 5 fixes `start_at` before Task 7 builds transcripts, and Task 8 only clips intervals to the existing start, so "the first transcript event ... planning included" can never become the start. A transcript start would also move the window Task 8 clips to. The fix must move start resolution after Task 7 and recompute `elapsed_hours` and `pre-claim`.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: R:159; P:80 (Task 5 sets the start); P:102 Task 7 "Depends on: Task 2" and runs after Task 5; P:115 "between the record's start and end"; C:33.

ID: INV-005
CATEGORY: sufficiency_challenge
ASSUMPTION: moving P:38's check to Task 6 makes "the policy is demonstrably fixed before any record is computed" checkable. Falsifier: the manifest records whatever `policy.json` holds at build time; no task saves the Task 1 hash, so an edit between Task 1 and the Task 6 or Task 8 build (for example the C-012 marker) passes. A hash present is not proof of order.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:38; P:91 "The manifest lists the policy SHA-256"; P:115 "extend ... `build_dataset.py`"; R:537 "before any active time is computed".

ID: INV-006
CATEGORY: sufficiency_challenge
ASSUMPTION: removing "n under 10" from P:163 and P:177 (C-006) removes the chosen floor. Falsifier: P:160 ("every thin class") and P:184 ("thin classes") still need a floor, and with the floor unset every class is thin. Unless "thin" is defined per illustrative floor 5, 10 and 15 (as P:137 does) in all four places, either every class is listed or the reviewer cannot check the list.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:160; P:184; P:137; R:165 "While the floor is unset, every class is thin."

ID: INV-007
CATEGORY: sufficiency_challenge
ASSUMPTION: copying the gap rule and thresholds into the manifest header (C-016) satisfies FR-6. Falsifier: Task 6 writes the header and Task 8 later adds active hours; no acceptance line checks that each record's `idle_seconds` set equals the header list, so a header from one policy state and records from another both pass.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: R:537; P:119 "carry `active_hours_by_threshold` with the three policy thresholds"; S:65 "`active_hours_by_threshold` (list of `idle_seconds` ...)".

ID: INV-008
CATEGORY: sufficiency_challenge
ASSUMPTION: rewording Constraint P:22 to admit `gh repo list IronbellyOrg` and `gh api graphql` (C-017) settles the constraint. Falsifier: the only repository-argument grep covers `visibility.py`; `survey.py` and `acquire.py` get none, and P:71's write grep misses GraphQL `mutation` and REST calls without `--method GET`, which this repository's own client says default to POST. The amended constraint stays unchecked where the calls are; C-013 (Medium) is its precondition.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:22; P:48; P:71; `src/superclaude/cli/issue_watch/github.py:155-156` "gh defaults to POST once parameters are added".

ID: INV-009
CATEGORY: sufficiency_challenge
ASSUMPTION: filling `subsystems` and adding the FR-11 dataset-wide test (X-001) gives correct `complex` and `not-complex` rows. Falsifier: the structural rule also needs "a security or data-migration flag", and no task defines or acquires one (Task 4 takes "type and labels" with no flag mapping). The rows Task 14 copies to Clay are then entry-count-only while labelled as the structural rule.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:148 "complex when two or more entries or a security or data-migration flag"; P:67 "type and labels"; R:316.

## Other categories

ID: INV-010
CATEGORY: state_variables
ASSUMPTION: the snapshot identifier names one immutable set of files from Task 6 to Task 14. It hashes only the policy and the raw sources, while Task 8 adds active hours to the records, Task 11 re-runs `table.py` into the same folder, and X-001's fix re-runs the build to fill `subsystems` from a registry whose hash is not an input. One identifier names at least three different `dataset.jsonl` or `table.json` contents; each rebuild-twice test still passes because both runs see the same state.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: P:91; S:67 "snapshot id = first 12 hex characters of the SHA-256 of the manifest's policy and source hashes"; P:119; P:154; R:173 "Published snapshots are immutable".

ID: INV-011
CATEGORY: guard_conditions
ASSUMPTION: the in-scope population is non-empty. P:60 makes scope depend only on the claim-marker search returning at least one hit. If the search misses the HTML-comment marker (C-008; recall UNVERIFIED), IronClaude drops out of scope and every later acceptance line passes vacuously: included plus excluded is 0 = 0, the per-claim table "covers every completed claim" of none, and Task 12's recount only lists mismatches against E-3's 87. No check fails on an empty or unexpectedly small population.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:60; P:84; P:152; P:165; R:82 "87 issues carry a claim comment"; C:16.

ID: INV-012
CATEGORY: collection_boundaries
ASSUMPTION: `~/.claude/projects/*/*.jsonl` reaches every session's events. Subagent transcripts sit one level deeper, in `<project>/<session>/subagents/agent-*.jsonl`; at reading time this worktree's project folder held 1 top-level transcript and 25 subagent transcripts. While a subagent works the main session shows gaps above T, so union active hours are undercounted, summed agent-hours omit all subagent time, and coverage can still read `complete`.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: P:104; P:115 "Coverage is `complete` only when attributed sessions span the start-to-end window"; Glob of `~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-721/` returned `d14b79b3-111c-4aa4-b7d4-28795931fdaa.jsonl` and 25 files under `d14b79b3-111c-4aa4-b7d4-28795931fdaa/subagents/`.

ID: INV-013
CATEGORY: collection_boundaries
ASSUMPTION: paginating `pulls/<n>/files` yields the full file list. GitHub caps that endpoint at 3000 files, and pagination then ends normally, so a page-link check sees no truncation. The largest linked pull request already has 2831 files. Detection needs a compare against the pull request's changed-file count, which the plan does not name; the only test is 250 files.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:67; P:70 "a pull request with 250 files yields all 250 paths"; R:98 "the largest pull request has 2831 files"; https://docs.github.com/en/rest/pulls/pulls "Responses include a maximum of 3000 files" (read 2026-11-29).

ID: INV-014
CATEGORY: interaction_effects
ASSUMPTION: the C-012 fix (mark the clock end as owner value O-2) stays local to Task 1. P:36 says owner values the plan does not choose appear as nulls with `"owner_value": true`. Read literally, the fix nulls the clock-end rule Task 5 needs for `end_at` and `end_kind`, and the same reading nulls the O-1 thresholds Tasks 8 and 10 iterate over. The plan never says that illustration values stay beside the marker.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:36 "holds no null except the owner values that the plan does not choose, which are present as explicit `"owner_value": true` markers"; P:33 "labelled "illustration, owner value O-1""; P:80; P:115; C:20.

ID: INV-015
CATEGORY: count_divergence
ASSUMPTION: the floor of 10 (C-006) is the only owner value an acceptance line hard-codes. P:67 fixes a retry bound of three and P:70 makes it an acceptance line, while O-18 gives the retry bound to Clay and P:25 says no Clay value is chosen. The consensus graded this pattern Blocking for C-006 and is silent here; the value changes no figure Clay sees, so Medium.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:67 "a plan default of three attempts, labelled owner decision O-18"; P:70 "a retry bound of three is enforced"; R:646 "with which retry bound for acquisition"; P:25.

ID: INV-016
CATEGORY: count_divergence
ASSUMPTION: the counts the plan and consensus state match their sources. Checked: 14 tasks (P:31 to P:190); O-1 to O-21 (R:629 to R:649) plus the two decisions S:227 to S:230 adds (DD-3 confirmation, shadow-record location), as P:184 says; 300, 900 and 1800 seconds equal R:629's 5, 15 and 30 minutes; consensus tally 9 + 9 + 1 + 8 = 27 (S-002's Note counted as form-only); round 1 agreement of 20 of 27 matches the seven grade-class splits (C-014 to C-019, A-001) in the round 1 tables; the cards' cites P:38, P:163, P:177, P:189, S:202, S:203, R:537, R:540, R:542 and R:615 point at the quoted text.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: P:184 "O-1 to O-21 ... and the two added by section 10 of ./source.md"; S:227 "This design adds two"; R:629 "the research example is 5, 15 and 30 minutes"; C:35.
