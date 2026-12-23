e0b9d17e27d5833dc4888c0a7e663f87eb077ed7
Review one task for spec compliance.

Task brief: ## Task 14: Rewrite section 10 as pointer tables

Depends on: Task 13

Rewrite `## 10. Complete Examples` so each example is a pointer table (columns: real file path, what to read in it, which rule of the guide it shows) and not a copy of the file. Example 1 (command plus agent): pick one real command with its agent; Example 2 (command plus skill with compliance): src/superclaude/commands/task.md and src/superclaude/skills/sc-task-protocol/SKILL.md; Example 3 (complex command, skill, agents and refs): src/superclaude/commands/adversarial.md, src/superclaude/skills/sc-adversarial-protocol/SKILL.md, its refs/ files and the agents debate-orchestrator and merge-executor under src/superclaude/agents/. The old Example 3 claimed to be "the full `/sc:adversarial` implementation as it exists in the codebase" but lacked `allowed-tools`, `mcp-servers: [litellm, context7]`, `## Examples`, `## Activation`, `## Unattended mode` and `## Related Commands`, and gave the skill the name `sc:adversarial` without `Skill` in `allowed-tools`; the pointer table replaces it. An excerpt is a prose quote with its path, never a fenced frontmatter copy. State once at the top of section 10 that the pointers assume a checkout near the guide's revision. The old section 10 names files that do not exist (for example `src/superclaude/commands/summary.md` at old line 1312); every path of the new tables is checked against the repository. Label every fenced example with its kind. Add ledger rows (class D for every path, with the line range a reader should open) and the corrections-table row for Example 3.

Covers: REQ-1582001, REQ-1582002

Acceptance criteria:
- Section 10 holds no fenced block with `---` frontmatter; each of the three examples is a table whose first column holds repository paths that exist.
- `test_guide_section_10_copies_no_frontmatter` and `test_guide_inline_repo_paths_exist` pass in full (the last dead inline paths, old lines 1312, 1373, 1425 and 1495, are removed here); the two pinned tests still pass.
- The corrections table records the Example 3 fix with the old claim and the real files and lines that contradict it.
- A reader who did not write this section has re-read its ledger rows and recorded OK or a mismatch note for each row before the next task starts.

Acceptance criteria ids:
T14.AC1: Section 10 holds no fenced block with `---` frontmatter; each of the three examples is a table whose first column holds repository paths that exist.
T14.AC2: `test_guide_section_10_copies_no_frontmatter` and `test_guide_inline_repo_paths_exist` pass in full (the last dead inline paths, old lines 1312, 1373, 1425 and 1495, are removed here); the two pinned tests still pass.
T14.AC3: The corrections table records the Example 3 fix with the old claim and the real files and lines that contradict it.
T14.AC4: A reader who did not write this section has re-read its ledger rows and recorded OK or a mismatch note for each row before the next task starts.
Global constraints: ## Constraints

