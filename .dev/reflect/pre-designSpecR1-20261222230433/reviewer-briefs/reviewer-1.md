## T1 card

Spec: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-230129/source.md
Tasklist: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-230129/TASK-WF-designSpecR1-20261222-230129.md

# reflection-card.yaml (STUB, filled in place): Tier 1 card, UC-1
mode: UC-1
tier: 1
spec: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-230129/source.md
tasklist: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-230129/TASK-WF-designSpecR1-20261222-230129.md
coverage_matrix: .dev/reflect/pre-designSpecR1-20261222230433/artifacts/coverage-matrix.yaml
verdict: "Plan carries all 7 blocking and all 5 medium items of Revision 1 in its text and keeps the plan gates (no REQ id off a Covers line, no checkbox or numbered line, no verification-only task), but it needs edits before /sc:implement: 1 HIGH (the Task 9 size-fit acceptance line cannot pass together with Task 5's fit_budget: D-002 is carried in words only) and 5 MEDIUM findings (a clock rule placed where no clock exists, a phase word that contradicts the spec, an undefined worktree key, a snapshot export shape that differs from the spec, Task 8 and Task 10 ordering)."
best_practice_grade: 4   # scale 1 to 5; the first plan of this spec had 1 HIGH and 7 MEDIUM and was graded 3
coverage_summary: {parsed_count: 6, inferred_count: 60, coverage_pct: 1.0, coverage_pct_union: 0.9091, coverage_degraded: parsed-sparse, coverage_undefined: false, S_scope: 16, S_domains: 4, S_dev_density: 0.0909}
finding_counts: {HIGH: 1, MEDIUM: 5, LOW: 7}
findings:
  - id: F-01
    severity: HIGH
    kind: Grounded
    claim: "Revision 1 item D-002 is carried in words but its acceptance line cannot pass. Task 9's fixture (100 worktrees x 235 package entries x about 86 bytes) is 2,021,000 bytes before any progress row is added (my arithmetic on the plan's own figures), and the budget SWEEP_FILE_BUDGET_BYTES is 1.75 MiB = 1,835,008 bytes. So rest_bytes alone is over the budget. Task 5's fit_budget then drops every progress row first (its own AC says a fixture whose rest_bytes alone exceeds the budget 'drops every row and returns a positive still_over_by'), and only afterwards does Task 9's step 2 cut the packages lists. Nothing brings progress rows back, so the Task 9 line 'keeps progress rows for the first worktrees' is false by construction. The order 'drop progress rows first, then shrink the sweep lists' is the spec's (source.md:205) and Revision 1's (source.md:401); applied to the real worst case it publishes a file with no progress rows at all, which defeats the feature exactly when many worktrees exist."
    citation:
      - "TASK-WF-designSpecR1-20261222-230129.md:92 (Task 5 body: fit_budget step 1 drops rows until the document fits, returns still_over_by)"
      - "TASK-WF-designSpecR1-20261222-230129.md:97 (Task 5 AC: rest_bytes alone over the budget drops every row, positive still_over_by)"
      - "TASK-WF-designSpecR1-20261222-230129.md:156 (Task 9 body: step 2 runs when still_over_by is above 0)"
      - "TASK-WF-designSpecR1-20261222-230129.md:162 (Task 9 AC: 100 x 235 x about 86 bytes, 'keeps progress rows for the first worktrees')"
      - "source.md:205 (order of the two fit steps) and source.md:401 (D-002 and the fixture sizes)"
      - "src/superclaude/cli/observe/sweepfile.py:26 (SWEEP_FILE_MAX_BYTES = 2 MiB)"
    recommended_change: "Task 5 and Task 9: when rest_bytes alone is over the budget, dropping progress rows cannot help, so cut the worktrees[].packages lists first (last worktree backwards, packages_omitted on each cut entry) until rest fits with room for the progress document, then run fit_budget on what room is left. Give fit_budget the post-cut rest_bytes (Task 5 keeps its signature; to_json does the cut before the call), reword Task 9 body and AC to that order, and add the arithmetic to the AC: for the 100 x 235 fixture the cut leaves the file under 1.75 MiB and omittedWorktrees is 0 or small. Note the order change as a deliberate deviation from source.md:205 in the plan. If the owner prefers the spec order, reword the AC to 'omittedWorktrees equals 100 and coverage is partial', and say so in Task 16."
  - id: F-02
    severity: MEDIUM
    kind: Grounded
    claim: "Task 11 puts the 30 second clock rule of D-012 into parse_sweep, but parse_sweep(data, file_name) has no clock and neither has read_sweep or the collector's cache. The observer's clock exists only in build_view(result, session, clock, ...), where the existing skew rule already sits with a different limit: _sweep_skewed marks the whole read 'skewed' when collected_end is more than SKEW_TOLERANCE_S = 1.0 second ahead. The progress observedAt is the same instant as collected.end (source.md:379), so a file 29 seconds ahead is accepted by Task 11's AC while the sweep line already says 'skewed', and nothing says whether the band shows. A SweepRead cached by the collector is also never re-judged as the clock moves."
    citation:
      - "TASK-WF-designSpecR1-20261222-230129.md:189 and :196 (Task 11 body and AC: 31 s invalid, 29 s accepted, in parse_sweep)"
      - "src/superclaude/cli/observe/sweepfile.py:268 (parse_sweep(data, file_name), no clock) and :317-321 (read_sweep, no clock)"
      - "src/superclaude/cli/observe/view.py:36-38 (SKEW_TOLERANCE_S = 1.0) and :540-542 (_sweep_skewed) and :1324-1330 (build_view has clock)"
      - "src/superclaude/cli/observe/collector.py:261-287 (cache by folder, inode, mtime_ns, size; no clock)"
    recommended_change: "Task 11: apply the 30 s rule in build_view next to _sweep_skewed (View.progress None, progress_state invalid), not in parse_sweep; keep parse_sweep pure. State which rule wins when the sweep is 'skewed' (1 s) but the progress stamp is within 30 s: say the band is not drawn while the sweep state is skewed, or say the 30 s limit is deliberately looser and why. AC: a fixture at +29 s, +31 s and +0.5 s, and one for the collector keeping its last accepted object (that part can stay in Collector._read_sweep)."
  - id: F-03
    severity: MEDIUM
    kind: Grounded
    claim: "Task 3's acceptance line contradicts the spec's phase rule. The plan says a four-task plan with two complete, one blocked and one untouched task gives phase `running`; source.md:188 defines `blocked` as 'any blocked task and none running'. In that fixture one task is blocked and no task has an open start, so by the spec the phase is `blocked`. The plan also never defines what 'running' means (a latest start with no later verdict is the only reading that fits the spec), so an implementer must guess."
    citation:
      - "TASK-WF-designSpecR1-20261222-230129.md:69 (Task 3 AC 4)"
      - "source.md:188 (phase rule) and source.md:406 (D-007)"
    recommended_change: "Task 3: either change the AC phase to `blocked` or change the fixture (two complete, one blocked, one started and not finished, one untouched gives `running`); add one AC line per phase value (not-started, running, blocked, awaiting-final, complete, archived) and one sentence in the body that running means 'some task has a latest start and no later verdict'."
  - id: F-04
    severity: MEDIUM
    kind: Grounded
    claim: "A worktree's identity is never defined. WorktreeFacts needs worktree_key and label, build_document orders by worktreeKey and the observer keeps the raw key apart from the cleaned label, yet Task 4's helper is unknown_worktree(reason) with no key or label, Task 6 attaches that helper in _failed_worktree, and Task 4 makes build_document turn a None progress into an unknown row. A None carries no path, so the row cannot get a key, two unread worktrees collide, and the display order (blocked, stage index, worktreeKey) is undefined for them. The words worktreeKey appear in the plan only as a schema field (line 31) and in the ordering sentence (line 76). _failed_worktree itself has the path (path, packages, name, reason)."
    citation:
      - "TASK-WF-designSpecR1-20261222-230129.md:31 and :76 (the only two mentions of worktreeKey; unknown_worktree(reason) at :76)"
      - "TASK-WF-designSpecR1-20261222-230129.md:84 (AC: a worktree handed in with progress None appears as an unknown row) and :108 (Task 6 attaches unknown_worktree(reason))"
      - "source.md:87-90 (WorktreeFacts holds worktree_key and label) and source.md:201 (order by worktreeKey)"
      - "src/superclaude/cli/sweep/probes.py:1439-1443 (_failed_worktree has path)"
    recommended_change: "Task 4: define worktree_key and label once (for example the project-relative or final path part cleaned by sanitize, with a short hash of the resolved path when two share a name; main checkout labelled 'main checkout'), change the helper to unknown_worktree(key, label, reason), and have to_json hand build_document pairs (path, facts or None) so a None still has a key. AC: two unread worktrees with the same folder name get two rows with different keys, and the order is the same on two runs."
  - id: F-05
    severity: MEDIUM
    kind: Grounded
    claim: "Task 13 exports 'the consumed progress object (the fields parse_consumer keeps)' as the snapshot's new root `progress`, but the spec says the snapshot holds 'the same document' / 'the document unchanged'. The two are different shapes: a tolerant consumer drops unknown fields and shows unknown enums as raw text. The plan gives no field list for ConsumedProgress, the snapshot root is closed (`additionalProperties: false`), so the new property needs a schema, and the plan's AC ('validates with and without the root progress object') cannot pin a shape that no task defines. Other dashboards would read a snapshot whose `progress` is not the contract of progress.schema.json."
    citation:
      - "TASK-WF-designSpecR1-20261222-230129.md:218 (Task 13 body) and :224 (AC)"
      - "source.md:151 (optional root progress holding the same document) and source.md:248 (holding the document unchanged)"
      - "src/superclaude/cli/observe/snapshot.schema.json:6 (additionalProperties false at the root)"
      - "TASK-WF-designSpecR1-20261222-230129.md:92 (ConsumedProgress named, no fields listed)"
    recommended_change: "Task 13: export the validated producer document (strings sanitized) so the snapshot's `progress` is valid against progress.schema.json, declare the property in snapshot.schema.json as an object that references the same field list, and say in Task 5 what ConsumedProgress holds (at least the whole sanitized dict as `document`). AC: the exported progress validates with validate_document."
  - id: F-06
    severity: MEDIUM
    kind: Grounded
    claim: "Task 8 and Task 10 are mis-ordered, and Task 8 describes guards that do not exist. (a) Task 8 is a test-only task whose allow-list names 'names inside one brainstorm folder', code that Task 10 adds later; Task 10's third AC relies on 'the wrapped-open test of Task 8' but Task 10 depends only on Task 7. (b) Task 8 says the new reads are 'covered by the same guards as the existing ones: allowed reads are ...'. The existing tests hold no file-read allow-list: test_probes_allowlist.py pins argv templates and scans probes.py for write-verb strings, test_readonly.py diffs the tree for stray writes and records argv. The wrapped open/scandir allow-list is new, and the plan puts it in tests/test_progress.py. This is the same ordering fault the first review raised (its F-09), only half repaired."
    citation:
      - "TASK-WF-designSpecR1-20261222-230129.md:136-146 (Task 8: depends on Task 7; brainstorm names in the allow-list) and :171 (Task 10 depends on Task 7) and :180 (Task 10 AC uses Task 8's test)"
      - "tests/sweep/test_probes_allowlist.py:420-450 (argv allow-lists) and :563-574 (write-verb string scan)"
      - "tests/sweep/test_readonly.py:1-7 and :498-507 (snapshot-diff and stray-write tests)"
      - "tests/sweep/conftest.py:388-403 (the `reads` fixture only counts read sizes through probes.open)"
    recommended_change: "Task 10: `Depends on: Task 7, Task 8`, and Task 8 names the brainstorm reads as 'added by Task 10' (or move Task 8's brainstorm clause into Task 10). Task 8 body: say plainly that the file-read allow-list test is new, name its file, and keep the extensions to test_readonly.py and test_probes_allowlist.py to what they can pin (no write, no process, no new argv)."
  - id: F-07
    severity: LOW
    kind: Grounded
    claim: "Task 6 reads inputs 'for each bound package' and one of its ACs needs a bound package (a pair read that changes gives conflict), but the binding rule is written in Task 7. The existing _package_active(pkg, changed) already exists and gives Task 6 a working bound set, so the two tasks can pass in order; the plan just does not say so."
    citation:
      - "TASK-WF-designSpecR1-20261222-230129.md:108 and :115 (Task 6) and :123 (Task 7 writes the binding)"
      - "src/superclaude/cli/sweep/probes.py:1315-1319 (_package_active)"
    recommended_change: "Task 6: add one sentence 'binds by _package_active(pkg, changed) only; Task 7 adds the locator, the memo and the activity rule'."
  - id: F-08
    severity: LOW
    kind: Grounded
    claim: "Work package WP8 is only partly carried. T15 (empty diff of the implement protocol) sits in Task 8 AC 4 and Task 16 AC 4. `make test`, `make lint` and a look at the rendered band on a known fixture appear in no task: the plan names only `make lint-architecture` (Task 5). The coverage matrix row INF-035 matches by words only. quality-gates.md:22 gives final verification to the executor and forbids a verification-only task, so the gap is small; the one part with no owner is the fixture check of the counts."
    citation:
      - "source.md:297 and :312 (make test, make lint, fixture check)"
      - "TASK-WF-designSpecR1-20261222-230129.md:99 (only make target named), :148 and :272 (T15 checks)"
      - "~/.claude/skills/sc-workflow-protocol/refs/quality-gates.md:22"
    recommended_change: "Task 16: add one AC 'make test and make lint pass on the final tree' and one AC that a recorded run of the observer over a fixture sweep file with a known ledger shows the expected counts (command and expected text in the AC)."
  - id: F-09
    severity: LOW
    kind: "[INFERRED]"
    claim: "Task 15 has two loose ends on the render side. (a) The '+k more' text belongs on the project row, but the plan builds the band lines in _compose and hands them to _framed_ledger as an argument; the allowed count is known only inside _framed_ledger (pass 2), so a finished project line cannot be passed in. A callable or a (project row builder, worktree rows) pair solves it and still passes the field guard. (b) On the plain path the band lines go into `head`, so `top` also feeds the inspector focus branch right after it and would shorten the inspector body; neither document mentions or tests that."
    citation:
      - "TASK-WF-designSpecR1-20261222-230129.md:247 (band lines built in _compose, '+k more' on the project row)"
      - "src/superclaude/cli/observe/render.py:1172-1178 (_framed_ledger signature, only caller at :1430), :1418 (top = head + gap_part + tail), :1420-1424 (inspector branch uses top)"
      - "tests/observe/test_render.py:2421-2447 (guard collects view.<name> reads in _framed_ledger)"
    recommended_change: "Task 15: say the argument is a builder taking the allowed count, and add an AC that inspector focus is byte-identical with and without a band (or that the band is shown there and the height is tested)."
  - id: F-10
    severity: LOW
    kind: Grounded
    claim: "Task 12 says to correct the 'comments' that call the sweep a ten minute job, but the text is also in the --sweep-max-age help string and ties to the default value: SWEEP_MAX_AGE_DEFAULT = 1200.0 'two intervals of the 10 minute sweep job'. With the real 300 second cadence 1200 is four intervals, not two. The plan edits no number, and tests/observe/test_commands.py:902-904 pins 1200.0 and repeats the old words in a comment. The AC 'no comment in observe/commands.py says every ten minutes' passes while the help string still does."
    citation:
      - "src/superclaude/cli/observe/commands.py:102-104 (default and comment) and :529-530 (help string)"
      - "tests/observe/test_commands.py:902-904"
      - "TASK-WF-designSpecR1-20261222-230129.md:203 and :211"
    recommended_change: "Task 12: name the help string as well, keep 1200 and say 'four intervals of the 300 second sweep tick' (or 'twenty minutes'), and make the AC check the help text of --sweep-max-age and --sweep-dir."
  - id: F-11
    severity: LOW
    kind: Grounded
    claim: "Task 6 adds `progress: WorktreeFacts | None` to WorktreeState in models.py, whose docstring says 'Only the standard library is imported, and no type from superclaude.contracts is redeclared here'. The annotation needs the name WorktreeFacts to resolve (a TYPE_CHECKING import at least), which becomes the first import of superclaude.contracts from cli (no module outside contracts/ imports it today) and makes the docstring false. No test pins stdlib-only: test_b5 compares class names only, and contracts/__init__.py imports only dataclasses and typing, so no cycle."
    citation:
      - "src/superclaude/cli/sweep/models.py:1-8 (docstring) and :339-356 (WorktreeState)"
      - "tests/sweep/test_classify.py:2767-2774 (class-name comparison)"
      - "src/superclaude/contracts/__init__.py:38-41 (imports)"
    recommended_change: "Task 6: name the import (under TYPE_CHECKING) and the docstring line to edit in models.py."
  - id: F-12
    severity: LOW
    kind: Grounded
    claim: "Task 14 makes the mock-ups and label table in .dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md sections 5 and 6 the contract for cell-for-cell tests, but that folder is untracked in this worktree (git status shows `??`), and the project rule stages .dev/tasks, not .dev/brainstorms. A test that opens that file fails in any other checkout; a test that holds its own copy is fine, but the task does not say which."
    citation:
      - "TASK-WF-designSpecR1-20261222-230129.md:234 and :239"
      - ".dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md:222 and :263 (section 5 and section 6 headings)"
    recommended_change: "Task 14: first step copies the three mock-ups and the label table into golden files under tests/observe/ (tracked), so no test reads the brainstorm folder."
  - id: F-13
    severity: LOW
    kind: Grounded
    claim: "Two small wording points. (a) Task 7 says the memo lives in the Budget object 'that collect creates'; collect(ctx, runs, root, budget) receives it (the caller builds it), so the field must be initialised in Budget.__init__ for the many tests that call read_worktree(path, Budget()). (b) Task 13 quotes 'build_view has 109 callers'; codegraph lists a second unrelated build_view (src/superclaude/cli/asks/decision_view.py:260) and .dev scratch scripts, and I could not reproduce 109 for the observer function."
    citation:
      - "TASK-WF-designSpecR1-20261222-230129.md:123 and :218"
      - "src/superclaude/cli/sweep/probes.py:190-215 (Budget.__init__) and :2050-2052 (collect signature)"
      - "tests/sweep/test_classify.py:2666 (probes.read_worktree(path, probes.Budget()))"
    recommended_change: "Task 7: 'a new defaulted field set in Budget.__init__'. Task 13: drop the count, name the test files."
