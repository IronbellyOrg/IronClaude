# Code analysis: coordinator post-merge finish (#771)

## Scope and method

Default-depth `/sc:analyze` pass, following the installed command's Discover, Scan, Evaluate, Recommend and Report flow, without a depth override. Main target: `src/superclaude/core/WORKER-CONTRACT.md`; adjacent surfaces: closeout, worktrees, coordinator rule tests, watcher/pipeline state, sweep observations and the human worktree policy.

Baseline: `origin/integration` at `2eba2d81fabbfcc8e437470500e4b21cbb446237`, checked 2026-12-01. The checkout is master-derived. Default-branch content was read with git show for differing contract/pipeline/watcher files. HEAD/default diffs established that closeout, worktrees, their existing cleanup script and D22 are unchanged; sweep changes were separately inspected. This is static analysis, not an execution of either finishing command.

Codegraph: index_state=fresh, checked_at=2026-12-01T05:20:04Z; degraded: graph:unlisted

Access was CLI only (version 1.6.2, current worktree, guarded single status check showed up to date); lookup MCP tools are not exposed. Augment tools are also unavailable. As the command requires for CLI-only access, discovery and analysis used Glob, Grep and Read rather than graph lookups. No graph mutation was performed.

## Severity-rated findings

### Medium: the coordinator still has no post-merge closeout/hand-back consumer

The default contract's Issue pipeline duties now occupy lines 310-327. Completion at 321 reports a stage and moves success to In review; subsequent duties advance stages and send bounded continuation instructions. They do not observe a merged PR, call closeout or consume remaining criteria. Scoped default-branch searches of watcher, pipeline, claim skill and watcher designs found no closeout/worktrees references.

The feature therefore remains needed; the new stage machinery is not a substitute. In particular, `continue.md` is an Implement-stage continuation request and must not be repurposed implicitly as a closeout result. An agreed recipient must read the structured closeout result and decide the next step under current Task, grant and freeze rules.

### Medium: the proposed merge trigger is not provided by sweep or the watcher store

Sweep's probes use allowlisted local git and Orca reads, not GitHub PR state. Its `removable` classification returns no or could not determine; unobservable PR/report/commit facts are not positive removal proof. The newer sweep ledger and contract-path fixes improve observation coverage, not merge authority.

Default watcher `record.py`'s Entry/StoreDoc schema stores claim/approval/launch information and status re-arm state, not a PR merge event. Pipeline completion reads issue/project status and preserves a PR number from the three-line result file; it does not turn that number into a merged-versus-closed verdict. Existing stage moves do not imply a merge.

Recommendation: the design must choose an explicit person-triggered route or an approved authoritative PR-state observation at the coordinator wake. Do not claim a push notification or automatic monitoring already exists. Any new executable trigger needs tests for merged, closed-unmerged, open and unreadable PR states and repeated wakes.

### Medium: the simplest literal automatic-cleanup interpretation would violate existing policy

`src/superclaude/commands/closeout.md:19,23` already permits a person or orchestrator to initiate closeout after a merge. In contrast, `src/superclaude/commands/worktrees.md:17,21,40` is person-only and requires the person to type apply. Both stay on the contract's never-as-worker list at 23. No new permission follows from Full Submit; its default-contract rule at 264 still excludes merge and ends on PR merge/close.

`src/superclaude/core/HOW-WE-WORK.md:365`, added after this issue opened, also requires lessons, closeout and unpinning before removal. The cleanup script does not inspect the lessons comment. A plain new duty saying run both commands automatically would conflict with these rules even if it preserved the script's eight checks.

Recommendation: preserve the existing person-only cleanup handoff unless the owner explicitly changes it. A preview is not removal authority. Also distinguish archive from preview: archive writes to the evidence repository even without apply. A left-open issue should not be forced through cleanup: the existing removal rules require its related issues closed.

### Low: stale issue anchors and historical design assumptions can misdirect implementation

The issue's contract 292-303 and ownership 246 references are obsolete; the current anchors are duties 310-327 and ownership 264. Closeout line 19, worktrees lines 17/21/40 and D22 at design line 78 remain accurate. The base should be integration rather than the old master snapshot.

D22 still describes a rolled-back orchestrator's plan/update/worker sequence. Use its current closeout result contract for field meanings, but design the recipient using today's coordinator rules; do not restore automatic merge or historical orchestration waves by copying design prose. The historical findings linked in PR #861 exist at their pinned commit, but #861 closed unmerged and is not delivery evidence.

