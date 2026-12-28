3320ed6fa33dc82812acb0775933c5648c1d8441
Review one task for spec compliance.

Task brief: task T3; AC ids T3.AC1.. number the Acceptance criteria bullets in order
## Task 3: Say who reads the constant registry

Statement C-0738: the registry has no runtime consumer, yet lint Check 11 guards it. Removing the registry would remove that check, which this work may not do, so the constants and the check stay. In `src/superclaude/contracts/__init__.py`, say in the module docstring that no runtime module reads these constants, that `superclaude.tools.arch_lint` and its tests do, and that they are kept because Check 11 guards them; correct the comments that name `spec_parser` or `structural_checkers` as current consumers. Only comments and docstrings change. Record the search behind the statement in `./artifacts/t3-consumer-search.md`.

Covers: REQ-1776002

Acceptance criteria:
- The artifact holds the search for each name in `__all__` over `src/` outside the contracts module and what it found.
- The docstring and comments name no consumer that does not exist in the repository.
- The diff of the file changes only comments and docstrings, and `uv run pytest tests/contracts -q` passes.
Global constraints: ## Constraints

- The work is split into numbered parts inside issue 1776, one pull request per part, no sub-issues and no follow-up issues. This plan is part 4, the last one. Parts 1, 2 and 3 merged as pull requests 2035, 2042 and 2050.
- No guard or check is removed or made weaker: Makefile Check 11, every arch_lint rule and the `arch-lint: allow-duplicate` opt-out keep working, and no check is narrowed.
- Nothing under `src/superclaude/execution/` changes; its removal waits for the owner.
- No file is removed, moved or merged, and no name in `superclaude.contracts.__all__` changes.
- The pull request names issue 1776 with `Refs`, not `Fixes`, because statements C-1221, C-1222 and C-0870 stay open.
- Do not run `make test`; the hosted checks are the full gate. Run the commands named in each task.
- A file outside the source's allowed list may change only when the task records the file and the reason in one line.

Explicit task instructions from the coordinator, applying on top of the plan:
Coordinator additions with the approval of 2026-12-27 (wording only, plan unchanged):

- Correct the arch_lint name list and state its real scan scope (task 2).
- Give the new literal rule a message naming the roadmap entity patterns, and assert the "could not be checked" message in a test (task 2).
- Fill in the commit before opening the pull request (task 4).
- Carry part 3's sentence that explains the kept constant list (task 4).

