# /sc:analyze — coordinator guide loading

## Scope

Standard analysis without a depth override, covering issue #785 and coordinator startup. Baseline: `origin/integration` at `806810a3a91b02f13f5289da0cb729291c49a641`, fetched on 2026-12-03. This checkout is older; branch contents were inspected with `git show`, `git grep` and `git ls-tree` rather than assuming working-tree files were current.

Codegraph: index_state=fresh, checked_at=2026-12-03T08:07:13Z; degraded: graph:unlisted

The local graph reports up to date and CLI version 1.6.2, but graph MCP lookup tools and Augment/auggie are not exposed to this worker. Access is CLI only; this analysis follows the command's Glob/Grep/Read fallback. Markdown is outside graph indexing. No source edits, builds, automated tests, dispatches or GitHub writes were performed.

## Discovery

- `src/superclaude/skills/sc-coordinator-protocol/` and the coordinator command are absent on the checked branch. There is no implemented wave-0 filename to cite; agree that filename with #782.
- Branch searches across `src` and `tests` for `skills get orchestration` and `sc-coordinator-protocol` found only historical guide quotations in `tests/skills/fixtures/stoprule/ctl-r1/spec-v3.md`, not a loader or its tests.
- Coordinator duties live in `src/superclaude/core/WORKER-CONTRACT.md`. Startup also depends on the Coder launch prompt outside this repository.
- Historical specification: `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`, section 8.2, S14 names the command/skill; S13 to S15 cover surrounding architecture. This is not a dedicated C4 implementation plan. The C4 in section 7 concerns exclusive-create state, not this issue's C4.
- Exact C4-specific review: `.dev/issuecleanup/b/2/785/findings.md`. It maps the loader to #782, empty-guide STOP to #783, Run startup to #786 and permissions to #787. It is historical advice, not proof of implementation or owner approval.

## Findings

### Medium — the requested runtime load is still missing

No current source instructs coordinator startup to run `orca skills get orchestration`. The skill directory is absent, so this issue needs #782's layout or a coordinated skeleton change. Manually reading the guide here does not satisfy the product acceptance test.

### Medium — a successful load must not broaden authority

The live `orca skills get orchestration` call succeeded and returned a nonempty guide containing Coordinator and Handoff owner roles, the supervised loop, task-spec requirements and completion accounting. It also permits helper fan-out by dispatched workers and demonstrates Run creation. IronClaude's current contract forbids worker fan-out and requires reusing the project's existing Run, with explicit conditions before creation. Do not copy the example loop literally.

Evidence: `src/superclaude/core/WORKER-CONTRACT.md`, Run rule, WC-8 and WC-13; #977 and #988. The issue already asks for precedence, but FR-26's closed `refuse(argv)` reference is not an implemented safety mechanism. R38 in `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` supersedes adopted architecture rows of the historical specification. Use today's contract, not revived architecture rows.

### Medium — a loader inside an uncalled skill leaves startup uncovered

The 2026-12-02 comment adds a Coder launch-prompt change or follow-up filing. The merged gap review documents the missing skill call in Coder's `templates/VSCode-AIDev02/image/bin/coordinator-ensure`; #1106 records the answer. Today's Coder branch was not independently checked because this worker's GitHub access is limited to IronClaude. Treat the Coder source claim as attributed merged evidence. Filing the allowed follow-up, instead of making separate Coder code changes, keeps implementation within one subsystem.

### Low — plan availability text is stale

The issue says its source plans are local and unpushed. Branch tree checks confirm SPEC.md, DECISIONS.md, D08/VERDICT.md, FOLLOW-UPS.md and section-02/section-06 analyses are tracked. The spec last changed in commit `d0723cb4b09c0bd28ed2dd986402ce53db116f63`. Publication is not approval. The final watch-out ends mid-sentence after “must not ...”; do not infer its omitted text.

## Recommendations

1. Reuse #782's actual startup ref; load the runtime guide before any worker start. Keep guide text ephemeral rather than vendoring it.
2. Fail closed on command failure or empty/whitespace-only output: escalate, record the reason and perform no dispatch. Agree the STOP name with #783.
3. State and test that the current worker contract and approved plan override broader guide permissions. Preserve the Run rule and no-worker-fan-out rule.
4. Add fixture-driven checks for successful load ordering, empty/whitespace/error refusal and conflicting guide permissions. Add a no-vendored-guide test scoped to the coordinator skill. A command-name string check alone does not prove ordering.
5. Record the Coder prompt change or file the allowed follow-up through the orchestrator, then link its evidence.

## Verification limits

Observed: the guide read returned nonempty text successfully. This is an availability check, not an end-to-end startup or version-provenance test. No workers were started; failures were not injected; proposed tests have not run. No runtime, performance or coverage measurements are claimed.

All 161 scout PR records and their changed-file metadata were screened for relevance. #860 carries the prior review; #1079/#1106 publish/update gap analysis; #977/#988, #1012, #1065 and #1100 evolve the contract without adding the loader. The PR list was not truncated at 200, but #860's file array contains 100 entries, so it alone is not proof of full changed-file coverage. Direct branch searches and tree checks establish the missing loader.
