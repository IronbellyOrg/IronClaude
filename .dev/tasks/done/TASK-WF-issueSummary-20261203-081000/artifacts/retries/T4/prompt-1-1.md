e4d58edc3106fdb13f279e4f79766f2ee0c05e84
Review one task for spec compliance.

Task brief: ## Task 4: Add the steps-check call to the claim reference

Depends on: Task 2

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md` add Wave 5 step 4b after the `Plan boundary` step (design spec section 4.1): run `steps-check` for every `--stage` claim; on refusal rewrite `next-steps.md` once from the template and check again (never rewrite a file already bound to an open handoff); a second refusal prints `W-NEXT-STEPS-INVALID <reason>`, ends the claim without Wave 8 at `--pipeline none` (a bad list is reported and does not block the start, owner answer S10), and otherwise skips Wave 7 and writes the Wave 8 handoff with `--outcome blocked --reason <reason>`, `--worktree-status none` and none of `--path`, `--branch`, `--match-key`, `--launch-prompt`, `--next-steps`, `--issue-summary`. Add the `W-NEXT-STEPS-INVALID` remedy row (design section 4.1), the blocked-claim Final output bullet (section 4.2: no `Level:` line and no "the coordinator starts the agent" sentence; print the reason and the settle command), and the `continue.md` guard in Wave 8 (section 5, O-2: only when the open handoff's outcome is `ready`, read with `handoff-show`; otherwise write nothing and print the stored reason).

Acceptance criteria:
T4.AC1: `claim.md` names `steps-check`, `W-NEXT-STEPS-INVALID`, `--outcome blocked` and the `ready`-only `continue.md` rule.
T4.AC2: The pinned `written` bullet test at `tests/skills/test_issue_protocol.py:1034-1039` still passes unchanged.
T4.AC3: New tests in `tests/skills/test_issue_protocol.py` assert that Wave 5 names `steps-check`, the blocked Final-output bullet, and the `continue.md` guard text.
Global constraints: ## Constraints
- Design spec: `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` is the authority for wording and behavior; its section numbers are cited per task. `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md` is secondary context (R-D1 Full sentence, R-T1 relaunch line).
- No change to `src/superclaude/cli/issue_watch/cycle.py`, `record.py`, `launch.py`, the `END_STATUS` and `STAGE_MOVES` tables, or `orca_worktree.py`.
- Edit installed primitives at their source under `src/superclaude/` (never `.claude/`), then run `make sync-dev`. Never stage anything under `.claude/`. Primitives must not name `src/superclaude/...` paths for another primitive to read.
- Full Submit through the coordinator stays refused until amendment A5, and the ship gate is not changed. The five other out-of-date sentences go to issue 774 and are not touched here.
- The two UNVERIFIED items of the source (what a real stage claim writes into `next-steps.md`; the Pipeline field option text on the Project board) stay marked UNVERIFIED; no text may call Full verified end to end.
- Use `uv run` for every Python command. Make no commit, push or pull request in this plan; the submit step belongs to the caller.
Start sha: e4d58edc3106fdb13f279e4f79766f2ee0c05e84
Diff against the start snapshot: ### src/superclaude/skills/sc-issue-protocol/refs/claim.md
diff --git aa/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 94fb206d6..cfd566b04 100644
--- aa/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -103,6 +103,12 @@ Load `refs/chains.md`.
 2. Write `<D>/next-steps.md` from `templates/next-steps.md`: the `/model` tier line first (simple -> `claude-gw-tier2`, medium and complex -> `claude-gw-tier1b`, with the note to use `claude-gw-tier2` when `claude-gw-tier1b` is not in the user's `/model` list, default D6), then the commands in order with their flags and the inputs each needs (`@.dev/issues/<N>/issue-summary.md`), the effort estimate, and, when `/sc:recommend` chose differently from the default row (never for a `--stage` claim), one line naming the default row and why it was not used (default D23). When `/sc:recommend` asks a question or finds no route, record that in `recommend.md` and use the default row, saying so (a `--stage` claim never calls it). With `--stage <stage>` (the watcher's per-Status prompt, `docs/designs/issue-watcher-status-pipelines.md`), step 1 is the stage's chain instead of the recommended chain, and the `Default row not used` line is not written. The stage commands are: `research` runs `/sc:research`, `spec` runs `/sc:design` (or `/sc:brainstorm` then `/sc:design`, by the `spec-route:` line the summary carries: `design` when the issue is well defined, else `brainstorm`, with the reason), `plan` runs `/sc:workflow` and stops at the tasklist package, `implement` runs `/sc:implement <tasklist path>` on the tasklist found by the tasklist locator below, and `debug` runs `/sc:troubleshoot` with `--fix` only at `--pipeline full` (at `worktree` without it). The level `<L>` (step 3) picks the chain: at levels `none` and `worktree` every stage runs only its own command and the run ends In review; at levels `full` and `full submit` the chains are: research alone; spec, plan, implement; plan, implement; implement alone; debug alone (the same table is in `refs/chains.md`, section "Stage chains by level"). The file also carries the lines `Stage: <stage>` and `Level: <level>` so a coordinator can read them. Only the implement stage, and the chains that reach it at level `full` or `full submit`, run `/sc:implement`; no other chain runs `/sc:implement` or `/task`. Whichever route was chosen (the `/sc:recommend` pick, the default row or a `--stage` chain), every `/sc:design` step of the final chain gets `--output <design file>` and is followed by one step that runs the `append` of `refs/chains.md` (criteria carry rule) on that file, and the planning step after it reads `<design file>`; the design file is the path the step already names, else `<brainstorm dir>/design-spec.md`, or `.dev/issues/<N>/design-spec.md` when the chain has no brainstorm step. Without `--stage` the file carries the same two lines, `Stage: <stage>` and `Level: <level>`, so a coordinator can read them and `handoff-create` has a real stage word: `<stage>` is the stage of the first step of the final chain by this closed map: `/sc:research` gives `research`; `/sc:brainstorm` and `/sc:design` give `spec`; `/sc:workflow` gives `plan`; `/sc:implement` and `/task` give `implement`; `/sc:troubleshoot` gives `debug`; any other first command gives `plan`. The `Level:` line is written as for a stage claim.
 3. Launch level rule: Resolve the level `<L>`. When `--pipeline` was given, `<L>` is its value (an explicit value always wins) and no rule runs. When it was omitted, read `Type`, `Complexity` and `Effort estimate` from `<D>/issue-summary.md`. If any of the three cannot be read (a missing line, a value that is not one of the allowed words, or hours that are not a number), `<L>` is `worktree` and no other check runs; this check comes first, so a bug whose hours cannot be read also gets `worktree`. Otherwise `<L>` is `full` for a bug (every bug, including a complex one), `full` for a feature whose complexity is `simple` or `medium` and whose effort is 16 hours or less, and `worktree` for a feature whose complexity is `complex` or whose effort is over 16 hours. Hold one line and print nothing yet; the Final output prints it once, with the launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L> (default: <reason>)` with the reason one of `bug`, `simple or medium feature of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not read type, complexity or hours`. `--pipeline none` prints no level line. The `--submit` check of the command has already run: `--submit` needs an explicit `--pipeline full`.
 4. Set the plan boundary. `next-steps.md` carries the line `Plan boundary: after step <K>` under its title. `<K>` is the number of the last step before the first step whose command is `/sc:implement` or `/task` (default D7); when the first step is itself the implementation step the line reads `Plan boundary: before step 1` (so it does for the implement stage at level `worktree`). Level `worktree` stops there until a human approves; `--pipeline full` ignores the line.
