# Reviewer 3 card (refactorer, opus)

Saved by the orchestrator from the reviewer's returned message (complete).

FAIL

## Findings

### F1: Blocking (Decision), Task 4 tells the executor to write a picker ID into the developer guide, which the spec forbids
**Evidence:**
- `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:66` says the rewrite should state that an agent file may name "a known ccsession tier picker ID such as `claude-gw-tier1b`".
- The spec says the opposite at `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:20`: "No picker id ... is added to the cleanup-audit files, the developer guide...". The plan's own constraint at `TASK-WF-docsScope-20261201-095750.md:21` also bans `claude-gw-tier1b` in the developer guide.
- The coverage matrix has no row for `source.md:20`. Row INF-005 (`.dev/reflect/pre-docsScope-20261201095932/artifacts/coverage-matrix.md:15`) covers only the cleanup-audit sentence at `source.md:12`.
- Nothing would catch the mistake. Task 4's checks (`TASK-WF-...md:69-71`) never search the guide for `claude-gw-`. `test_tier_ids_appear_only_in_allowed_paths` only scans `src/superclaude/{agents,commands,skills,cli,hooks,core}` (`tests/skills/test_model_alias_policy.py:110`, `:251-266`), never `docs/`.
- Sentence 2 of `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414` already uses `claude-gw-tier3` as the example issue-worker pin. That is false: the workers and judges pin tier2b, tier2 and tier1b (`tests/skills/test_model_alias_policy.py:29-38`). Task 4 does not say to remove it.

**What changes if corrected:** The Task 4 edit and its checks. Task 4 should describe the picker-ID case in words with no `claude-gw-*` string, remove the false `claude-gw-tier3` example, and add a check that the rewritten paragraph contains no `claude-gw-` string.
**Confidence:** 0.8

### F2: Blocking (Decision), Task 1's count check expects 12 `claude-gw-tier1b` lines, but the command prints 14
**Evidence:**
- `TASK-WF-...md:34` says `grep -h "^model:" src/superclaude/agents/*.md | sort | uniq -c` "shows 12 lines with `claude-gw-tier1b` plus the three issue-worker and three issue-judge pins".
- A live grep finds 14 files with `model: claude-gw-tier1b`: the 12 moved agents plus `src/superclaude/agents/issue-worker-t1.md:6` and `src/superclaude/agents/issue-judge-t1.md:6`. It also finds 2 `claude-gw-tier2`, 2 `claude-gw-tier2b`, 2 `opus` and 32 `inherit`.
- `uniq -c` prints "14 model: claude-gw-tier1b". No line of its output says 12. "The rest inherit" checks no number at all.

**What changes if corrected:** The expected output in the Task 1 check becomes exact: 14 `claude-gw-tier1b` (the 12 moved agents plus worker-t1 and judge-t1), 2 `claude-gw-tier2`, 2 `claude-gw-tier2b`, 2 `opus`, 32 `inherit`. As written, one reader passes the same output and another fails it.
**Confidence:** 0.6

### F3: Blocking (Missing), Task 1 drops the spec's rule to "state only what it enforces"
**Evidence:**
- `source.md:11` says "Read the test first ... and state only what it enforces."
- `TASK-WF-...md:30` changes this to "says only what is true". It then lists facts that are true today but that the test does not enforce: "the other agent files say `inherit`", and that the 12 agents pin `claude-gw-tier1b`. It also drops the spec's "any remaining alias agents name an alias" (`source.md:11`).
- The test lets any ordinary agent name an alias, `inherit`, a known tier ID or any non-image gateway picker ID (`tests/skills/test_model_alias_policy.py:3-6`, `:95-103`, `:152-161`). The only exact pins it enforces are `ISSUE_WORKER_PINS` and `OWNER_MODEL_PINS` (`:29-44`).
- The paragraph opens "Within the scope of `tests/skills/test_model_alias_policy.py`" (`src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68`). A rewrite that follows `TASK-WF-...md:30` would credit the test with rules it does not have.
- Task 1's checks (`TASK-WF-...md:33-34`) compare the paragraph only with the live agent files, never with the test. A paragraph that misstates the test would pass them.