revision_1_check:
  # status per item: carried | carried-in-words-only | not-carried
  - {item: D-001, status: carried, where: "Task 9 body :156 and AC :161", note: "key only when facts exist; test_cli_contract.py edited on purpose (15 to 16 keys, GOLDEN_V1 entry), checked at test_cli_contract.py:1014 and :1110-1132; test_report.py:2036-2044 builds worktrees with no facts (default progress None) and passes; real callers named, no '48'"}
  - {item: D-002, status: carried-in-words-only, where: "Task 5 :92, Task 9 :156 and :162", note: "packages_omitted and the 1.75 MiB constant (Task 2 :45) are there; the AC cannot pass, see F-01"}
  - {item: D-003, status: carried, where: "Task 9 body :156 and AC :164", note: "one real run of `uv run superclaude sweep run` after the change, wall time in ./artifacts/t9-timing.md, pass line under 90 s and no unscanned worktree; the command exists (src/superclaude/cli/sweep/commands.py:632-655) and .dev/sweeps is ignored (.gitignore:263)"}
  - {item: D-004, status: carried, where: "Task 4 :76 and :84, Task 6 :108 and :116", note: "the four early exits at probes.py:1411,1416,1421,1427 verified; the row still lacks a key and label, see F-04"}
  - {item: D-005, status: carried, where: "Task 7 :123 and :128-131, Task 10 :179", note: "activity rule stated once in Task 7, Task 10 feeds it; no-evidence and finished-spec-run cases present"}
  - {item: D-006, status: carried, where: "Task 8 :139 and :146", note: "locator reads named with the 4096 byte limit; see F-06 for what the guard really is"}
  - {item: D-007, status: carried, where: "Task 2 AC :50, Task 3 AC :69", note: "Task 2 uses ledger records only; the untouched-task check sits in Task 3, but its phase word is wrong, see F-03"}
  - {item: D-008, status: carried, where: "Task 2 :45 and Task 5 :92", note: "stdlib only at module level; jsonschema inside validate_document; never on the producer path"}
  - {item: D-009, status: carried, where: "Task 15 :247 and AC :255", note: "guard at test_render.py:2421-2447 verified; see F-09 for the '+k more' builder"}
  - {item: D-010, status: carried, where: "Task 2 :45 and AC :54", note: "nine forms; the nine fenced '^' lines are ledger.md:24,38,57,71,102,103,242,243,244, each inside a fence (fence lines 23-25, 37-39, 56-58, 70-72, 101-104, 241-245)"}
  - {item: D-011, status: carried, where: "Task 5 :99", note: "AST test plus lint run; the claim sits on the AST test"}
  - {item: D-012, status: carried, where: "Task 11 :189 and AC :196", note: "both rules present; the clock rule is put where no clock exists, see F-02"}
  - {item: "Task 7 memo note", status: carried, where: "Task 7 :123", note: "memo in the Budget object, no signature change; see F-13 for the wording"}