+4b. Check the step list of every `--stage` claim (a claim without `--stage` is not checked: its `Stage:` word comes from the file itself). Run `superclaude issue-pipeline steps-check --next-steps <D>/next-steps.md --stage <stage> --level <L>`, with `<L>` one of `none`, `worktree`, `full` or `full-submit` (`full-submit` when `--submit` was given). It prints `ok sha256=<hex>` or `refused:<reason>` and exits 1. On `refused:<reason>`, write `<D>/next-steps.md` again from `templates/next-steps.md` and check again, once; never rewrite a file that an open handoff of this issue already holds. A second refusal is a warning, never a STOP: print `W-NEXT-STEPS-INVALID <reason>`, where `<reason>` is the code printed after `refused:` (it already starts with `next-steps-`; add no second prefix). At `--pipeline none` the claim then ends as it does today, with no Wave 7 and no Wave 8: a bad step list is reported and does not block the start. At `worktree` and `full` skip Wave 7 and write the Wave 8 handoff with `--outcome blocked --reason <reason> --worktree-status none`, and without `--path`, `--branch`, `--match-key`, `--launch-prompt`, `--next-steps` and `--issue-summary` (the form of the failed-worktree handoff in Wave 8). The coordinator's own check of every adopted record is in `~/.claude/WORKER-CONTRACT.md` (H2).
+
+| Code | Remedy line |
+|---|---|
+| `W-NEXT-STEPS-INVALID` | the claim could not produce a valid step file; a person settles the blocked handoff with `handoff-mark --to settled` (ids from `handoff-show`), then re-runs the same claim by hand; for every Status except Implement the watcher does not re-dispatch a claimed issue, because only an approver's move to Implement re-arms it |
+
 5. Render the launch prompt, for `--pipeline` `worktree` or `full` (not `none`): `uv run --no-project python "<skill base>/scripts/orca_worktree.py" prompt --template "<skill base>/templates/launch-prompt.md" --level <L> [--submit] [--stage <stage>] --number <N> --repo <R> --source "<D>" --out "<D>/launch-prompt.md"`, where `<L>` is the level from step 3. It is written before Wave 7 so the copy into the worktree carries it. The script keeps an existing `<D>/launch-prompt.md` (it prints `status: kept`) only while `<D>/worktree.json` has a `launch` entry whose worktree still exists, because that agent reads the file; when the worktree was removed and replaced, it renders a fresh prompt for the new launch.
 6. Do not run any of the steps of `next-steps.md` (B2): the launched agent runs them, at the level the user chose.
 
