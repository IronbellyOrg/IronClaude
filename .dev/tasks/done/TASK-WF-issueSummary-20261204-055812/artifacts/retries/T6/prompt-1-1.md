8632f19304045ce722c8566cc5495110fd9d8dd8
Review one task for spec compliance.

Task brief: T6 (Task 6: Drop rf-analyst from the four DNSP audit tests)

Depends on: Task 1

These tests read `src/superclaude/agents/rf-analyst.md` through `RF_ANALYST_SRC`, so they fail once the file is gone. In `tests/audit/test_dnsp_all_agents_fail_bypass.py` (lines 12, 60, 63, 278), `tests/audit/test_dnsp_dedup_collapse.py` (lines 8, 53, 57, 158, 167), `tests/audit/test_dnsp_does_not_serialize_cohort.py` (lines 9, 39, 59, 63, 227, 243, 260, 271, 307) and `tests/audit/test_dnsp_twice_exhaust.py` (lines 30, 40, 64, 68, 140, 251, 256, 291, 347, 368): delete the `RF_ANALYST_SRC` constant, make `WRAPPER_SOURCES` and the two `agent_sites` tuples (twice_exhaust lines 347 and 368) hold only `RF_QA_SRC` and `RF_QA_QUAL_SRC`, change docstring and comment wording from "four sites" and "four wrapper sites" to the real count of sites after the change (read each file to count), drop `rf-analyst.md` from file lists in the docstrings, and rename the sample identifiers `rf-analyst-partition-N` and `spawn-log-rf-analyst-partition-2*.txt` to `rf-qa-partition-N` and `spawn-log-rf-qa-partition-2*.txt`. Keep every behaviour check and the pinned Fix Cycles sha256 as they are.

Acceptance criteria: (AC ids below are T6.AC1, T6.AC2, ... in order)
- [T6.AC1] `uv run pytest tests/audit -q` (including `tests/audit/test_dnsp_all_agents_fail_bypass.py`, which reads only rf-qa and rf-qa-qualitative once the rf-analyst constant is gone; M1) passes, with the same number of test functions per file as before except for parametrisations that were per-site.
- [T6.AC2] `git grep -n -w rf-analyst -- tests/audit` prints nothing.
Global constraints: - Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).
Start sha: 8632f19304045ce722c8566cc5495110fd9d8dd8
Diff against the start snapshot: 
diff --git a/tests/audit/test_dnsp_all_agents_fail_bypass.py b/tests/audit/test_dnsp_all_agents_fail_bypass.py
index 8036f232d..78f8fc9d6 100644
--- a/tests/audit/test_dnsp_all_agents_fail_bypass.py
+++ b/tests/audit/test_dnsp_all_agents_fail_bypass.py
@@ -7,10 +7,10 @@ Phase-6 / T06.16 deliverable. Codifies AC2 of T06.16:
 
 The Fix Cycles rule used to live in a separate team-lead agent, which was
 removed in the issue 572 cleanup. Its one rule line now sits, byte for byte,
-in each of the three wrapper agents below, and this file pins it there.
+in each of the two wrapper agents below, and this file pins it there.
 
-The wrapper bullets at the four sites (``rf-analyst.md``,
-``rf-qa.md``, ``rf-qa-qualitative.md``, ``SKILL.md``) pin R-122
+The wrapper bullets at the three sites (``rf-qa.md``,
+``rf-qa-qualitative.md``, ``SKILL.md``) pin R-122
 guard precedence as three mutually-exclusive cohort-outcome paths:
 
   - **Path A** (``success_count == 0``) — zero partitions succeeded.
@@ -57,10 +57,9 @@ import pytest
 
 REPO_ROOT = Path(__file__).resolve().parents[2]
 
-RF_ANALYST_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-analyst.md"
 RF_QA_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-qa.md"
 RF_QA_QUAL_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-qa-qualitative.md"
-WRAPPER_SOURCES = (RF_ANALYST_SRC, RF_QA_SRC, RF_QA_QUAL_SRC)
+WRAPPER_SOURCES = (RF_QA_SRC, RF_QA_QUAL_SRC)
 
 # Snapshot fixture for the Fix Cycles rule. Path C / COMP-006-M6:
 # pin by content (fixture bytes), not by line number — resilient to line