grounding_check:
  verified_as_named: "probes.py:190 Budget, :793 _stable, :1270 _worktree_state, :1315 _package_active, :1402 _read_worktree, :1411/1416/1421/1427 the four _failed_worktree exits, :1423 the status call, :1429, :1433 read_worktree, :1439 _failed_worktree, :2050 collect; models.py:339 WorktreeState and :329 PackageRecord; report.py:1063 to_json and :1119-1142; module.py:99, :120, :217, :320; contract.py:50; sweepfile.py:26, :120, :268, :317; collector.py:244; view.py:373, :427, :1324; render.py:1131-1163 _plain_ledger, :1169, :1172, :1260, :1418, :1430, :1436; terminal.py:21-24, :30, :32, :35; scope.py:15 and :73; archive_workspace.py:68-70; ledger.md nine patterns and fences; claim.md 'Tasklist locator' section; sc-brainstorm-protocol/SKILL.md artifact list (seed-brief, enrichment, merged-requirements, return-contract); tests test_cli_contract.py:1014 and :1110-1132, test_report.py:219 and :2036-2044, test_classify.py:2276 and :2675-2774, test_asks.py:1941 and :1985, test_render.py:2421-2447, test_sweepfile.py:685, test_collector.py:874, test_commands.py:902-904; every test and doc file named by the 16 tasks exists (existence checked); tests/test_progress.py does not exist yet, as the plan says; src/superclaude/contracts/ holds only __init__.py; wheel include of src/** ships the new JSON file (pyproject.toml:73-78)"
  mismatches:
    - "tasklist:139 'covered by the same guards as the existing ones: allowed reads are ...': the existing sweep tests hold no file-read allow-list, see F-06"
    - "tasklist:218 snapshot holds 'the consumed progress object' vs source.md:151 and :248 'the same document', see F-05"
    - "tasklist:123 'Budget object that collect creates' vs probes.py:2050-2052, see F-13"
    - "tasklist:203 and :211 say 'comments'; the text is also in a click help string and ties to the default 1200.0, see F-10"
    - "tasklist:69 phase `running` vs source.md:188, see F-03"
  not_verified: "any test run (nothing was executed beyond read-only text matching and one read-only script); the plan's size figures (about 86 bytes per package entry, 235 entries, 100 worktrees) are the plan's own and my 2,021,000 byte product uses them; the real sweep run time on this checkout; the observer golden files were not diffed; whether `uv run superclaude sweep run` finishes here without an Orca Run bound; the 105 to-do package count; the 109 build_view caller count"