@@ -156,6 +162,8 @@ Runs only when `--pipeline` is not `none`. It never starts an agent: the claim r
 
 `--claim-terminal` and `--claim-session` are passed only when the claim obtained its own handle from a source Orca names for that very terminal, never from a filter over a terminal list: the claim and the coordinator share one worktree, so a filter could select the coordinator's own terminal. Otherwise omit both; the coordinator then records the claim terminal closure as `blocked` with reason `claim-handle-unknown` and escalates it.
 
+When Wave 5 step 4b ended with `W-NEXT-STEPS-INVALID` (levels `worktree` and `full`), Wave 7 did not run: write the handoff with `--outcome blocked --reason <the code printed after refused:> --worktree-status none` and leave out `--path`, `--branch`, `--match-key`, `--launch-prompt`, `--next-steps` and `--issue-summary`. A blocked handoff never starts an agent; a person settles it. The claim `status` stays `success`.
+
 When Wave 7 `status` is `failed`, write the handoff anyway with `--outcome failed --reason <the Wave 7 warning code in lower case, for example w-worktree-create-failed>` and `--worktree-status none`, and leave out `--path`, `--branch` and `--match-key`. A failed or blocked handoff never starts an agent; a person settles it. The claim `status` stays `success`.
 
 Read the one JSON object it prints: `status` (`written`, `already` or `blocked`; a closed refusal prints `refused:<reason>` and exits 1, and a held lock prints `lock-held, retry` and exits 75, which is run again once), `state`, `revision`, `reason` and `handoff_id`. `already` means an identical handoff exists and was left unchanged. `blocked` with reason `handoff-open` means an earlier handoff of this issue is not yet settled: write nothing else and report it. Every failure is a warning, never a STOP: the assignment and the comments cannot be undone, so the claim `status` stays `success`. A re-run of a claim that died after Wave 7 reuses the worktree through the existing reuse lookup (marker, record, basename, branch) and writes the handoff when none is open.
@@ -169,7 +177,7 @@ The `launch` subcommand of `orca_worktree.py` is a retired manual path. The clai
 | `W-ENFORCEMENT-ABSENT` | the manual launch was refused and no agent was started; fix each condition the `detail` names (most are fixed by running `superclaude install`; a stale installed guard or registration needs `superclaude install --force`), then launch again |
 | `W-L2-ABSENT` | the L2 pre-push hook is not in effect for this worktree, so the limits are enforced by the L1 guard only |
 
