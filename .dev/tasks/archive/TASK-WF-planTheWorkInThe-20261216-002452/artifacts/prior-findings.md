review: 2 of 3

```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
verdict: FAIL
confidence_calibrated: 0.805          # mean of the two blind-calibrated Tier 2 cards (0.80, 0.81); Tier 1 card 0.78
citations_total: 179                  # 60 report citations + 119 inferred-requirement rows
citations_revalidated: 179
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread   # chosen over the sampled policy for more than 20 citations (stricter); every citation re-read
coverage_degraded: parsed-sparse
finding_counts: {blocking: 1, label_high: 1, medium: 7, note: 10}
```

# Reflect review (pre-execution): rebuild and republish the Iteration 4 handoff

**Verdict: FAIL.** The plan repairs every finding of the first review (Revision 1 of its source), but one acceptance check cannot pass on a correct rebuild (D-M1, Blocking). Seven Medium findings and ten Notes remain. Merged by an adversarial debate of two heterogeneous reviewer cards (convergence 1.0); every citation below was re-read by the evidence validator.

Path conventions: `plan:N` is line N of `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md`; `source.md:N` is line N of the package's `source.md`; `scripts/...`, `plan/...`, `xlink/...`, `templates/...`, `apply-log.md` and `open-issues-raw.json` are in the IronFlow planning folder `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/`; `.dev/iterations/iteration-4/...` is the published handoff in this IronClaude worktree.

Coverage (UC-1): Pass 1 found no labelled requirement ids; Pass 2 inferred 119 quote-pinned requirements. The containment matcher maps 95 of 119 to a task (`coverage_pct_union` 0.7983); of the 24 unmatched rows, 19 are carried by the plan's Constraints block or by a task in other words and 5 are about the package itself (`t1-card.md` section 1). One requirement-bearing sentence the matrix missed (the supervision sentence, `source.md:9`) is D-M16.

## Inferred requirements (Pass 2)