**What changes if corrected:** The Task 1 instruction and its checks. The paragraph should separate what the test enforces from what happens to be true today:
- **Enforced:** exact pins for the 6 workers and judges and the 2 `opus` owner exceptions; aliases only for skills and commands; for ordinary agents, an alias, `inherit`, a tier ID or a gateway picker ID; an explicit `model:` line in every agent file.
- **True today:** the 12 moved agents use tier1b and 32 agents say `inherit`.

Add a check that every rule the paragraph credits to the test matches the test.
**Confidence:** 0.55

### F4: Blocking (Decision), Task 1's test search misses the issue-protocol test file that reads `tiers.md`
**Evidence:**
- The search at `TASK-WF-...md:35` uses the pattern `sc-issue-protocol/refs/tiers\|refs/tiers.md`. It finds `test_issue_judge_agents.py`, `test_issue_t1_fallback.py` and `test_model_alias_policy.py`.
- It misses `tests/skills/test_issue_protocol.py`, which reads every ref through `REFS.glob("*.md")` (`:31`, `:33`, `:163`, `:174`, `:522`, `:952`). That file names the target only as `"tiers.md"` (`:232`). It also runs `test_no_source_tree_path_in_skill_files` over the whole skill folder (`:992-1003`).
- `source.md:23` asks for "the tests that cover the ... issue-protocol text (find them with grep on the file names)". A grep for `tiers.md` or `sc-issue-protocol` finds this file.
- The risk is concrete. `TASK-WF-...md:30` sends the executor to `ISSUE_WORKER_PINS` and `OWNER_MODEL_PINS`, whose keys are `src/superclaude/agents/...` paths (`tests/skills/test_model_alias_policy.py:29-44`). Copying one into `tiers.md` would break `test_no_source_tree_path_in_skill_files` and the CLAUDE.md installed-path rule, while every Task 1 check still passes.

**What changes if corrected:** The Task 1 test-list check. Add `tests/skills/test_issue_protocol.py` to it, or widen the search to `grep -rln "tiers.md\|sc-issue-protocol" tests --include='*.py'`, and have `t1-tests.log` cover it.
**Confidence:** 0.65

### F5: Blocking (Decision), the test searches return files that are not tests, so the pytest runs they feed fail as written (broken plan check)
**Evidence:**
- The search at `TASK-WF-...md:58`, `grep -rln "sc-cleanup-audit-protocol\|cleanup-audit.md" tests`, matches `tests/recommend/fixtures/routing_refresh_cases.json:485` (`"report": "analyses/cleanup-audit.md"`).
- Passing a `.json` path to pytest makes it stop with a usage error (exit code 4), because it cannot collect that file. I know this from how pytest works; I did not run it. So Task 3's third check (`t3-tests.log`) fails even though no test failed.
- The searches at `:35` and `:71` have the same weakness. `grep -rl` also lists compiled `.pyc` files. `tests/skills/__pycache__/test_model_alias_policy.cpython-310.pyc` exists now and very likely contains the strings `"skills/sc-issue-protocol/refs/tiers.md"` and `"skills/sc-cleanup-audit-protocol"` (source at `tests/skills/test_model_alias_policy.py:350`, `:508`). Every pytest run in the plan adds more `.pyc` files.
- The cause is the plan's choice of an unfiltered `grep -rln ... tests`. The checks hit are Task 1 bullet 3 and Task 3 bullet 3, and Task 4 bullet 3 if a `.pyc` matches. The failing step is the pytest call that receives those paths.

**What changes if corrected:** Add `--include='*.py'` to the three searches.
**Confidence:** 0.6 (the `.json` match is certain; the pytest exit code comes from my knowledge of pytest, not a run)

### F6: Medium, Task 4 (and Task 1's "rule for ordinary agents") describes what agents may name more narrowly than the test does
**Evidence:**
- `TASK-WF-...md:66` says "an agent file may name an alias, `inherit` or a known ccsession tier picker ID".
- The test also accepts the picker ID of any non-image gateway model, whether or not it is in a tier. See the docstring at `tests/skills/test_model_alias_policy.py:3-6`, `_gateway_id_allowed` at `:95-103`, `_model_allowed` at `:152-161`, and `test_agent_may_name_a_gateway_model_in_no_tier` at `:443-455`.
- The spec has the same narrow wording (`source.md:14`), and the plan copies it. Task 4's own check, "each matching the test file as it is on disk" (`TASK-WF-...md:69`), should catch the narrow sentence, so the instruction and the check disagree.

