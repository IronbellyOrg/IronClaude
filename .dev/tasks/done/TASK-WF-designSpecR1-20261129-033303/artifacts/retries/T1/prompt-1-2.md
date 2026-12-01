f9cfe9a6fe9abbbf534b7044d49e5dfef5b6c5ea
Review one task for spec compliance.

Task brief: ## Task 1: Freeze the measurement policy, create the layout and save the scope baseline

Create `.dev/estimation/policy.json`, `.dev/estimation/README.md`, `.dev/estimation/.gitignore` and the empty package marker `.dev/estimation/tools/__init__.py`. `policy.json` holds, as plain JSON, the rules the source fixes before any figure is computed: the gap rule `min(gap, T)` for active time; the reporting idle thresholds 300, 900 and 1800 seconds as the illustration of owner value O-1 (5, 15 and 30 minutes, the research example named in the requirements that ./source.md builds on); the clock-start event list in precedence order with the rule that the earliest event wins and the order only breaks ties (claim comment, first commit of a linked pull request, first attributed transcript event, watcher and worker events where a source exists); the clock-end rule as the illustration "merge of the last linked pull request, with the close time recorded beside it" under owner value O-2, with close-only issues as their own population; the three pull-request link channels (closing reference, a branch named `issue-<N>`, a closing keyword in the body); the class keys (issue type plus recorded complexity word, for evidence only, and issue type plus `complex` or `not-complex` from the draft registry); the range quantiles p25, p50 and p75 with nearest-rank computation; the sample-floor illustration values 5, 10 and 15 under owner value O-3; the acquisition retry bound with plan default 3 under owner value O-18; the interruption bound B with illustration 7200 seconds under owner value A-4; the standard allowance under owner value A-5, an object with `"owner_value": true`, `illustration: null`, an `illustration_rule` ("median, over records with complete coverage, of overhead hours divided by active hours, per component, rounded to the nearest 5 percentage points, at the middle idle threshold; no illustration when fewer than 5 records qualify") and a `reason` (R2-2); and the fixed list of exclusion and rejection reasons. Each owner value is an object with an `illustration` field and `"owner_value": true`. `README.md` explains in plain words what lives where and which paths are local only. `.dev/estimation/.gitignore` contains the single line `local/`.

The same task saves the scope baseline for the final check of Task 14 first, before it creates any other file and before any other task changes one: `./artifacts/base-commit.txt` holds the output of `git rev-parse HEAD`; `./artifacts/untracked-baseline.txt` holds the output of `git ls-files --others --exclude-standard`; `./artifacts/ignored-baseline.txt` holds the output of `git ls-files --others --ignored --exclude-standard -- .claude`.

Acceptance criteria:
- T1.AC1: `.dev/estimation/policy.json` parses as JSON, contains every item above under named keys, and every owner value (O-1, O-2, O-3, O-18 and the others named in the Constraints) is an object that holds an `illustration` value and `"owner_value": true`, except the acceptance margin, the confusion cap and the minimum evaluable coverage (O-9) and the standard allowance (A-5), each of which is an object with `"owner_value": true`, `illustration: null` and a `reason` (C-005); the standard allowance also holds an `illustration_rule`, and the interruption bound (A-4) is an ordinary owner value with illustration 7200 (R2-2).
- T1.AC2: `.dev/estimation/.gitignore` makes `git check-ignore .dev/estimation/local/x.json` succeed and leaves `.dev/estimation/policy.json` not ignored.
- T1.AC3: The three baseline files exist in `./artifacts/`, `base-commit.txt` holds a 40-character commit hash that equals `git rev-parse HEAD` at the time of the task, and the untracked baseline lists the folders that already existed before this plan ran.
- T1.AC4: `.dev/estimation/policy-hash.txt` (tracked in git, next to `policy.json`, not in this package) holds one line per hash of `policy.json`, each `<sha256> <reason>`; the first line is the hash of the finished file with the reason `initial freeze`. A deliberate policy change appends a new line with its recorded reason, and the next build makes a new snapshot (C-004).
Global constraints: ## Constraints

