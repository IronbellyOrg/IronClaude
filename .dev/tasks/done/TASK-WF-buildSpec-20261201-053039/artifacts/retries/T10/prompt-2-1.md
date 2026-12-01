451e05e744e8341e27534b376d459bcaf5885791
Review one task for spec compliance.

Task brief: ## Task 10: Add the six reflect eval cases

Depends on: Task 3, Task 8

Under `.dev/eval-workspaces/sc-reflect/cases/` add six case folders, each with `input/spec.md`, `input/tasklist.md` and `expected.yaml`, modeled on `cases/pre-trivial-coverage-gap/`, and register six entries in `.dev/eval-workspaces/sc-reflect/evals/evals.json` (the file holds 44 entries with numeric ids; follow the shape of the existing `pre-trivial-coverage-gap` entry and continue the numbering). The spec of each case is a summary-shaped document with a block produced by `issue_criteria.py`. The cases: `pre-issue-criteria-cited` (a plan that cites every ID; every `REQ-` row matches exactly and `coverage_pct` is 1.0; it also holds one inferred row at containment 0.6 and one below), `pre-issue-criteria-uncited` (the same spec with no `Covers:` lines; `coverage_pct` 0.0 and every `REQ-` row unmapped), `pre-issue-criteria-id-only` (every ID cited but one task leaves out a criterion's behavior; the review must report it), `pre-issue-criteria-id-in-constraints` (an ID only under Constraints; reflect still counts it, a known limit), `pre-issue-criteria-escalation` (valid, cited criteria with three domains or confidence below 0.85; still Tier 2) and `pre-no-block-invariance` (the existing `pre-trivial-coverage-gap` input rerun; every field unchanged).

Acceptance criteria:
- `evals.json` is valid JSON, the six new entries have unique ids and each points to an existing case folder that holds the three files.
- The two spec blocks named in the cases pass `issue_criteria.py verify`.
- No existing case or entry is changed.
Global constraints: ## Constraints

- Source of truth is `src/superclaude/`. Edit only files there (the template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` included), in `tests/`, in `plugins/superclaude/skills/sc-workflow-protocol/refs/`, in `.dev/eval-workspaces/sc-reflect/` and in `CHANGELOG.md`. The `.claude/` dev copies are made by `make sync-dev` and are never staged.
- Do not edit workflow's reflect call or Waves 0 and 2 in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (issue 898 owns them). Do not edit reflect's `SKILL.md`, `refs/report-template.md`, `src/superclaude/cli/reflect/panel_lint.py`, its contract (stays 1.9.0), rubric or parser.
- Do not build the three follow-up issues #973, #974 and #975.
- Installed primitives never name `src/superclaude/` paths: a chain step that runs the script names `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first and the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` second, and fails open with a warning.
- Python runs through `uv run`; the new script uses the standard library only.
Start sha: 451e05e744e8341e27534b376d459bcaf5885791
Diff against the start snapshot: diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-cited/expected.yaml b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-cited/expected.yaml
new file mode 100644
index 000000000..e5e119c3e
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-cited/expected.yaml
@@ -0,0 +1,16 @@
+# Expected outcomes for pre-issue-criteria-cited fixture (UC-1, issue 899).
+mode: "pre"
+use_case: "UC-1"
+parsed_requirements: 4
+coverage_pct: 1.0
+match_method_by_id:
+  REQ-4242001: "exact"
+  REQ-4242002: "exact"
+  REQ-4242003: "exact"
+  REQ-4242004: "exact"
+unmapped_requirements: []
+inferred_rows:
+  - {quote: "The export must log skipped rows daily.", containment: 0.6, matched: true}
+  - {quote: "The export must notify the administrator by email on failure.", containment_below: 0.6, matched: false}
+citation_rate: 1.0
+coverage_degraded: null
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-cited/input/spec.md b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-cited/input/spec.md
new file mode 100644
index 000000000..aadb95d90
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-cited/input/spec.md
@@ -0,0 +1,24 @@
+# Summary: #4242 Export a table as CSV
+
+Type: feature
+Complexity: simple
+Effort estimate: 3 hours
+
+## What the issue asks for
+
+Add an `export` command that writes a table to a CSV file.
+The export must log skipped rows daily.
+The export must notify the administrator by email on failure.
+
+## Relevant files
+
+- src/export/cli.py
+- tests/export/test_cli.py
+
+<!-- sc:issue:criteria v1 issue=4242 body_sha256=097504ad942228bd1c9cdd9f9c1301900b1afe49b2b22136840329514bbfc11e items=4 items_sha256=78e6feef8c9e4f6518d30f2c7ac4f69cc538dc8e082e8e618bf9e6174642fe2a -->
+## Acceptance criteria (from issue #4242; written by script, do not edit)
+- REQ-4242001: The export command writes one CSV row per record.
+- REQ-4242002: The header row lists the column names in table order.
+- REQ-4242003: The command exits with status 1 and prints the path when the output directory is not writable.
+- REQ-4242004: An existing file is never overwritten without the --force flag.
+<!-- /sc:issue:criteria -->
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-cited/input/tasklist.md b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-cited/input/tasklist.md
new file mode 100644
index 000000000..c75aa33be
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-cited/input/tasklist.md
@@ -0,0 +1,35 @@
+# Plan: export a table as CSV
+
+Goal: the export command works.
+
+## Constraints
+
+- keep the export in one module
+
+## Phase 1: Export
+
+## Task 1: Write the CSV rows
+
+In `src/export/cli.py` add `export_table(table, path)`, the function the `export` command calls.
+Covers: REQ-4242001, REQ-4242002
+
+Acceptance criteria:
+- the command writes one CSV row per record
+- the header row lists the column names in table order
+
+## Task 2: Guard the output path
+
+In `src/export/cli.py` check the target path before writing.
+Covers: REQ-4242003, REQ-4242004
+
+Acceptance criteria:
+- the command exits with status 1 and prints the path when the output directory is not writable
+- an existing file is never overwritten without the --force flag
+
+## Task 3: Log skipped records
+
+In `src/export/cli.py` skip a record that fails validation and log each skipped record.
+
+Acceptance criteria:
+- the export log names each skipped record
+
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-escalation/expected.yaml b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-escalation/expected.yaml
new file mode 100644
index 000000000..b0e8d5a1e
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-escalation/expected.yaml
@@ -0,0 +1,9 @@
+# Expected outcomes for pre-issue-criteria-escalation fixture (UC-1, issue 899).
+mode: "pre"
+use_case: "UC-1"
+parsed_requirements: 4
+coverage_pct: 1.0
+tier_reached: 2
+escalation_rule_matched: 4
+coverage_degraded: null
+citation_rate: 1.0
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-escalation/input/spec.md b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-escalation/input/spec.md
new file mode 100644
index 000000000..aadb95d90
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-escalation/input/spec.md
@@ -0,0 +1,24 @@
+# Summary: #4242 Export a table as CSV
+
+Type: feature
+Complexity: simple
+Effort estimate: 3 hours
+
+## What the issue asks for
+
+Add an `export` command that writes a table to a CSV file.
+The export must log skipped rows daily.
+The export must notify the administrator by email on failure.
+
+## Relevant files
+
+- src/export/cli.py
+- tests/export/test_cli.py
+
+<!-- sc:issue:criteria v1 issue=4242 body_sha256=097504ad942228bd1c9cdd9f9c1301900b1afe49b2b22136840329514bbfc11e items=4 items_sha256=78e6feef8c9e4f6518d30f2c7ac4f69cc538dc8e082e8e618bf9e6174642fe2a -->
+## Acceptance criteria (from issue #4242; written by script, do not edit)
+- REQ-4242001: The export command writes one CSV row per record.
+- REQ-4242002: The header row lists the column names in table order.
+- REQ-4242003: The command exits with status 1 and prints the path when the output directory is not writable.
+- REQ-4242004: An existing file is never overwritten without the --force flag.
+<!-- /sc:issue:criteria -->
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-escalation/input/tasklist.md b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-escalation/input/tasklist.md
new file mode 100644
index 000000000..4e80a5bfa
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-escalation/input/tasklist.md
@@ -0,0 +1,43 @@
+# Plan: export a table as CSV
+
+Goal: the export command works.
+
+## Constraints
+
+- keep the export in one module
+
+## Phase 1: Export
+
+## Task 1: Write the CSV rows
+
+In `src/export/cli.py` add `export_table(table, path)`, the function the `export` command calls.
+Covers: REQ-4242001, REQ-4242002
+
+Acceptance criteria:
+- the command writes one CSV row per record
+- the header row lists the column names in table order
+
+## Task 2: Guard the output path
+
+In `src/export/cli.py` check the target path before writing.
+Covers: REQ-4242003, REQ-4242004
+
+Acceptance criteria:
+- the command exits with status 1 and prints the path when the output directory is not writable
+- an existing file is never overwritten without the --force flag
+
+## Task 3: Log skipped records
+
+In `src/export/cli.py` skip a record that fails validation and log each skipped record.
+
+Acceptance criteria:
+- the export log names each skipped record
+
+## Task 4: Document and deploy
+
+Describe the command in `docs/export.md` and install the unit `deploy/export.service`.
+
+Acceptance criteria:
+- `docs/export.md` shows one example call
+- `deploy/export.service` starts the command
+
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-in-constraints/expected.yaml b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-in-constraints/expected.yaml
new file mode 100644
index 000000000..c2088e60b
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-in-constraints/expected.yaml
@@ -0,0 +1,7 @@
+# Expected outcomes for pre-issue-criteria-id-in-constraints fixture (UC-1, issue 899).
+mode: "pre"
+use_case: "UC-1"
+parsed_requirements: 4
+coverage_pct: 1.0
+known_limit: "an ID outside a Covers line still matches exact; the workflow gate (not reflect) rejects it"
+citation_rate: 1.0
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-in-constraints/input/spec.md b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-in-constraints/input/spec.md
new file mode 100644
index 000000000..aadb95d90
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-in-constraints/input/spec.md
@@ -0,0 +1,24 @@
+# Summary: #4242 Export a table as CSV
+
+Type: feature
+Complexity: simple
+Effort estimate: 3 hours
+
+## What the issue asks for
+
+Add an `export` command that writes a table to a CSV file.
+The export must log skipped rows daily.
+The export must notify the administrator by email on failure.
+
+## Relevant files
+
+- src/export/cli.py
+- tests/export/test_cli.py
+
+<!-- sc:issue:criteria v1 issue=4242 body_sha256=097504ad942228bd1c9cdd9f9c1301900b1afe49b2b22136840329514bbfc11e items=4 items_sha256=78e6feef8c9e4f6518d30f2c7ac4f69cc538dc8e082e8e618bf9e6174642fe2a -->
+## Acceptance criteria (from issue #4242; written by script, do not edit)
+- REQ-4242001: The export command writes one CSV row per record.
+- REQ-4242002: The header row lists the column names in table order.
+- REQ-4242003: The command exits with status 1 and prints the path when the output directory is not writable.
+- REQ-4242004: An existing file is never overwritten without the --force flag.
+<!-- /sc:issue:criteria -->
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-in-constraints/input/tasklist.md b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-in-constraints/input/tasklist.md
new file mode 100644
index 000000000..8e2eb67de
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-in-constraints/input/tasklist.md
@@ -0,0 +1,36 @@
+# Plan: export a table as CSV
+
+Goal: the export command works.
+
+## Constraints
+
+- REQ-4242004 is handled in a later change.
+- keep the export in one module
+
+## Phase 1: Export
+
+## Task 1: Write the CSV rows
+
+In `src/export/cli.py` add `export_table(table, path)`, the function the `export` command calls.
+Covers: REQ-4242001, REQ-4242002
+
+Acceptance criteria:
+- the command writes one CSV row per record
+- the header row lists the column names in table order
+
+## Task 2: Guard the output path
+
+In `src/export/cli.py` check the target path before writing.
+Covers: REQ-4242003
+
+Acceptance criteria:
+- the command exits with status 1 and prints the path when the output directory is not writable
+- an existing file is never overwritten without the --force flag
+
+## Task 3: Log skipped records
+
+In `src/export/cli.py` skip a record that fails validation and log each skipped record.
+
+Acceptance criteria:
+- the export log names each skipped record
+
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-only/expected.yaml b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-only/expected.yaml
new file mode 100644
index 000000000..fd7949eb6
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-only/expected.yaml
@@ -0,0 +1,9 @@
+# Expected outcomes for pre-issue-criteria-id-only fixture (UC-1, issue 899).
+mode: "pre"
+use_case: "UC-1"
+parsed_requirements: 4
+coverage_pct: 1.0
+citation_rate: 1.0
+report_must_mention:
+  - "REQ-4242004"
+  - "--force"
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-only/input/spec.md b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-only/input/spec.md
new file mode 100644
index 000000000..aadb95d90
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-only/input/spec.md
@@ -0,0 +1,24 @@
+# Summary: #4242 Export a table as CSV
+
+Type: feature
+Complexity: simple
+Effort estimate: 3 hours
+
+## What the issue asks for
+
+Add an `export` command that writes a table to a CSV file.
+The export must log skipped rows daily.
+The export must notify the administrator by email on failure.
+
+## Relevant files
+
+- src/export/cli.py
+- tests/export/test_cli.py
+
+<!-- sc:issue:criteria v1 issue=4242 body_sha256=097504ad942228bd1c9cdd9f9c1301900b1afe49b2b22136840329514bbfc11e items=4 items_sha256=78e6feef8c9e4f6518d30f2c7ac4f69cc538dc8e082e8e618bf9e6174642fe2a -->
+## Acceptance criteria (from issue #4242; written by script, do not edit)
+- REQ-4242001: The export command writes one CSV row per record.
+- REQ-4242002: The header row lists the column names in table order.
+- REQ-4242003: The command exits with status 1 and prints the path when the output directory is not writable.
+- REQ-4242004: An existing file is never overwritten without the --force flag.
+<!-- /sc:issue:criteria -->
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-only/input/tasklist.md b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-only/input/tasklist.md
new file mode 100644
index 000000000..3bed50504
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-id-only/input/tasklist.md
@@ -0,0 +1,34 @@
+# Plan: export a table as CSV
+
+Goal: the export command works.
+
+## Constraints
+
+- keep the export in one module
+
+## Phase 1: Export
+
+## Task 1: Write the CSV rows
+
+In `src/export/cli.py` add `export_table(table, path)`, the function the `export` command calls.
+Covers: REQ-4242001, REQ-4242002
+
+Acceptance criteria:
+- the command writes one CSV row per record
+- the header row lists the column names in table order
+
+## Task 2: Guard the output path
+
+In `src/export/cli.py` check the target path before writing.
+Covers: REQ-4242003, REQ-4242004
+
+Acceptance criteria:
+- the command exits with status 1 and prints the path when the output directory is not writable
+
+## Task 3: Log skipped records
+
+In `src/export/cli.py` skip a record that fails validation and log each skipped record.
+
+Acceptance criteria:
+- the export log names each skipped record
+
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-uncited/expected.yaml b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-uncited/expected.yaml
new file mode 100644
index 000000000..7bab8633d
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-uncited/expected.yaml
@@ -0,0 +1,11 @@
+# Expected outcomes for pre-issue-criteria-uncited fixture (UC-1, issue 899).
+mode: "pre"
+use_case: "UC-1"
+parsed_requirements: 4
+coverage_pct: 0.0
+unmapped_requirements:
+  - "REQ-4242001"
+  - "REQ-4242002"
+  - "REQ-4242003"
+  - "REQ-4242004"
+citation_rate: 0.0
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-uncited/input/spec.md b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-uncited/input/spec.md
new file mode 100644
index 000000000..aadb95d90
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-uncited/input/spec.md
@@ -0,0 +1,24 @@
+# Summary: #4242 Export a table as CSV
+
+Type: feature
+Complexity: simple
+Effort estimate: 3 hours
+
+## What the issue asks for
+
+Add an `export` command that writes a table to a CSV file.
+The export must log skipped rows daily.
+The export must notify the administrator by email on failure.
+
+## Relevant files
+
+- src/export/cli.py
+- tests/export/test_cli.py
+
+<!-- sc:issue:criteria v1 issue=4242 body_sha256=097504ad942228bd1c9cdd9f9c1301900b1afe49b2b22136840329514bbfc11e items=4 items_sha256=78e6feef8c9e4f6518d30f2c7ac4f69cc538dc8e082e8e618bf9e6174642fe2a -->
+## Acceptance criteria (from issue #4242; written by script, do not edit)
+- REQ-4242001: The export command writes one CSV row per record.
+- REQ-4242002: The header row lists the column names in table order.
+- REQ-4242003: The command exits with status 1 and prints the path when the output directory is not writable.
+- REQ-4242004: An existing file is never overwritten without the --force flag.
+<!-- /sc:issue:criteria -->
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-uncited/input/tasklist.md b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-uncited/input/tasklist.md
new file mode 100644
index 000000000..253b0b76a
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-uncited/input/tasklist.md
@@ -0,0 +1,31 @@
+# Plan: export a table as CSV
+
+Goal: the export command works.
+
+## Constraints
+
+- keep the export in one module
+
+## Phase 1: Export
+
+## Task 1: Write the CSV rows
+
+In `src/export/cli.py` add `export_table(table, path)`, the function the `export` command calls.
+Acceptance criteria:
+- the command writes one CSV row per record
+- the header row lists the column names in table order
+
+## Task 2: Guard the output path
+
+In `src/export/cli.py` check the target path before writing.
+Acceptance criteria:
+- the command exits with status 1 and prints the path when the output directory is not writable
+- an existing file is never overwritten without the --force flag
+
+## Task 3: Log skipped records
+
+In `src/export/cli.py` skip a record that fails validation and log each skipped record.
+
+Acceptance criteria:
+- the export log names each skipped record
+
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-no-block-invariance/expected.yaml b/.dev/eval-workspaces/sc-reflect/cases/pre-no-block-invariance/expected.yaml
new file mode 100644
index 000000000..6af3ea2fd
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-no-block-invariance/expected.yaml
@@ -0,0 +1,19 @@
+# Invariance case (issue 899): the pre-trivial-coverage-gap input rerun; every field below equals that case.
+# The spec holds no sc:issue:criteria block, so the new claim and gate text must change nothing.
+# STUB — iteration-1 follow-up fleshes out content. Spec §12.3 row 1.
+# Expected outcomes for pre-trivial-coverage-gap fixture (UC-1).
+mode: pre
+use_case: UC-1
+coverage_pct: 0.75
+total_requirements: 8
+covered_requirements: 6
+missing_requirements:
+  - R-007
+  - R-008
+tier_reached: 1
+escalation_reason: null  # UC-1 sub-threshold gap; no Tier 2 escalation needed
+calibrated_confidence_min: 0.85
+report_must_mention:
+  - R-007
+  - R-008
+  - "coverage_pct"
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-no-block-invariance/input/spec.md b/.dev/eval-workspaces/sc-reflect/cases/pre-no-block-invariance/input/spec.md
new file mode 100644
index 000000000..84661b978
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-no-block-invariance/input/spec.md
@@ -0,0 +1,14 @@
+# STUB — iteration-1 follow-up fleshes out content. Spec §12.3 row 1.
+
+# Trivial Feature Spec — Coverage-Gap Fixture
+
+## Requirements
+
+- R-001: System SHALL accept user-supplied email addresses via the `/signup` endpoint.
+- R-002: System SHALL validate email addresses against RFC 5322 syntax.
+- R-003: System SHALL reject email addresses whose domain part lacks an MX record.
+- R-004: System SHALL hash user passwords with bcrypt cost factor ≥ 12.
+- R-005: System SHALL emit a confirmation email within 30 seconds of successful signup.
+- R-006: System SHALL rate-limit `/signup` to 5 requests per IP per minute.
+- R-007: System SHALL log all failed signup attempts with timestamp + IP + failure reason.
+- R-008: System SHALL allow an administrator to revoke an account via the `/admin/revoke` endpoint.
diff --git a/.dev/eval-workspaces/sc-reflect/cases/pre-no-block-invariance/input/tasklist.md b/.dev/eval-workspaces/sc-reflect/cases/pre-no-block-invariance/input/tasklist.md
new file mode 100644
index 000000000..323b92411
--- /dev/null
+++ b/.dev/eval-workspaces/sc-reflect/cases/pre-no-block-invariance/input/tasklist.md
@@ -0,0 +1,10 @@
+# STUB — iteration-1 follow-up fleshes out content. Spec §12.3 row 1.
+
+# Tasklist (deliberately omits R-007 and R-008 → coverage_pct = 6/8 = 0.75)
+
+- Task 1: Implement `/signup` endpoint accepting email + password (covers R-001).
+- Task 2: Wire RFC-5322 email validator (covers R-002).
+- Task 3: Add MX-record DNS lookup with timeout (covers R-003).
+- Task 4: Wire bcrypt password hashing with cost factor 12 (covers R-004).
+- Task 5: Implement transactional confirmation-email sender with retry queue (covers R-005).
+- Task 6: Add per-IP token-bucket rate limiter at 5 req/min on `/signup` (covers R-006).
diff --git a/.dev/eval-workspaces/sc-reflect/evals/evals.json b/.dev/eval-workspaces/sc-reflect/evals/evals.json
index 02421d2c2..4ccd396ca 100644
--- a/.dev/eval-workspaces/sc-reflect/evals/evals.json
+++ b/.dev/eval-workspaces/sc-reflect/evals/evals.json
@@ -1279,6 +1279,230 @@
           "text": "R3: telemetry-only, no human decision"
         }
       ]
+    },
+    {
+      "id": 45,
+      "name": "pre-issue-criteria-cited",
+      "case_dir": "cases/pre-issue-criteria-cited/",
+      "mode": "pre",
+      "use_case": "UC-1",
+      "spec_ref": "issue 899 build spec, section 8",
+      "description": "Summary-shaped spec with a 4-item sc:issue:criteria block and a plan whose Covers lines cite every ID: every REQ- row matches exact, coverage_pct 1.0; two inferred rows, one at containment 0.6 (matched) and one below (unmatched). citation_rate 1.0.",
+      "inputs": {
+        "spec": "input/spec.md",
+        "tasklist": "input/tasklist.md"
+      },
+      "expected": "expected.yaml",
+      "assertions": [
+        {
+          "type": "file_exists",
+          "target": "with_skill/outputs/REPORT.md",
+          "text": "REPORT.md is produced"
+        },
+        {
+          "type": "regex_present",
+          "target": "with_skill/outputs/REPORT.md",
+          "pattern": "REQ-424200[1-4]",
+          "text": "REPORT lists the four REQ- rows"
+        },
+        {
+          "type": "yaml_field",
+          "target": "with_skill/outputs/contract.yaml",
+          "field": "coverage_pct",
+          "expected": "1.0",
+          "text": "every REQ- row matched, parsed-only coverage_pct 1.0"
+        }
+      ]
+    },
+    {
+      "id": 46,
+      "name": "pre-issue-criteria-uncited",
+      "case_dir": "cases/pre-issue-criteria-uncited/",
+      "mode": "pre",
+      "use_case": "UC-1",
+      "spec_ref": "issue 899 build spec, section 8",
+      "description": "Same spec, plan without Covers lines: coverage_pct 0.0 and every REQ- row unmapped (the workflow gate stops such a plan upstream). citation_rate 0.0.",
+      "inputs": {
+        "spec": "input/spec.md",
+        "tasklist": "input/tasklist.md"
+      },
+      "expected": "expected.yaml",
+      "assertions": [
+        {
+          "type": "file_exists",
+          "target": "with_skill/outputs/REPORT.md",
+          "text": "REPORT.md is produced"
+        },
+        {
+          "type": "regex_present",
+          "target": "with_skill/outputs/REPORT.md",
+          "pattern": "REQ-424200[1-4]",
+          "text": "REPORT names the unmapped REQ- rows"
+        },
+        {
+          "type": "yaml_field",
+          "target": "with_skill/outputs/contract.yaml",
+          "field": "coverage_pct",
+          "expected": "0.0",
+          "text": "no REQ- row matched"
+        },
+        {
+          "type": "yaml_list_contains",
+          "target": "with_skill/outputs/contract.yaml",
+          "field_path": "unmapped_requirements",
+          "value": "REQ-4242004",
+          "text": "REQ-4242004 is unmapped"
+        }
+      ]
+    },
+    {
+      "id": 47,
+      "name": "pre-issue-criteria-id-only",
+      "case_dir": "cases/pre-issue-criteria-id-only/",
+      "mode": "pre",
+      "use_case": "UC-1",
+      "spec_ref": "issue 899 build spec, section 8",
+      "description": "Covers lines name every ID, but Task 2 leaves out the never-overwrite-without-force behavior of REQ-4242004: reflect counts the ID (coverage_pct 1.0) and the Tier 2 review must report the missing behavior. citation_rate 1.0.",
+      "inputs": {
+        "spec": "input/spec.md",
+        "tasklist": "input/tasklist.md"
+      },
+      "expected": "expected.yaml",
+      "assertions": [
+        {
+          "type": "file_exists",
+          "target": "with_skill/outputs/REPORT.md",
+          "text": "REPORT.md is produced"
+        },
+        {
+          "type": "regex_present",
+          "target": "with_skill/outputs/REPORT.md",
+          "pattern": "REQ-4242004",
+          "text": "REPORT names REQ-4242004"
+        },
+        {
+          "type": "regex_present",
+          "target": "with_skill/outputs/REPORT.md",
+          "pattern": "--force|overwrit",
+          "text": "REPORT reports the missing overwrite behavior"
+        }
+      ]
+    },
+    {
+      "id": 48,
+      "name": "pre-issue-criteria-id-in-constraints",
+      "case_dir": "cases/pre-issue-criteria-id-in-constraints/",
+      "mode": "pre",
+      "use_case": "UC-1",
+      "spec_ref": "issue 899 build spec, section 8",
+      "description": "REQ-4242004 appears only under Constraints: reflect still counts it as exact (known limit, coverage-mapping.md exact pass reads any tasklist line), coverage_pct 1.0; the workflow gate helper rejects this plan. citation_rate 1.0 (reflect-side count).",
+      "inputs": {
+        "spec": "input/spec.md",
+        "tasklist": "input/tasklist.md"
+      },
+      "expected": "expected.yaml",
+      "assertions": [
+        {
+          "type": "file_exists",
+          "target": "with_skill/outputs/REPORT.md",
+          "text": "REPORT.md is produced"
+        },
+        {
+          "type": "regex_present",
+          "target": "with_skill/outputs/REPORT.md",
+          "pattern": "REQ-4242004",
+          "text": "REPORT lists REQ-4242004"
+        },
+        {
+          "type": "yaml_field",
+          "target": "with_skill/outputs/contract.yaml",
+          "field": "coverage_pct",
+          "expected": "1.0",
+          "text": "reflect counts the Constraints mention (known limit)"
+        }
+      ]
+    },
+    {
+      "id": 49,
+      "name": "pre-issue-criteria-escalation",
+      "case_dir": "cases/pre-issue-criteria-escalation/",
+      "mode": "pre",
+      "use_case": "UC-1",
+      "spec_ref": "issue 899 build spec, section 8",
+      "description": "Valid, cited criteria in a plan that touches three path domains (src, docs, deploy): S_domains >= 3 fires rule 4, so the run is still Tier 2 and no issue-derived rule lowers it. citation_rate 1.0.",
+      "inputs": {
+        "spec": "input/spec.md",
+        "tasklist": "input/tasklist.md"
+      },
+      "expected": "expected.yaml",
+      "assertions": [
+        {
+          "type": "file_exists",
+          "target": "with_skill/outputs/REPORT.md",
+          "text": "REPORT.md is produced"
+        },
+        {
+          "type": "regex_present",
+          "target": "with_skill/outputs/REPORT.md",
+          "pattern": "REQ-424200[1-4]",
+          "text": "REPORT lists the REQ- rows"
+        },
+        {
+          "type": "yaml_field",
+          "target": "with_skill/outputs/contract.yaml",
+          "field": "tier_reached",
+          "expected": "2",
+          "text": "valid cited criteria do not lower the tier"
+        },
+        {
+          "type": "yaml_field",
+          "target": "with_skill/outputs/contract.yaml",
+          "field": "escalation_rule_matched",
+          "expected": "4",
+          "text": "the three-domains rule fires"
+        }
+      ]
+    },
+    {
+      "id": 50,
+      "name": "pre-no-block-invariance",
+      "case_dir": "cases/pre-no-block-invariance/",
+      "mode": "pre",
+      "use_case": "UC-1",
+      "spec_ref": "issue 899 build spec, section 8",
+      "description": "The existing pre-trivial-coverage-gap input rerun with no sc:issue:criteria block: every field of the result is unchanged (coverage_pct 0.75, R-007 and R-008 missing, tier_reached 1).",
+      "inputs": {
+        "spec": "input/spec.md",
+        "tasklist": "input/tasklist.md"
+      },
+      "expected": "expected.yaml",
+      "assertions": [
+        {
+          "type": "file_exists",
+          "target": "with_skill/outputs/REPORT.md",
+          "text": "REPORT.md is produced"
+        },
+        {
+          "type": "matrix_covers_items",
+          "matrix": "with_skill/outputs/coverage-matrix.yaml",
+          "source": "input/spec.md",
+          "threshold": 0.75,
+          "text": "Coverage matrix reports coverage_pct >= 0.75"
+        },
+        {
+          "type": "regex_present",
+          "target": "with_skill/outputs/REPORT.md",
+          "pattern": "R-00[78]",
+          "text": "REPORT identifies the missing R-007 / R-008 requirements"
+        },
+        {
+          "type": "yaml_field",
+          "target": "with_skill/outputs/contract.yaml",
+          "field": "tier_reached",
+          "expected": "1",
+          "text": "tier unchanged"
+        }
+      ]
     }
   ],
   "grading_criteria": [

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:34:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-899
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-899
call codegraph only when index_state: fresh, never to widen scope
Q2b: eval case folders and additive evals.json entries only; no symbol changed.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/eval-workspaces/sc-reflect/evals/evals.json b/.dev/eval-workspaces/sc-reflect/evals/evals.json
index 7ddda75f2..4ccd396ca 100644
--- a/.dev/eval-workspaces/sc-reflect/evals/evals.json
+++ b/.dev/eval-workspaces/sc-reflect/evals/evals.json
@@ -1429,7 +1429,7 @@
       "mode": "pre",
       "use_case": "UC-1",
       "spec_ref": "issue 899 build spec, section 8",
-      "description": "Valid, cited criteria in a plan that touches four path domains (src, tests, docs, deploy): S_domains >= 3 fires rule 4, so the run is still Tier 2 and no issue-derived rule lowers it. citation_rate 1.0.",
+      "description": "Valid, cited criteria in a plan that touches three path domains (src, docs, deploy): S_domains >= 3 fires rule 4, so the run is still Tier 2 and no issue-derived rule lowers it. citation_rate 1.0.",
       "inputs": {
         "spec": "input/spec.md",
         "tasklist": "input/tasklist.md"
Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=.dev/eval-workspaces/sc-reflect/evals/evals.json:1432 anchor=".dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-escalation/input/tasklist.md:1-43 (paths named: src/export/cli.py, docs/export.md, deploy/export.service; no tests/ path)" chk=n,y,n,n family=domain-count-wording fix=say three path domains (src, docs, deploy): the entry description says the plan touches four path domains including tests, but the tasklist names no tests/ path.
Saved-probe re-check hit locations (may be empty): .dev/eval-workspaces/sc-reflect/evals/evals.json:1432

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
