c80692be3d0733c1d16709bd938bfb9769873643
Review one task for spec compliance.

Task brief: ## Task 7: Update `README.md`, G15 Step 23 and G17 for live rows and person steps

Depends on: Task 6

In `docs/testing/release/README.md`: the "Who runs what" table (lines 20-24) has no `GnnC` row (a group row runs every tier: A and B by an agent with the runner, C in live sessions on the Coder test workspace); line 29 says a candidate with no test workspace on the staging head leaves its live rows without a result (no owner waiver route for live tests); the `[PERSON]` marker (line 80) is reported as not run, listed in `human_open` of the result block, never a failure, and the rest of the row is posted. In `docs/testing/release/G15-freshness-hooks.md` Step 23 (lines 279-287): the `grep -c` count of `auggie-first.jsonl` for `/tmp/d09/live` is read with `check` before the session, and the expected result is that it does not grow during Step 23 (the workspace's real home keeps Step 24's rows from an earlier run); Step 24 expects one more `warn_emitted` row than before it. In `docs/testing/release/G17-session-ccsession.md`: Step 8 keeps `[PERSON]` and its closing sentence "The row stays `MISSING` until the person pastes the evidence and the restored command" becomes the not-run rule; Step 14 says its lines run as written in an `orca terminal create` shell on the test workspace, its Claude launches through `scripts/live-session.sh open --shell` with the launch line ending `; exit`, and its checks between launches through `check`; its scripted tiers run on the test workspace (its Step 14 guard needs `/tmp/d08/home` from Tier B on the same machine).