**What changes if corrected:** The sentence lists every value the test allows: an alias, `inherit`, a known tier picker ID, or any non-image gateway model's picker ID, without writing a literal ID (see F1).
**Confidence:** 0.6

### F7: Medium, the coverage matrix wrongly drops "Commit locally", and the plan has no commit step
**Evidence:**
- Row INF-013 (`coverage-matrix.md:23`) marks the commit "excluded-by-spec" and cites `source.md:26-28`. That section lists only what happens after pull request 1020 merges: rebase, re-run the gates, open the pull request.
- "Commit locally on `clayphi/issue-916-docs`" is in the spec's Constraints (`source.md:24`).
- The plan has no commit step and no `--commit-tasks` instruction. `/sc:implement` commits only with `--commit-tasks` or an existing `commits.md` (`src/superclaude/skills/sc-implement-protocol/SKILL.md:18`).
- So the run ends with uncommitted changes. The later rebase needs a commit, so the agent will probably commit afterwards; nothing inside the plan depends on it.

**What changes if corrected:** Either add a closing step ("commit locally, stage `.dev/tasks`, do not push") or tell the executor to run `/sc:implement` with `--commit-tasks`. INF-013 stops being "excluded-by-spec", and the union coverage becomes 12/13 or 13/13.
**Confidence:** 0.5

### F8: Note, the matrix leaves out spec sentences that carry requirements (the plan covers the two below)
**Evidence:**
- `source.md:19`, second sentence ("check with `grep -rl` before assuming there is none"), is missing from INF-010 (`coverage-matrix.md:20`). `TASK-WF-...md:19` states the result instead of making it a step. I confirmed with Glob that `plugins/superclaude/` has no copy of `tiers.md`, the cleanup-audit files or the developer guide.
- `source.md:12`, "Read each line and change only what the move makes false; keep every other word", is not quoted in any row, but the plan carries it at `TASK-WF-...md:53`.
- `source.md:20` is also missing; that gap is the root of F1.

**What changes if corrected:** Matrix rows only; the plan's behaviour does not change.
**Confidence:** 0.7

### F9: Note, Task 4 widens "make the sentence true" to "rewrite the first two sentences"
**Evidence:** `source.md:14` asks to make "the sentence" true, meaning sentence 2, which is about the test. `TASK-WF-...md:66` says "rewrite the first two sentences". Sentence 1 of `docs/developer-guide/...md:414` describes what Claude Code accepts, not the test. Changing its word "optional" can be justified, because the test now requires a `model:` line in every agent file (`tests/skills/test_model_alias_policy.py:186-198`). `TASK-WF-...md:70` still keeps the last two sentences byte-identical.
**What changes if corrected:** Wording scope only.
**Confidence:** 0.5

## Checked and found sound
- **Targets exist as the plan cites them:**
  - `refs/tiers.md:68` has the quoted text.
  - The eight "Sonnet" lines are where stated: `SKILL.md:68`, `:95`, `:114`; `templates/final-report.md:77-79`; `commands/cleanup-audit.md:46`, `:56`.
  - The current test is at `test_model_alias_policy.py:346-353`.
  - Reflect sections 7.1 and 11.3 are at `sc-reflect-protocol/SKILL.md:631` and `:1219`.
  - `.dev/issues/916/caller-override-inventory-tiers.md` is present.
- **Task 2 then Task 3 order works.**
  - Task 3 depends on Task 2 (`TASK-WF-...md:51`).
  - Under the skill folder, only `SKILL.md` and `templates/final-report.md` contain "Sonnet". Together with `cleanup-audit.md`, the failing list is exactly the three files Task 2 names.
  - `/sc:implement` does not count an expected red test as a failed task (`sc-implement-protocol/SKILL.md:187-189`).
- **Task 3's "git diff shows only the lines named above" holds.** Every replacement stays inside an existing line, so no line moves.
- **Out-of-bounds edits:** no task touches agent files, `model:` lines, the reflect SKILL.md or `plugins/superclaude/`.
- **Not checked:** I did not run pytest, grep or `make`, so the exit code in F5 is from pytest's known behaviour, not a run. I also did not check whether `make lint` is already failing before the change.

reviewer_model_self_report: claude-gw-tier1a[1m]