Pass 1 (regex ids) found none, so every row below is inferred (Pass 2, requirements-analyst). Match result is the deterministic containment matcher (content words, threshold 0.6, one of the 15 Task sections). Full matrix: `artifacts/coverage-matrix.jsonl`.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Plan the work in the brief /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/william-handoff-rebuild.md (read it in full; it names every input, step and rule). | source.md:1 | none (best Task 15, 0.3913) |
| INF-002 | rebuild the Iteration 4 handoff after William's stories moved to Clay and Ryan, then publish it by pull request | source.md:1 | containment Task 15 (0.8571) |
| INF-003 | All edits to scripts and plan files are in the IronFlow planning folder /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/ | source.md:1 | none (best Task 12, 0.4286) |
| INF-004 | absolute paths | source.md:1 | none (best Task 1, 0.5) |
| INF-005 | run its scripts from that folder | source.md:1 | containment Task 1 (1.0) |
| INF-006 | never rewrite history files | source.md:1 | containment Task 10 (0.75) |
| INF-007 | append dated entries to PROCESS.md and apply-log.md | source.md:1 | containment Task 14 (1.0) |
| INF-008 | The publish step runs in the IronClaude worktree /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild on a branch from origin/integration | source.md:1 | containment Task 15 (0.6) |
| INF-009 | copying the rebuilt .dev/iterations/iteration-4/ the way PR 1221 and its repair PR did (see handoff-pr-body.md and handoff-fix-pr-body.md in the planning folder) | source.md:1 | containment Task 15 (0.7647) |
| INF-010 | the plan must compare the rebuilt output with the currently published files and keep those repairs, using scripts/check-handoff-regressions.py | source.md:1 | containment Task 12 (0.8) |
| INF-011 | the plan must decide from how split4.sh and mapinputs.sh model iteration membership whether they leave the Iteration 4 handoff | source.md:1 | containment Task 4 (0.7692) |
| INF-012 | record exactly what was done and why | source.md:1 | containment Task 12 (1.0) |
| INF-013 | the independent review of the rebuilt files needs a fresh reviewer that has not seen the builder's notes, up to two rounds | source.md:1 | containment Task 13 (0.7692) |
| INF-014 | the final result file william-removal/result-handoff-rebuild.md is created as a stub first | source.md:1 | containment Task 13 (0.9091) |
| INF-015 | no GitHub issue, assignee, label, board or ClickUp write | source.md:1 | containment Task 15 (1.0) |
| INF-016 | never merge | source.md:1 | containment Task 15 (1.0) |
| INF-017 | Write no size number as a limit anywhere | source.md:1 | none (best Task 3, 0.4) |
| INF-018 | use no em dashes | source.md:1 | none (best Task 14, 0.3333) |
| INF-019 | rebuild and republish the Iteration 4 handoff files after William's work moved (workflow, then implement) | source.md:7 | containment Task 15 (0.8462) |
| INF-020 | rebuild the handoff files so they no longer name William, then publish them by pull request | source.md:9 | containment Task 15 (0.7273) |
| INF-021 | read them from the live state, do not redo the writes | source.md:11 | none (best Task 3, 0.5) |
| INF-022 | Coder #583 is closed; left alone | source.md:12 | containment Task 3 (0.6) |
| INF-023 | IronClaude #825 and #1163 are closed and stay in history. | source.md:12 | containment Task 3 (0.6667) |
| INF-024 | Decide from how the scripts model iteration membership whether they leave the Iteration 4 handoff | source.md:13 | containment Task 4 (0.7) |
| INF-025 | report exactly what you did and why | source.md:13 | none (best Task 13, 0.3333) |
| INF-026 | read section 4.1, 4.2 and step 5 of section 5 | source.md:14 | containment Task 1 (0.8571) |
| INF-027 | What to do (planning folder `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/`) | source.md:16 | none (best Task 11, 0.3) |
| INF-028 | Add one row per William story (the 24 of epic E4, closed ones included so counts stay whole) to `plan/person-overrides.tsv` as "owner ruling 15 Dec 2026" with the new owner from `reassign-rows.tsv` | source.md:17 | containment Task 2 (0.8077) |
| INF-029 | add the two Coder stories (Clay to Ryan) | source.md:17 | containment Task 2 (1.0) |
| INF-030 | Change `plan/theme-owner.tsv` rows 6 and 9 from William to Clay. | source.md:17 | containment Task 2 (1.0) |
| INF-031 | Make `scripts/split4.sh` stop giving William a share (its `WILLIAM_SHARE` light-work rule and the William name table) | source.md:18 | containment Task 5 (0.7692) |
| INF-032 | update the William checks in `scripts/check-workmap.py` (15 mentions) | source.md:18 | containment Task 7 (1.0) |
| INF-033 | the single William mentions in `scripts/epic-files4.py`, `scripts/by-owner-table.py` and `scripts/work-map.sh` | source.md:18 | containment Task 9 (0.9167) |
| INF-034 | Edit, do not just run. | source.md:18 | containment Task 5 (0.6667) |
| INF-035 | Re-run in the 6 Dec order: `split4.sh`, `mapinputs.sh`, `apply-xlink.sh`, `work-map.sh`, `overview.sh`, `epic-files4.py`, `by-owner-table.py`, then `check-workmap.py` | source.md:19 | containment Task 11 (0.95) |
| INF-036 | until it prints ALL PASS (its check 12 is known to fail on the first run and pass on the second) | source.md:19 | containment Task 12 (1.0) |
| INF-037 | Delete the six William rows of `plan/assignee-exceptions.tsv` (each says to delete once GitHub shows the planned owner). | source.md:19 | containment Task 12 (0.7857) |
| INF-038 | Append a dated entry to `PROCESS.md` and `apply-log.md` | source.md:19 | containment Task 14 (1.0) |
| INF-039 | never rewrite history files | source.md:19 | containment Task 10 (0.75) |
| INF-040 | Expected: no epic E4 and no `E4*` feature files; William 0. | source.md:19 | containment Task 12 (0.7143) |
| INF-041 | State the real counts you get (the plan expected Clay 78, Ryan 51 before the Iteration 5 and Coder moves) and why any differ. | source.md:19 | none (best Task 12, 0.5882) |
| INF-042 | An independent review of the rebuilt files: a fresh reviewer who has not seen your notes | source.md:20 | containment Task 13 (0.7778) |
| INF-043 | checks the counts | source.md:20 | containment Task 1 (1.0) |
| INF-044 | the lane row E2-L13 | source.md:20 | containment Task 12 (1.0) |
| INF-045 | that no story lost its owner | source.md:20 | containment Task 13 (1.0) |
| INF-046 | that a search of the new handoff finds William only in one deliberate history sentence | source.md:20 | containment Task 12 (0.7778) |
| INF-047 | Two rounds were needed for Leandro; allow it. | source.md:20 | containment Task 13 (0.6) |
| INF-048 | Publish: in the IronClaude worktree you were launched in (branch from `origin/integration`) | source.md:21 | containment Task 15 (0.75) |
| INF-049 | copy the rebuilt `.dev/iterations/iteration-4/` handoff in the way the 6 and 7 Dec publish did (pull request 1221 and its repair are the precedent) | source.md:21 | containment Task 15 (0.7647) |
| INF-050 | run `make` checks the repo needs for `.dev` content if any | source.md:21 | containment Task 15 (0.8571) |
| INF-051 | commit, push, and open the pull request with `/sc:pr-submit --monitor 3 --head <branch> --base integration` | source.md:21 | containment Task 15 (1.0) |
| INF-052 | (repo `IronbellyOrg/IronClaude` only) | source.md:21 | containment Task 15 (1.0) |
| INF-053 | Never merge; a person merges. | source.md:21 | none (best Task 15, 0.5) |
| INF-054 | Task file for the work: `/sc:workflow ... --depth standard --handoff none` | source.md:24 | none (best Task 9, 0.5556) |
| INF-055 | read its review, then `/sc:implement` | source.md:24 | containment Task 15 (0.75) |
| INF-056 | Stub-first result file | source.md:24 | containment Task 13 (1.0) |
| INF-057 | plain English | source.md:24 | containment Task 14 (1.0) |
| INF-058 | no em dashes | source.md:24 | none (best Task 14, 0.5) |
| INF-059 | no size number as a limit anywhere | source.md:24 | none (best Task 1, 0.25) |
| INF-060 | You write no GitHub issue, assignee, label or board field, and nothing in ClickUp. | source.md:25 | containment Task 15 (0.9) |
| INF-061 | Result file (stub first): `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/william-removal/result-handoff-rebuild.md` | source.md:26 | none (best Task 1, 0.5) |
| INF-062 | what changed per file | source.md:26 | containment Task 1 (1.0) |
| INF-063 | the counts before and after | source.md:26 | containment Task 1 (1.0) |
| INF-064 | the check output | source.md:26 | containment Task 1 (1.0) |
| INF-065 | the review rounds | source.md:26 | containment Task 1 (1.0) |
| INF-066 | the pull request link | source.md:26 | containment Task 15 (1.0) |
| INF-067 | what you could not verify | source.md:26 | none (best Task 1, 0.5) |
| INF-068 | Revision 1: findings of the first plan review that the new plan must fix | source.md:29 | containment Task 13 (0.75) |
| INF-069 | The new plan must repair every blocking finding in its tasks and acceptance checks | source.md:31 | containment Task 13 (0.875) |
| INF-070 | must not repeat the wrong statements quoted here | source.md:31 | none (best Task 12, 0.5) |
| INF-071 | File paths without a prefix are in the IronFlow planning folder. | source.md:31 | containment Task 15 (0.7143) |
| INF-072 | closed stories are KEPT in the plan | source.md:33 | containment Task 7 (1.0) |
| INF-073 | a closed story keeps its closing assignee, as the William plan says | source.md:33 | containment Task 7 (1.0) |
| INF-074 | check 2 of `scripts/check-workmap.py` must accept a story that is CLOSED | source.md:33 | containment Task 1 (0.875) |
| INF-075 | check 11 must accept the swill-ib closing assignee of a CLOSED issue | source.md:33 | containment Task 7 (0.7778) |
| INF-076 | A story the login cannot read at all (the two GFxAI keys 95079 and 95080 answer "Could not resolve") is reported as not verifiable and does not fail the check, with a note naming it. | source.md:33 | containment Task 7 (0.7647) |
| INF-077 | Blocking findings to fix: | source.md:35 | containment Task 13 (1.0) |
| INF-078 | Check 2 (`scripts/check-workmap.py` lines 60 to 83) fails every story whose GitHub state is not OPEN: 34 of 208 today | source.md:37 | containment Task 7 (0.8125) |
| INF-079 | A task must change check 2 as decided above. | source.md:37 | containment Task 2 (0.6667) |
| INF-080 | The script prints "ALL CHECKS PASS" (not "ALL PASS"). | source.md:37 | containment Task 7 (0.75) |
| INF-081 | Other checks that need care: check 5 (see INV-005 below), check 11, check 12 (fails on the first run, passes on the second). | source.md:37 | none (best Task 12, 0.5294) |
| INF-082 | A task changes the assertion to the number of distinct owners in `stories.json` and the message to match | source.md:38 | containment Task 8 (0.8) |
| INF-083 | keeping every other required-phrase check | source.md:38 | containment Task 8 (0.8) |
| INF-084 | `open-issues-raw.json` holds swill-ib in two author fields (lines 10955 and 10989) that must stay unchanged | source.md:39 | containment Task 3 (0.9333) |
| INF-085 | a whole-file `grep -c swill-ib` can never print 0 | source.md:39 | containment Task 7 (0.6667) |
| INF-086 | Closed #672, #825 and #1163 are still swill-ib on GitHub and stay so. | source.md:39 | containment Task 3 (0.8889) |
| INF-087 | the assignee refresh touches only issues that are OPEN on GitHub today | source.md:39 | containment Task 3 (0.7143) |
| INF-088 | the zero check is a `jq` test over `.assignees[].login` of entries whose live state is OPEN | source.md:39 | containment Task 3 (0.8) |
| INF-089 | entries of closed issues are left untouched and listed in the result file | source.md:39 | containment Task 3 (0.875) |
| INF-090 | `william-removal/reassign-rows.tsv` has 23 rows (18 clayphi, 5 ironbelly), not 22. | source.md:40 | containment Task 2 (0.9091) |
| INF-091 | Rows 376 and 1261 are not among the 24 William plan stories (#376 is already Clay's in `plan/SPLIT-ALL.tsv`; #1261 is not a plan story). | source.md:40 | containment Task 2 (1.0) |
| INF-092 | #313, #825 and #1163 are among the 24 but not in the file. | source.md:40 | containment Task 2 (1.0) |
| INF-093 | The agreement check says exactly this. | source.md:40 | containment Task 7 (0.75) |
| INF-094 | The Clay keys of the 24 are 18 (313, 465, 603, 618, 825, 869, 920, 939, 955, 971, 973, 993, 994, 995, 1082, 1141, 1157, 1215). | source.md:41 | containment Task 2 (1.0) |
| INF-095 | After the five Iteration 5 moves (869, 971, 993, 994, 995) 13 stay in Iteration 4, one of them closed (#825). | source.md:41 | containment Task 2 (0.7059) |
| INF-096 | Any loop over them uses 18 and 13, never 17. | source.md:41 | none (best Task 11, 0.5714) |
| INF-097 | After the planned edit `scripts/split4.sh` still names swill-ib in the ignored-assignee filter (line 25) and William in comments (lines 27 and 31). | source.md:42 | containment Task 5 (0.7) |
| INF-098 | The acceptance check names the exact allowed hits instead of "only the header sentence". | source.md:42 | containment Task 7 (0.6667) |
| INF-099 | `scripts/check-workmap.py` check 10 must still reject William by name. | source.md:43 | containment Task 7 (0.8889) |
| INF-100 | The acceptance check names its allowed hits (check 10's line, the new handoff-text check and its message, one comment). | source.md:43 | containment Task 7 (0.7143) |
| INF-101 | The snapshot must hold every file the later steps read or rewrite, among them `PROCESS.md`, `apply-log.md`, `plan/DEPENDENCIES.md`, `overlap/OVERLAP-REPORT.md`, `overlap/pairs.tsv`, `plan/xlink-same-owner.tsv`, `plan/xlink-adjustments.tsv`, `plan/min50/` generated files and `open-issues-raw.json`. | source.md:44 | containment Task 1 (0.7667) |
| INF-102 | The simplest complete form is one copy of the folders `plan/`, `xlink/`, `overlap/`, `scripts/` and `templates/` plus the root `*.md`, `*.tsv` and `*.json` files and `ITERATION-4.html`. | source.md:44 | containment Task 1 (0.8) |
| INF-103 | The existing `snapshots/before-william-removal-15dec/` is flat and holds no `plan/` folder, no `open-issues-raw.json` and no handoff folder. | source.md:44 | containment Task 1 (0.9333) |
| INF-104 | Medium findings (the new plan must not repeat them) | source.md:46 | none (best Task 2, 0.5) |
| INF-105 | F11 the owner table reads `snapshots/before-william-removal-15dec/iteration-4-files/stories.json`, which does not exist (name one path, the copy inside the new snapshot) | source.md:46 | containment Task 1 (0.7727) |
| INF-106 | F12 the xlink rewrite task needs the split task first | source.md:46 | containment Task 10 (0.7143) |
| INF-107 | F13 the lane id E2-L13 is numbered by order of first appearance and can change (locate the lane that holds #991 and record the old and new row) | source.md:46 | containment Task 12 (0.7059) |
| INF-108 | F14 the independent reviewer must be given the new snapshot, not the 15 Dec snapshot | source.md:46 | containment Task 7 (0.625) |
| INF-109 | F16 the first review's coverage matrix missed source lines 1, 19, 21, 24 and 26 (keep the published repairs, remove the E4 files, copy and run the repository checks, never merge, the writing rules, the result-file contents) | source.md:46 | none (best Task 12, 0.4194) |
| INF-110 | Findings found only by the invariant probe, to be handled in the tasks they belong to | source.md:48 | none (best Task 2, 0.125) |
| INF-111 | INV-005 `plan/work-map/start-waits.tsv` still holds #869 and check 5 fails once #869 is Later (delete that row in the Iteration 5 task) | source.md:48 | containment Task 4 (0.85) |
| INF-112 | INV-007 `/sc:pr-submit --monitor 3` replies to and resolves review comments and may push fixes, so the Constraints and the last task's acceptance must say that the monitor's replies, resolutions and fix pushes on the pull request are the only writes besides the branch push and the pull request creation | source.md:48 | containment Task 15 (0.6071) |
| INF-113 | nothing is written to any issue, board field or ClickUp | source.md:48 | containment Task 15 (1.0) |
| INF-114 | INV-012 rebuilt pages carry a build stamp (`scripts/epic-files4.py` line 19, the templates' line 3, `scripts/work-map.sh` line 140) so the comparison with the published copy needs a sixth class, "build stamp only" | source.md:48 | none (best Task 12, 0.48) |
| INF-115 | INV-002 `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder, so the plan names that rule once in the Constraints | source.md:48 | none (best Task 15, 0.5294) |
| INF-116 | Notes (do not repair, avoid repeating) | source.md:50 | none (best Task 13, 0.5) |
| INF-117 | F5 the number of issues with a swill-ib assignee in the raw file is five (927, 672, 956, 961, 973) | source.md:50 | containment Task 3 (0.9286) |
| INF-118 | F15 `/sc:pr-submit` takes `--body` and has no `--body-file` | source.md:50 | containment Task 15 (0.8571) |
| INF-119 | `check-workmap.py` has 16 lines matching william | source.md:50 | containment Task 10 (0.8571) |

Postscript: the evidence validator checked all 119 rows against their cited lines; none was dropped, so `coverage_pct_union` (0.7983), `unmapped_requirements_union` (24 rows) and `S_dev_density` (0.2017) stand as computed.

## Deviations

Grades come from the merged card (`adversarial/merged-review-card.md`). UC-1 classes: regression = the plan contradicts the source or a real file; drift = the plan does something the source does not ask, without reason; missing = a source requirement the plan does not cover (outside the four UC-2 classes, kept as the merge graded it).

### Deviation D-M1: Task 15's allowed-change list and Task 12's classification cannot hold on a correct rebuild (Blocking)

- **Location:** plan:206 (Task 15 acceptance); plan:165 and plan:171 (Task 12)
- **Mapped tasklist item:** Task 12, Task 15
- **Spec section:** source.md:19 (rebuild, expected no epic E4) and source.md:21 (publish)
- **Evidence:** plan:206 allows only "a deleted `epics/E4-swill-ib.md`, deleted `features/E4*.md`, five deleted story files, changed owner text, the README sentence, build stamps"; plan:165 has six classes. The generator numbers features and stories by position: `scripts/work-map.sh:60` ("Iteration 4 stories first in a feature") and `scripts/work-map.sh:83` (`printf "%s\t%s-F%d-S%d\t..."`), and writes one feature file per feature (`scripts/epic-files4.py:258`). Clay gains the subject 9 and subject 12 stories (#920, #1157; #313, #618) and has no Iteration 4 feature for either today, so new Clay feature files appear and Clay's feature and story ids shift; the reworded E2 goal also changes every Clay story file.
- **Classification:** regression
- **Classification rationale:** an acceptance check that the real generator makes impossible to pass; both reviewers and the debate confirmed it (calibrated 0.75).
- **Default remediation:** add named classes (id renumbered with the same owner; feature file added; epic goal sentence reworded) to plan:165 and plan:206, and pin a `jq` key comparison of the old and new `stories.json` (5 removed, 21 new owners, 124 in total).
- **[INFERRED] notes:** [INFERRED] the debate's replay of the ordering rule (not a script run) gives Clay 15 Iteration 4 features instead of 13 and new story ids for 51 of 103 unchanged-owner stories; the exact counts come only from the real rebuild.

### Deviation D-M2: No step reads the board Iteration of the five moved stories (Medium)

- **Location:** plan:57 (Task 3 reads only state and assignees), plan:68 (Task 4), plan:203 ("the live board read only through the checks")
- **Mapped tasklist item:** Task 3, Task 4, Task 15
- **Spec section:** source.md:11 ("Facts already true (read them from the live state, do not redo the writes)") and source.md:13
- **Evidence:** no script of the chain reads the board; check 2 reads issue state and milestone (`scripts/check-workmap.py:68`). The writes are logged at `apply-log.md:720` ("IronClaude#869: board iteration/status 'Iteration 4 / Backlog' -> 'Iteration 5 / Backlog'").
- **Classification:** missing
- **Classification rationale:** the source asks for live reads; graded Medium, not Blocking, because the five leave through the new input `plan/moved-later.tsv` and no output changes when the facts hold (read-only board reads during the debate showed all five at Iteration 5). The part about reassign rows 376 and 1261 was dropped in the debate.
- **Default remediation:** in Task 4, read the board once (read-only, output under `./artifacts/`, never `board-items-raw.json`), stop if any of the five is not at Iteration 5, cite `apply-log.md:720-724`, and reword plan:203.

### Deviation D-M3: The rename rule makes a handoff owner sentence false (Medium)

- **Location:** plan:140 (rename to "the new owner of that story"), plan:144 (acceptance)
- **Mapped tasklist item:** Task 10
- **Spec section:** source.md:20 (no story lost its owner)
- **Evidence:** `xlink/XLINK-21.md:629` ends "Different owners (Clay holds #975, William holds #1082)." and the sentence reaches `.dev/iterations/iteration-4/stories/975.md:36`; after the rebuild both stories are Clay's (plan:45 moves #1082 to Clay). Check 15 (`scripts/check-workmap.py:244`) does not match this form.
- **Classification:** regression
- **Classification rationale:** a mechanical rename produces "Different owners (Clay holds #975, Clay holds #1082)"; neither check 15 nor plan:144 catches it.
- **Default remediation:** rewrite such sentences as "Same owner (X)" and add an acceptance grep over the rebuilt folder for owner-difference sentences whose two stories share an owner.

### Deviation D-M4: Check 21 is coded against a sentence that is not fixed yet (Medium)

- **Location:** plan:104 (check 21 matches "the history sentence of Task 9"), plan:102 (Task 7 depends only on Task 5)
- **Mapped tasklist item:** Task 7, Task 9
- **Spec section:** source.md:20 (William only in one deliberate history sentence)
- **Evidence:** plan:127 gives the sentence only "for example".
- **Classification:** drift
- **Classification rationale:** the check is written against text another task has not fixed and does not depend on.
- **Default remediation:** state the exact sentence once (for example in the Constraints), have Task 9 write it verbatim and check 21 match it verbatim.

### Deviation D-M5: The 6 Dec Origin label overwrites the 15 Dec one (Medium)

- **Location:** plan:127 (Task 9: "then keep the existing 6 Dec comparison")
- **Mapped tasklist item:** Task 9
- **Spec section:** source.md:18 (the single William mentions in the scripts)
- **Evidence:** `scripts/by-owner-table.py:46-47` sets `origin = f"moved to {s['owner']} 6 Dec"` whenever the 6 Dec snapshot owner differs, after any earlier assignment; the legend at `scripts/by-owner-table.py:28` names only the 6 Dec label.
- **Classification:** drift
- **Classification rationale:** stories that were William's before 6 Dec (for example #313) would read "moved to Clay 6 Dec"; the output `ITERATION-4-BY-OWNER.md` is a planning-folder table, not part of the pull request.
- **Default remediation:** say the 15 Dec label wins, add it to the legend and docstring, and check #313 and #825.

### Deviation D-M6: The publish copy deletes files with no guard (Medium, consumer-unknown)

- **Location:** plan:203 ("a copy that also deletes files that no longer exist")
- **Mapped tasklist item:** Task 15
- **Spec section:** source.md:21 (copy the way the 6 and 7 Dec publish did)
- **Evidence:** `templates/EPIC-FILE-TEMPLATE-4.md:10` tells each lead to "Keep your progress in .dev/iterations/iteration-4/progress/{{EPIC_ID}}.md"; the generator recreates only its own folders (`scripts/epic-files4.py:207`). Today the folder holds only generated paths.
- **Classification:** missing
- **Classification rationale:** a progress file merged before the publish would be deleted; the comparison base is also not re-checked after the rebase.
- **Default remediation:** after the rebase, stop if the target holds a path the generator never writes (or exclude `progress/`), and re-run `diff -rq` against the snapshot copy.

### Deviation D-M7: A false reason on the two Coder override rows (Medium)

- **Location:** plan:45 ("same reason" for key 10569 and key 10505)
- **Mapped tasklist item:** Task 2
- **Spec section:** source.md:12 ("Clay's 2 open Coder stories #569 and #505 also moved to Ryan")
- **Evidence:** `plan/SPLIT-ALL.tsv:39` (10505, Clay) and `plan/SPLIT-ALL.tsv:48` (10569, Clay); the reason "William's work was reassigned" does not describe them.
- **Classification:** regression
- **Classification rationale:** a recorded reason contradicts the source; it lands in the rule column of `plan/SPLIT-ALL.tsv`, not in the handoff.
- **Default remediation:** give the two rows their own reason.

### Deviation D-M8: split4.sh line 3 is not in Task 5's reword list (Note)

- **Location:** plan:81 (reword list), plan:84 (grep acceptance allows two kinds of hit)
- **Mapped tasklist item:** Task 5
- **Spec section:** source.md:18
- **Evidence:** `scripts/split4.sh:3` reads "his themes and stories went to William, Ryan and Clay."; `scripts/split4.sh:2` also names William.
- **Classification:** drift
- **Classification rationale:** the acceptance fails until the executor folds line 3 into the one 15 Dec sentence.
- **Default remediation:** name line 3 in the reword list.

### Deviation D-M9: No rule for William sentences about stories with no owner in the plan (Note)

- **Location:** plan:140
- **Mapped tasklist item:** Task 10
- **Spec section:** source.md:20
- **Evidence:** `xlink/XLINK-05.md:44` ("William writes the check so it scans the live folder ...") is about #878, which has no row in `plan/SPLIT-ALL.tsv`.
- **Classification:** missing
- **Classification rationale:** "the new owner of that story" does not exist for #857 and #878; the sentence reaches no published file.
- **Default remediation:** allow neutral wording or a kept mention listed in the result file.

### Deviation D-M10: Task 3 details for Coder entries (Note)

- **Location:** plan:57
- **Mapped tasklist item:** Task 3
- **Spec section:** source.md:39 (F3/F4 rule)
- **Evidence:** `open-issues-raw.json:5571` (`"number": 10505`) and `open-issues-raw.json:5576` (`"origNumber": 505`).
- **Classification:** drift
- **Classification rationale:** the `gh issue view` number for a Coder entry must be `origNumber`; the written assignee shape and the pinned author line numbers are not fixed.
- **Default remediation:** say the Coder calls use `origNumber`, write `{login}` objects only, check the two author values rather than their line numbers.

### Deviation D-M11: apply-xlink.sh runs once, not twice (Note)

- **Location:** plan:31
- **Mapped tasklist item:** Task 1
- **Spec section:** source.md:44 (F10 snapshot)
- **Evidence:** `scripts/check-workmap.py:294` is the only run (`subprocess.run(["bash", "scripts/apply-xlink.sh"], ...)`); the docstring at `scripts/check-workmap.py:6` says twice. `scripts/apply-xlink.sh:46-50` can rewrite `cards/` through `card-set.sh`, and `cards/` is not in the snapshot list.
- **Classification:** regression
- **Classification rationale:** a wrong statement about a real file; low risk.
- **Default remediation:** say "once" and add `cards/` to the snapshot.

### Deviation D-M12: Distinct epics against distinct owners (Note)

- **Location:** plan:116
- **Mapped tasklist item:** Task 8
- **Spec section:** source.md:38 ("the number of distinct owners in `stories.json`")
- **Evidence:** each epic has one owner (`scripts/epic-files4.py:100`), so the two counts are equal today.
- **Classification:** drift
- **Classification rationale:** wording differs from the source; no effect today.
- **Default remediation:** none required; optionally "distinct owners (one epic each)".

### Deviation D-M13: QA template edit is outside the brief and partial (Note)

- **Location:** plan:104 and plan:109
- **Mapped tasklist item:** Task 7
- **Spec section:** source.md:18 (asks for the check-workmap.py checks and three single mentions)
- **Evidence:** `templates/QA-CHECKS-WORKMAP.txt:6` still names William with old counts ("Ryan 29, Clay 31, Leandro 18, William 4"), and five more lines name him.
- **Classification:** drift
- **Classification rationale:** an unrequested edit that leaves other William lines.
- **Default remediation:** state the scope: leave the file alone, or reword all six lines and list the edit.

### Deviation D-M14: Cross-notes still sequence staying stories with #869 (Note)

- **Location:** plan:93 (cross-notes left as written)
- **Mapped tasklist item:** Task 6
- **Spec section:** source.md:13
- **Evidence:** `scripts/mapinputs.sh:48` ("#869 and #901 edit the same worker contract rules ...: run in sequence") and `scripts/mapinputs.sh:57`.
- **Classification:** drift
- **Classification rationale:** harmless but misleading once #869 is Later.
- **Default remediation:** say so in the result file, or add "(#869 is Later)" to those lines.

### Deviation D-M15: Fixed log date (Note)

- **Location:** plan:193 ("Tue 15 Dec 2026")
- **Mapped tasklist item:** Task 14
- **Spec section:** source.md:19 (append a dated entry)
- **Evidence:** the date is fixed in the task text.
- **Classification:** drift
- **Classification rationale:** wrong if the work runs on another day.
- **Default remediation:** use the date and Central time of the run.

### Deviation D-M16: The review's coverage record has no row for the supervision sentence (Note)

- **Location:** coverage record of this review (not the plan); plan:180 keeps the escalation to the coordinator
- **Mapped tasklist item:** Task 13
- **Spec section:** source.md:9 ("You are a supervised builder for the general IronFlow coordinator session.")
- **Evidence:** Pass 2 row INF-020 covers source line 9 for rebuilding and publishing only.
- **Classification:** missing
- **Classification rationale:** a gap in this review's record, not in the plan.
- **Default remediation:** no plan change.

### Deviation D-P1: Task 13's reviewer is not told about the five moved stories (Medium, from the invariant probe)

- **Location:** plan:180 (reviewer inputs and checklist)
- **Mapped tasklist item:** Task 13
- **Spec section:** source.md:20 (no story lost its owner)
- **Evidence:** the reviewer gets no `plan/moved-later.tsv`, no override rows and no names of the five, yet must confirm no story was dropped except "the five moved ones"; it will see #993, #994 and #995 leave the lane shown at `.dev/iterations/iteration-4/epics/E2-clayphi.md:59`.
- **Classification:** missing
- **Classification rationale:** risks a false blocking finding and a spent review round (plan:183 allows two).
- **Default remediation:** add `plan/moved-later.tsv` and the 26 new override rows to the reviewer's paths and name the five.

### Deviation D-P2: After a repair round the Task 12 comparison is not redone (Note, from the invariant probe)

- **Location:** plan:180 (re-run "the chain of Task 11 and the checks of Task 12")
- **Mapped tasklist item:** Task 13
- **Spec section:** source.md:20
- **Evidence:** Task 12's comparison, classes, counts and lane rows (plan:165, plan:171) are not named in the repair loop, though Task 15 relies on them (plan:206).
- **Classification:** missing
- **Classification rationale:** stale comparison after a repair.
- **Default remediation:** after any repair, redo the Task 12 comparison, classification, counts and lane rows before Task 14.

Dropped in the debate: the part of reviewer-2's live-read finding about reassign rows 376 and 1261 (no plan output depends on them). Corrected citations from the cards: `scripts/work-map.sh:47` is line 60; `scripts/by-owner-table.py:503-504` and `:485` are lines 46-47 and 28; `scripts/split4.sh:1` is line 2.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 179` = 0.01
- Zero-drop flag: the validator dropped no citation (179 of 179 held). The protocol treats a zero-drop pass as a flag for meta-review, not as proof; the validator's notes (`artifacts/evidence-validation.yaml`) name the weaker supports (D-M12, D-P1) and the uncited replay counts of D-M1, now tagged [INFERRED].

## Recommendations

### Recommendation R-001: Make the comparison classes match what the generator really changes

- **File:** the plan, Task 12 and Task 15
- **Change:** add three named classes (feature, story or order id renumbered with the same owner; feature file added; epic goal sentence reworded) to plan:165 and replace plan:206's closed list with the same classes; pin a `jq` key comparison of the snapshot and rebuilt `stories.json` (5 removed, 21 new owners, 124 in total) saved under `./artifacts/`.
- **Verifier:** re-read plan:165 and plan:206; the key comparison is named with its expected numbers and stops on any other result.
- **Linked deviation(s):** D-M1
- **Priority:** P0

### Recommendation R-002: Read the board once before the five stories leave

- **File:** the plan, Task 4 and Task 15
- **Change:** add a read-only board read of the five stories' Iteration value in Task 4 (output under `./artifacts/`, never the root `board-items-raw.json`), stop if any is not Iteration 5, cite `apply-log.md:720-724`, and reword plan:203.
- **Verifier:** re-read Task 4 for the read, its output path and the stop rule.
- **Linked deviation(s):** D-M2
- **Priority:** P1

### Recommendation R-003: Fix owner-difference sentences, not only names

- **File:** the plan, Task 10
- **Change:** rewrite any "Different owners" sentence whose two stories now share an owner as "Same owner (X)" (name `xlink/XLINK-21.md:629`), and add a grep acceptance over the rebuilt folder for such sentences.
- **Verifier:** the new acceptance names the grep and its expected empty result.
- **Linked deviation(s):** D-M3
- **Priority:** P1

### Recommendation R-004: Fix the README history sentence in one place

- **File:** the plan, Constraints, Task 7 and Task 9
- **Change:** state the exact sentence once; Task 9 writes it verbatim; check 21 matches it verbatim; add "Depends on: Task 9" to Task 7.
- **Verifier:** re-read plan:102, plan:104 and plan:127.
- **Linked deviation(s):** D-M4
- **Priority:** P1

### Recommendation R-005: Let the 15 Dec Origin label win

- **File:** the plan, Task 9
- **Change:** say the 15 Dec label wins over the 6 Dec test, add it to the legend and docstring of `scripts/by-owner-table.py`, and check #313 and #825.
- **Verifier:** re-read Task 9 and its acceptance.
- **Linked deviation(s):** D-M5
- **Priority:** P1

### Recommendation R-006: Guard the publish copy

- **File:** the plan, Task 15
- **Change:** after the rebase, stop if the target folder holds a path the generator never writes (or exclude `progress/`), and re-run `diff -rq` against the snapshot copy before copying.
- **Verifier:** re-read Task 15 for the guard and the re-check.
- **Linked deviation(s):** D-M6
- **Priority:** P1

### Recommendation R-007: Give the Coder override rows their own reason

- **File:** the plan, Task 2
- **Change:** a separate reason for key 10569 and key 10505 (Clay's two open Coder stories moved to Ryan).
- **Verifier:** re-read plan:45.
- **Linked deviation(s):** D-M7
- **Priority:** P1

### Recommendation R-008: Tell the Task 13 reviewer about the five moved stories, and redo the comparison after repairs

- **File:** the plan, Task 13
- **Change:** add `plan/moved-later.tsv` and the 26 new override rows to the reviewer's paths and name the five; after any repair, redo Task 12's comparison, classes, counts and lane rows before Task 14.
- **Verifier:** re-read plan:180.
- **Linked deviation(s):** D-P1, D-P2
- **Priority:** P1

### Recommendation R-009: Clear the Notes in the same pass

- **File:** the plan, Tasks 1, 3, 5, 6, 7, 8, 10 and 14
- **Change:** name `scripts/split4.sh` line 3 in Task 5 (D-M8); allow neutral wording for #857 and #878 (D-M9); use `origNumber` and `{login}` objects in Task 3 (D-M10); say `apply-xlink.sh` runs once and add `cards/` to the snapshot (D-M11); optionally "distinct owners (one epic each)" (D-M12); state the QA template scope (D-M13); note the #869 cross-notes in the result file (D-M14); use the date of the run (D-M15).
- **Verifier:** re-read each named line of the plan.
- **Linked deviation(s):** D-M8 to D-M15
- **Priority:** P2

No recommendation for D-M16 (a gap in this review's coverage record, not in the plan).

## Run record

- **Mode and tier:** UC-1 (`--mode pre`). Tier 2 forced: `coverage_degraded: parsed-sparse` (0 parsed ids, 119 inferred rows) blocks every Tier 1 stop; first escalate row matched is rule 4 (3 domains); rules 5 (`S_dev_density` 0.2017) and 6 (Tier 1 calibrated C 0.78) also hold (`artifacts/tier_decision.yaml`).
- **Tier 1:** inline orchestrator card (`t1-card.md`, opus class), blind-calibrated by `confidence-calibrator` on sonnet (C 0.78).
- **Tier 2 engine:** requested panel (default), effective panel. `superclaude review panel resolve --template @wonsol --env anthropic-only --strict-distinct` gave two reviewers: t5a-1 (claude-sonnet-5-5, launch sonnet, analyzer) and t5b-1 (claude-haiku-5-5, launch haiku, qa); slot t5c had no model. Two is the Tier 2 floor. Executor class unknown (no flag, no env, no task log), so no class was excluded and `executor_class_resolved` is false.
- **Identity warning:** this workspace runs through a gateway (`T3Model01` is set; launch aliases map to `claude-gw-tier1b[1m]` and `claude-gw-tier2[1m]`). The qa reviewer reported itself as an OpenAI model, not Claude Haiku, so the pinned ids are unverified (`identity_mismatch_suspected: true`) and the alias-name vendor check (`t2_vendor_diversity: single`) understates the real mix. No claim of verified independence is made.
- **Calibration (Wave 3C):** `confidence-calibrator` on opus, disjoint from both reviewer classes (`calibrator_diversity: full`): reviewer-1 C 0.80 (three of its line citations were wrong and are corrected above), reviewer-2 C 0.81.
- **Panel pre-checks:** findings blocks valid on first parse (2 of 2); `review cluster` agreement 0.46875, calibration coverage 16 of 16; `verify-citations` flagged all 41 card citations as not in the snapshot because the snapshot lists absolute paths (the inputs span two repositories); flag-only, all re-read by the validator.
- **Merge (Wave 4):** `sc-adversarial-protocol` Mode A, run whole by a `debate-orchestrator` agent: status success, `merge_method: adversarial`, convergence 1.0, base reviewer-1. Its advocates, fault-finder, scoring passes and merge ran on the orchestrator's model (opus class), and it made read-only live GitHub reads (`gh issue view`, `gh project item-list`). The skill wrote its process files to `adversarial/adversarial/`; the orchestrator wrote `adversarial/merged-verdict.yaml`.
- **Evidence gate (Wave 5):** `evidence-validator`, full re-read: 179 of 179 citations held (60 report citations, 119 inferred rows). Input drift check before synthesis: unchanged (58 files).
- **Not done, by instruction or by scope:** the memory write of section 6.3 was skipped by the caller's instruction (`memory_persist_failed: true`); the cross-run line in `.dev/reflect/runs.jsonl` was not written (outside the output folder); no Tier 3 (`--remediate` not given); no promotion (UC-1).
- **Disclosures:** while checking how `/sc:pr-submit`'s plan gate treats packages, the orchestrator grepped two keys (`status`, `superseded_by`) of the archived package's `return-contract.yaml`; no other part of the archived package, its review or its report was read by the orchestrator or given to any agent. The requirements-analyst agent's own check created a `.venv/` folder in the worktree root (gitignored; left in place).