- This plan covers phase P0 only (section 1 and build steps 1 to 3 of ./source.md). Phases P1, P2 and P3 (build steps 4 to 9: the lookup script, filter, estimate agent, guard hook, Wave 4 and Wave 5 edits, the switch commit, adoption, and the promotion of the P0 tools into `src/superclaude/cli/estimate/`) are deferred on purpose, not dropped. The source (section 1, requirement FR-66) forbids any change under `src/` before Clay approves the snapshot and the proposal, and `/sc:implement` cannot wait for an approval. After Clay approves, a second `/sc:workflow` run on ./source.md, with the approval recorded and with the owner revision of 29 Nov 2026 (the last Constraint below) as additional input, plans P1 to P3 (Q-1).
- Every file this plan creates lands under `.dev/estimation/` (tools, tests, policy, registry draft, pre-registration draft, dataset, evidence) or under this package's `./artifacts/`. The only other paths that may change are written by the review tooling, not by a task: `.dev/reflect/` and `docs/memory/reflect/`. No file under `src/`, `tests/`, `plugins/`, `docs/` (except `docs/memory/reflect/`) or `.claude/` changes.
- Tools are stdlib-only Python 3.10 run with `uv run python <script>`. Tests live beside the tools under `.dev/estimation/tools/` and run with `uv run pytest .dev/estimation/tools -q` (the project's `testpaths` is `tests`, so `make test` does not collect them). Step 1 of section 8 of ./source.md names `tests/estimate/`; this plan departs from it for the reason just given, and Task 14 lists the departure as a decision for Clay.
- GitHub access is read-only. Every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path), with two exceptions: `gh repo list IronbellyOrg`, which names the owner, and `gh api graphql`, whose query text names the owner and the repository. Every `gh api repos/...` call carries `--method GET`. No GraphQL text contains `mutation`. No write, no comment, no label, no issue-field change. Only `IronbellyOrg` repositories are queried; no repository of `SuperClaude-Org` is touched.
- Private data stays local. `gh` lists `IronbellyOrg/IronClaude` as PUBLIC while the project instructions call it a private fork; the plan trusts `gh` and treats any repository that is not PUBLIC as private. Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under `.dev/estimation/local/`, which an added `.dev/estimation/.gitignore` excludes; committed outputs for such repositories hold counts and distributions only.
- No transcript body, prompt text, tool output or credential is read into any stored file; only timestamps, session identifiers, `cwd`, `gitBranch` and `type` values are used (requirement FR-71) (Q-4).
- Effort is active working time, never wall-clock time; wall-clock figures are reported only as labelled upper bounds. A projection is working time plus an allowance for overhead (human reply wait, interruptions, downtime); the overhead is measured separately and never folded into the active-time figures, and the allowance is Clay's owner value (R2-2).
- No value that Clay owns (idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound (A-4), standard allowance (A-5)) is chosen. Each is stored in `policy.json` as an object that holds its illustration value next to `"owner_value": true`, and is reported at the illustration value or at several values, labelled as illustration; the acceptance margin, the confusion cap, the minimum evaluable coverage (owner decision O-9) and the standard allowance (A-5) have no illustration chosen here: each is stored with `"owner_value": true`, `illustration: null` and a `reason` ("no source proposes a value") (C-005); the standard allowance also holds an `illustration_rule` (its one `reason` is the one just named) (Q-5), and its illustration is computed by Task 10 from the measured data and shown in the proposal, not chosen here (R2-2). No acceptance line of any task fixes such a value.
- Every stored file ends with exactly one newline and has no trailing spaces, and every stored page is under 1000 KB, so the repository's pre-commit hooks leave it unchanged after its hash is written.
- No live Jev call and no external model service is used in any step.
- The pull request goes to the fork only through `/sc:pr-submit --monitor 3`; nothing is merged; nothing under `.claude/` or `.dev/issues/` is staged.
- Owner revision of 29 Nov 2026 (Clay): R2-1, the evidence and the proposal show how projected time varies by complexity (per-class figures, and the decision on how the claim estimate scales with complexity, added decision A-6, a proposal decision); R2-2, the evidence phase measures from session timestamps only separate overhead components (time waiting for a human reply, interruptions, downtime between sessions), reported per class with sample sizes, and the proposal states a standard allowance for them, Clay's owner value with an illustration (added decision A-5; the interruption bound is added decision A-4), so that a projection is working time plus that allowance. The spec snapshot ./source.md does not contain this revision; this bullet and Tasks 7, 8, 10, 12, 13 and 14 are its record (Q-1).
Start sha: f9cfe9a6fe9abbbf534b7044d49e5dfef5b6c5ea
Diff against the start snapshot: diff --git a/.dev/estimation/policy.json b/.dev/estimation/policy.json
new file mode 100644
index 000000000..c0f943e62
--- /dev/null
+++ b/.dev/estimation/policy.json
@@ -0,0 +1,106 @@
+{
+  "schema_version": "1",
+  "gap_rule": {
+    "rule": "min(gap, T)",
+    "meaning": "each gap between consecutive events adds at most T seconds of active time; T is an idle threshold"
+  },
+  "idle_thresholds_seconds": {
+    "id": "O-1",
+    "owner_value": true,
+    "illustration": [300, 900, 1800],
+    "note": "5, 15 and 30 minutes, the research example in the requirements; reported side by side, never chosen"
+  },
+  "clock_start": {
+    "events_in_precedence_order": [
+      "claim_comment",
+      "first_commit_of_linked_pull_request",
+      "first_attributed_transcript_event",
+      "watcher_and_worker_events_where_a_source_exists"
+    ],
+    "rule": "the earliest listed event is the start; the order only breaks ties"
+  },
+  "clock_end": {
+    "id": "O-2",
+    "owner_value": true,
+    "illustration": "merge of the last linked pull request, with the close time recorded beside it",
+    "close_only_issues": "issues with no linked merged pull request are their own population"
+  },
+  "pull_request_link_channels": [
+    "closing_reference",
+    "branch_named_issue_N",
+    "closing_keyword_in_body"
+  ],
+  "class_keys": {
+    "evidence_only": ["issue_type", "recorded_complexity_word"],
+    "draft_registry": ["issue_type", "complex_or_not_complex"]
+  },
+  "range_quantiles": {
+    "id": "O-6",
+    "owner_value": true,
+    "illustration": ["p25", "p50", "p75"],
+    "computation": "nearest rank: element floor((n-1)p) of the sorted list"
+  },
+  "sample_floor": {
+    "id": "O-3",
+    "owner_value": true,
+    "illustration": [5, 10, 15],
+    "note": "thin status is shown at each of these, labelled illustration; no single floor is applied"
+  },
+  "simple_medium_band_hours": {
+    "id": "O-5",
+    "owner_value": true,
+    "illustration": 4,
+    "note": "one advocate recommends 4 hours; shown for reference only"
+  },
+  "acquisition_retry_bound": {
+    "id": "O-18",
+    "owner_value": true,
+    "illustration": 3
+  },
+  "interruption_bound_seconds": {
+    "id": "A-4",
+    "owner_value": true,
+    "illustration": 7200,
+    "note": "a gap longer than this is an interruption, not a wait for a human reply"
+  },
+  "standard_allowance": {
+    "id": "A-5",
+    "owner_value": true,
+    "illustration": null,
+    "illustration_rule": "median, over records with complete coverage, of overhead hours divided by active hours, per component, rounded to the nearest 5 percentage points, at the middle idle threshold; no illustration when fewer than 5 records qualify",
+    "reason": "no source proposes a value"
+  },
+  "acceptance_margin": {
+    "id": "O-9",
+    "owner_value": true,
+    "illustration": null,
+    "reason": "no source proposes a value"
+  },
+  "confusion_cap": {
+    "id": "O-9",
+    "owner_value": true,
+    "illustration": null,
+    "reason": "no source proposes a value"
+  },
+  "minimum_evaluable_coverage": {
+    "id": "O-9",
+    "owner_value": true,
+    "illustration": null,
+    "reason": "no source proposes a value"
+  },
+  "exclusion_reasons": [
+    "no-claim-comment",
+    "not-planned",
+    "duplicate",
+    "no-completion-evidence",
+    "outside-in-scope-repositories"
+  ],
+  "rejection_reasons": [
+    "invalid-json",
+    "impossible-event-order",
+    "conflicting-identity",
+    "negative-duration",
+    "non-finite-value",
+    "claim-estimate-unparseable"
+  ]
+}
diff --git a/.dev/estimation/README.md b/.dev/estimation/README.md
new file mode 100644
index 000000000..8d0ad7afc
--- /dev/null
+++ b/.dev/estimation/README.md
@@ -0,0 +1,23 @@
+# Claim-estimate evidence (issue 721, phase P0)
+
+This folder holds the evidence work for the claim effort estimate. It is project data and tools, not product code. Nothing here is read when a claim runs.
+
+## What lives where
+
+- `policy.json`: the measurement rules fixed before any figure is computed. Values that belong to Clay are stored as objects with `"owner_value": true` and an `illustration` (or `null` and a reason). They are shown as illustrations, never chosen.
+- `policy-hash.txt`: one line per version of `policy.json`, `<sha256> <reason>`. A build refuses to run when the file does not match the last line.
+- `tools/`: stdlib-only Python scripts and their tests. Run the tests with `uv run pytest .dev/estimation/tools -q`.
+- `dataset/<snapshot id>/`: committed data for public repositories (raw pages, `dataset.jsonl`, `rejects.jsonl`, `manifest.json`, table files).
+- `evidence/`: the written findings and the proposal for Clay.
+- `subsystems.json`, `preregistration.draft.json`: drafts that Clay reviews.
+
+## Local only (never committed)
+
+Everything under `local/` is excluded by `.gitignore`. It holds per-record data of any repository that is not public, raw JSON of such repositories, and the session-transcript interval and coverage files (transcripts are private to this host). Per-record active hours and table figures of public repositories are committed under `dataset/<snapshot id>/`. Committed files for a non-public repository hold counts and distributions only.
+
+## Rules in short
+
+- Effort is active working time. Wall-clock time appears only as a labelled upper bound.
+- Overhead (waiting for a human reply, interruptions, downtime) is measured separately and never folded into active time.
+- GitHub access is read-only and every call names its repository.
+- No message text is ever read from a transcript.
diff --git a/.dev/estimation/.gitignore b/.dev/estimation/.gitignore
new file mode 100644
index 000000000..51b4cfda1
--- /dev/null
+++ b/.dev/estimation/.gitignore
@@ -0,0 +1 @@
+local/
diff --git a/.dev/estimation/tools/__init__.py b/.dev/estimation/tools/__init__.py
new file mode 100644
index 000000000..e69de29bb
diff --git a/.dev/estimation/policy-hash.txt b/.dev/estimation/policy-hash.txt
new file mode 100644
index 000000000..16f42daef
--- /dev/null
+++ b/.dev/estimation/policy-hash.txt
@@ -0,0 +1 @@
+449217e2938f42861f2bdaddd2d27a6ea727891c6227e606f7707f12fa3be780 initial freeze
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/base-commit.txt b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/base-commit.txt
new file mode 100644
index 000000000..f5d4109d1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/base-commit.txt
@@ -0,0 +1 @@
+44e87731900b9f092110659e434603a23dafc869
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/untracked-baseline.txt b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/untracked-baseline.txt
new file mode 100644
index 000000000..db65c11b7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/untracked-baseline.txt
@@ -0,0 +1,126 @@
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/.transcript-head.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/.transcript-tail.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/base-selection.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/blind/variant-A.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/blind/variant-B.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/blind/variant-C.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/debate-transcript.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/diff-analysis.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/invariant-probe.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/merge-log.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/qual-pass1.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/qual-pass2.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/refactor-plan.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/return-contract.yaml
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round1-advocate-A.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round1-advocate-B.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round1-advocate-C.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round2-advocate-A.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round2-advocate-B.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round2-advocate-C.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round3-advocate-A.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round3-advocate-B.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round3-advocate-C.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/variant-1-opus-architect.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/variant-2-opus-analyzer.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/variant-3-haiku-backend.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/merged-spec.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/design-spec.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/enrichment/codebase-context.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/enrichment/research-deep.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/return-contract.yaml
+.dev/brainstorms/20261128-211731-claim-estimate-evidence/seed-brief.md
+.dev/issues/721/accuracy-check.md
+.dev/issues/721/analysis/analyze-claim.md
+.dev/issues/721/claim-comment.md
+.dev/issues/721/clickup.json
+.dev/issues/721/issue-summary.md
+.dev/issues/721/next-steps.md
+.dev/issues/721/recommend.md
+.dev/issues/721/scout.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/REPORT.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/base-selection.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/consensus-after-round2.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/diff-analysis.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/invariant-probe-raw.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/invariant-probe.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/merge-log.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/qual-pass1.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/qual-pass2.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/refactor-plan.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/return-contract.yaml
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/round1-advocate-1.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/round1-advocate-2.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/round2-advocate-1.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/round2-advocate-2.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/variant-1-original.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/variant-2-original.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/merged-output.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/merged-verdict.yaml
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/coverage-matrix.json
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/gaps.txt
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/inferred-rows.json
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/input-snapshot.yaml
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/legend.txt
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/t1-calibration.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tier_decision.yaml
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/build_report.sh
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/coverage_match.py
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/fill_report.sh
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/fix_dropped.py
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/make_briefs.sh
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/snapshot.py
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/verify_citations.py
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/metrics.json
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/return-contract.yaml
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/reviewer-briefs/reviewer-1.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/reviewer-briefs/reviewer-2.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/reviewer-cards/reviewer-1-card.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/reviewer-cards/reviewer-2-card.md
+.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/t1-card.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/REPORT.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/base-selection.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/consensus-after-round2.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/diff-analysis.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/invariant-probe-raw.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/invariant-probe.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/merge-log.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/qual-pass1.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/qual-pass2.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/refactor-plan.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/return-contract.yaml
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/round1-advocate-1.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/round1-advocate-2.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/round2-advocate-1.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/round2-advocate-2.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/variant-1-original.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/variant-2-original.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/merged-output.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/merged-verdict.yaml
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/coverage-matrix.json
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/evidence-validation.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/gaps.txt
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/inferred-rows.json
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/input-snapshot.yaml
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/rows-new.json
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tier_decision.yaml
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/build_report.sh
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/coverage_match.py
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/fix_dropped.py
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/make_briefs.sh
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/make_contract.py
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/snapshot.py
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/verify_citations.py
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/metrics.json
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/return-contract.yaml
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/reviewer-briefs/reviewer-1.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/reviewer-briefs/reviewer-2.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/reviewer-cards/reviewer-1-card.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/reviewer-cards/reviewer-2-card.md
+.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/t1-card.md
+.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/base-commit.txt
+.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/codegraph.md
+.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/retries/T1/q0-head
+.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/untracked-baseline.txt
+.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/progress.md
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/ignored-baseline.txt b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/ignored-baseline.txt
new file mode 100644
index 000000000..e69de29bb

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/estimation/.gitignore b/.dev/estimation/.gitignore
deleted file mode 100644
index 51b4cfda1..000000000
--- a/.dev/estimation/.gitignore
+++ /dev/null
@@ -1 +0,0 @@
-local/
diff --git a/.dev/estimation/README.md b/.dev/estimation/README.md
deleted file mode 100644
index 2857ee704..000000000
--- a/.dev/estimation/README.md
+++ /dev/null
@@ -1,23 +0,0 @@
-# Claim-estimate evidence (issue 721, phase P0)
-
-This folder holds the evidence work for the claim effort estimate. It is project data and tools, not product code. Nothing here is read when a claim runs.
-
-## What lives where
-
-- `policy.json`: the measurement rules fixed before any figure is computed. Values that belong to Clay are stored as objects with `"owner_value": true` and an `illustration` (or `null` and a reason). They are shown as illustrations, never chosen.
-- `policy-hash.txt`: one line per version of `policy.json`, `<sha256> <reason>`. A build refuses to run when the file does not match the last line.
-- `tools/`: stdlib-only Python scripts and their tests. Run the tests with `uv run pytest .dev/estimation/tools -q`.
-- `dataset/<snapshot id>/`: committed data for public repositories (raw pages, `dataset.jsonl`, `rejects.jsonl`, `manifest.json`, table files).
-- `evidence/`: the written findings and the proposal for Clay.
-- `subsystems.json`, `preregistration.draft.json`: drafts that Clay reviews.
-
-## Local only (never committed)
-
-Everything under `local/` is excluded by `.gitignore`. It holds per-record data of any repository that is not public, raw JSON of such repositories, and everything derived from session transcripts (transcripts are private to this host). Committed files for a non-public repository hold counts and distributions only.
-
-## Rules in short
-
-- Effort is active working time. Wall-clock time appears only as a labelled upper bound.
-- Overhead (waiting for a human reply, interruptions, downtime) is measured separately and never folded into active time.
-- GitHub access is read-only and every call names its repository.
-- No message text is ever read from a transcript.
diff --git a/.dev/estimation/policy-hash.txt b/.dev/estimation/policy-hash.txt
deleted file mode 100644
index 16f42daef..000000000
--- a/.dev/estimation/policy-hash.txt
+++ /dev/null
@@ -1 +0,0 @@
-449217e2938f42861f2bdaddd2d27a6ea727891c6227e606f7707f12fa3be780 initial freeze
diff --git a/.dev/estimation/policy.json b/.dev/estimation/policy.json
deleted file mode 100644
index c0f943e62..000000000
--- a/.dev/estimation/policy.json
+++ /dev/null
@@ -1,106 +0,0 @@
-{
-  "schema_version": "1",
-  "gap_rule": {
-    "rule": "min(gap, T)",
-    "meaning": "each gap between consecutive events adds at most T seconds of active time; T is an idle threshold"
-  },
-  "idle_thresholds_seconds": {
-    "id": "O-1",
-    "owner_value": true,
-    "illustration": [300, 900, 1800],
-    "note": "5, 15 and 30 minutes, the research example in the requirements; reported side by side, never chosen"
-  },
-  "clock_start": {
-    "events_in_precedence_order": [
-      "claim_comment",
-      "first_commit_of_linked_pull_request",
-      "first_attributed_transcript_event",
-      "watcher_and_worker_events_where_a_source_exists"
-    ],
-    "rule": "the earliest listed event is the start; the order only breaks ties"
-  },
-  "clock_end": {
-    "id": "O-2",
-    "owner_value": true,
-    "illustration": "merge of the last linked pull request, with the close time recorded beside it",
-    "close_only_issues": "issues with no linked merged pull request are their own population"
-  },
-  "pull_request_link_channels": [
-    "closing_reference",
-    "branch_named_issue_N",
-    "closing_keyword_in_body"
-  ],
-  "class_keys": {
-    "evidence_only": ["issue_type", "recorded_complexity_word"],
-    "draft_registry": ["issue_type", "complex_or_not_complex"]
-  },
-  "range_quantiles": {
-    "id": "O-6",
-    "owner_value": true,
-    "illustration": ["p25", "p50", "p75"],
-    "computation": "nearest rank: element floor((n-1)p) of the sorted list"
-  },
-  "sample_floor": {
-    "id": "O-3",
-    "owner_value": true,
-    "illustration": [5, 10, 15],
-    "note": "thin status is shown at each of these, labelled illustration; no single floor is applied"
-  },
-  "simple_medium_band_hours": {
-    "id": "O-5",
-    "owner_value": true,
-    "illustration": 4,
-    "note": "one advocate recommends 4 hours; shown for reference only"
-  },
-  "acquisition_retry_bound": {
-    "id": "O-18",
-    "owner_value": true,
-    "illustration": 3
-  },
-  "interruption_bound_seconds": {
-    "id": "A-4",
-    "owner_value": true,
-    "illustration": 7200,
-    "note": "a gap longer than this is an interruption, not a wait for a human reply"
-  },
-  "standard_allowance": {
-    "id": "A-5",
-    "owner_value": true,
-    "illustration": null,
-    "illustration_rule": "median, over records with complete coverage, of overhead hours divided by active hours, per component, rounded to the nearest 5 percentage points, at the middle idle threshold; no illustration when fewer than 5 records qualify",
-    "reason": "no source proposes a value"
-  },
-  "acceptance_margin": {
-    "id": "O-9",
-    "owner_value": true,
-    "illustration": null,
-    "reason": "no source proposes a value"
-  },
-  "confusion_cap": {
-    "id": "O-9",
-    "owner_value": true,
-    "illustration": null,
-    "reason": "no source proposes a value"
-  },
-  "minimum_evaluable_coverage": {
-    "id": "O-9",
-    "owner_value": true,
-    "illustration": null,
-    "reason": "no source proposes a value"
-  },
-  "exclusion_reasons": [
-    "no-claim-comment",
-    "not-planned",
-    "duplicate",
-    "no-completion-evidence",
-    "outside-in-scope-repositories"
-  ],
-  "rejection_reasons": [
-    "invalid-json",
-    "impossible-event-order",
-    "conflicting-identity",
-    "negative-duration",
-    "non-finite-value",
-    "claim-estimate-unparseable"
-  ]
-}
diff --git a/.dev/estimation/tools/__init__.py b/.dev/estimation/tools/__init__.py
deleted file mode 100644
index e69de29bb..000000000
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/base-commit.txt b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/base-commit.txt
deleted file mode 100644
index f5d4109d1..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/base-commit.txt
+++ /dev/null
@@ -1 +0,0 @@
-44e87731900b9f092110659e434603a23dafc869
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/ignored-baseline.txt b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/ignored-baseline.txt
deleted file mode 100644
index e69de29bb..000000000
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/untracked-baseline.txt b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/untracked-baseline.txt
deleted file mode 100644
index db65c11b7..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/untracked-baseline.txt
+++ /dev/null
@@ -1,126 +0,0 @@
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/.transcript-head.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/.transcript-tail.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/base-selection.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/blind/variant-A.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/blind/variant-B.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/blind/variant-C.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/debate-transcript.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/diff-analysis.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/invariant-probe.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/merge-log.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/qual-pass1.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/qual-pass2.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/refactor-plan.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/return-contract.yaml
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round1-advocate-A.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round1-advocate-B.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round1-advocate-C.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round2-advocate-A.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round2-advocate-B.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round2-advocate-C.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round3-advocate-A.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round3-advocate-B.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/round3-advocate-C.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/variant-1-opus-architect.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/variant-2-opus-analyzer.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/variant-3-haiku-backend.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/merged-spec.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/design-spec.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/enrichment/codebase-context.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/enrichment/research-deep.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/return-contract.yaml
-.dev/brainstorms/20261128-211731-claim-estimate-evidence/seed-brief.md
-.dev/issues/721/accuracy-check.md
-.dev/issues/721/analysis/analyze-claim.md
-.dev/issues/721/claim-comment.md
-.dev/issues/721/clickup.json
-.dev/issues/721/issue-summary.md
-.dev/issues/721/next-steps.md
-.dev/issues/721/recommend.md
-.dev/issues/721/scout.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/REPORT.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/base-selection.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/consensus-after-round2.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/diff-analysis.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/invariant-probe-raw.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/invariant-probe.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/merge-log.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/qual-pass1.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/qual-pass2.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/refactor-plan.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/return-contract.yaml
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/round1-advocate-1.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/round1-advocate-2.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/round2-advocate-1.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/round2-advocate-2.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/variant-1-original.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/adversarial/variant-2-original.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/merged-output.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/merged-verdict.yaml
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/coverage-matrix.json
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/gaps.txt
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/inferred-rows.json
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/input-snapshot.yaml
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/legend.txt
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/t1-calibration.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tier_decision.yaml
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/build_report.sh
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/coverage_match.py
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/fill_report.sh
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/fix_dropped.py
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/make_briefs.sh
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/snapshot.py
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/artifacts/tools/verify_citations.py
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/metrics.json
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/return-contract.yaml
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/reviewer-briefs/reviewer-1.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/reviewer-briefs/reviewer-2.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/reviewer-cards/reviewer-1-card.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/reviewer-cards/reviewer-2-card.md
-.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/t1-card.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/REPORT.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/base-selection.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/consensus-after-round2.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/diff-analysis.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/invariant-probe-raw.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/invariant-probe.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/merge-log.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/qual-pass1.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/qual-pass2.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/refactor-plan.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/return-contract.yaml
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/round1-advocate-1.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/round1-advocate-2.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/round2-advocate-1.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/round2-advocate-2.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/variant-1-original.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/adversarial/variant-2-original.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/merged-output.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/adversarial/merged-verdict.yaml
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/coverage-matrix.json
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/evidence-validation.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/gaps.txt
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/inferred-rows.json
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/input-snapshot.yaml
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/rows-new.json
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tier_decision.yaml
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/build_report.sh
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/coverage_match.py
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/fix_dropped.py
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/make_briefs.sh
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/make_contract.py
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/snapshot.py
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/artifacts/tools/verify_citations.py
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/metrics.json
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/return-contract.yaml
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/reviewer-briefs/reviewer-1.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/reviewer-briefs/reviewer-2.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/reviewer-cards/reviewer-1-card.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/reviewer-cards/reviewer-2-card.md
-.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/t1-card.md
-.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/base-commit.txt
-.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/codegraph.md
-.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/retries/T1/q0-head
-.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/untracked-baseline.txt
-.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/progress.md

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=.dev/estimation/README.md:16 anchor=.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/TASK-WF-designSpecR1-20261129-033303.md:23 chk=n,y,n,n family=readme-local-scope fix=Reword README line 16: local/ holds per-record data and raw JSON of non-public repositories plus the transcript interval and coverage files; per-record active hours and table figures of public repositories are committed under dataset/<snapshot id>/ first=A1 origin=new: README line 16 says local/ holds "everything derived from session transcripts"; the plan says only transcript-derived figures of a NON-public repository are local-only (plan line 23).

Saved-probe re-check hit locations (may be empty): probe-1-1 readme-local-scope:
14:## Local only (never committed)
16:Everything under `local/` is excluded by `.gitignore`. It holds per-record data of any repository that is not public, raw JSON of such repositories, and the session-transcript interval and coverage files (transcripts are private to this host). Per-record active hours and table figures of public repositories are committed under `dataset/<snapshot id>/`. Committed files for a non-public repository hold counts and distributions only.
23:- No message text is ever read from a transcript.


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