-When a handoff for the issue is already open and the stage is `implement` (a re-armed claim), create no new handoff and write the file `continue.md` with the one line `continue: implement` into the worktree copy of the issue folder that Wave 7 made, `<wt>/.dev/issues/<N>/continue.md` (`<wt>` is the `path` Wave 7 printed), never into the claim checkout folder `<D>`. The coordinator reads `continue.md` from the worktree only.
+When a handoff for the issue is already open and the stage is `implement` (a re-armed claim), read it with `handoff-show`. Only when that open handoff's outcome is `ready`: create no new handoff and write the file `continue.md` with the one line `continue: implement` into the worktree copy of the issue folder that Wave 7 made, `<wt>/.dev/issues/<N>/continue.md` (`<wt>` is the `path` Wave 7 printed), never into the claim checkout folder `<D>`. The coordinator reads `continue.md` from the worktree only. When that open handoff's outcome is `failed` or `blocked`, write nothing, print the stored reason and say that a person settles the record first: such a handoff never starts an agent, so a `continue.md` would sit in a worktree with no agent.
 
 Ship gate: open. OB-H1 item 1 (parent `session_id` in subagent payloads), OB-H1 item 5 (self-started turns wrapped), OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and the watcher's constant `GOVERNED_LEVELS_ALLOWED` is `True`: one boolean for all levels, so a governed claim (`--pipeline worktree` or `full`) may be used on a real issue. Still NOT observed: the `worker-start` path of a governed level (the coordinator start of this handoff); OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. The observations of the handoff stay open next to the OB-H1 items, by their source ids: AC-12 (the argv shows `worker-start` and the `worker-list` row has a Dispatch id); AC-1 (at most one governed start, live count reported); AC-7 (a failed or blocked handoff starts nothing); AC-10 and the two-coordinator race (one start only); AC-11 (a second attempt writes a new file); a foreign agent in the worktree blocks the start (INV-001, INV-002); a stale session file does not raise the count (INV-009); three disagreeing sources reconcile in the order of authority (INV-010); a settled row in an unbound Run is seen (INV-016); the Run id is read back from Orca (INV-018). Also open: whether the launch-level guard accepts a coordinator-started agent at stage `implement` or level `full-submit`, where a session obtains its own terminal handle, whether a claim can read the watcher's `dispatch.json`, and which worktree holds the claim session that step H4 counts. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits. The guard can over-block (a finding, not a failure); run FS saw `SendMessage` refused inside `/sc:adversarial`, a quoted `.claude/` in a grep pattern refused as tamper, and a piped push of the feature branch refused as a push form. A prompt whose first line is `/sc:implement` or `/task` approves the Skill call, whoever sends it: the guard never reads who sent the turn. A commit or a push is never unlocked, so the risk is bounded. The evidence and the full list are in `sc-issue-launch-level-hook.md`, section 19.8.
 