owner_gates_check: "respected: no database (Task 16 names it an open owner decision, tasklist:264 and :270), no new service, no host-timer install (tasklist:21), no change to sc-implement-protocol or the plugins mirror (Task 8 AC :148 and Task 16 AC :272), nothing under .claude/, no Orca link flag; OD-1 to OD-13 stay unanswered and each default is used as the spec names it. The real sweep run of Task 9 writes under .dev/sweeps, which .gitignore:263 ignores."
best_practice_notes:
  strengths: "plan gates hold: REQ ids appear only on Covers lines (grep of the plan finds none elsewhere), no checkbox or numbered line, no verification-only task (Task 8 edits tests/, which are delivery files); Depends on chains are acyclic and follow WP1 (Tasks 1-5), then the sweep lane (6-10) and the observer lane (11-13), then 14, 15, 16; every one of the 12 Revision 1 items has a body edit and, for 11 of them, an acceptance line; the first review's findings on the render guard, the pin test scope, the stdlib-only module, the lint claim, the timing and the untouched task were all repaired; ACs are numeric and observable"
  weaknesses: "one acceptance line that cannot pass (F-01), a rule placed where no clock exists (F-02), a wrong phase word (F-03), an undefined worktree identity (F-04), an export shape that differs from the spec (F-05), and a half-repaired ordering fault (F-06); the first plan's WP8 gap is still open at LOW (F-08)"