## Quality, security and performance assessment

- **Quality/architecture:** the missing element is a policy/ownership connection, not a missing closeout result format. Reuse the existing interface and extend the current stage-aware duties/tests rather than adding a parallel lifecycle. No new scheduler or service is justified by the current evidence alone.
- **Permission/data safety:** no new vulnerability was demonstrated by this read-only pass. The main implementation hazards are removal without typed permission, treating archive as a read-only action, overwriting a person's Status decision, restarting a frozen plan, or granting worker access to coordinator-only commands. Keep these as negative acceptance cases, not new permissions.
- **State retention:** closeout `refs/result.md:40-49` exposes remaining criteria and a temporary verdict path. A recipient that needs the criteria later must record them promptly; persisting only the path could lose the hand-back. `settle.sh:729-743` already reuses its not-done marker on rerun.
- **Performance:** no runtime measurements were taken and no bottleneck is claimed. If PR polling is chosen, define its cadence and bounded/repeat-safe behavior explicitly; do not add a second unbounded loop alongside WC-16.
- **Metrics:** 85 PR results screened (80 strictly after creation); 22 supplied per-PR file lists hit 100 entries. The complete default-branch log and direct searches were used to avoid interpreting those lists as complete. Three Medium integration/design gaps and one Low documentation-drift finding are recorded here. No test pass rate or coverage percentage was measured.

## Recommendations and verification

1. Design the named initiator, trigger, recipient and cleanup handoff against the current default contract and human worktree policy. Keep #716 C16-C19 overlap explicit. Assumption for the bounded estimate: a coordinator policy change using existing commands, with cleanup retained by the person, not a new event service.
2. Add a short post-merge duty only after those choices are settled. The duty must distinguish merged from closed-unmerged, handle unreadable state by taking no outward action, preserve the no-merge and never-as-worker rules, and name where remaining criteria go. The design must address repeated observations without duplicate work or duplicate outward actions.
3. Extend `tests/skills/test_worker_contract.py` beside its current pipeline/stage and Full Submit ownership checks. Add negative mutations for each new required rule. Retain `tests/commands/test_worktrees_command.py`'s typed-apply and person-only checks. If the human policy changes, keep `tests/core/test_how_we_work_worktree_policy.py` and the HOW-WE-WORK mirror aligned.
4. Planned verification, not run here: targeted contract/worktrees tests; a read-only walkthrough of merged, closed-unmerged and not-done results; full pytest and lint; source-to-development-copy sync and verification. The issue's existing test plan names these gates. Any executable PR observer added by design needs its own unit tests in addition to text rules.
5. Walkthrough assertions: repeated wake does not duplicate a Task or note; left_open preserves criteria and has a named recipient; a move to Done or withdrawn approval does not authorize continuation; a frozen plan is not restarted; no merge or cleanup apply is inferred from Full Submit. Never use a live issue write or removal merely to validate the text route.

Suggested effort: 12 hours (3 design, 3 contract/docs, 4 tests, 2 regression/walkthrough), Medium within one coordinator-workflow area. If new cross-subsystem execution machinery is selected, this estimate no longer applies and the work should be reclassified Complex.

## Limits

No source, configuration, tasks or external state was changed. No tests, build, sync, cleanup, closeout, Orca action or GitHub write ran. Actual scheduled cleanup enablement, external merge-event sources and live coordinator behavior are Not known yet. Static command/rule tests do not prove a live coordinator will execute the route. The issue's alternatives and historical design rulings do not constitute current approval for outward actions.

All scout PR titles/file lists and the relevant full default-branch changed-path log were screened. Directly relevant intervening work includes #944/#946 stage movement, #966 settings, #965/#933 liveness, #938 release approval, #855 confirmation wording, #851 ship gate, #887/#896 human worktree policy, #875 iteration-only cleanup and #907/#937/#945/#948 sweep collection. Claim/create changes #850/#833/#852 and base change #824 affect surrounding workflow, not post-merge settlement. #912 points git cleanup at worktrees without executing it. #836 is research-routing evidence despite its closeout title. Release rollups and unrelated model/evaluation/install/ruleset/work-file changes do not supply this missing route. See the accuracy-check table for per-change effects and unchanged issue claims.