Start sha: 3320ed6fa33dc82812acb0775933c5648c1d8441
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-212316/artifacts/t3-consumer-search.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-212316/artifacts/t3-consumer-search.md
new file mode 100644
index 0000000000..9c52bd3e6a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-212316/artifacts/t3-consumer-search.md
@@ -0,0 +1,18 @@
+# Who reads the constant registry
+
+Search: `grep -rnw -I <name> src --exclude-dir=__pycache__`, leaving out `src/superclaude/contracts/__init__.py`.
+
+- `ID_PATTERNS`: `src/superclaude/tools/arch_lint.py`
+- `CONVERGENCE_THRESHOLDS`: `src/superclaude/tools/arch_lint.py`
+- `GATE_FIELD_NAMES`: `src/superclaude/tools/arch_lint.py`
+- `THRESHOLDS`: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/themes.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py`, `src/superclaude/tools/arch_lint.py`
+- `UnaddressedInvariant`: `src/superclaude/tools/arch_lint.py`
+- `AdversarialReturn`: `src/superclaude/tools/arch_lint.py`
+- `RETURN_CONTRACTS`: `src/superclaude/tools/arch_lint.py`
+- `ROADMAP_ENTITY_ID_FAMILIES`: `src/superclaude/tools/arch_lint.py`
+- `TOOL_WRITE_ROADMAP_ID_FAMILIES`: `src/superclaude/tools/arch_lint.py`
+- `roadmap_ids_pattern`: `src/superclaude/tools/arch_lint.py`
+
+`src/superclaude/tools/arch_lint.py` is the lint itself. The `THRESHOLDS` hits under `skills/sc-iteration-plan-protocol/scripts/lib/` are a separate name those scripts load from their own JSON file, not this registry.
+The only other imports of `superclaude.contracts` under `src/` are of its `progress` submodule (`cli/observe/sweepfile.py`, `cli/sweep/probes.py`, `cli/sweep/report.py`, `cli/sweep/models.py`).
+Outside `src/`, `tests/contracts/test_arch_lint.py` reads the constants and `Makefile` Check 11 runs the lint.
diff --git a/src/superclaude/contracts/__init__.py b/src/superclaude/contracts/__init__.py
index 89f85dc97e..1ebb5d6d6d 100644
--- a/src/superclaude/contracts/__init__.py
+++ b/src/superclaude/contracts/__init__.py
@@ -2,8 +2,12 @@
 
 This module is the **source of truth** for cross-skill / cross-module constants.
 Per Contract #5 + #8 (master:§Recurrence #7 + master:§Flaw 5), no other module
-may redefine these constants — ``make lint-architecture`` enforces this via
-:mod:`superclaude.tools.arch_lint`.
+may redefine these constants — ``make lint-architecture`` checks this for
+``src/superclaude/cli/`` via :mod:`superclaude.tools.arch_lint`.
+
+No runtime module reads these constants (the ``progress`` submodule, which
+runtime code does import, is separate). :mod:`superclaude.tools.arch_lint` and
+its tests read them, and they are kept because lint Check 11 guards them.
 
 The R0.3 surface lands the minimal constant set per BUILD-REQUEST §R0 item 3 +
 §MVR §5:
@@ -11,8 +15,8 @@ The R0.3 surface lands the minimal constant set per BUILD-REQUEST §R0 item 3 +
 - :data:`ID_PATTERNS` — requirement-ID regex bodies per family (FR/NFR/SC/G/D).
 - :data:`CONVERGENCE_THRESHOLDS` — per-skill ``(high, low)`` convergence pair
   per BUILD-REQUEST §MVR §5 example.
-- :data:`GATE_FIELD_NAMES` — canonical frontmatter field names that gate
-  predicates consume (the ``ambiguous_deviations`` key being the most-cited
+- :data:`GATE_FIELD_NAMES` — canonical frontmatter field names for gate
+  predicates (the ``ambiguous_deviations`` key being the most-cited
   per master:§Flaw 5 prose-vs-impl alignment hazard).
 
 R1.1 (Phase 6 in the task) extends this module with:
@@ -53,19 +57,17 @@ from typing import Final
 #     R1.1 reconciles by either widening the SoT or adding an
 #     `NFR_SUB` family — see contracts-consumer-sites.md §E.
 #
-# Pattern bodies do NOT include word-boundary anchors `\b…\b`. Consumers that
-# need anchored matching (e.g. `spec_parser._REQUIREMENT_PATTERNS`) wrap with
-# `\b{ID_PATTERNS["FR"]}\b` at compile time. Keeping bodies anchor-free keeps
-# the SoT regex composable for non-word-boundary contexts (heading-anchored
-# variants in `fidelity_checker.py` — migrated in R1.1 Step 6.3).
+# Pattern bodies do NOT include word-boundary anchors `\b…\b`. A caller that
+# needs anchored matching wraps them with `\b{ID_PATTERNS["FR"]}\b` at compile
+# time. Keeping bodies anchor-free keeps the SoT regex composable for
+# non-word-boundary contexts.
 # ---------------------------------------------------------------------------
 ID_PATTERNS: Final[dict[str, str]] = {
     # MD ordered BEFORE D: milestone-prefixed deliverable IDs (M{n}-D{nn}) form
     # their own family rather than being silently collapsed under the bare-D family.
     # Ported from PR #111 (fix/roadmap-md-family-tokenizer-canonicalizer, commit
-    # 861047c2) as the contracts-SoT body; consumers (spec_parser, structural_checkers)
-    # source it from here — the regex literal is NOT re-inlined (Contract #8 / arch-lint
-    # Rule 2). The bare-D trailing portion is de-duplicated in spec_parser.extract_requirement_ids.
+    # 861047c2) as the contracts-SoT body. The regex literal must not be re-inlined
+    # elsewhere (Contract #8 / arch-lint literal rule).
     "MD": r"M\d+-D-?\d+",
     "FR": r"FR-\d+(?:\.\d+)?",
     "NFR": r"NFR-\d+(?:\.\d+)?",  # broader than BUILD-REQUEST verbatim — see §E
@@ -91,8 +93,8 @@ CONVERGENCE_THRESHOLDS: Final[dict[str, tuple[float, float]]] = {
 }
 
 # ---------------------------------------------------------------------------
-# GATE_FIELD_NAMES — canonical frontmatter field names that gate predicates
-# consume. Centralizing these names eliminates the
+# GATE_FIELD_NAMES — canonical frontmatter field names for gate predicates.
+# Centralizing these names eliminates the
 # ``ambiguous_count``/``ambiguous_deviations`` field-mismatch class of bug
 # documented in the former roadmap gate module (B-1).
 # ---------------------------------------------------------------------------
@@ -117,8 +119,7 @@ GATE_FIELD_NAMES: Final[dict[str, dict[str, str]]] = {
 #     former roadmap structural audit.
 #
 # Distinct from :data:`CONVERGENCE_THRESHOLDS` (per-skill ``(high, low)`` pair):
-# THRESHOLDS holds single-scalar tunables used as default arguments or gate
-# comparators inside individual modules.
+# THRESHOLDS holds single-scalar tunables.
 # ---------------------------------------------------------------------------
 THRESHOLDS: Final[dict[str, float]] = {
     "fingerprint.coverage_min": 0.7,
@@ -207,10 +208,8 @@ RETURN_CONTRACTS: Final[dict[str, type]] = {
 # DECLARES). These are the entity-ID families the LLM MINTS while elaborating a
 # roadmap in tool-write mode: component / data-model / API / test / migration /
 # operational deliverables, plus milestone open-question IDs. They are kept OUT
-# of ``ID_PATTERNS`` deliberately — promoting them would make
-# ``spec_parser.extract_requirement_ids`` match roadmap-internal entity IDs as
-# if they were spec requirements, polluting the ``spec_ids`` universe that
-# ``tool_writer.validate_id_subset`` checks against
+# of ``ID_PATTERNS`` deliberately — promoting them would count roadmap-internal
+# entity IDs as spec requirements
 # (TASK-RF-20260602-162259, research/02: REJECT promoting extras into
 # ID_PATTERNS). Bodies are anchor-free; the per-step assembler
 # :func:`roadmap_ids_pattern` wraps them. This registry is the single owner of
@@ -255,7 +254,7 @@ TOOL_WRITE_ROADMAP_ID_FAMILIES: Final[dict[str, tuple[str, ...]]] = {
 def roadmap_ids_pattern(step: str) -> str:
     """Assemble the ``roadmap_ids.items.pattern`` regex for a tool-write step.
 
-    This is the single derivation source for the four roadmap tool-write
+    This is the single derivation source for the four former roadmap tool-write
     schemas' ``properties.roadmap_ids.items.pattern`` strings. It emits
     ``"^(" + "|".join(spec_bodies + entity_bodies) + ")$"`` where:
 

checkout root: /home/coder/workspaces/worktrees/IronClaude/issue-1776
Codegraph context
index_state: stale; do not call codegraph, use Grep and Read

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
