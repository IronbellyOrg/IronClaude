b8dc7d9a467da66c22a42186b313bb34548b6034
Review one task for spec compliance.

Task brief: ## Task 6: Write the definitions file with its constants block and register it in the skill

Depends on: Task 5

Create `src/superclaude/skills/sc-issue-protocol/refs/estimate.md` with the definitions of subsystem, complexity and time basis (design section 3.4 and requirements FR-27 and FR-36), the channel rules, a section "Phases" in its final text (phase 1 is live, the switch and adoption are blocked, and it points at the status document of the evidence folder of the repository by its name `estimator-status.md`, with no `.dev/` path), a section "Shadow records" in its final text (shadow records are plain JSON, one per run, kept in the shadow folder of the estimation folder, which is ignored until Clay decides whether they are tracked; and the `isolation: instruction-only` rule of design decision DD-3), and the one machine-read fenced JSON block, written here in full and valid as JSON: `{"estimate_constants": {"phase": 1, "floor": null, "registry_path": ".dev/estimation/subsystems.json", "table_path": "data/estimate-table.json", "primary_idle_s": null, "clock_end": null, "band_simple_medium_h": null, "range_quantiles": null, "allowance_form": null, "allowance": null}}`. `clock_end` is `null`, `merge` or `close` once Clay chooses; `allowance_form` is one of a share of working time per component, fixed hours per day per component, or one total share, once Clay chooses, and `allowance` is the value in that form. The file names project data paths of the repository a claim runs in (the registry path above) but no `src/superclaude/...` path, contains the sentence "never pass the `model` parameter" that `tests/skills/test_issue_protocol.py:160-164` requires of every ref, and none of the strings `git add`, `git commit`, `git push`, `gh pr` or `gh api`. Mark each defining sentence of the file as a definition (one `Definition:` paragraph per term) so that the grep test of FR-27 can find them. Add its row to the "Files of this skill" table of `src/superclaude/skills/sc-issue-protocol/SKILL.md` (table at `SKILL.md:24-50`). Update `tests/skills/test_issue_protocol.py`: `test_all_five_refs_exist` (`:224-231`) becomes the six-refs test with `estimate.md` added, and the `== 5` assertions at `:248` and `:292` become `== 6`; leave `:878-927` untouched.

Acceptance criteria:
- T6.AC1: `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py tests/skills/test_model_alias_policy.py -q` passes, including `test_every_named_path_exists_and_every_file_is_named` for the new ref.
- T6.AC2: A new test `tests/skills/test_issue_estimate_constants.py` reads the fenced block, asserts it is valid JSON with exactly the ten keys above, `phase` equal to 1, `registry_path` and `table_path` as written, and every other value `null`; it also asserts the block holds no `...`.
- T6.AC3: A grep test in the same file (FR-27) takes every `Definition:` paragraph of `refs/estimate.md` and fails when the same sentence occurs in `refs/claim.md`, `refs/create.md`, `agents/issue-worker-t1.md`, `agents/issue-worker-t2.md` or, once it exists, `agents/issue-estimator.md`.
- T6.AC4: `make sync-dev`, `make verify-sync` and the `grep -rn 'src/superclaude'` check pass.
Global constraints: ## Constraints