- Files that may change: docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md (called "the guide"), tests/docs/test_post_release_docs.py (the only file that receives new tests), and files under this package's ./artifacts/. tests/skills/test_closeout_protocol.py is read and kept passing but not edited. A task that needs any other repo file stops and asks first; no task edits documentation-index.md, orchestration-cli-internals.md, README.md, a command, a skill, an agent or WORKER-CONTRACT.md.
- Neither pinned test is edited: test_developer_guide_never_as_worker_list_names_post_release (tests/docs/test_post_release_docs.py:101) and test_developer_guide_names_closeout_on_the_never_as_worker_list (tests/skills/test_closeout_protocol.py:4296). The guide keeps exactly one physical line starting with `- The never-as-worker list (`; it holds `/sc:agent`, `/sc:closeout`, `/sc:post-release` and `/sc:iteration-plan` in backticks. No other line, inside or outside a code fence, starts with that text, and no other line holds the phrase "never-as-worker list" together with `/sc:agent` unless it also holds `/sc:closeout`.
- The five anchored headings keep their exact text: `## 3. Commands Deep Dive`, `## 4. Agents Deep Dive`, `## 5. Skills Deep Dive`, `### 7.7 Orca Orchestration: Commands as Workers`, `## 8. Development Workflow`. Subsection numbers 3.1 to 3.6, 4.1 to 4.4 and 7.7 keep their numbers; section 9 numbers may move.
- The guide teaches rules and points at real files. Its running text carries no count of source files (commands, skills, agents, converted commands, templates, functions, hook scripts, phase commands), no version or tag fact base, and no size range that claims to describe all files. A number stays only as a rule quoted with its source (for example the 4-minute limit of rule WC-10, cited by rule id and section heading of WORKER-CONTRACT.md, never by line number) or as Claude Code's 500-line advice for SKILL.md with its documentation link and fetch date.
- Every fenced example in the guide has a label: the first word of the fence info string stays the language (`markdown`, `yaml`, `bash`, `text`) and the second word is the label `command`, `skill`, `agent`, `ref` or `plain`. A four-backtick fence opening with `markdown command` is an example. A block with `---` frontmatter and no label fails the checks.
- Every new test function in tests/docs/test_post_release_docs.py is named with the prefix `test_guide_`, so `-k test_guide_` selects exactly the block. The file already defines `_guide(heading)` (line 119, used by six tests), so the new text helper is named `_guide_text` and reads the module global `ROOT` at call time, because a test at line 198 replaces `ROOT` with monkeypatch. Source files read by the new tests are located with a new constant `REPO = Path(__file__).resolve().parents[2]`, never through `ROOT`, so that `POST_RELEASE_DOCS_ROOT=<folder>` can point the block at a saved copy of the old guide.
- Checking whole-guide tests during the rewrite: every `test_guide_` function reads the whole guide, so a task's criterion is judged by the failure output, which prints heading, line number and matched text through `_hits_message` and must name no hit under that task's headings. The first full pass of each function is where its last old hit goes: size ranges and old wrong sentences in the section 9 task, drift counts in the section 8 task, inline repo paths in the section 10 task, example labels and the table of contents in the appendices task. Every section task ends with a re-read of its ledger rows by a reader who did not write the section.
- Authority: real files under src/superclaude/ (commands, skills, agents, core), the tests, the Makefile and pyproject.toml decide repository conventions; the Claude Code pages https://code.claude.com/docs/en/skills and https://code.claude.com/docs/en/sub-agents decide what Claude Code does. Each section is written from the live source, not from the old guide text. Where the two sources disagree the guide says so and names both.
- Paths in installed-primitive examples never start with `src/superclaude/`; they use `~/.claude/skills/<name>/SKILL.md`, `~/.claude/agents/<name>.md`, `~/.claude/commands/sc/<name>.md` and the project dev copy of the same folders.
- Evidence ledger: ./artifacts/guide-evidence.md has three parts: a claim ledger (columns: guide heading, short quote, claim class, evidence, verifier, result), a corrections table, and a run log. Claim classes: A counts and value sets, B rules a test pins, C Claude Code behaviour, D repository paths, E commands and make targets, F worker-contract rules. Result is `OK`, `FIXED` or `REMOVED`. Evidence is a file and line, the exact read-only command with its output, or a documentation URL with the quoted sentence and fetch date. The first lines state the counting rule: README.md and `__init__.py` are excluded and a skill is a folder that holds a SKILL.md. The ledger is never linked from the guide.
- No task commits, pushes or stages. A later step of the launch makes the commit. Nothing under the gitignored dev copy folder of the commands, skills and agents is ever staged; that copy is refreshed only by `make sync-dev`.
- The branch is behind origin/integration; the rebase happens at submit time. Counts recorded in the ledger are re-run if the base moves.
Start sha: e0b9d17e27d5833dc4888c0a7e663f87eb077ed7
Diff against the start snapshot: saved at .dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/review-diffs/T14-r1-1.diff (repo-relative, line-numbered unified diff of the task's product paths between the start snapshot and the reviewed tree; read it in full with the Read tool, at most 80 lines at a time). Only the guide, tests/docs/test_post_release_docs.py and files under the package's artifacts folder (guide-evidence.md, t4-old-guide-run.log and similar) are in the task's touched set. Live files may be read to check a claim. Codegraph context: index_state: fresh, checked_at 2026-12-22T22:33:11Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-1582, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1582; call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: none that the task changes.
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
