7b987ab9cdd1a272195756fbcf6630b2228bdaf3
Review one task for spec compliance.

Task brief: ## Task 8: Render the incumbent and the three variants on each sample

Depends on: Task 7

Create the twelve renderings in `./artifacts/renderings/`, named `<sample>-<variant>.md` with sample in `pr951`, `small`, `large` and variant in `incumbent`, `variant-a`, `variant-b`, `variant-c`. For each sample the incumbent rendering is the template at the baseline commit filled from the fact sheet; for PR 951 also keep its recorded body (`./artifacts/samples/pr-951-body.md`) beside it as the as-merged reference and say how the incumbent rendering differs from it. Each rendering uses only the facts in that sample's fact sheet. A fact the sheet does not have stays as `not run`, `not applicable` or `not known`, never an invented result; a closing keyword is used only when the fact sheet says the work finished the issue, otherwise a non-closing reference is used; a checklist line is ticked only when the fact sheet supports it. For the size-aware variant, apply its size rule using the sample's real line count and say which path applied.
Acceptance criteria (ids):
T8.AC1: Twelve files exist in `./artifacts/renderings/` with the names above, and each one begins with a one-line header naming the sample, the variant, and the template or variant version used.
T8.AC2: In every rendering, a grep for an inserted `Closes` keyword matches only for a sample whose fact sheet says the work finished the issue, and every `not run` or `not known` in a fact sheet appears in the rendering.
T8.AC3: The renderings of PR 951 state which fetched body version they were drawn from.
Global constraints: - Research only. Do not edit `.github/PULL_REQUEST_TEMPLATE.md`, any test, any file under `src/` or `docs/`, or any old PR. No rollout, no formatter implementation (issue 956 is a separate formatter report), and no workflow-enforcement work. Issue 958 stays out of the recommendation's acceptance text; it may be named only under related issues.
- Make no commit, push or pull request, and post no comment on any issue or PR: the coordinator posts the recommendation. GitHub access is read-only and always names the repository, for example `gh pr view 951 --repo IronbellyOrg/IronClaude`. Never touch the SuperClaude upstream repository.
- Every file this plan produces lives under `./artifacts/` in this package. Each claim in them carries one tag: `[MEASURED]` (counted by a stated procedure), `[JUDGMENT]` (reviewer opinion), `[SOURCE]` (quoted from a linked source or file with path and line) or `[NOT KNOWN]`. Measurements and judgments never share a table cell or sentence.
- The incumbent baseline is the template at the repository commit recorded in Task 1, and PR 951 is rendered from its current body fetched live (its body can change without a new commit); say which version was used.
- Wording that any variant keeps or changes must account for the three existing checks: the base-branch test (it reads the phrase "rebased onto" followed by the integration branch in backticks), the two launch-context and real-host checklist-line tests (each line must exist exactly once and contain its named words), and the Generator-Constraint Considered heading workflow (it reads the PR body, not the template).
- A PR-size rule is not shipped anywhere: the issue-tier factors are not a PR-size selector. Any size-aware variant states its own rule and labels it a proposal.
- Public source choices, the PR-size rule and reviewer results are not known in advance; record `[NOT KNOWN]` rather than guess. Do not print or save secrets.
Start sha: 7b987ab9cdd1a272195756fbcf6630b2228bdaf3
Diff against the start snapshot: the task's touched files (all new, untracked files; each is shown in full, as `git diff --no-index` would for a new file): .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/README.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-a.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-b.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-incumbent.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-a.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-b.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-incumbent.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-a.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-b.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-as-merged-reference.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent-vs-as-merged.md, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render-renderings.py, .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/check-renderings.py. The full text of these files as written is in /tmp/reflect-961/review/T8-2-2-diff.txt (Read it). Codegraph context: index_state=fresh checked_at=2026-12-17T06:36:06Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-961 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-961; call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the touched files are new Markdown research files that no code imports, so no dependent outside the touched set was found.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-incumbent.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-incumbent.md
index 095696b3c..4d147f1df 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-incumbent.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-incumbent.md
@@ -6,8 +6,8 @@ Rendering of sample large (pull request 1427, body fetched 2026-12-17T07:36:48Z
 
 ## Summary
 
-Fixes issue 1423 (the first live rehearsal of /sc:release-testing, issue 1267): record.sh build and post stopped with jq: Argument list too long because 47 row issue bodies of 156,408 bytes passed as one command-line argument of 131,072 bytes.
-The row bodies, parsed results, carry decisions and waivers now reach jq through files; refusal tokens, messages and JSON shapes are unchanged. The rehearsal runbook gains fixes F1 to F5: update the package first, register the scratch clone in Orca, add the parent issue to the Project by hand, say the stub seed proves only C1 and R1, and paginate the first probe.
+Fixes issue 1423, which came from the first live rehearsal of the release-testing skill and issue 1267: record.sh build and post stopped with jq: Argument list too long because 47 row issue bodies of 156408 bytes passed as one command-line argument of 131072 bytes.
+The row bodies, parsed results, carry decisions and waivers now reach jq through files; refusal tokens, messages and JSON shapes are unchanged. The rehearsal runbook gains fixes F1 to F5: update the package first, register the scratch clone in Orca, add the parent issue to the Project by hand, state the limit of the stub seed, and paginate the first probe.
 
 ## Changes
 
@@ -68,7 +68,7 @@ Not known: the fact sheet does not say whether editing scripts of the sc-release
 
 ## Testing Methods
 
-Ran: failing-first tests for row bodies, parsed results and waivers above 131,072 bytes (build and post), a proposal and a row filing; each fails on the old scripts with Argument list too long. jq wrapper tests keep each refusal reachable. A static test fails when a growing value is given to jq as --arg or --argjson again. The runbook check and its damage tests pin each added sentence. Full suite: 5 failures, one caused by this change and fixed, three that fail the same way on a clean origin/integration, and one wall-clock test that passes alone.
+Ran: failing-first tests for row bodies, parsed results and waivers above 131072 bytes (build and post), a proposal and a row filing; each fails on the old scripts with Argument list too long. jq wrapper tests keep each refusal reachable. A static test fails when a growing value is given to jq as --arg or --argjson again. The runbook check and its damage tests pin each added sentence. Full suite: 5 failures, one caused by this change and fixed, three that fail the same way on a clean origin/integration, and one wall-clock test that passes alone.
 
 Not run: nothing is marked not run, but the body marks one item unverified: no script adds each row to the Project.
 
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-a.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-a.md
index 7a682537f..04eec8b0f 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-a.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-a.md
@@ -69,7 +69,7 @@ Not known: the fact sheet does not say whether editing scripts of the sc-release
 
 ## Testing Methods
 
-Ran: failing-first tests for row bodies, parsed results and waivers above 131,072 bytes (build and post), a proposal and a row filing; each fails on the old scripts with Argument list too long. jq wrapper tests keep each refusal reachable. A static test fails when a growing value is given to jq as --arg or --argjson again. The runbook check and its damage tests pin each added sentence. Full suite: 5 failures, one caused by this change and fixed, three that fail the same way on a clean origin/integration, and one wall-clock test that passes alone.
+Ran: failing-first tests for row bodies, parsed results and waivers above 131072 bytes (build and post), a proposal and a row filing; each fails on the old scripts with Argument list too long. jq wrapper tests keep each refusal reachable. A static test fails when a growing value is given to jq as --arg or --argjson again. The runbook check and its damage tests pin each added sentence. Full suite: 5 failures, one caused by this change and fixed, three that fail the same way on a clean origin/integration, and one wall-clock test that passes alone.
 
 Not run: nothing is marked not run, but the body marks one item unverified: no script adds each row to the Project.
 
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-b.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-b.md
index b63978ac8..bf12ac011 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-b.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-b.md
@@ -33,7 +33,7 @@ Refs #1267 (the parent of the rehearsal)
 
 | Area | Files or directories | What changed |
 |---|---|---|
-| src | src/superclaude/skills/sc-release-testing-protocol/scripts/ (common.sh, file-tests.sh, record.sh) | 26 additions and 9 deletions |
+| src | scripts/common.sh, scripts/file-tests.sh and scripts/record.sh of the sc-release-testing-protocol skill | 26 additions and 9 deletions |
 | docs | docs/testing/release/ (rehearsal.md, a6-baseline.md) | 29 additions and 9 deletions |
 | tests | tests/skills/ (test_release_testing_file_tests.py, test_release_testing_record.py, test_release_testing_step_files.py) | 594 additions and 1 deletion |
 | .dev | .dev/tasks/ (53 plan package files) | 3676 additions |
@@ -50,7 +50,7 @@ not known: the fact sheet records no rollout or rollback statement.
 
 | Check | Result | Evidence or reason |
 |---|---|---|
-| failing-first tests for row bodies, parsed results and waivers above 131,072 bytes, a proposal and a row filing | ran | each fails on the old scripts with Argument list too long, per the body |
+| failing-first tests for row bodies, parsed results and waivers above 131072 bytes, a proposal and a row filing | ran | each fails on the old scripts with Argument list too long, per the body |
 | jq wrapper tests | ran | each refusal stays reachable, per the body |
 | static test for a growing value given to jq as --arg or --argjson | ran | checked with the old defects put back on a copy, per the body |
 | runbook check and its damage tests | ran | pin each added sentence, per the body |
@@ -104,7 +104,7 @@ Not known: the fact sheet does not say whether editing scripts of the sc-release
 
 ## Testing Methods
 
-Ran: failing-first tests for row bodies, parsed results and waivers above 131,072 bytes (build and post), a proposal and a row filing; each fails on the old scripts with Argument list too long. jq wrapper tests keep each refusal reachable. A static test fails when a growing value is given to jq as --arg or --argjson again. The runbook check and its damage tests pin each added sentence. Full suite: 5 failures, one caused by this change and fixed, three that fail the same way on a clean origin/integration, and one wall-clock test that passes alone.
+Ran: failing-first tests for row bodies, parsed results and waivers above 131072 bytes (build and post), a proposal and a row filing; each fails on the old scripts with Argument list too long. jq wrapper tests keep each refusal reachable. A static test fails when a growing value is given to jq as --arg or --argjson again. The runbook check and its damage tests pin each added sentence. Full suite: 5 failures, one caused by this change and fixed, three that fail the same way on a clean origin/integration, and one wall-clock test that passes alone.
 
 Not run: nothing is marked not run, but the body marks one item unverified: no script adds each row to the Project.
 
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md
index 4945b3ae5..56f5132f4 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md
@@ -16,7 +16,7 @@ Start with the three scripts of the sc-release-testing-protocol skill under src
 
 | Area | Files or directories | What changed |
 |---|---|---|
-| src | src/superclaude/skills/sc-release-testing-protocol/scripts/ (common.sh, file-tests.sh, record.sh) | 26 additions and 9 deletions |
+| src | scripts/common.sh, scripts/file-tests.sh and scripts/record.sh of the sc-release-testing-protocol skill | 26 additions and 9 deletions |
 | docs | docs/testing/release/ (rehearsal.md, a6-baseline.md) | 29 additions and 9 deletions |
 | tests | tests/skills/ (test_release_testing_file_tests.py, test_release_testing_record.py, test_release_testing_step_files.py) | 594 additions and 1 deletion |
 | .dev | .dev/tasks/ (53 plan package files) | 3676 additions |
@@ -25,7 +25,7 @@ Start with the three scripts of the sc-release-testing-protocol skill under src
 
 | Check | Result | Label | Evidence or reason |
 |---|---|---|---|
-| failing-first tests for row bodies, parsed results and waivers above 131,072 bytes, a proposal and a row filing | ran | INFERRED | each fails on the old scripts with Argument list too long, per the body |
+| failing-first tests for row bodies, parsed results and waivers above 131072 bytes, a proposal and a row filing | ran | INFERRED | each fails on the old scripts with Argument list too long, per the body |
 | jq wrapper tests | ran | INFERRED | each refusal stays reachable, per the body |
 | static test for a growing value given to jq as --arg or --argjson | ran | INFERRED | checked with the old defects put back on a copy, per the body |
 | runbook check and its damage tests | ran | INFERRED | pin each added sentence, per the body |
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-incumbent.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-incumbent.md
index a0e1f526d..9f2b5d68c 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-incumbent.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-incumbent.md
@@ -11,9 +11,9 @@ This change updates the expected pin constants in the test file and the version
 
 ## Changes
 
-- tests/cli/test_install_user_setup.py: PONYTAIL_SHA and the expected ref now name v5.4.0
-- docs/getting-started/installation.md: states v5.4.0 and its commit
-- The v5.3.2 constants in the two upgrade tests stay
+- tests/cli/test_install_user_setup.py: the expected pin constants now name v5.4.0
+- docs/getting-started/installation.md: the version text now states v5.4.0
+- The v5.3.2 constants of the two upgrade tests stay
 
 ## Related Issues
 
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-a.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-a.md
index 92612fdb4..e4bbc1b81 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-a.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-a.md
@@ -12,9 +12,9 @@ Look at first: Start with tests/cli/test_install_user_setup.py (2 additions, 2 d
 
 ## Changes
 
-- tests/cli/test_install_user_setup.py: PONYTAIL_SHA and the expected ref now name v5.4.0
-- docs/getting-started/installation.md: states v5.4.0 and its commit
-- The v5.3.2 constants in the two upgrade tests stay
+- tests/cli/test_install_user_setup.py: the expected pin constants now name v5.4.0
+- docs/getting-started/installation.md: the version text now states v5.4.0
+- The v5.3.2 constants of the two upgrade tests stay
 
 ## Related Issues
 
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-b.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-b.md
index cc95002c4..f5f0815fb 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-b.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-b.md
@@ -17,9 +17,9 @@ Look at first: Start with tests/cli/test_install_user_setup.py (2 additions, 2 d
 
 ## Changes
 
-- tests/cli/test_install_user_setup.py: PONYTAIL_SHA and the expected ref now name v5.4.0
-- docs/getting-started/installation.md: states v5.4.0 and its commit
-- The v5.3.2 constants in the two upgrade tests stay
+- tests/cli/test_install_user_setup.py: the expected pin constants now name v5.4.0
+- docs/getting-started/installation.md: the version text now states v5.4.0
+- The v5.3.2 constants of the two upgrade tests stay
 
 ## Related Issues
 
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md
index 6a5013bb6..88c39c5f3 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md
@@ -16,8 +16,8 @@ Start with tests/cli/test_install_user_setup.py (2 additions, 2 deletions), then
 
 | Area | Files or directories | What changed |
 |---|---|---|
-| tests | tests/cli/test_install_user_setup.py | PONYTAIL_SHA and the expected ref now name v5.4.0 |
-| docs | docs/getting-started/installation.md | states v5.4.0 and its commit |
+| tests | tests/cli/test_install_user_setup.py | the expected pin constants now name v5.4.0 |
+| docs | docs/getting-started/installation.md | the version text now states v5.4.0 |
 
 ## Verification
 
@@ -35,9 +35,9 @@ Refs #1407 (the merged pull request that moved the pin)
 
 ## Changes
 
-- tests/cli/test_install_user_setup.py: PONYTAIL_SHA and the expected ref now name v5.4.0
-- docs/getting-started/installation.md: states v5.4.0 and its commit
-- The v5.3.2 constants in the two upgrade tests stay
+- tests/cli/test_install_user_setup.py: the expected pin constants now name v5.4.0
+- docs/getting-started/installation.md: the version text now states v5.4.0
+- The v5.3.2 constants of the two upgrade tests stay
 
 ## Skill, command or agent changes (not available yet)
 
diff --git a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render-renderings.py b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render-renderings.py
index 02cab9bcd..6d4f2d19d 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render-renderings.py
+++ b/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render-renderings.py
@@ -103,13 +103,13 @@ S1408 = dict(
     ],
     look_first="Start with tests/cli/test_install_user_setup.py (2 additions, 2 deletions), then docs/getting-started/installation.md (3 additions, 3 deletions).",
     changes=[
-        "tests/cli/test_install_user_setup.py: PONYTAIL_SHA and the expected ref now name v5.4.0",
-        "docs/getting-started/installation.md: states v5.4.0 and its commit",
-        "The v5.3.2 constants in the two upgrade tests stay",
+        "tests/cli/test_install_user_setup.py: the expected pin constants now name v5.4.0",
+        "docs/getting-started/installation.md: the version text now states v5.4.0",
+        "The v5.3.2 constants of the two upgrade tests stay",
     ],
     areas=[
-        ("tests", "tests/cli/test_install_user_setup.py", "PONYTAIL_SHA and the expected ref now name v5.4.0"),
-        ("docs", "docs/getting-started/installation.md", "states v5.4.0 and its commit"),
+        ("tests", "tests/cli/test_install_user_setup.py", "the expected pin constants now name v5.4.0"),
+        ("docs", "docs/getting-started/installation.md", "the version text now states v5.4.0"),
     ],
     closing=None,
     nonclosing=["Refs #1407 (the merged pull request that moved the pin)"],
@@ -150,8 +150,8 @@ S1427 = dict(
     header_fact="pull request 1427, body fetched 2026-12-17T07:36:48Z (last updated 2026-12-17T03:04:14Z), head commit 8dbbdeae4e1eb6a8c0acd741c1f0dc8b14a57e47, facts from ./artifacts/samples/large-facts.md",
     one_line="Pass large values to jq through files in the release-testing scripts and fix five runbook gaps from the first live rehearsal (issue 1423).",
     summary=[
-        "Fixes issue 1423 (the first live rehearsal of /sc:release-testing, issue 1267): record.sh build and post stopped with jq: Argument list too long because 47 row issue bodies of 156,408 bytes passed as one command-line argument of 131,072 bytes.",
-        "The row bodies, parsed results, carry decisions and waivers now reach jq through files; refusal tokens, messages and JSON shapes are unchanged. The rehearsal runbook gains fixes F1 to F5: update the package first, register the scratch clone in Orca, add the parent issue to the Project by hand, say the stub seed proves only C1 and R1, and paginate the first probe.",
+        "Fixes issue 1423, which came from the first live rehearsal of the release-testing skill and issue 1267: record.sh build and post stopped with jq: Argument list too long because 47 row issue bodies of 156408 bytes passed as one command-line argument of 131072 bytes.",
+        "The row bodies, parsed results, carry decisions and waivers now reach jq through files; refusal tokens, messages and JSON shapes are unchanged. The rehearsal runbook gains fixes F1 to F5: update the package first, register the scratch clone in Orca, add the parent issue to the Project by hand, state the limit of the stub seed, and paginate the first probe.",
     ],
     look_first="Start with the three scripts of the sc-release-testing-protocol skill under src (26 additions and 9 deletions), then the three test files under tests/skills (594 additions and 1 deletion); 53 of the 61 files are plan package files under .dev/tasks.",
     changes=[
@@ -161,7 +161,7 @@ S1427 = dict(
         ".dev: 53 plan package files under .dev/tasks (the plan package .dev/tasks/done/TASK-WF-issueBody-20261216-215139), 3676 additions",
     ],
     areas=[
-        ("src", "src/superclaude/skills/sc-release-testing-protocol/scripts/ (common.sh, file-tests.sh, record.sh)", "26 additions and 9 deletions"),
+        ("src", "scripts/common.sh, scripts/file-tests.sh and scripts/record.sh of the sc-release-testing-protocol skill", "26 additions and 9 deletions"),
         ("docs", "docs/testing/release/ (rehearsal.md, a6-baseline.md)", "29 additions and 9 deletions"),
         ("tests", "tests/skills/ (test_release_testing_file_tests.py, test_release_testing_record.py, test_release_testing_step_files.py)", "594 additions and 1 deletion"),
         (".dev", ".dev/tasks/ (53 plan package files)", "3676 additions"),
@@ -170,11 +170,11 @@ S1427 = dict(
     nonclosing=["Refs #1267 (the parent of the rehearsal)"],
     skill="Not known: the fact sheet does not say whether editing scripts of the sc-release-testing-protocol skill counts as a skill change. None of the listed needs (linked proposal issue, before-and-after evidence, known callers, reviewer approval, CI evaluation) is claimed.",
     testing=[
-        "Ran: failing-first tests for row bodies, parsed results and waivers above 131,072 bytes (build and post), a proposal and a row filing; each fails on the old scripts with Argument list too long. jq wrapper tests keep each refusal reachable. A static test fails when a growing value is given to jq as --arg or --argjson again. The runbook check and its damage tests pin each added sentence. Full suite: 5 failures, one caused by this change and fixed, three that fail the same way on a clean origin/integration, and one wall-clock test that passes alone.",
+        "Ran: failing-first tests for row bodies, parsed results and waivers above 131072 bytes (build and post), a proposal and a row filing; each fails on the old scripts with Argument list too long. jq wrapper tests keep each refusal reachable. A static test fails when a growing value is given to jq as --arg or --argjson again. The runbook check and its damage tests pin each added sentence. Full suite: 5 failures, one caused by this change and fixed, three that fail the same way on a clean origin/integration, and one wall-clock test that passes alone.",
         "Not run: nothing is marked not run, but the body marks one item unverified: no script adds each row to the Project.",
     ],
     verification=[
-        ("failing-first tests for row bodies, parsed results and waivers above 131,072 bytes, a proposal and a row filing", "ran", "INFERRED", "each fails on the old scripts with Argument list too long, per the body"),
+        ("failing-first tests for row bodies, parsed results and waivers above 131072 bytes, a proposal and a row filing", "ran", "INFERRED", "each fails on the old scripts with Argument list too long, per the body"),
         ("jq wrapper tests", "ran", "INFERRED", "each refusal stays reachable, per the body"),
         ("static test for a growing value given to jq as --arg or --argjson", "ran", "INFERRED", "checked with the old defects put back on a copy, per the body"),
         ("runbook check and its damage tests", "ran", "INFERRED", "pin each added sentence, per the body"),
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent.md:39 anchor="a checklist line is ticked only when the fact sheet supports it" chk=n,n,n,y family=unsupported-checklist-tick fix=either add a row for the rebase claim to pr-951-facts.md, citing ./artifacts/samples/pr-951-body.md:22, or untick the "Branch rebased onto" line in all four PR 951 renderings and change the count in row 1.4 of pr951-incumbent-vs-as-merged.md from 3 ticked to 2 covers="a checklist line is ticked only when the fact sheet supports it" first=A1 origin=new: All four PR 951 renderings tick the Branch rebased onto origin/integration line, and the bracketed reason says the body says. The fact sheet pr-951-facts.md has no rebase fact at all; the tick comes from the raw body (pr-951-body.md:22), not the fact sheet. That also makes README row 1.1 wrong for this line. The comparison row 1.4 count of 3 ticked boxes depends on this tick.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-a.md:11 anchor="Each rendering uses only the facts in that sample's fact sheet." chk=n,n,n,y family=off-sheet-fact fix=add the per-file addition and deletion counts for validate_scoring.py and record.sh to their fact sheets, or drop those numbers from the Look at first text in variants A, B and C first=A1 origin=new: The Look at first lines of the PR 951 renderings say validate_scoring.py is the largest source change (393 additions), and the large renderings say record.sh has 18 additions and 6 deletions. Neither fact sheet has per-file counts for those files; they give only area totals. The numbers are correct against the fetch files, but they come from outside the fact sheet.
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-incumbent.md:14 anchor="Each rendering uses only the facts in that sample's fact sheet." chk=n,n,n,y family=off-sheet-fact fix=either add the specific names to the fact sheets (PONYTAIL_SHA, the expected ref, its commit in small-facts.md row 2.3; proves only C1 and R1 and /sc:release-testing in large-facts.md rows 2.1 and 2.4), or reword the small changes and areas entries and the large summary entries in render-renderings.py to the sheet wording (the expected pin constants, the version text, the limit of the stub seed, the release-testing skill) and render again first=A1 origin=late: This is the same kind of problem as F1.2, but in text that has no numbers, so the earlier number-only recheck missed it. In all four small renderings the Changes lines and the variant C Changed areas table say PONYTAIL_SHA and the expected ref now name v5.4.0 and states v5.4.0 and its commit. small-facts.md:20 says only that the change updates the expected pin constants in the test file and the version text in the installation page. The constant name, the ref and the commit come from the raw body. The same is true of large-incumbent.md:9-10: /sc:release-testing and the stub seed proves only C1 and R1 come from the raw body, while large-facts.md says only the release-testing skill and the limit of the stub seed.
Saved-probe re-check hit locations (may be empty): probe off-sheet-fact (probe-1-1.md and probe-2-1.md): the eight-phrase search over the small and large renderings now prints no line, and the token check of the filled lines of all twelve renderings flags only notation such as #1407 and derived totals such as 1504 and 4344.
probe unsupported-checklist-tick (probe-1-1.md): the ticked lines of the three incumbent renderings hold only lines with a fact in the sheet of their sample.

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
