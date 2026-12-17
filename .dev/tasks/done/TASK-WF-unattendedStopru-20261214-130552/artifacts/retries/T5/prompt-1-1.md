0bbe862cfd23785c72e94cc91b5ca1f5895d92c6
Review one task for spec compliance.

Task brief: ## Task 5: Sync the development copies and refresh the plugin mirrors of the command and the skill

Depends on: Task 4

Run `make sync-dev` so the gitignored development copies match `src/superclaude/`, then copy exactly two files to their mirrors: `src/superclaude/commands/spec-panel-stoprule.md` to `plugins/superclaude/commands/spec-panel-stoprule.md`, and `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` to `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` (the other files of that skill folder are unchanged and already identical). The routing-guide mirror was done in Task 4. Leave the other plugin command copies alone: many already differ from `src/` and are not part of this issue. Do not touch any path under the `.claude/` folder by hand and do not stage any of them.

Acceptance criteria:
- `cmp` shows each of the two mirrored files identical to its source, and `diff -rq src/superclaude/skills/sc-spec-panel-stoprule-protocol plugins/superclaude/skills/sc-spec-panel-stoprule-protocol` prints nothing.
- `make verify-sync` exits 0 and `make lint-architecture` exits 0 (the command file is at most 500 lines).
- `git status --short` lists no path under the `.claude/` folder as a staged change.
Global constraints: ## Constraints

- Source of truth is `src/superclaude/`. Edit only there, in `tests/`, in the three `plugins/superclaude/` mirrors named in Tasks 4 and 5, and on the five documentation lines named in Task 4 (G8). The development copies under `.claude/` are sync-dev output made by `make sync-dev`; they are never edited by hand and never staged. When the work is later committed, whoever commits stages `.dev/tasks` (`git add .dev/tasks`) together with the `src/`, `plugins/` and `tests/` changes (issue 734, Step 5; the staging line of `./source.md` is a short paraphrase and its Revision 1 section corrects it). No task here commits, pushes or opens a pull request; the coordinator does those later (`/sc:pr-submit --monitor 3`).
- Installed primitives (the command file, the protocol skill, the worker contract, the routing guide) never name a `src/superclaude/` path or an Orca command. They name installed locations only, for example `~/.claude/WORKER-CONTRACT.md` and `~/.claude/rules/prompts/document_review_loop_prompts.md`. `tests/skills/test_spec_panel_stoprule.py::test_no_new_src_superclaude_paths` and `_check_unattended_section` in `tests/skills/test_worker_contract.py` enforce this.
- Out of scope, enforced by leaving the files byte-identical (`git diff --quiet HEAD -- <path>` exits 0 before any commit): `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, `refs/rubric.md` (pinned hash prefix `dbc4926c7421`), `refs/canaries.json`, `src/superclaude/agents/finding-grader.md`, the 3-review cap, and every attended path of the command. Also out of scope: any waiver of the `/sc:implement` plan-review gate (issue 733), the coordinator's own rules for consuming the contract, and unattended modes for other commands.
- Reading of the issue that this plan fixes (the issue text points two ways): the worker runs the Reviser itself on a copy under its report directory, ends `blocked`, and the coordinator decides what to do with the copy and starts the next review as a new Task (WC-6). The Reviser never touches the input plan. A review that follows an unattended fix cycle takes the revised copy as its specification and the previous review's saved snapshot as `--baseline`, because `stoprule.py seal` refuses a specification that changed after `begin`. The Reviser is a separate step after S10 and outside Review Loop rule 4 of the command (rule 4 concerns the review run and its `--re-review` mode, which writes no revised specification).
- Stale claim carried from the 2026-11-24 issue comment: the stoprule command, protocol skill, `stoprule.py`, rubric, canaries and grader agent are NOT absent. They already exist under `src/superclaude/` and the mirrors under `plugins/superclaude/` (promotion commit `d31dc295f`). No promotion work is part of this plan.
- Review number rule, to be stated in the skill and never described any other way: `stoprule.py begin` takes the review number from the one prior report's sentinel (prior N plus 1); it does not count earlier reports. A review that ends `failed` keeps the number it was given, and a retry that reuses the same prior report reruns the same review number.
- The command file is a line-pinned variant of the 472-line base fixture `tests/skills/fixtures/stoprule/spec-panel-armb-base.md`, and `make lint-architecture` fails any command file above 500 lines. The file is 481 lines today, so the whole added block (heading through its trailing blank line) is at most 18 lines and the file at most 500 lines. Every new or changed line needs a matching exact rule in `expected_lines` of `tests/skills/test_spec_panel_stoprule.py`, so Task 1 and Task 6 must agree line for line.
- New lines in the command file and the skill must not trip the write-verb audit (`test_every_write_verb_hit_is_classified` in `tests/skills/test_worker_contract.py`): write "stages, commits and pushes nothing" in plain words and never type a git or gh verb phrase.
- Task order rule: each task's own acceptance check must be able to pass when that task is checked, because `/sc:implement` checks a task's criteria before it starts the next. The sync and mirror copy (Task 5) therefore comes before the tests that compare mirrors (Task 8). A later task that edits the command or the skill repeats the copy of Task 5 and names the equality check in its acceptance.
Start sha: 0bbe862cfd23785c72e94cc91b5ca1f5895d92c6
Diff against the start snapshot:  .../superclaude/commands/spec-panel-stoprule.md    | 17 +++++++++++++++-
 .../sc-spec-panel-stoprule-protocol/SKILL.md       | 23 ++++++++++++++++++++++
 2 files changed, 39 insertions(+), 1 deletion(-)

(Both plugin files now equal their src copies; cmp reported identical. The .claude/ development copies were produced by make sync-dev and are gitignored, so they have no diff.)
Results of the task checks run by the implementer: cmp identical for both files; diff -rq of the skill folders prints nothing; make verify-sync exit 0 ("All components in sync"); make lint-architecture exit 0 (0 errors, 5 warnings); no path under .claude/ is staged (git diff --cached --name-only | grep ^.claude/ prints nothing).

Codegraph context: index_state: fresh; checked_at: 2026-12-14T13:19:01Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-734; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-734
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b: Markdown copies only, no indexed symbol; Grep/Read floor.
diff --git a/plugins/superclaude/commands/spec-panel-stoprule.md b/plugins/superclaude/commands/spec-panel-stoprule.md
index e9830d534..64a1b3a24 100644
--- a/plugins/superclaude/commands/spec-panel-stoprule.md
+++ b/plugins/superclaude/commands/spec-panel-stoprule.md
@@ -18 +18 @@ If the skill is missing at both `~/.claude/skills/sc-spec-panel-stoprule-protoco
-This variant deliberately has no `## Unattended mode` section and does not accept `--unattended`; its base is the 472-line Arm B `spec-panel.md`.
+Under `--unattended` this command runs as a worker and applies the `## Unattended mode` section below; its base is the 472-line Arm B `spec-panel.md`.
@@ -31,0 +32 @@ This variant deliberately has no `## Unattended mode` section and does not accep
+/sc:spec-panel-stoprule @<file> --mode critique --unattended --report-dir <dir> [--re-review <prior-report> --baseline <saved-copy>] [--focus area1,area2,...] [--experts "name1,name2"]
@@ -457,0 +459,14 @@ The following integration points connect spec-panel outputs to downstream SuperC
+## Unattended mode
+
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