confidence:
  citation_grounding: 0.88          # every finding cites lines read in this run; the 2,021,000 byte figure is my product of the plan's own numbers and is marked so
  coverage_completeness: 0.84       # coverage_pct 1.0 parsed, 0.9091 union (0.8939 with the one false match removed); 6 unmapped rows classified, 1 true gap and 5 rule artefacts by judgement, not by the rule
  deviation_classification_clarity: 0.82   # UC-1 has no deviations; findings carry one severity and one kind each; the HIGH grade of F-01 is a judgement (an AC that cannot pass), not an existing-test break
  risk_surface_coverage: 0.80       # found AC contradictions, ordering and placement faults; no test was executed, goldens not diffed, real sweep cost not measured
  recommendation_actionability: 0.88   # each finding names a task, a file and a checkable AC
  overall_C: 0.844                  # arithmetic mean of the five; below 0.85, and coverage_degraded is parsed-sparse, so no Tier-1 stop is claimed
gap_list:
  spec_requirements_not_covered:
    - {row: INF-043, spec: "source.md:312", what: "WP8: make test, make lint, a look at the rendered band on a known fixture (T15 is carried)", finding: F-08}
  spec_requirements_weakened:
    - {row: INF-009, spec: "source.md:151", what: "snapshot root progress holds 'the same document'; the plan exports the consumed object", finding: F-05}
    - {row: "INF-020 / INF-047", spec: "source.md:205 and :401", what: "second fit step present in words; with step 1 first it cannot keep any progress row in the stated worst case", finding: F-01}
  tasks_that_contradict_existing_code_or_spec:
    - {task: Task 9, what: "AC 'keeps progress rows for the first worktrees' vs Task 5 fit_budget dropping every row when rest_bytes is over the budget", finding: F-01}
    - {task: Task 11, what: "30 s clock rule in parse_sweep (no clock) vs the existing 1 s skew rule in view.py:540-542", finding: F-02}
    - {task: Task 3, what: "phase running vs source.md:188 blocked", finding: F-03}
    - {task: Task 13, what: "export of the consumed object vs source.md:151 and :248", finding: F-05}
    - {task: Task 12, what: "'comments' only, while the stale text is in a help string tied to a pinned default of 1200", finding: F-10}
  risky_ordering:
    - {tasks: "Task 8 / Task 10", what: "Task 8's allow-list names brainstorm reads that Task 10 adds; Task 10's AC uses Task 8's test but depends only on Task 7", finding: F-06}
    - {tasks: "Task 6 / Task 7", what: "Task 6 reads bound packages; binding is written in Task 7 (_package_active already exists)", finding: F-07}
  hidden_assumptions:
    - "worktree identity (key and label) is derived somewhere; no task says where (F-04)"
    - "the '+k more' text can be finished after the allowed count is known inside _framed_ledger (F-09)"
    - "inspector focus is unaffected by band lines in head (F-09)"
    - "the mock-ups are available to tests although their folder is untracked (F-12)"
    - "a real `uv run superclaude sweep run` can finish in this environment (Task 9 AC :164)"
    - "the host cron line exists (OD-4): stated in tasklist:21 and Task 16, not checkable by any task"
  spec_internal_issues:
    - "source.md:205 and :401 order the fit steps so that the stated 100 x 235 fixture loses every progress row before the list cut runs (F-01)"
    - "source.md:414 asks for a 30 s clock limit while view.py:38 holds a 1 s skew limit on the same instant (F-02)"
    - "source.md:151 and :248 say the snapshot holds the same document; source.md:154 says the export carries all rows; neither says the consumer's object (F-05)"
  rule_artefact_misses_not_gaps: [INF-010, INF-012, INF-026, INF-042, INF-045]   # the single-task containment rule cannot see content spread over several tasks, kept in the Constraints section, or written in words where the spec uses identifiers
  false_match_by_words: [INF-035]   # counted as matched by the rule, but no task runs make test or make lint

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters; count them), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote that must occur verbatim in the cited lines, written with plain characters, never HTML escapes). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. Grade a finding blocking only when correcting the plan would change a named acceptance check, a required behaviour or deliverable, or a safety boundary; a defect of form only is MINOR. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-22T23:01:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1099 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1099

### src/superclaude/cli/sweep/probes.py:1270-1319

`````python
def _worktree_state(
    path: Path,
    status: StatusParse | None,
    packages: tuple[PackageRecord, ...],
    origin_repo: str | None = None,
) -> WorktreeState:
    if status is None:
        return WorktreeState(
            path=str(path),
            status_read=False,
            uncommitted=None,
            unpushed=None,
            dev_tasks_unsaved=None,
            changed_paths=(),
            packages=packages,
            shared_package_ids=(),
            frozen=None,
        )
    changed = tuple(p for _, p in status.entries)
    unpushed: bool | None
    if status.ahead is not None and status.ahead > 0:
        unpushed = True
    elif status.has_upstream and status.ahead == 0:
        unpushed = False
    else:
        unpushed = None
    marked = tuple(
        replace(pkg, active=_package_active(pkg, changed)) for pkg in packages
    )
    return WorktreeState(
        path=str(path),
        status_read=True,
        uncommitted=bool(changed),
        unpushed=unpushed,
        dev_tasks_unsaved=any(p.startswith(".dev/tasks/") for p in changed),
        changed_paths=changed,
        packages=marked,
        shared_package_ids=(),
        frozen=None,  # set to True by classify_all from the rows' policy, never here
        upstream_note=status.header_note,
        branch=status.branch,
        origin_repo=origin_repo,
    )


def _package_active(pkg: PackageRecord, changed: tuple[str, ...]) -> bool:
    """GQ-101: active when the one status call lists a path inside the package folder."""
    places = ("to-do", "done") if pkg.location == "both" else (pkg.location,)
    prefixes = tuple(f".dev/tasks/{place}/{pkg.id}/" for place in places)
    return any(p.startswith(prefixes) for p in changed)
`````

### src/superclaude/cli/sweep/probes.py:1402-1443