- This plan builds design phase P1 only. The design is the file `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (sections 2 to 9, build steps 4 to 7 of its section 8), written on the requirements in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (FR-1 to FR-71, O-1 to O-21). The evidence it rests on is in `.dev/estimation/evidence/` and in the snapshot `.dev/estimation/dataset/4ee616f7a807/`. Clay's approval to build (his message of 30 Nov 2026, relayed by the supervising session) satisfies requirement FR-66 for the work named here.
- Phase 2 (the switch commit: flip `phase` to 2, move the new definitions into the launch inputs, remove the guess from the accuracy worker, change the 16-hour cutoff text and every restated copy of it, edit `tests/skills/test_issue_protocol.py:878-927`) is deferred on purpose, not dropped. Its design precondition is that issue 772 has merged, and issue 772 is open (read-only read of `IronbellyOrg/IronClaude` on 1 Dec 2026); it also needs Clay's approval of a before-and-after route table (FR-48). Phase 3 (adoption) needs prospective shadow records that do not exist yet. Task 18 records both as blocked, with what unblocks each.
- Clay's two requirements hold in every task that touches a figure or a line of output. Projected time varies with complexity: the lookup is per class (issue type plus the structural complexity word) and carries the class step ratios. The projection allows for human reply wait, interruptions and downtime, measured separately: the three components stay apart everywhere, and the standard allowance and its form are owner values stored as `null` in the constants block of `refs/estimate.md` (never chosen by the build, changeable by Clay without a code change). These two requirements are met in the structure and shown working on fixtures that set the owner values. Under the shipped constants every class is thin (FR-23), so no figure is produced; the evidence does not show projected time growing with complexity for every issue type (the Bug class `complex` has a lower median than the class `medium`, ratio 0.669, thin, in `.dev/estimation/dataset/4ee616f7a807/table-report.md`). No task may say otherwise.
- No value that Clay owns is chosen: idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound, standard allowance and its form. Each is stored as `null` or as a labelled illustration.
- Everything a claim runs is a stdlib-only script in the skill folder, called as `uv run --no-project python "<skill base>/scripts/<name>.py"`. Installed primitives (files under `src/superclaude/skills`, `agents`, `commands`, `core`, `hooks`) never name a `src/superclaude/...` path; the new files must pass the existing checks `tests/skills/test_issue_protocol.py:972-983` and `tests/skills/test_worker_contract.py:1886-1948` (no write verbs such as `git add`, `git commit`, `git push`, `gh pr` or `gh api` in new text files of the skill or agent folders). Every task that changes a file under `src/superclaude/` ends with `make sync-dev`, `make verify-sync` and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, whose hits are checked against the allowed list of the repository `CLAUDE.md`.
- Python only through `uv run`. Edit under `src/superclaude/` and `tests/`; never stage `.claude/` contents (only `.claude/settings.json` is tracked). New package code under `src/superclaude/cli/estimate/` and new tests must pass `make lint` (ruff rules E, F, I, N, W, TID, line length 88, Python 3.10 target).
- The table and every new document hold public-repository data only; non-public repositories contribute counts only; `.dev/estimation/local/` is never committed. The folder `.dev/estimation/` is untracked today and its tests and documents are committed with the pull request (everything except `local/`, `shadow/` and `dataset/*/raw/`, which Task 1 sets in `.dev/estimation/.gitignore`; the manifest of the raw pages, `dataset/4af79006e845/raw-manifest.json`, is committed too, and the committed derived records, the snapshot `dataset/4ee616f7a807/` and the non-raw files of `dataset/4af79006e845/`, are not ignored); every test that reads data kept only on this host (`local/`, `raw/`) skips when that data is absent; every check that "nothing changed" compares file hashes or `git status --porcelain`, never `git diff --stat`, which cannot see untracked files.
- A test that pins unchanged text pins literals written in the test, never the text of an earlier commit (`git show HEAD:` is green only until the commit).
- Work stays on the feature branch `clayphi/issue-721`. Nothing merges and nothing goes to `master` or `integration`; `SuperClaude-Org/SuperClaude_Framework` is never touched; the Orca link flags `--issue` and `--pr` are never passed for this repository. The pull request is opened later by `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`. `.dev/tasks/` is always staged (`git add .dev/tasks`); no task commits.
Start sha: b8dc7d9a467da66c22a42186b313bb34548b6034
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index a0e35e22c..27d033f78 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -30,6 +30,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the `I
 | `refs/chains.md` | claim Wave 5: the six default next-step chains and the `/sc:recommend` goal format |
 | `refs/labels.md` | create Wave 5: the mode labels, the issue type and Complexity field rules, the output lines and the maintainer's one-time label creation lines |
 | `refs/tiers.md` | before the first worker spawn of either mode: tier map, pinning rule, `E-TIER-UNAVAILABLE` |
+| `refs/estimate.md` | claim Wave 4, the estimate job (phase 1, shadow): the definitions of subsystem, complexity and time basis, the summary-line channel rules, the Phases and Shadow records sections and the machine-read constants block |
 | `scripts/origin_repo.py` | Wave 0 of both modes: prints `owner/repo` from `origin`; with `--claim` also checks the claim argument against it |
 | `scripts/clickup_claim.py` | claim Wave 3: assigns the matching ClickUp task |
 | `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`), Wave 7 (`worktree`) and Wave 8 (`launch`): the only file that calls `orca` |
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/estimate.md b/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
new file mode 100644
index 000000000..18f34f902
--- /dev/null
+++ b/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
@@ -0,0 +1,101 @@
+# Estimate definitions and constants
+
+Loaded by the estimate job of claim Wave 4 and read by the scripts that apply the reference table. It is the one place that defines "subsystem", complexity and the time basis; the estimate job and the lookup scripts follow these definitions, and no other ref, worker or agent file restates them. The accuracy worker's own `Complexity:` line keeps following the rubric of `refs/claim.md` until the switch (see Phases).
+
+Spawn workers with `subagent_type: issue-worker-t<N>` and never pass the `model` parameter. (This file spawns nothing; the rule is repeated here so every ref carries it.)
+
+## Definitions
+
+Each defining paragraph below starts with the word `Definition:` and the term it defines. A test reads these paragraphs and fails when another ref or an agent file repeats one of their sentences.
+
+Definition: subsystem. A subsystem is one entry of the subsystem registry of the repository a claim runs in. An entry has a name, a one-line capability, a boundary (the contract or the persistent state the entry owns) and a non-empty list of path prefixes. The registry also has an ignore list of path prefixes that never count, and a list of restates links; a restates link names a document prefix, the entry that document belongs to and the listed sources whose content the document restates. The registry lives in the repository the claim runs in, at the registry path of the constants block, and never in the skill folder. A repository without a valid registry gets today's behaviour, with the basis `no subsystem registry for <repo>`. The capability of an entry is judged once, when the entry is added in a reviewed change, and never on each claim.
+
+Definition: subsystem: path mapping. A changed path, predicted or merged, is mapped by the lookup script and never by a worker. The ignore list is applied first and drops every path under it. Each remaining path maps to the entry with the longest matching prefix, so a source, its test, its sync copy, its plugin mirror and a document that restates only it map to the entry that lists their prefixes. A path that matches no prefix is listed as `unmapped:<top folder>`, where the top folder is the first segment of the path, and it adds no entry.
+
+Definition: subsystem: count. The subsystem count of a change is the number of distinct entries that its mapped paths reach. A source, its test, its sync copy and its mirror count 1 together, and two entries that share one folder count 2. A path of a restates link counts 0 only when the same change also touches a source that the link lists, and counts 1 otherwise.
+
+Definition: complexity. The complexity word of a change is structural: it is `complex` when the change maps to two or more registry entries or carries the security flag or the data-migration flag, and `not-complex` otherwise. Hours never decide it. The lookup script computes the word from the predicted paths and the flags, the agent is not trusted for it, and no output field of a worker or an agent supplies the word or a subsystem id. A verified scope with zero predicted paths gives `not-complex` with the basis `no predicted paths`, while a failed scope discovery is a failure and never gives `not-complex`.
+
+Definition: complexity: recorded word. The recorded Complexity word is a separate field, the `Complexity:` line of the issue summary and the Complexity issue field, and it is written by the accuracy worker or the person who files the issue. No class key of the lookup reads it, and the table keeps the classes keyed by it only as evidence beside the structural classes.
+
+Definition: time basis. The hours of the reference table and of the estimate mean working time, which is active time at the primary idle threshold T, and never elapsed time and never the sum of agent hours. T is the owner value `primary_idle_s` of the constants block; it is `null` until Clay freezes it, and until then the table reports every idle threshold side by side.
+
+Definition: time basis: working time. Working time is active time under the gap rule min(gap, T): each gap between two consecutive events of an issue adds at most T seconds, so a gap longer than T adds exactly T. Overlapping sessions of one issue count their union, and the sum of their times is reported apart as agent hours. The clock starts at the earliest of the claim comment, the first commit of the linked pull request, the first attributed session event and the watcher and worker events where a source exists, and the order of that list only breaks ties.
+
+Definition: time basis: elapsed time. Elapsed time runs from the clock start to a clock end, and it is shown beside working time as an upper bound, never in its place. The clock end is the merge of the last linked pull request or the close time of the issue, and the choice between the two is the owner value `clock_end`, `null` until Clay chooses. An issue with no linked merged pull request forms its own population.
+
+Definition: time basis: overhead. Overhead is time that is not working time, and it is kept in three components that are never added together and never folded into working time: human wait, which is time spent waiting for a human reply (a long gap that follows an assistant event and ends at a user event), interruption, which is a gap longer than the interruption bound, and downtime, which is the time between two different sessions. The interruption bound is an owner value held in the evidence policy of the repository, and it is not chosen here. Other idle time is none of the three and is not added, and overhead exists only for records with complete transcript coverage.
+
+Definition: time basis: standard allowance. The standard allowance is what a projection adds to the working time of a class to allow for human wait, interruption and downtime, and it is added only at projection time, one amount for each component and never merged into one hidden figure. Its form is the owner value `allowance_form` of the constants block, one of `share_per_component` (a share of working time for each component), `fixed_hours_per_day_per_component` (fixed hours per day for each component) or `total_share` (one share of working time for the three together), and its value is the owner value `allowance` in that form: an object with the keys `human_wait`, `interruption` and `downtime` for the first two forms, and one number for `total_share`. While either value is `null` no allowance is added, and the basis says `allowance not set`.
+
+## Summary lines
+
+The accuracy worker writes `issue-summary.md` from its template. The estimate job adds only the lines and the section that the table below gives to the lookup script. The lookup script is the only writer of these new lines, so one place enforces who owns each line, and the orchestrator derives the `spec-route:` line after the switch because it depends on complexity.
+
+| Line | Phase 1 (shadow) | Phase 2 (switch) | Phase 3 (adopted) |
+|---|---|---|---|
+| `- Type:` | accuracy worker | accuracy worker | accuracy worker |
+| `- Complexity:` | accuracy worker (today's rubric) | lookup script | lookup script |
+| `- Effort estimate: N hours` | accuracy worker (today's number) | lookup script, equal to `Total:` | lookup script: the class p50, else a coarser key, else `Total:` |
+| `- spec-route:` | accuracy worker | orchestrator, derived from the two lines above | same |
+| `- Estimate basis:` | lookup script, not read by any rule | lookup script, not read by any rule | lookup script |
+| `## Effort breakdown` section (its heading says "worker estimate, not measured", and in phase 1 also that no rule uses it) | lookup script, written from the estimate agent's output | same, without the words about no rule using it | same |
+
+The headline line is always `- Effort estimate: <number> hours`. The output of the lookup script carries `headline_hours` and the script refuses to print anything else on that line.
+
+`Estimate basis:` takes one of these forms:
+
+- `reference class <key> (n=<n>, p50 <h>, range <lo>-<hi> h, snapshot <date> <short sha>)`
+- `thin evidence (class <key>, n=<n>[, observed <min>-<max> h], snapshot <date> <short sha>)`
+- `no records for class <key>`
+- `no adopted reference class: worker breakdown total`
+- `no subsystem registry for <repo>`
+- `no table: <cause>`, where `<cause>` is `missing`, `invalid`, `unsupported schema`, `registry changed since table <date>`, `definitions changed since table <date>` or `repository not covered`
+- `estimate job: <failure cause>` (phase 1 only)
+- `no predicted paths`
+
+A class with fewer records than the floor is thin and shows no median and no quantile: the basis shows n alone at n of 1 or 2, n with the observed minimum and maximum at n of 3 or more, and `no records for class <key>` at n of 0; with the floor `null` every class is thin. When an owner value that the lookup needs is `null`, the basis names it, and it states the allowance state.
+
+The breakdown lines keep a fixed grammar so a test can parse them: `- <id> | <kind> | <hours> hours | <predicted paths, comma separated> | <text>` for each piece, then `- Total: <hours> hours`. `<id>` is the registry entry name assigned by the script, never by the worker, and `Total:` is the exact sum of the pieces and is never scaled.
+
+## Phases
+
+Phase 1 is live. A claim computes, records and reports an estimate in shadow mode, and the headline line `- Effort estimate: N hours` is still the number of the accuracy worker, which also still writes the `Complexity:` and `spec-route:` lines by the rubric of `refs/claim.md`. Phase 2, the switch, is blocked: it needs issue 772 to have merged and Clay's approval of a before-and-after table of launch levels and chains. Phase 3, adoption, is blocked: it needs prospective shadow records, which do not exist yet, and the acceptance values that Clay owns. Both are on record in the status document `estimator-status.md` in the evidence folder of the repository, which also lists what is built, what unblocks each phase and the owner values that are still `null`. The `phase` key of the constants block changes only in the switch commit, to 2, and in an adoption commit, to 3.
+
+## Shadow records
+
+A shadow record is plain JSON, one per run, and it is never edited. Each claim run writes its record as `result.json` in the folder of that run, and the collect command of the `superclaude estimate` group copies the records into the shadow folder of the estimation folder of the repository. That folder is ignored by git until Clay decides whether shadow records are tracked. A record notes `isolation: instruction-only` when the guard hook did not run, for example in a plugin install or in an untrusted project folder, and otherwise `isolation: guarded`. A run noted `instruction-only` is excluded from the primary evaluation, because a record made without the guard is not comparable.
+
+## Constants
+
+The fenced block below is the only machine-read part of this file. It is valid JSON, and every `null` in it is an owner value that Clay sets: no build and no claim chooses one, and Clay changes one by editing the block, with no code change.
+
+```json
+{
+  "estimate_constants": {
+    "phase": 1,
+    "floor": null,
+    "registry_path": ".dev/estimation/subsystems.json",
+    "table_path": "data/estimate-table.json",
+    "primary_idle_s": null,
+    "clock_end": null,
+    "band_simple_medium_h": null,
+    "range_quantiles": null,
+    "allowance_form": null,
+    "allowance": null
+  }
+}
+```
+
+| Key | Meaning | Set by |
+|---|---|---|
+| `phase` | `1`, `2` or `3`, as described under Phases | a reviewed commit |
+| `floor` | the fewest records a class needs to be shown with a median; `null` means every class is thin | Clay |
+| `registry_path` | the path of the subsystem registry, relative to the root of the repository a claim runs in | fixed |
+| `table_path` | the path of the reference table, relative to the folder of this skill | fixed |
+| `primary_idle_s` | the idle threshold T in seconds, as defined under time basis | Clay |
+| `clock_end` | `merge` or `close`, as defined under time basis | Clay |
+| `band_simple_medium_h` | the simple versus medium band on the breakdown `Total:`, in hours; while it is `null` the simple and medium bands stay as `refs/claim.md` has them | Clay |
+| `range_quantiles` | the quantiles that make the range of a class; `null` means no range and no `Estimate check:` line | Clay |
+| `allowance_form` | the form of the standard allowance, as defined under time basis | Clay |
+| `allowance` | the value of the standard allowance in that form | Clay |
diff --git a/tests/skills/test_issue_estimate_constants.py b/tests/skills/test_issue_estimate_constants.py
new file mode 100644
index 000000000..01439444b
--- /dev/null
+++ b/tests/skills/test_issue_estimate_constants.py
@@ -0,0 +1,375 @@
+"""Static tests for refs/estimate.md of the sc-issue-protocol skill (issue 721, task 6).
+
+Enforcement type: STATIC (skill package text). Pins the one machine-read constants
+block (ten keys, valid JSON, the shipped state with every owner value null), the
+`Definition:` paragraphs and the FR-27 rule that no other ref or agent file repeats
+one of their sentences, and the final text of the sections `Phases` and
+`Shadow records`.
+
+The shape checks run on fixture copies as well as on the shipped file, so a later
+owner edit of the shipped block (Clay sets a floor, say) breaks only the one test
+that pins the shipped null state, and the checks themselves stay proven.
+"""
+
+import json
+import re
+from pathlib import Path
+
+import pytest
+
+ROOT = Path(__file__).resolve().parents[2]
+SKILL_DIR = ROOT / "src/superclaude/skills/sc-issue-protocol"
+SKILL = SKILL_DIR / "SKILL.md"
+ESTIMATE = SKILL_DIR / "refs/estimate.md"
+AGENTS = ROOT / "src/superclaude/agents"
+
+# The files whose text must not repeat a definition sentence (FR-27). The estimate
+# agent is checked once its file exists (a later task adds it).
+OTHER_FILES = [
+    SKILL_DIR / "refs/claim.md",
+    SKILL_DIR / "refs/create.md",
+    AGENTS / "issue-worker-t1.md",
+    AGENTS / "issue-worker-t2.md",
+    AGENTS / "issue-estimator.md",
+]
+
+KEYS = [
+    "phase",
+    "floor",
+    "registry_path",
+    "table_path",
+    "primary_idle_s",
+    "clock_end",
+    "band_simple_medium_h",
+    "range_quantiles",
+    "allowance_form",
+    "allowance",
+]
+FIXED = {
+    "registry_path": ".dev/estimation/subsystems.json",
+    "table_path": "data/estimate-table.json",
+}
+OWNER_KEYS = [k for k in KEYS if k not in ("phase", *FIXED)]
+ALLOWANCE_FORMS = (
+    "share_per_component",
+    "fixed_hours_per_day_per_component",
+    "total_share",
+)
+DEFINITION_TERMS = ("subsystem", "complexity", "time basis")
+SPAWN_RULE = "never pass the `model` parameter"
+FORBIDDEN = ("git add", "git commit", "git push", "gh pr", "gh api")
+ANCHOR_WORDS = (
+    "First guesses",
+    "sizes the issue",
+    "complex claim",
+)
+
+_FENCE = re.compile(r"^```json[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)
+_SENTENCE_END = re.compile(r"(?<=[.!?])\s+")
+
+
+def _text(path: Path) -> str:
+    return path.read_text(encoding="utf-8")
+
+
+def constants_blocks(text: str) -> list[str]:
+    """Every fenced json block of `text` that holds the constants key."""
+    return [b for b in _FENCE.findall(text) if "estimate_constants" in b]
+
+
+def shape_problems(text: str) -> list[str]:
+    """What is wrong with the constants block of `text` (empty: nothing).
+
+    Owner values may be null or a well-formed value: this is the shape check that
+    stays true after Clay sets a value.
+    """
+    blocks = constants_blocks(text)
+    if len(blocks) != 1:
+        return [f"{len(blocks)} fenced blocks hold the constants, not 1"]
+    block = blocks[0]
+    problems = []
+    if "..." in block:
+        problems.append("the block holds ...")
+    try:
+        data = json.loads(block)
+    except ValueError as err:
+        return [*problems, f"not valid JSON: {err}"]
+    if not isinstance(data, dict) or list(data) != ["estimate_constants"]:
+        return [*problems, "the top level is not exactly the estimate_constants key"]
+    consts = data["estimate_constants"]
+    if not isinstance(consts, dict) or list(consts) != KEYS:
+        return [*problems, f"the keys are not exactly {KEYS}"]
+    if consts["phase"] not in (1, 2, 3) or isinstance(consts["phase"], bool):
+        problems.append("phase is not 1, 2 or 3")
+    for key, value in FIXED.items():
+        if consts[key] != value:
+            problems.append(f"{key} is not {value}")
+    problems += _owner_problems(consts)
+    return problems
+
+
+def _is_number(value) -> bool:
+    return isinstance(value, (int, float)) and not isinstance(value, bool)
+
+
+def _owner_problems(consts: dict) -> list[str]:
+    """Type rules for an owner value that is set (a null is always allowed)."""
+    problems = []
+    rules = {
+        "floor": lambda v: isinstance(v, int) and not isinstance(v, bool) and v >= 1,
+        "primary_idle_s": lambda v: _is_number(v) and v > 0,
+        "clock_end": lambda v: v in ("merge", "close"),
+        "band_simple_medium_h": lambda v: _is_number(v) and v > 0,
+        "range_quantiles": lambda v: isinstance(v, list) and bool(v),
+        "allowance_form": lambda v: v in ALLOWANCE_FORMS,
+    }
+    for key, ok in rules.items():
+        if consts[key] is not None and not ok(consts[key]):
+            problems.append(f"{key} is set to a value of the wrong kind")
+    form, value = consts["allowance_form"], consts["allowance"]
+    if (form is None) != (value is None):
+        problems.append("allowance_form and allowance must be set together")
+    elif form == "total_share" and not _is_number(value):
+        problems.append("allowance of total_share is not a number")
+    elif form in ALLOWANCE_FORMS[:2] and not (
+        isinstance(value, dict)
+        and sorted(value) == ["downtime", "human_wait", "interruption"]
+        and all(_is_number(v) for v in value.values())
+    ):
+        problems.append("allowance of a per-component form is not the three numbers")
+    return problems
+
+
+def shipped_state_problems(text: str) -> list[str]:
+    """What differs from the shipped state: phase 1, two fixed paths, owner values null."""
+    problems = shape_problems(text)
+    if problems:
+        return problems
+    consts = json.loads(constants_blocks(text)[0])["estimate_constants"]
+    if consts["phase"] != 1:
+        problems.append("phase is not 1")
+    problems += [f"{k} is not null" for k in OWNER_KEYS if consts[k] is not None]
+    return problems
+
+
+def with_constants(text: str, **changes) -> str:
+    """A copy of `text` whose constants block carries `changes`."""
+    block = constants_blocks(text)[0]
+    data = json.loads(block)
+    data["estimate_constants"].update(changes)
+    return text.replace(block, json.dumps(data, indent=2) + "\n")
+
+
+def normalize(text: str) -> str:
+    return " ".join(text.split())
+
+
+def definition_paragraphs(text: str) -> list[tuple[str, str]]:
+    """(term, body) of every paragraph that starts with `Definition:`."""
+    found = []
+    for para in re.split(r"\n\s*\n", text):
+        para = para.strip()
+        if para.startswith("Definition:"):
+            match = re.match(r"Definition: ([^.]+)\. (.+)", para, re.S)
+            assert match, f"a Definition paragraph has no term: {para[:60]}"
+            found.append((match.group(1).strip(), normalize(match.group(2))))
+    return found
+
+
+def definition_sentences(text: str) -> list[str]:
+    return [
+        s
+        for _, body in definition_paragraphs(text)
+        for s in _SENTENCE_END.split(body)
+        if s.strip()
+    ]
+
+
+def restated(definitions: str, others: dict[str, str]) -> list[tuple[str, str]]:
+    """(file, sentence) for every definition sentence that another text repeats."""
+    flat = {name: normalize(text) for name, text in others.items()}
+    return [
+        (name, sentence)
+        for sentence in definition_sentences(definitions)
+        for name, text in flat.items()
+        if sentence in text
+    ]
+
+
+def section(text: str, heading: str) -> str:
+    match = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
+    assert match, f"refs/estimate.md has no section {heading!r}"
+    return match.group(1)
+
+
+# --- the constants block (shipped file) -------------------------------------------
+
+
+def test_shipped_block_is_valid_json_with_exactly_the_ten_keys():
+    text = _text(ESTIMATE)
+    assert len(constants_blocks(text)) == 1
+    data = json.loads(constants_blocks(text)[0])
+    assert list(data) == ["estimate_constants"]
+    assert list(data["estimate_constants"]) == KEYS
+    assert len(KEYS) == 10
+    assert shape_problems(text) == []
+
+
+def test_shipped_block_is_in_the_shipped_state():
+    consts = json.loads(constants_blocks(_text(ESTIMATE))[0])["estimate_constants"]
+    assert consts["phase"] == 1
+    assert consts["registry_path"] == FIXED["registry_path"]
+    assert consts["table_path"] == FIXED["table_path"]
+    assert [k for k in OWNER_KEYS if consts[k] is not None] == []
+    assert shipped_state_problems(_text(ESTIMATE)) == []
+
+
+def test_shipped_block_holds_no_ellipsis():
+    assert "..." not in constants_blocks(_text(ESTIMATE))[0]
+
+
+# --- the same checks on fixture copies --------------------------------------------
+
+
+def test_fixture_copy_with_owner_values_set_keeps_the_shape_and_loses_the_null_state():
+    text = with_constants(
+        _text(ESTIMATE),
+        floor=5,
+        primary_idle_s=900,
+        clock_end="merge",
+        band_simple_medium_h=4,
+        range_quantiles=[0.25, 0.75],
+        allowance_form="share_per_component",
+        allowance={"human_wait": 0.1, "interruption": 0.2, "downtime": 0.0},
+    )
+    assert shape_problems(text) == []
+    assert shipped_state_problems(text) == [f"{k} is not null" for k in OWNER_KEYS]
+
+
+@pytest.mark.parametrize(
+    ("changes", "needle"),
+    [
+        ({"phase": 4}, "phase is not 1, 2 or 3"),
+        ({"phase": True}, "phase is not 1, 2 or 3"),
+        ({"registry_path": "elsewhere.json"}, "registry_path is not"),
+        ({"table_path": "x.json"}, "table_path is not"),
+        ({"floor": 0}, "floor is set to a value of the wrong kind"),
+        ({"clock_end": "never"}, "clock_end is set to a value of the wrong kind"),
+        ({"primary_idle_s": "900"}, "primary_idle_s is set to a value"),
+        ({"allowance_form": "other"}, "allowance_form is set to a value"),
+        ({"allowance": 0.1}, "must be set together"),
+        (
+            {"allowance_form": "total_share", "allowance": {"human_wait": 1}},
+            "total_share is not a number",
+        ),
+        (
+            {"allowance_form": "share_per_component", "allowance": 0.1},
+            "per-component form is not the three numbers",
+        ),
+    ],
+)
+def test_fixture_copy_with_a_bad_value_is_reported(changes, needle):
+    problems = shape_problems(with_constants(_text(ESTIMATE), **changes))
+    assert any(needle in p for p in problems), problems
+
+
+def test_fixture_copy_with_a_missing_extra_or_ellipsis_key_is_reported():
+    text = _text(ESTIMATE)
+    block = constants_blocks(text)[0]
+    missing = json.loads(block)
+    del missing["estimate_constants"]["allowance"]
+    extra = json.loads(block)
+    extra["estimate_constants"]["added"] = None
+    for bad in (missing, extra):
+        problems = shape_problems(text.replace(block, json.dumps(bad) + "\n"))
+        assert problems and "the keys are not exactly" in problems[0]
+    dotted = text.replace(block, '{"estimate_constants": {"phase": "..."}}\n')
+    assert "the block holds ..." in shape_problems(dotted)
+    broken = text.replace(block, '{"estimate_constants": {"phase": 1,}}\n')
+    assert "not valid JSON" in shape_problems(broken)[0]
+    assert "0 fenced blocks" in shape_problems(text.replace(block, ""))[0]
+
+
+# --- the Definition paragraphs and the FR-27 grep test -----------------------------
+
+
+def test_every_term_has_a_definition_paragraph():
+    terms = [term for term, _ in definition_paragraphs(_text(ESTIMATE))]
+    categories = {term.split(":")[0].strip().lower() for term in terms}
+    assert set(DEFINITION_TERMS) <= categories, terms
+    assert len(terms) == len(set(terms)), "a term is defined twice"
+
+
+def test_definitions_are_found_by_the_paragraph_marker_only():
+    paras = definition_paragraphs(_text(ESTIMATE))
+    assert len(paras) >= 3
+    assert all(body for _, body in paras)
+    assert len(definition_sentences(_text(ESTIMATE))) >= 10
+
+
+def test_no_other_file_repeats_a_definition_sentence():
+    others = {path.name: _text(path) for path in OTHER_FILES if path.is_file()}
+    assert {"claim.md", "create.md"} <= set(others)
+    assert {"issue-worker-t1.md", "issue-worker-t2.md"} <= set(others)
+    assert restated(_text(ESTIMATE), others) == []
+
+
+def test_the_grep_test_catches_a_restated_sentence():
+    text = _text(ESTIMATE)
+    sentence = definition_sentences(text)[0]
+    claim = _text(SKILL_DIR / "refs/claim.md")
+    hits = restated(text, {"claim.md": claim + "\n\n" + sentence.upper(), "x": claim})
+    assert hits == []  # a different case is a different sentence
+    spaced = sentence.replace(" ", "  ", 3)
+    hits = restated(text, {"claim.md": f"{claim}\n\n{spaced}\n", "x": claim})
+    assert hits == [("claim.md", sentence)]
+
+
+# --- the final text of Phases and Shadow records -----------------------------------
+
+
+def test_phases_section_states_the_state_and_names_the_status_document():
+    body = normalize(section(_text(ESTIMATE), "Phases"))
+    assert "Phase 1 is live" in body
+    assert "shadow mode" in body
+    assert "Phase 2, the switch, is blocked" in body
+    assert "Phase 3, adoption, is blocked" in body
+    assert "`estimator-status.md`" in body
+    assert "evidence folder of the repository" in body
+    assert ".dev/" not in body
+    assert "the headline line `- Effort estimate: N hours` is still" in body
+
+
+def test_shadow_records_section_states_the_record_rules():
+    body = normalize(section(_text(ESTIMATE), "Shadow records"))
+    assert "plain JSON, one per run" in body
+    assert "never edited" in body
+    assert "shadow folder of the estimation folder" in body
+    assert (
+        "ignored by git until Clay decides whether shadow records are tracked" in body
+    )
+    assert "`isolation: instruction-only` when the guard hook did not run" in body
+    assert "excluded from the primary evaluation" in body
+    assert ".dev/" not in body
+
+
+# --- file hygiene --------------------------------------------------------------------
+
+
+def test_the_file_carries_the_spawn_rule_and_none_of_the_forbidden_text():
+    text = _text(ESTIMATE)
+    assert SPAWN_RULE in text
+    assert [s for s in FORBIDDEN if s in text] == []
+    assert "src/superclaude/" not in text
+    assert "{owner}/{repo}" not in text
+
+
+def test_the_file_holds_no_anchoring_text_for_the_estimate_agent_to_read():
+    text = _text(ESTIMATE)
+    assert [w for w in ANCHOR_WORDS if w.lower() in text.lower()] == []
+    assert re.findall(r"\b(?:tiers?|routing)\b", text, re.I) == []
+
+
+def test_the_skill_names_the_file_in_its_files_table():
+    rows = [ln for ln in _text(SKILL).splitlines() if ln.startswith("| `refs/")]
+    assert any(ln.startswith("| `refs/estimate.md` |") for ln in rows)
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 44c705f6f..e7d2ad5c9 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -222,10 +222,12 @@ def test_reference_slug_never_leaves_the_issues_directory(description):
 
 
 def test_all_five_refs_exist():
+    """The name stays; the skill now has six refs (estimate.md joined in issue 721)."""
     assert sorted(p.name for p in REFS.glob("*.md")) == [
         "chains.md",
         "claim.md",
         "create.md",
+        "estimate.md",
         "labels.md",
         "tiers.md",
     ]
@@ -245,7 +247,7 @@ def test_st5_orca_script_is_named_in_the_files_table_and_exists():
     rows = [ln for ln in _text(SKILL).splitlines() if ln.startswith("| `scripts/")]
     assert any(ln.startswith("| `scripts/orca_worktree.py` |") for ln in rows)
     assert (SKILL_DIR / "scripts/orca_worktree.py").is_file()
-    assert len(list(REFS.glob("*.md"))) == 5
+    assert len(list(REFS.glob("*.md"))) == 6
 
 
 def test_st6_preflight_is_in_wave_0_and_worktree_is_wave_7_after_the_posts():
@@ -289,7 +291,7 @@ def test_st5_launch_prompt_template_is_in_the_files_table_and_exists():
     rows = [ln for ln in _text(SKILL).splitlines() if ln.startswith("| `templates/")]
     assert any(ln.startswith("| `templates/launch-prompt.md` |") for ln in rows)
     assert LAUNCH_TEMPLATE.is_file()
-    assert len(list(REFS.glob("*.md"))) == 5
+    assert len(list(REFS.glob("*.md"))) == 6
 
 
 LAUNCH_BLOCKS = [

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t6-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-issue-protocol/refs/estimate.md b/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
index 666588272..18f34f902 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/estimate.md
@@ -54,7 +54,7 @@ The headline line is always `- Effort estimate: <number> hours`. The output of t
 - `estimate job: <failure cause>` (phase 1 only)
 - `no predicted paths`
 
-A class with fewer records than the floor is thin and shows n only; with the floor `null` every class is thin. When an owner value that the lookup needs is `null`, the basis names it, and it states the allowance state.
+A class with fewer records than the floor is thin and shows no median and no quantile: the basis shows n alone at n of 1 or 2, n with the observed minimum and maximum at n of 3 or more, and `no records for class <key>` at n of 0; with the floor `null` every class is thin. When an owner value that the lookup needs is `null`, the basis names it, and it states the allowance state.
 
 The breakdown lines keep a fixed grammar so a test can parse them: `- <id> | <kind> | <hours> hours | <predicted paths, comma separated> | <text>` for each piece, then `- Total: <hours> hours`. `<id>` is the registry entry name assigned by the script, never by the worker, and `Total:` is the exact sum of the pieces and is never scaled.
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-issue-protocol/refs/estimate.md:57 anchor=.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md:557 chk=amiss:n,false:y,harm:n,constraint:n family=thin-class-display fix=reword the thin-class sentence to match FR-23 and the ref's own basis forms first=start origin=new: the line says a thin class shows n only, but FR-23 and the basis forms at estimate.md:49-50 show observed min and max at n of 3 or more and 'no records for class <key>' at n=0.

Saved-probe re-check hit locations (may be empty): 49:- `thin evidence (class <key>, n=<n>[, observed <min>-<max> h], snapshot <date> <short sha>)`
50:- `no records for class <key>`
57:A class with fewer records than the floor is thin and shows no median and no quantile: the basis shows n alone at n of 1 or 2, n with the observed minimum and maximum at n of 3 or more, and `no records for class <key>` at n of 0; with the floor `null` every class is thin. When an owner value that the lookup needs is `null`, the basis names it, and it states the allowance state.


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