@@ -275,7 +274,7 @@ def all_fail_cohort() -> CohortOutcome:
 
 class TestR122WrapperTextGuards:
     """The R-122 three-path table lives in the wrapper bullets at all
-    four sites; the ``this file's Fix Cycles rule`` byte-stability claim and
+    three sites; the ``this file's Fix Cycles rule`` byte-stability claim and
     the sha256 pin are load-bearing. A reword breaks TEST-020, so
     lock the strings."""
 
diff --git a/tests/audit/test_dnsp_dedup_collapse.py b/tests/audit/test_dnsp_dedup_collapse.py
index 7758889af..85d47c369 100644
--- a/tests/audit/test_dnsp_dedup_collapse.py
+++ b/tests/audit/test_dnsp_dedup_collapse.py
@@ -5,7 +5,7 @@ Phase-6 / T06.15 deliverable. Codifies the AC2 row of T06.15:
 
   "TEST-019 asserts cardinality=1 with found_n_times=2."
 
-The wrapper bullet (rf-analyst.md L70 tail, rf-qa.md L78 tail,
+The wrapper bullet (rf-qa.md L78 tail,
 rf-qa-qualitative.md L79 tail, SKILL.md L672 paragraph + L645
 A.8 merge paragraph) pins the within-cycle dedup collapse rule
 under R-123:
@@ -50,11 +50,10 @@ import pytest
 
 REPO_ROOT = Path(__file__).resolve().parents[2]
 
-RF_ANALYST_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-analyst.md"
 RF_QA_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-qa.md"
 RF_QA_QUAL_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-qa-qualitative.md"
 
-WRAPPER_SOURCES = (RF_ANALYST_SRC, RF_QA_SRC, RF_QA_QUAL_SRC)
+WRAPPER_SOURCES = (RF_QA_SRC, RF_QA_QUAL_SRC)
 
 # Reuse the canonical fixed values + validator from the TEST-018
 # helper module so a drift in either fixture affects the other.
@@ -155,7 +154,7 @@ def two_identical_dedup_key_emissions() -> List[Dict[str, Any]]:
     e1 = build_twice_exhaust_emission(
         assigned_files_range="${TASK_DIR}research/03-auth.md, 04-cache.md",
         exhaust_point="retry-2",
-        evidence_path="${TASK_DIR}qa/spawn-log-rf-analyst-partition-2.txt",
+        evidence_path="${TASK_DIR}qa/spawn-log-rf-qa-partition-2.txt",
     )
     e2 = build_twice_exhaust_emission(
         assigned_files_range="${TASK_DIR}research/03-auth.md, 04-cache.md",
@@ -164,7 +163,7 @@ def two_identical_dedup_key_emissions() -> List[Dict[str, Any]]:
         # (e.g., a second emission cites a second spawn-log path)
         # but the dedup_key is still identical because dedup_key is
         # the (range, exhaust_point) 2-tuple, not the evidence.
-        evidence_path="${TASK_DIR}qa/spawn-log-rf-analyst-partition-2-retry.txt",
+        evidence_path="${TASK_DIR}qa/spawn-log-rf-qa-partition-2-retry.txt",
     )
     return [e1, e2]
 
diff --git a/tests/audit/test_dnsp_does_not_serialize_cohort.py b/tests/audit/test_dnsp_does_not_serialize_cohort.py
index f851de48c..9e68e0dea 100644
--- a/tests/audit/test_dnsp_does_not_serialize_cohort.py
+++ b/tests/audit/test_dnsp_does_not_serialize_cohort.py
@@ -6,7 +6,7 @@ Phase-6 / T06.16 deliverable. Codifies AC3 of T06.16:
   "TEST-021 asserts spawn-log timing shows N-1 partitions overlap
    with synthesis."
 
-The wrapper bullets at the four sites (``rf-analyst.md``, ``rf-qa.md``,
+The wrapper bullets at the three sites (``rf-qa.md``,
 ``rf-qa-qualitative.md``, ``SKILL.md``) pin R-125 / INV-021 as the
 per-cohort instantiation of the NFR-CONV.10 parallel-research
 invariant:
@@ -36,7 +36,7 @@ concurrent spawn-logs pass.
 The wrapper-text guards lock R-125, INV-021, NFR-CONV.10, the
 "concurrently to their own success-or-exhaust" phrasing, and the
 ``INV-021-cohort-serialization-violation`` rejection symbol against
-silent drift at all four sites.
+silent drift at all three sites.
 
 Acceptance reference (phase-6-tasklist.md L780-784):
 - ``uv run pytest tests/audit/test_dnsp_all_agents_fail_bypass.py tests/audit/test_dnsp_does_not_serialize_cohort.py -v`` exits 0.
@@ -56,11 +56,10 @@ import pytest
 
 REPO_ROOT = Path(__file__).resolve().parents[2]
 
-RF_ANALYST_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-analyst.md"
 RF_QA_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-qa.md"
 RF_QA_QUAL_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-qa-qualitative.md"
 
-WRAPPER_SOURCES = (RF_ANALYST_SRC, RF_QA_SRC, RF_QA_QUAL_SRC)
+WRAPPER_SOURCES = (RF_QA_SRC, RF_QA_QUAL_SRC)
 
 # Named rejection symbol for cohort-level concurrency failures (R-125).
 SYM_COHORT_SERIALIZATION = "INV-021-cohort-serialization-violation"
@@ -224,7 +223,7 @@ def build_canonical_overlap_spawn_log(
     """
     cohort: List[PartitionWindow] = []
     exhausted = PartitionWindow(
-        partition_id="rf-analyst-partition-1",
+        partition_id="rf-qa-partition-1",
         start_ts=0.0,
         end_ts=10.0,
         terminal="exhaust",
@@ -240,7 +239,7 @@ def build_canonical_overlap_spawn_log(
         end_ts = 10.5 + 0.5 * (i + 1)
         cohort.append(
             PartitionWindow(
-                partition_id=f"rf-analyst-partition-{i + 2}",
+                partition_id=f"rf-qa-partition-{i + 2}",
                 start_ts=0.0,
                 end_ts=end_ts,
                 terminal="success",
@@ -257,7 +256,7 @@ def build_serialized_spawn_log(
     to start). This is the contract-violating case the R-125 wrapper
     bullet explicitly names."""
     exhausted = PartitionWindow(
-        partition_id="rf-analyst-partition-1",
+        partition_id="rf-qa-partition-1",
         start_ts=0.0,
         end_ts=10.0,
         terminal="exhaust",
@@ -268,7 +267,7 @@ def build_serialized_spawn_log(
     for i in range(n_siblings):
         cohort.append(
             PartitionWindow(
-                partition_id=f"rf-analyst-partition-{i + 2}",
+                partition_id=f"rf-qa-partition-{i + 2}",
                 start_ts=0.0,
                 end_ts=15.0,  # well before syn_start=20.0
                 terminal="success",
@@ -304,7 +303,7 @@ def serialized_spawn_log() -> Tuple[List[PartitionWindow], str]:
 
 class TestInv021WrapperTextGuards:
     """R-125 / INV-021 wording lives in the wrapper bullets at all
-    four sites. The "concurrently to their own success-or-exhaust"
+    three sites. The "concurrently to their own success-or-exhaust"
     phrasing and the ``INV-021-cohort-serialization-violation`` symbol
     are load-bearing — drift breaks TEST-021."""
 
diff --git a/tests/audit/test_dnsp_twice_exhaust.py b/tests/audit/test_dnsp_twice_exhaust.py
index c1815f32f..cd11db329 100644
--- a/tests/audit/test_dnsp_twice_exhaust.py
+++ b/tests/audit/test_dnsp_twice_exhaust.py
@@ -36,8 +36,8 @@ the four wrapper-level rejection contracts from T06.03–T06.05
 positive emission passes AND each negative-path tweak that drops or
 corrupts a fixed/dynamic field is rejected with the named symbol.
 
-The wrapper-text guards lock the 4 source-of-truth files
-(``rf-analyst.md``, ``rf-qa.md``, ``rf-qa-qualitative.md``,
+The wrapper-text guards lock the 3 source-of-truth files
+(``rf-qa.md``, ``rf-qa-qualitative.md``,
 ``SKILL.md``) against silent drift on the literal ``HIGH``,
 ``synthetic-dnsp``, ``Manual review required — partition agent
 failed twice``, and 7-field-schema strings, so a regression to one
@@ -61,11 +61,10 @@ import pytest
 
 REPO_ROOT = Path(__file__).resolve().parents[2]
 
-RF_ANALYST_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-analyst.md"
 RF_QA_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-qa.md"
 RF_QA_QUAL_SRC = REPO_ROOT / "src" / "superclaude" / "agents" / "rf-qa-qualitative.md"
 
-WRAPPER_SOURCES = (RF_ANALYST_SRC, RF_QA_SRC, RF_QA_QUAL_SRC)
+WRAPPER_SOURCES = (RF_QA_SRC, RF_QA_QUAL_SRC)
 
 # Closed vocabulary for the escalation_ladder_exhaust_point field
 # (API-003-M6 / R-121). The wrapper bullet pins these five literals
@@ -137,7 +136,7 @@ def validate_dnsp_emission(record: Dict[str, Any]) -> ValidationResult:
 
     Encodes the wrapper-level rejection contracts from T06.03
     (R-113 + R-114), T06.04 (R-115 + R-116), and T06.05
-    (R-117 + R-118 + R-119), all of which are pinned at all four
+    (R-117 + R-118 + R-119), all of which are pinned at all three
     wrapper sites per D-0070, D-0071, D-0072.
 
     Order of checks follows wrapper enumeration: schema → fixed
@@ -248,12 +247,12 @@ def build_twice_exhaust_emission(
     *,
     assigned_files_range: str = "${TASK_DIR}research/03-auth.md, 04-cache.md",
     exhaust_point: str = "retry-2",
-    evidence_path: str = ("${TASK_DIR}qa/spawn-log-rf-analyst-partition-2.txt"),
+    evidence_path: str = ("${TASK_DIR}qa/spawn-log-rf-qa-partition-2.txt"),
 ) -> Dict[str, Any]:
     """Construct the canonical TEST-018 emission: a partition agent
     has failed retry-1 and exhausted retry-2 (the "twice-exhaust"
     case named in the AC). Defaults align with the example output
-    block at ``rf-analyst.md:77-87`` (post-T06.05 byte-exact
+    block of the wrapper bullet (post-T06.05 byte-exact
     recommendation; dedup_key vocabulary value ``retry-2``).
     """
     return {
@@ -288,7 +287,7 @@ def wrapper_texts() -> Dict[Path, str]:
 
 
 class TestWrapperContractTextGuards:
-    """The four wrapper sites must keep naming the literals + the
+    """The three wrapper sites must keep naming the literals + the
     rejection symbols this fixture depends on. A reword would
     invalidate the runtime assertions, so lock the strings via grep.
     """
@@ -340,11 +339,11 @@ class TestWrapperContractTextGuards:
     def test_seven_field_phrasing_present_at_agent_sites(
         self, wrapper_texts: Dict[Path, str]
     ):
-        # The "7-field DM-003 contract" phrasing appears at the three
+        # The "7-field DM-003 contract" phrasing appears at the two
         # agent sites — SKILL.md uses a longer rationale-style
         # description instead. Locking the agent-site phrasing keeps
         # the schema-cardinality claim auditable from the wrapper.
-        agent_sites = (RF_ANALYST_SRC, RF_QA_SRC, RF_QA_QUAL_SRC)
+        agent_sites = (RF_QA_SRC, RF_QA_QUAL_SRC)
         for p in agent_sites:
             txt = wrapper_texts[p]
             assert "7-field DM-003 contract" in txt, (
@@ -357,7 +356,7 @@ class TestWrapperContractTextGuards:
     ):
         # The trigger phrase that scopes WHEN a synthetic-dnsp emits:
         # "after the single retry AND exhausts its escalation ladder".
-        # The three agent sites all use this exact phrasing; SKILL.md
+        # The two agent sites both use this exact phrasing; SKILL.md
         # phrases the same condition slightly differently (it scopes
         # the merge step, not the emission trigger).
         # NOTE (2026-05-24): markdownlint MD013 reflow per
@@ -365,7 +364,7 @@ class TestWrapperContractTextGuards:
         # phrase across a line-break + indentation. Normalise whitespace
         # before the substring check so the audit remains content-pinned
         # without being byte-pinned to a specific line wrap.
-        agent_sites = (RF_ANALYST_SRC, RF_QA_SRC, RF_QA_QUAL_SRC)
+        agent_sites = (RF_QA_SRC, RF_QA_QUAL_SRC)
         for p in agent_sites:
             txt = wrapper_texts[p]
             normalised = " ".join(txt.split())

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:02:25Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1188
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1188
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependents outside the touched files were found.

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