`````python
def _read_worktree(
    path: Path, budget: Budget
) -> tuple[WorktreeState, tuple[SourceCoverage, ...]]:
    """The state plus its git row and one row per unread package folder or ledger."""
    name = f"git status {path}"
    packages, package_rows = _packages(path, budget)
    try:
        os.stat(path)
    except OSError:
        state, row = _failed_worktree(path, packages, name, "worktree not readable")
        return state, (row, *package_rows)
    timeout = budget.call_timeout()
    if timeout is None:
        reason = _unscanned(budget.budget_reason())
        state, row = _failed_worktree(path, packages, name, reason)
        return state, (row, *package_rows)
    try:
        blocked, origin_repo = _filter_blocks_status(path, timeout)
        if blocked:
            state, row = _failed_worktree(path, packages, name, FILTER_REASON)
            return state, (row, *package_rows)
        raw = _git(path, *ALLOWED_GIT[0], timeout=timeout)
    except GitCallFailed as exc:
        cut = str(exc).startswith("timeout") and budget.cut()
        reason = _unscanned(budget.budget_reason()) if cut else "worktree not readable"
        state, row = _failed_worktree(path, packages, name, reason)
        return state, (row, *package_rows)
    state = _worktree_state(path, parse_status(raw), packages, origin_repo)
    return state, (SourceCoverage(name, "read", None, None), *package_rows)


def read_worktree(path: Path, budget: Budget) -> tuple[WorktreeState, SourceCoverage]:
    """One ``git status`` for ``path`` plus its package folders; never raises."""
    state, rows = _read_worktree(path, budget)
    return state, rows[0]


def _failed_worktree(
    path: Path, packages: tuple[PackageRecord, ...], name: str, reason: str | None
) -> tuple[WorktreeState, SourceCoverage]:
    state = _worktree_state(path, None, packages)
    return state, SourceCoverage(name, "unscanned", None, reason)
`````

### src/superclaude/cli/sweep/report.py:1063-1075

`````python
def to_json(
    result: SweepResult, ctx: SweepContext, report_path: str
) -> dict[str, object]:
    """The JSON v1 object (DESIGN 7.4): every key present, values sanitized but never cut."""
    summary = result.summary
    counts = summary["counts"]
    by_path = {_norm_path(w.path): w for w in result.worktrees}
    return {
        "schema_version": JSON_SCHEMA_VERSION,
        "observed_at": _iso(ctx.now),
        "collected": {
            "start": _iso(result.collected_start),
            "end": _iso(result.collected_end),
`````

### src/superclaude/cli/sweep/report.py:1119-1142

`````python
        "worktrees": [
            {
                "path": sanitize(w.path),
                "status_read": w.status_read,
                "uncommitted": w.uncommitted,
                "unpushed": w.unpushed,
                "dev_tasks_unsaved": w.dev_tasks_unsaved,
                "frozen": w.frozen,
                "packages": [
                    {"id": sanitize(p.id), "location": p.location, "state": p.state}
                    for p in w.packages
                ],
                "shared_package_ids": [sanitize(i) for i in w.shared_package_ids],
                "removable": w.removable,
                "removable_reason": (
                    None if w.removable_reason is None else sanitize(w.removable_reason)
                ),
                "branch": None if w.branch is None else sanitize(w.branch),
                "origin_repo": None
                if w.origin_repo is None
                else sanitize(w.origin_repo),
            }
            for w in result.worktrees
        ],
`````

### src/superclaude/cli/sweep/module.py:217-234

`````python
def quiet_step(
    data: dict[str, Any],
    report: Path,
    output_dir: Path,
    now: datetime,
    err: Callable[[str], None],
) -> tuple[str, bool]:
    """A quiet tick: no report pair, ``latest.json`` rewritten in place naming the newest pair."""
    latest_written = True
    try:
        data = {**data, "report_path": str(report)}
        payload = json.dumps(data)
        problem = commands._publish_latest(payload + "\n", output_dir)
        if problem is not None:
            latest_written = False
            err(f"[sweep publish] latest file not written: {problem}")
        else:
            for line in _trim(output_dir, now, True):
`````

### src/superclaude/cli/sweep/module.py:304-345

`````python
    def output(self, result: Processed, ctx: ModuleContext) -> ModuleOutput:
        """Publish through the same stages as ``run``; write nothing to stdout or stderr.

        ``reason`` is ``scope_unknown`` when the project of the root is not known (a scan of a
        folder that is not a checkout), else ``coverage_incomplete`` when ``ask_coverage.complete``
        is not the boolean ``True``, else ``latest_not_written`` when the latest file was not
        written, else None.
        """
        lines: list[str] = []
        # Only the default folder has a ``latest.json``, so only there can a tick be quiet.
        default = result.output_dir == (result.checkout / ".dev" / "sweeps").resolve()
        scan: dict[str, Any] | None = None
        fp: str | None = None
        quiet: Path | None = None
        if default:
            try:  # a scan that cannot be read for its fingerprint just publishes: output_step reports it
                scan = commands.to_json(result.result, result.ctx, "")
                fp = contract.fingerprint(scan)
                quiet = _quiet_report(
                    _read_publish_state(ctx.state_dir),
                    fp,
                    result.now,
                    result.output_dir,
                )
            except Exception:
                scan = fp = quiet = None
        if quiet is not None and scan is not None:
            payload, latest_written = quiet_step(
                scan, quiet, result.output_dir, result.now, lines.append
            )
        else:
            payload, latest_written = output_step(
                result.result,
                result.ctx,
                result.output_dir,
                result.checkout,
                result.now,
                lines.append,
                keep_newest=True,
            )
            if default and fp is not None:
                _write_publish_state(
`````

### src/superclaude/cli/observe/sweepfile.py:268-314

`````python
def parse_sweep(data: bytes, file_name: str | None = None) -> SweepRead:
    """Validate and reduce the bytes of one sweep file; never raises."""
    try:
        doc = json.loads(
            data, object_pairs_hook=_no_duplicates, parse_constant=_reject_constant
        )
    except _DuplicateKey:
        return _fail(UNAVAILABLE, "duplicate-key", file_name)
    except (ValueError, RecursionError):
        return _fail(UNAVAILABLE, "parse", file_name)
    if not isinstance(doc, dict):
        return _fail(UNAVAILABLE, "schema", file_name)
    version = doc.get("schema_version")
    if (
        isinstance(version, bool)
        or not isinstance(version, int)
        or version != 1
        or not isinstance(doc.get("observed_at"), str)
        or not isinstance(doc.get("collected"), dict)
        or not isinstance(doc.get("scope"), dict)
        or not isinstance(doc.get("rows"), list)
    ):
        return _fail(UNAVAILABLE, "schema", file_name)
    doc.pop("asks", None)  # question text is never held past this line
    scope = doc["scope"]
    runs = scope.get("runs")
    summary = _dict(doc.get("summary"))
    net = _dict(doc.get("safety_net"))
    lapsed = net.get("lapsed")
    rows, sweep_rows, bad_rows = _rows(doc["rows"])
    return SweepRead(
        state=OK,
        file_name=file_name,
        report_path=_text(doc.get("report_path")),
        collected_end=_epoch(doc["collected"].get("end")),
        scope_runs=tuple(sanitize(r) for r in runs if isinstance(r, str))
        if isinstance(runs, list)
        else (),
        scope_root=_text(scope.get("root")) or "",
        rows=MappingProxyType(rows),
        sweep_rows=sweep_rows,
        bad_rows=bad_rows,
        cut=bool(summary.get("bound_reached"))
        or summary.get("total_is_lower_bound") is True,
        ask_relay_scan=_text(net.get("last_scan_at")),
        ask_relay_lapsed=lapsed if isinstance(lapsed, bool) else None,
    )
`````