@@ -183,6 +191,7 @@ Print, in this order:
    - `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `full`; never pass `--submit` by hand, because the submit level stays refused until the owner approves contract amendment A5). The handoff written above stays open, because the manual launch does not settle it and a ready handoff cannot be settled by hand, so a later claim of this issue is blocked with `handoff-open` until the owner decides what to do with it." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `full`: "It runs every step and stops after implementation." For `full` with `--submit`: "The coordinator refuses this level until the owner approves contract amendment A5; once approved it commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."
    - `already`: "handoff already written" plus its `state`. In place of the Wave 5 `Level:` line print `Level: <stored level> (stored)`, read from `superclaude issue-pipeline handoff-show <D> --issue <N>`; the stored level wins over the level picked in Wave 5.
    - `blocked`: "handoff not written: an earlier handoff of this issue is still open" plus its `reason`; print the stored `Level:` line as for `already`.
+   - A handoff written with `--outcome blocked` (Wave 5 step 4b): print no `Level:` line and not the sentence that the coordinator starts the agent; print the stored reason and the settle command (`superclaude issue-pipeline handoff-mark <D> --issue <N> --handoff-id <id> --expect-revision <rev> --to settled`, ids from `handoff-show`), and say that the same claim is then re-run by hand.
    - Failed worktree (Wave 7 `status` `failed`) or a handoff written with `outcome` `failed`: print no `Level:` line; the handoff result and the warnings below name the failure, and no agent is started.
    - `--pipeline none`: "No worktree created and no agent launched. Open .dev/issues/<N>/next-steps.md in this checkout and run its commands in your own session."
 4. Every warning, the worktree one first (print the Wave 7 `warning` as `worktree_warning: <code>`, so an unattended run shows it): the code, its `detail`, and its remedy line from the worktree table above, then each warning stored in the handoff (such as `W-FIRST-TAB-LEFT`). The launch codes of the retired manual path are not printed: the claim launches no agent. Only when a person ran that manual launch, print the JSON's `release` line and the two `layers` lines (`L1 guard` first, then `L2 pre-push`) verbatim. When the Wave 2 blocker check could not run, also print the held `Blocker check: could not run (<reason>); the claim went ahead without it.` line, for `--pipeline none` too. When the Wave 4 acceptance criteria handoff failed, also print the held `criteria handoff unchecked: <reason>` line, for `--pipeline none` too.

### tests/skills/test_issue_protocol.py
diff --git aa/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index e808876e6..164b587e5 100644
--- aa/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2441,3 +2441,56 @@ def test_the_check_rules_are_read_from_claim_and_the_launch_prompt():
         assert stage_steps._APPEND_FORM.fullmatch(ok), script
     bad = "uv run --no-project python x.py append --criteria .dev/issues/12/criteria.md"
     assert not stage_steps._APPEND_FORM.fullmatch(bad)
+
+
+def test_wave5_runs_steps_check_and_blocks_the_handoff_on_a_second_refusal():
+    claim = _text(REFS / "claim.md")
+    wave5 = _wave(claim, 5)
+    assert "4b. Check the step list of every `--stage` claim" in wave5
+    assert (
+        "superclaude issue-pipeline steps-check --next-steps <D>/next-steps.md" in wave5
+    )
+    assert "write `<D>/next-steps.md` again from `templates/next-steps.md`" in wave5
+    assert "A second refusal is a warning, never a STOP" in wave5
+    assert "`W-NEXT-STEPS-INVALID <reason>`" in wave5
+    assert "add no second prefix" in wave5
+    # level none reports and goes on; the other levels write a blocked handoff
+    assert "a bad step list is reported and does not block the start" in wave5
+    assert "`--outcome blocked --reason <reason> --worktree-status none`" in wave5
+    assert "| `W-NEXT-STEPS-INVALID` |" in wave5
+    assert "`handoff-mark --to settled`" in wave5
+    wave8 = _wave(claim, 8)
+    assert "When Wave 5 step 4b ended with `W-NEXT-STEPS-INVALID`" in wave8
+    assert "Wave 7 did not run" in wave8
+
+
+def test_a_blocked_handoff_final_output_bullet_prints_no_level_and_no_start_sentence():
+    claim = _text(REFS / "claim.md")
+    bullet = next(
+        ln
+        for ln in claim.splitlines()
+        if "A handoff written with `--outcome blocked`" in ln
+    )
+    assert "print no `Level:` line" in bullet
+    assert "not the sentence that the coordinator starts the agent" in bullet
+    assert "--to settled" in bullet
+    # the pinned `written` bullet is a different line and keeps its sentence
+    written = next(ln for ln in claim.splitlines() if "- `written`:" in ln)
+    assert "the coordinator starts the agent." in written
+    assert "--outcome blocked" not in written
+
+
+def test_continue_md_is_written_only_for_a_ready_open_handoff():
+    wave8 = _wave(_text(REFS / "claim.md"), 8)
+    assert (
+        "read it with `handoff-show`. Only when that open handoff's outcome is `ready`"
+        in wave8
+    )
+    assert (
+        "When that open handoff's outcome is `failed` or `blocked`, write nothing"
+        in wave8
+    )
+    assert (
+        "print the stored reason and say that a person settles the record first"
+        in wave8
+    )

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