Acceptance criteria:
- T7.AC1: `grep -n 'GnnC\|stays .MISSING. until' docs/testing/release/README.md docs/testing/release/G17-session-ccsession.md` prints nothing.
- T7.AC2: G15 Step 23's expected result compares the count with the count read before the session instead of requiring `0`.
- T7.AC3: `uv run pytest tests/skills/test_release_testing_step_files.py tests/skills/test_release_testing_coverage.py -q` passes, the evidence in `./artifacts/t7-tests.log`.


Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/TASK-WF-workflowSource2-20261220-181924.md; `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/ (reading its logs is allowed; its retries/ folder is not).
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (you may Read any file there and run read-only commands).
Earlier tasks: Task 4 added scripts/live-session.sh; Task 5 and 6 rewrote the skill text (SKILL.md, refs/run.md, refs/result.md, refs/promote.md, refs/helpers.md). Coordinator direction (Clay's standing direction): only real bugs that give a wrong result in ordinary use block a task; hardening findings are notes. Another worker edits README.md and G01 too, so edits there stay minimal.
Global constraints: ## Constraints

- Build small (issue 1479, "Build small" section): reuse the release stages and their scripts, delete first, the smallest script, one small test per behaviour of a script, no test that pins the wording of skill, command or step-file prose, no new rules file, nothing beyond the issue and the design. A prose-pinning test of changed or removed text, or its asserts that pin that text, is deleted, never rewritten to pin the new text; a test of script behaviour is updated.
- The design `.dev/issues/1479/design.md` is the source of every interface (section 4.1 for the script), and the issue's correction comments win over its body: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` in A5 Parts 2 and 3; the session moves the test workspace itself and the template's active version is never changed.
- Sessions: every session is opened with `orca agent launch --agent claude --surface terminal`; never `claude -p`, never `--surface chat`. The two shell exceptions are G01 Step 8 and G17 Step 14 (`orca terminal create`), each because the step sets the environment Claude starts with, which `orca agent launch` cannot (`.dev/issues/1479/proof/home-env.txt`); both were decided by the coordinator on 20 Dec under Clay's standing direction, and Clay did not answer either himself. A second or later line of an entry is typed with `orca terminal send --enter` only into a session release testing opened for that entry, never into a worker, coordinator or person's terminal. G09 Step 13 opens no session: it runs through `check` under `script`.
- Safety: every session whose step puts a `gh` or `git` stand-in first (G01 Step 13, G06 Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so no session reaches the real, logged-in `gh` (sessions run with permission prompts off, `proof/typing-2.txt:46`).
- The test workspace is `clay/rt-staging-1478`, Orca environment `rt-staging-1478`. Moving it to a template version restarts it (empties `/tmp`, breaks the port forward, ends open sessions): only while no live session is open. No task before Task 12 runs a live entry.
- Plain English, no em or en dashes in every changed text; the new script and new skill text hold none of the words `integration`, `master` or `main`. Never stage `.claude/` copies (`make sync-dev` output); edit `src/superclaude/` and run `make sync-dev` before running tests that read `.claude/`. `.dev/tasks/` is staged. Never merge, never push to `integration`, `staging` or `master`.
- Not edited: `scripts/record.sh` (its group capture `C?` keeps working with one row per group), `human_rows` and the `human` Runner (design section 6), `docs/designs/sc-release-testing.md`.

Start sha: c80692be3d0733c1d16709bd938bfb9769873643
Diff against the start snapshot: diff --git a/docs/testing/release/G15-freshness-hooks.md b/docs/testing/release/G15-freshness-hooks.md
index b30f94029..4f9c3d9f5 100644
--- a/docs/testing/release/G15-freshness-hooks.md
+++ b/docs/testing/release/G15-freshness-hooks.md
@@ -284,6 +284,6 @@ reuse: docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md Steps 23 and 24
 
 **Expected result:** with `AUGGIE_FIRST_DISABLE=1` the `turn=2` block has no `auggie_` line and no dismiss file is created; without it the same session shows `auggie_project_not_indexed=1 (...)`; or SKIP with the reason when `jq -e '.mcpServers // {} | has("auggie")' ~/.claude.json` does not print `true`.
 
-Step 23 expects `ls ~/.claude/state/auggie-no-warn/tmp-d09-live` to say `No such file or directory` and the `grep -c` count to be `0`. Step 24 expects the dismiss file to exist afterwards and one log row `{"event":"warn_emitted","cause":"threshold"}` for `/tmp/d09/live`. After both steps run the guide's Cleanup block.
+Read the `grep -c` count of `auggie-first.jsonl` for `/tmp/d09/live` with `check` before the session starts. Step 23 expects `ls ~/.claude/state/auggie-no-warn/tmp-d09-live` to say `No such file or directory` and that count not to grow during the step (the workspace's real home keeps the rows of Step 24 from an earlier run). Step 24 expects the dismiss file to exist afterwards and one more log row `{"event":"warn_emitted","cause":"threshold"}` for `/tmp/d09/live` than before it. After both steps run the guide's Cleanup block.
 
 **Result:** (the runner fills this in)
diff --git a/docs/testing/release/G17-session-ccsession.md b/docs/testing/release/G17-session-ccsession.md
index 270f33fe5..2b12823a4 100644
--- a/docs/testing/release/G17-session-ccsession.md
+++ b/docs/testing/release/G17-session-ccsession.md
@@ -210,7 +210,7 @@ SKIP with the reason when this session has no gateway set up for `ccsession` (`~
 - Step 15: `Resuming 'd08 first' (session <id8>)`; the list still shows `d08 first` right after `/rename`; after the next message it shows `d08 renamed` with the same id and no `d08 first`; relaunching `d08 renamed` resumes the same id.
 - Step 16: only if `Tier mode:` was `on` in the Tier A entry: the help lists only the tiers of your `Access:` line; `d08-tier` prints `[ccsession] tier1a (...): model claude-gw-tier1a[1m]`, a shim line and `Starting new session labeled 'd08-tier'`; `ccsession: tier1a is not available to <user> (available: ...)` with `exit 2` is a PASS for a limited user. N/A when tier mode is off.
 
-Run every command through the guide's `c8` helper, which sets `HOME=/tmp/d08/c-home`; ccsession starts Claude Code with `--dangerously-skip-permissions`, so type only the prompts the guide gives. Every Claude Code session here is interactive.
+Run every command through the guide's `c8` helper, which sets `HOME=/tmp/d08/c-home`; ccsession starts Claude Code with `--dangerously-skip-permissions`, so type only the prompts the guide gives. Every Claude Code session here is interactive. The lines run as written in an `orca terminal create` shell on the test workspace (the scripted tiers of this file run on the same workspace, and the guard of this step needs `/tmp/d08/home` from Tier B on the same machine): the Claude launches go through `scripts/live-session.sh open --shell`, with the launch line ending `; exit`, and the checks between launches through `check`.
 
 **Result:** (the runner fills this in)
 
@@ -232,6 +232,6 @@ Before D08 Step 17, write down Orca's current Claude command (Settings > Agents
 - Steps 11 and 12: the `ccsession-orca` cases of the guide (automatic name, resume, untagged print mode, `CCSESSION_NAME`) and the tier-mode help. Run D08 Step 12 with its `for t in 0:2 1a:2 1b:3 2:6 3:6 4:1` loop replaced by the `jq` block of Step 23 above, changed to write `/tmp/d08/defaults.sh` and to name the slots `d08-t$n-m$k` instead of `e01-t$n-m$k`; keep the guide's `sed` line that patches `T1aModel01` (to `claude-opus-5-5`, window `1000000`) and the rest of the step as it is. The stale 5.0.0 loop leaves `T2bModel01` unset and the help check stops with `T2bModel01 is not set (needed by tier2b)`. The Step 12 expected text then reads: the help ends with `Tiers in this workspace (* = default):` and seven entries, `ccsession --tier tier0`, `tier1a`, `tier1b`, `tier2`, `tier2b`, `tier3`, `tier4`, each followed by `Tier <n>, 400000 token window: <its models>`; `tier1a` lists `claude-opus-5-5, d08-t1a-m2`, `tier2b` lists `d08-t2b-m1` to `d08-t2b-m4`, and only `tier2` carries the `*`; the `Tier mode:` line ends `tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4`. The `--tier 1A`, `--model claude-opus-5-5` and `--tier 9` results are as in the guide.
 - Step 17: only with Orca; `ccsession-orca` as Orca's Claude command names the tab `<name>` followed by `Claude Code` and an Enter at the question gives an automatic name; Ctrl+C starts no Claude. SKIP with the reason without Orca.
 
-First restore Orca's Claude command (see above), then stop the leftover test shim by its `/tmp/d08/home/...` path only. The row stays `MISSING` until the person pastes the evidence and the restored command.
+First restore Orca's Claude command (see above), then stop the leftover test shim by its `/tmp/d08/home/...` path only. This step is reported as not run and listed in `human_open`; it never holds the verdict.
 
 **Result:** (the runner fills this in)
diff --git a/docs/testing/release/README.md b/docs/testing/release/README.md
index ea02c6bf4..a56797d2d 100644
--- a/docs/testing/release/README.md
+++ b/docs/testing/release/README.md
@@ -19,14 +19,13 @@ The catalogue is `~/.claude/skills/sc-release-testing-protocol/templates/catalog
 
 | Row | Tiers | Who runs it |
 |---|---|---|
-| `Gnn` (a group) | Tier A and Tier B | an agent, in a throwaway HOME |
-| `GnnC` (the same group, only when its file has Tier C steps) | Tier C | a live, interactive Claude Code session of the installed candidate: an agent session in the Coder test template, or a stand-in session with the candidate installed, or a person. Never a headless run |
+| `Gnn` (a group) | Tier A and Tier B, then Tier C when its file has Tier C steps | an agent runs Tier A and B with the runner, in a throwaway HOME; Tier C runs in live, interactive Claude Code sessions of the installed candidate on the Coder test workspace. Never a headless run |
 | `C1` to `R1` | one entry each | an agent |
 
 - **Tier A**: free, read-only smoke on the installed candidate (`--help`, version, file presence).
 - **Tier B**: a script or hook run with a fed input in a throwaway HOME, and its exit code and output checked.
 - **Tier C**: text typed into a live session, then the file or screen checked afterwards.
-- There is no headless fallback. A candidate with no live session leaves every `GnnC` row `MISSING`, and only the owner's waiver (with the owner's own words) lets the verdict pass.
+- There is no headless fallback. A candidate with no test workspace on the staging head leaves its live rows without a result.
 - Run the tiers of a file in order, **one shell per tier**: the helper functions a Tier B file defines in its first step are used by its later steps. Every cross-cutting entry is one shell of its own.
 - Where a step says "covered by C1", the group's pytest folders already ran in the CI `Tests` workflow on this commit. Cite the path and do not rerun it.
 - The build helper `scripts/build-template.sh` is tested only with fake GitHub answers, and no release test row dispatches a live build.
@@ -77,7 +76,7 @@ covers: cmd:<name>, skill:<name>, agent:<name>, hook:<name>, cli:<name> (copied
 
 ## Markers
 
-- **`[PERSON]`** goes at the end of the `####` heading of a step that only a person can do (for example a real pull request on a sandbox branch). The step stays in its `GnnC` row; the session posts the evidence the person pastes, and the row stays `MISSING` until it is posted. A row whose `####` headings all carry `[PERSON]` is a `human` row (its runner is `human`); one ordinary step in the file stops that.
+- **`[PERSON]`** goes at the end of the `####` heading of a step that only a person can do (for example a real pull request on a sandbox branch). The step stays in its row; the session reports it as not run and lists it in `human_open` of the result block, which is never a failure, and the rest of the row is posted. A row whose `####` headings all carry `[PERSON]` is a `human` row (its runner is `human`); one ordinary step in the file stops that.
 - **`[NOT RUN: 16 Nov ruling]`** goes at the end of the heading of a step that exists only as a headless or proxy run, which the owner's ruling of 16 Nov 2026 puts in the backlog. The runner does not run it, writes `NOT RUN: 16 Nov ruling` as its Result, and it is not a failure. A headless command may be written in a step file only inside such a step. The interactive steps of the same guide stay and run.
 
 ## Reusing the 5.0.0 guides

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:25:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor): the three step files are read by tests/skills/test_release_testing_step_files.py and tests/skills/test_release_testing_coverage.py (the AC test run); the live-session.sh verbs the G17 text names are those of scripts/live-session.sh.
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