### src/superclaude/cli/observe/collector.py:235-290

`````python
    def sweep_max_age(self) -> float | None:
        """The ``--sweep-max-age`` limit in seconds, None when no limit is set."""
        return self._sweep_max_age

    @property
    def sweep_last_good(self) -> SweepRead | None:
        """The previous good read; kept only when a max age is set, else always None."""
        return self._sweep_last_good

    def _read_sweep(self) -> SweepRead:
        """Read latest.json, unless its folder, inode, mtime and size are those of the last good read.

        The sweep rewrites the file in place (the same inode), which moves the modification time
        and usually the size; its first run, and a person who replaces the file, give a new inode.
        """
        fixed = getattr(
            self._source, "sweep_dir", None
        )  # a replay: explicit, no search
        folder_arg, auto = (
            (fixed, False)
            if fixed is not None
            else (
                self._sweep_dir,
                self._sweep_auto,
            )
        )
        key: tuple[Any, ...] | None = None
        folder = find_sweep_dir(folder_arg, auto)
        if folder is not None:
            try:
                info = os.stat(folder / LATEST_NAME, follow_symlinks=False)
                key = (
                    str(folder),
                    LATEST_NAME,
                    info.st_ino,
                    info.st_mtime_ns,
                    info.st_size,
                )
            except OSError:
                key = None
        cache = self._sweep_cache
        if key is not None and cache is not None and cache[0] == key:
            return cache[1]
        read = read_sweep(folder_arg, auto)
        if read.state == SWEEP_OK:
            self._sweep_cache = (key, read) if key is not None else None
            if self._sweep_max_age is not None:
                self._sweep_last_good = read
        else:
            self._sweep_cache = None
            if self._sweep_last_good is not None:  # only ever set when a limit is set
                read = replace(read, last_good=self._sweep_last_good)
        return read

    def _question_fields(
        self, previous: CycleResult, started: float, number: int, namespace: str
`````

### src/superclaude/cli/observe/render.py:1172-1236

`````python
def _framed_ledger(
    view: View,
    policy: TerminalPolicy,
    title: list[Line],
    tail: list[Line],
    footer_height: int,
) -> tuple[list[Line], object] | None:
    """The ledger screen (no questions panel) as three full-width panes, or ``None`` when the
    framed screen would leave fewer than ``MIN_LEDGER_ROWS`` ledger rows (or overflow the
    height), in which case the caller keeps the plain head.

    Order: the title bar, the attention pane (heavy amber, ``QUESTIONS_TITLE``, the gap notice and
    the historical-hidden note, or the panel summary while nothing is read), the observation pane
    (round slate: ``header2``, the counts lines laid out to the inner width, ``changes_line``),
    ``tail`` (the filter input, notes and the one-off message stay outside the frames), then the
    ledger pane (round slate, border only: the legend, the column heading and the rows). Every
    body is built from those view fields and the ledger rows, nothing else.
    Returns ``(lines above the footer rule, window)``."""
    width = policy.width
    inner = width - 2 * (1 + INNER_PAD)
    panel = view.questions
    hist = view.historical_note
    attention = _wrapped(view.gap_notice, inner, policy, "muted")
    if panel is not None and not panel.replaces_gap:  # questions on, nothing read yet
        attention += _wrapped(panel.summary, inner, policy, "muted")
    if hist:  # shares the gap notice's row when both fit on it, else its own lines
        if (
            len(attention) == 1
            and cell_len(attention[0].plain) + 2 + cell_len(hist) <= inner
        ):
            attention[0] = join(attention[0], seg(f"  {hist}", "muted"))
        else:
            attention += _wrapped(hist, inner, policy, "muted")
    observation = _wrapped(view.screen_header2 or view.header2, inner, policy, "muted")
    observation += counts_line_objects(
        view.screen_counts_tokens or view.counts_tokens, policy, width=inner
    )
    if view.changes_line:
        observation += _wrapped(view.changes_line, inner, policy, "muted")
    above = list(title)
    above += _frame(QUESTIONS_TITLE, attention, width, policy, weight="heavy")
    above += _frame(OBSERVATION_TITLE, observation, width, policy)
    above += tail
    above_len = len(above)

    avail = width - 2  # the ledger frame is border only: no pad, no margin
    if cell_len(view.ledger_title) > avail - 2:  # the title would be cut: keep it whole
        return None
    legend = LEDGER_LEGEND.format(dot=glyph("alive", policy))
    heading = _heading_rows(view, policy)
    capacity = policy.height - above_len - FRAME_ROWS - 1 - heading - footer_height
    if capacity < min(MIN_LEDGER_ROWS, max(len(view.visible_rows), 1)):
        return None
    columns, getters = _columns(
        policy,
        avail,
        max((cell_len(_status_text(r)) for r in view.visible_rows), default=None),
        max(
            (cell_len(_alive_text(r, policy)) for r in view.visible_rows), default=None
        ),
        max((cell_len(r.dispatch_id) for r in view.visible_rows), default=None),
    )
    window = view.window(capacity)
    body = [seg(legend, "muted")]
    if heading:
`````

### src/superclaude/cli/observe/render.py:1418-1440

`````python
    top = head + gap_part + tail

    if view.focus == "inspector" and view.inspector is not None:
        footer_lines = [seg(clip(view.inspector_help, width, policy), "muted")]
        body = _inspector_lines(
            view, policy, max(policy.height - len(top) - len(footer_lines), 1)
        )
        return top + body + footer_lines

    framed = (
        None
        if panel_in_gap
        else _framed_ledger(view, policy, title_lines, outside, footer_height)
    )
    if framed is not None:
        top, window = framed
        body: list[Line] = []
    else:  # the plain head and the unframed table
        body, window = _plain_ledger(view, policy, len(top), footer_height)

    footer = view.footer(window)
    if cell_len(footer) <= width:
        footer_lines = [
`````

### tests/sweep/test_cli_contract.py:1005-1030

`````python
    "frozen": (bool, type(None)),
    "packages": [{"id": str, "location": str, "state": str}],
    "shared_package_ids": [str],
    "removable": str,
    "removable_reason": (str, type(None)),
    # Issue 706, additive: the worktree's branch and lower-cased owner/name of its origin.
    "branch": (str, type(None)),
    "origin_repo": (str, type(None)),
}
GOLDEN_V1 = {
    "schema_version": int,
    "observed_at": str,
    "collected": {"start": str, "end": str},
    "scope": {"runs": [str], "root": str, "worktrees": int},
    "window": str,
    "orca_available": bool,
    "sources": [
        {
            "name": str,
            "coverage": str,
            "age_seconds": (int, type(None)),
            "unscanned": (str, type(None)),
        }
    ],
    "rows": [_ROW],
    "worktrees": [_WORKTREE],
`````

### tests/sweep/test_cli_contract.py:1105-1145

`````python
            f"{path}: {type(value).__name__} not in {[t.__name__ for t in allowed]}"
        ]
    return []


def test_golden_v1_top_level_key_set_is_fifteen_keys_with_schema_version_1(env):
    _captured_world(env)

    payload = _payload(_run(env, "--run", CAPTURED_RUN))

    assert set(payload) == {
        "schema_version",
        "observed_at",
        "collected",
        "scope",
        "window",
        "orca_available",
        "sources",
        "rows",
        "worktrees",
        "waiting",
        "asks",  # issue 980: added after the first twelve; the schema version stays 1
        "safety_net",  # issue 980: the ask safety net's last scan
        "ask_coverage",  # issue 757: added after the first fourteen; the version stays 1
        "summary",
        "report_path",
    }
    assert len(payload) == 15
    assert payload["schema_version"] == 1
    assert type(payload["schema_version"]) is int


def test_golden_v1_keys_and_types_at_every_level(env):
    other = _captured_world(env)
    env.sweep_root.package("pkg-a", worktree=other, ledger="ledger\n")

    payload = _payload(_run(env, "--run", CAPTURED_RUN))

    assert _misfits(payload, GOLDEN_V1) == []
    # An empty list proves nothing about its element shape, so each list that holds an
    # object type must hold at least one here.
`````

### tests/sweep/test_report.py:2020-2047

`````python

def detail_result(ctx, branch=None, origin=None, *, with_worktree=True):
    wts = [wtree("/wt/a", branch=branch, origin_repo=origin)] if with_worktree else []
    row = crow(
        "orca:D1",
        WORKING,
        "working",
        evidence="liveness_verdict live",
        orca=obs("D1", worktree_path="/wt/a/" if with_worktree else None),
        lifecycle="running",
        health="ok",
        result="unknown",
    )
    return result_of(ctx, [row], worktrees=wts)


def test_json_keeps_every_key_written_before_issue_706(ctx):
    payload = report.to_json(detail_result(ctx, "x/issue-1", FORK), ctx, "/r.md")
    assert _survives(PRE_706_TOP, payload) == []
    assert payload["schema_version"] == 1
    assert type(payload["schema_version"]) is int
    assert all(_survives(PRE_706_ROW, r) == [] for r in payload["rows"])
    assert all(_survives(PRE_706_WORKTREE, w) == [] for w in payload["worktrees"])
    # the one top-level key added since is ask_coverage (issue 757)
    assert set(payload) == set(PRE_706_TOP) | {"ask_coverage"}
    assert payload["worktrees"][0]["branch"] == "x/issue-1"
    assert payload["worktrees"][0]["origin_repo"] == FORK

`````

### tests/observe/test_render.py:2421-2447

`````python
def test_the_ledger_panes_are_built_from_the_allowed_fields_only():
    import inspect

    source = inspect.getsource(render_module._framed_ledger)
    used = set(re.findall(r"view\.(\w+)", source)) | set(
        re.findall(r"panel\.(\w+)", source)
    )
    assert used <= {
        "gap_notice",
        "historical_note",
        "questions",
        "replaces_gap",
        "summary",
        "screen_header2",
        "header2",
        "screen_counts_tokens",
        "counts_tokens",
        "changes_line",
        "ledger_title",
        "visible_rows",
        "all_rows",
        "ledger_empty",
        "window",
    }, used
    for invented in ("owner", "requester", "mapped", "SIGNALS", "affected"):
        assert invented not in source
        assert invented not in render_module.OBSERVATION_TITLE
`````

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| REQ-1099001 (parsed) | Task 6, Task 7, Task 11, Task 13, Task 14, Task 15 | covered | source.md:422 |
| REQ-1099002 (parsed) | Task 2, Task 3, Task 4, Task 10 | covered | source.md:423 |
| REQ-1099003 (parsed) | Task 2, Task 6, Task 9, Task 12 | covered | source.md:424 |
| REQ-1099004 (parsed) | Task 4, Task 7, Task 9, Task 13, Task 14 | covered | source.md:425 |
| REQ-1099005 (parsed) | Task 16 | covered | source.md:426 |
| REQ-1099006 (parsed) | Task 1, Task 5, Task 8, Task 9, Task 11, Task 13, Task 16 | covered | source.md:427 |
| INF-010 (inferred) | none | unmapped | source.md:154 ARTEFACT: Task 13 (tasklist:218) carries every worktree row in display order and Task 15 (tasklist:247) budgets the rows; the words differ and the content is sp |
| INF-012 (inferred) | none | unmapped | source.md:178 ARTEFACT: Task 2 (tasklist:45) states the same rule in words ('done when the latest verdict is complete and the latest start precedes it'); the spec uses identi |
| INF-026 (inferred) | none | unmapped | source.md:244 ARTEFACT/benign: no task adds a focus mode or key, so the restriction holds by silence; the plan does not record the follow-up" |
| INF-042 (inferred) | none | unmapped | source.md:311 ARTEFACT: Task 16 (tasklist:264, 269) states every item; the phrasing differs" |
| INF-043 (inferred) | none | unmapped | source.md:312 TRUE GAP (partial): no task AC runs make test or make lint and none checks a rendered fixture against known counts outside goldens; T15 (empty diff) is carried  |
| INF-045 (inferred) | none | unmapped | source.md:392 ARTEFACT: WP1 is Tasks 1 to 5 (first), the OD-4 dependency sits in the Constraints (tasklist:21) and Task 16, and every REQ id sits on a Covers line; the block  |
