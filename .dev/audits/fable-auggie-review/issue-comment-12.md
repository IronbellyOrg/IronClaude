**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 12 of 17. The auggie pass did not run.**

### primitives M6. spec-panel tells the agent to read a src/superclaude/examples path that is never installed
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/commands/spec-panel.md:220` (layering)
- Evidence:
```markdown
- **Read**: Specification content analysis and parsing; `src/superclaude/examples/release-spec-template.md` — read when generating scoped release spec output from TDD input (Step 6b / `--downstream roadmap` mode)
```
- Why: The repository CLAUDE.md forbids installed primitives from pointing an agent at a src/superclaude path and states that src/superclaude/examples is not installed to ~/.claude. In any other project the Read fails and the downstream roadmap output is produced without its template. The same line is copied into spec-panel-stoprule.md.
- Fix: Ship the template under an installed location (for example ~/.claude/templates/) and name that path first, with the in-checkout path only as a labelled fallback.
- Orchestrator check: src/superclaude/commands/spec-panel.md:220 and spec-panel-stoprule.md:229 tell the agent to Read 'src/superclaude/examples/release-spec-template.md'; the file exists only at that source path, and the repository CLAUDE.md rule on installed primitives says src/superclaude/examples is not installed. No installed path or fallback label is given on either line.

### primitives M7. task.md forbids any tool call before classification but also makes the Skill call mandatory first
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/commands/task.md:56` (api-contract)
- Evidence:
```markdown
1. **TEXT-ONLY**: Do NOT invoke ANY tools (Skill, Read, Grep, etc.) for classification. Tool invocation begins AFTER classification.
```
- Why: The same file's Activation section makes the sc:task-protocol Skill call mandatory, and the core CLAUDE.md says the skill must be invoked before any other output and that this step is blocking. Line 59 demands the classification header as the very first output, and line 101 says EXEMPT and LIGHT need no Skill call at all. An agent cannot satisfy both rules, and the routing guide only notes the conflict instead of removing it.
- Fix: Pick one order and state it once: either move classification into the skill, or exempt /sc:task by name in the core skill-first rule.
- Orchestrator check: src/superclaude/commands/task.md:56 forbids any tool including Skill before classification and line 59 demands the header as first output, line 101-102 say EXEMPT and LIGHT need no Skill call, while lines 160-161 make 'Skill sc:task-protocol' mandatory and core/CLAUDE.md:90 says the skill call comes before any other output. HOW-WE-WORK.md:248 only notes that the prose 'does not waive the governing skill-first rule'.

### primitives M8. validate-tests defaults to a tests/sc-task folder that does not exist
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/commands/validate-tests.md:22` (correctness)
- Evidence:
```markdown
- `target`: Test file or directory (default: `tests/sc-task/`)
```
- Why: No tracked file exists under tests/sc-task, so a run with no target has nothing to validate, and the category table and examples in the same file describe a suite that is not there. The routing guide itself records that the advertised default is absent, which confirms the defect is known and unfixed. The command also points at skills/sc-validate-tests-protocol/classification-algorithm.yaml by a relative path that does not resolve from an installed command.
- Fix: Make target required (stop with usage when it is absent) or ship the suite, and name the classification file by its installed path under ~/.claude/skills/.
- Orchestrator check: src/superclaude/commands/validate-tests.md:22 defaults to 'tests/sc-task/' and line 45 uses a file in it; a file search finds nothing under tests/sc-task, and HOW-WE-WORK.md:241 itself says the advertised default is absent. Line 72 names 'skills/sc-validate-tests-protocol/classification-algorithm.yaml' by a relative path (the file exists under src/superclaude/skills/).

### primitives M9. Level 2 guidance attributes the STANDARD, LIGHT and EXEMPT tiers to /sc:implement
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/core/HOW-WE-WORK.md:16` (docs)
- Evidence:
```markdown
| **2. Make a small, direct change** | The change is in one source file (plus its test file), needs five edits or fewer, and you already know exactly what it should be. | Ask Claude to make the change and run the related test, or use `/sc:implement "Rename recieved_at to received_at in src/jobs/runner.py and update its tests"`. Inspect the actual classification and verification evidence: STANDARD permits affected tests or documented manual verification; LIGHT includes scope/sanity checks; EXEMPT covers non-code operations. Do not assume every tier ran tests, describe LIGHT as unchecked, or report manual verification as a test pass. Run the related test if it has not run. | The bounded edit and its recorded verification, including an observed related-test result when available. |
```
- Why: The STANDARD, LIGHT and EXEMPT tiers are defined by /sc:task; the sc-implement-protocol skill contains none of these words, so /sc:implement prints no such classification to inspect. A reader told to inspect a classification that never appears cannot tell whether verification ran. The row is copied word for word into core/CLAUDE.md, which is loaded into every session.
- Fix: Either name /sc:task as the level 2 command, or replace the tier sentence with what /sc:implement really records for a prompt-form run.
- Orchestrator check: src/superclaude/core/HOW-WE-WORK.md:16 and core/CLAUDE.md:79 tell the reader to inspect a STANDARD, LIGHT or EXEMPT classification after /sc:implement; commands/implement.md has none of these words and a search of the whole skills/sc-implement-protocol folder finds zero matches, while the tiers are defined at commands/task.md:73-93. implement.md:121 even says it will not invoke /sc:task.

### primitives M10. The anti-sycophancy rule file is a byte-for-byte copy of the anti-hallucination rule file
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/rules/core/anti_sycophancy.md:2` (docs)
- Evidence:
```markdown
title: "Anti-Hallucination Controls and Task Completion Standards"
```
- Why: A diff of anti_sycophancy.md against anti_hallucination_task_completion_rules.md prints nothing: the two files are identical, including the title and the id. The rule table in ib_agent_core.md line 291 says anti_sycophancy.md holds truth over agreement, a risk assessment on every query and multi-perspective analysis, and quality_gates.md grades outputs against those layers. None of that text exists in any shipped file, so every reference to the anti-sycophancy protocol leads to the wrong content.
- Fix: Restore the real anti-sycophancy text, or delete the file and remove the references to it in ib_agent_core.md, quality_gates.md and context_embedding.md.
- Orchestrator check: A byte comparison of src/superclaude/rules/core/anti_sycophancy.md and anti_hallucination_task_completion_rules.md reports no difference (both 204 lines); anti_sycophancy.md:2 carries the Anti-Hallucination title and line 4 the anti-hallucination id. ib_agent_core.md:291 and quality_gates.md:119-132 describe anti-sycophancy content (risk score, three layers) that this file does not hold.

### primitives M11. Core rule tells agents to run a workflow script and helper scripts that are not shipped anywhere
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/rules/core/ib_agent_core.md:222` (correctness)
- Evidence:
```markdown
bash .claude/scripts/automated_qa_workflow.sh <task_file> <batch_size> <max_iterations> [force_new_session]
```
- Why: The rule gives this command as the way to run and resume tasks (also lines 205, 207, 241-250, 834, 861, 931-940) and lists parse_checklist.py, pablov_evidence_mining.sh, rollover_context_functions.sh and session_message_counter.sh as its helpers. A search of the repository finds none of these files, and no installer creates .claude/scripts/. An agent that follows the rule runs a command that fails, and the whole Worker and QA loop the rule describes (automatic QA agent selection, session files, batch state) does not exist. Line 351 also lists four names as available agents that are prompt files only, not agent files.
- Fix: Remove the script sections and the agent list from the rule, or replace them with the commands that exist today (/sc:workflow and /sc:implement, which the rule already names at line 460).
- Orchestrator check: src/superclaude/rules/core/ib_agent_core.md:205-250, 834, 861 and 931-940 give bash .claude/scripts/automated_qa_workflow.sh as the run command and lines 274-277 list four helper scripts; a file search of the whole checkout finds none of the five files and no .claude/scripts folder. Line 351 lists four agent names that exist only as prompt files under src/superclaude/rules/prompts, not under src/superclaude/agents.

### primitives M12. Core rule says the rule files are already loaded by a session hook that does not exist; the installer does the opposite
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/rules/core/ib_agent_core.md:283` (docs)
- Evidence:
```markdown
**IMPORTANT:** The following rules files are loaded into every session via sessionstart hooks. You already have their full contents. These are references to remind you of critical requirements.
```
- Why: Line 301 names the hook as .claude/hooks/load-context2.py, which is in no folder of the repository; the only session-start hook in src/superclaude/hooks/hooks.json is session-init.sh. The installer adds every rule group to the claudeMdExcludes setting and prints that the rules are never auto-loaded (src/superclaude/cli/install_user_setup.py lines 5-8 and 197). An agent that reads this rule is told it already holds seven rule files and must follow them, so it will not open them and will act on rules it never saw.
- Fix: Delete the auto-loading section and tell the reader to Read each named rule file on demand.
- Orchestrator check: src/superclaude/rules/core/ib_agent_core.md:283, 295 and 299-309 say the rule files are already loaded by .claude/hooks/load-context2.py; that file exists nowhere, the SessionStart entries in src/superclaude/hooks/hooks.json (lines 3-43) do not load rules, and src/superclaude/cli/install_user_setup.py:5-8 and 186-198 add each rule group to claudeMdExcludes and print 'never auto-loaded' (the message is at line 198, not 197).

### primitives M13. Return contract field unresolved_conflicts is an integer in one place and a list in another
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:2086` (api-contract)
- Evidence:
```markdown
type: "list[string]"
```
- Why: The mandatory return contract at lines 442 and 460 defines unresolved_conflicts as an integer count, and the pipeline manifest at line 2723 also stores an integer. The second definition of the same contract at lines 2085 to 2087 says it is a list of diff point IDs. The brainstorm skill, a caller, expects a list of strings (handoff-routing.md line 111 and its own contract at SKILL.md line 355), so a caller that iterates the value gets a number.
- Fix: Pick one type, state it once, and align the brainstorm consumer with it.
- Orchestrator check: SKILL.md:442 and 460 define unresolved_conflicts as an integer count and 2723 stores 'integer', while 2085-2087 of the same file define it as list[string] of diff point IDs. The brainstorm caller expects a list at sc-brainstorm-protocol/refs/handoff-routing.md:111 and SKILL.md:355, and extracts the field at SKILL.md:302.

### primitives M14. Adversarial pipeline mode forbids --source but its generate phases need it
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:2545` (correctness)
- Evidence:
```markdown
source: "Inherited from --source or upstream phase merged_output"
```
- Why: The pipeline guard at line 551 stops the run when --pipeline is given together with --source or --generate, and the parameter table at line 338 calls them mutually exclusive. The phase executor then says a generate phase takes its source from --source and its artifact type from 'pipeline config', but neither the inline shorthand grammar nor the YAML schema (allowed fields: id, type, agents, depends_on, config with depth, convergence, output) can carry a source file or a type. A first-level generate phase therefore has no input and no artifact type, so every pipeline that starts with generate cannot run under the skill's own rules.
- Fix: Either allow --source and --generate with --pipeline (and drop them from the conflict STOP), or add source and generate fields to the pipeline definition and document them.
- Orchestrator check: src/superclaude/skills/sc-adversarial-protocol/SKILL.md:549-551 stops when --pipeline comes with --source or --generate, yet line 2545-2546 says a generate phase inherits its source from --source and its type from 'pipeline config'; the shorthand grammar (2252-2267) and the YAML schema (2323-2338, allowed fields id, type, agents, depends_on, config) have no place for either. The command's own example at src/superclaude/commands/adversarial.md:128-129 passes --pipeline with --source, which the guard rejects.

### primitives M15. Review skill posts to a pull request with gh calls that do not name the repository
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:329` (security)
- Evidence:
```markdown
- Summary comment: `gh pr review <PR> --comment --body-file <output-dir>/REVIEW.md`
```
- Why: The gh pr view, gh pr diff, gh pr review and review-URL calls (lines 30, 99, 129, 329 and 341) carry no --repo, so GitHub CLI picks the repository itself; in a fork checkout that choice can be the parent repository. Posting is on by default for a PR target with no confirmation, so a review of PR number N can be read from, and posted to, the wrong repository. The closeout and issue skills in the same tree resolve the repo from origin and pass --repo on every call for exactly this reason.
- Fix: Resolve owner/repo from the origin remote in Wave 0 and pass --repo on every gh pr call; refuse to post when the resolved PR URL is not on that repo.
- Orchestrator check: sc-auggie-review-protocol/SKILL.md:30, 99, 129, 329 and 341 run gh pr view, gh pr diff and gh pr review with no --repo, and commands/auggie-review.md:51 makes posting the default on a PR target with no confirmation; sc-closeout-protocol/SKILL.md:49 shows the sibling skill naming --repo on every call. What I could not run is gh itself: that it picks the parent repository in a fork checkout is stated by this repository's own CLAUDE.md, not observed here, and a PR given as a URL carries its own repo.

### primitives M16. Brainstorm builds single-quoted instructions that the adversarial parser rejects
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:232` (api-contract)
- Evidence:
```markdown
- Wrap each instruction in single-quoted strings
```
- Why: Brainstorm serializes each agent as model:persona:'instruction' and passes the string to the adversarial skill. That skill requires the instruction in double quotes and stops with 'Instruction must be quoted' otherwise (SKILL.md lines 583, 587 and 592, and refs/agent-specs.md line 69). Every brainstorm run with three or more proposals carries instructions, so the hand-off breaks or the instruction is silently dropped, depending on how strictly the agent follows the callee.
- Fix: Use one quoting rule in both skills (double quotes, as the adversarial skill and its command document), and update the round-trip test vectors.
- Orchestrator check: sc-brainstorm-protocol/SKILL.md:232 and refs/agent-spec-builder.md:110 and 131 build model:persona:'instruction' in single quotes; the callee requires double quotes (sc-adversarial-protocol/SKILL.md:581-587, refs/agent-specs.md:65-69) and has STOP 'Instruction must be quoted' (SKILL.md:592, agent-specs.md:73). Instructions are only omitted when proposals is 2 (agent-spec-builder.md:101), and brainstorm passes the string to Skill sc-adversarial-protocol (SKILL.md:269-299).

### primitives M17. Token budget numbers differ tenfold between the skill and its ref, and the skill's numbers always stop a deep run
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:240` (correctness)
- Evidence:
```markdown
- depth_multiplier: quick=80K, standard=150K, deep=350K per proposal
```
- Why: The skill uses 80K, 150K and 350K per proposal with limits 500000 and 650000; the ref it tells the agent to load uses 8000, 15000 and 35000 with limits 250000 and 350000 (agent-spec-builder.md lines 146 to 153). With the skill's numbers the smallest deep run (2 proposals) estimates 700000, is 'downgraded' to 3 proposals (1050000) and then stops with 'Token budget exhausted', so --depth deep can never pass the check. A standard run with 5 proposals (750000) is also over the stop limit.
- Fix: Keep one set of numbers in one file and make the downgrade target lower the estimate below the stop limit.
- Orchestrator check: sc-brainstorm-protocol/SKILL.md:240-243 uses 80K/150K/350K per proposal with limits 500000 and 650000; refs/agent-spec-builder.md:146-153 uses 8000/15000/35000 with 250000 and 350000. With the skill's numbers and the minimum of 2 proposals (SKILL.md:98), deep gives 700000, is set to 3 proposals (at least 1050000) and then exceeds the 650000 stop, so the arithmetic holds. The standard-5 case rests on reading 'post-downgrade' as applying without a downgrade, which the text leaves open; I did not check the depth cap for standard.

### primitives M18. Agent-spec validation splits on commas, but the built-in instruction templates contain commas
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md:126` (correctness)
- Evidence:
```markdown
1. **Split on `,`**: count of agents == expected proposal count
```
- Why: The templates for refactorer, qa, backend, frontend, devops, performance, scribe and mentor contain commas (lines 86 to 93), and the required test vector at line 166 has three agents and seven comma-separated pieces. Only the colon split is said to respect quote boundaries, so the comma check fails on the default three-proposal code-domain run and triggers the STOP 'Agent-spec serialization produced invalid output'. The adversarial skill also splits --agents on commas (SKILL.md line 577), so the same string is cut in the wrong places there.
- Fix: State that the comma split respects quote boundaries in both skills, or remove commas from the templates and add comma to the forbidden characters of an instruction.
- Orchestrator check: refs/agent-spec-builder.md:126 splits on ',' with no quote rule (only the ':' split at 127 respects quotes; SKILL.md:235 says the same), while the templates at 85-93 contain commas and the required vector at 166 has three agents. One detail is wrong: that vector has 7 commas, so 8 pieces, not seven. The adversarial side describes --agents as comma-separated (SKILL.md:577, 2258) with no quote rule either.

### primitives M19. Escalation table default row stops at T1 when the coverage floor or scope limit is missed
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:449` (correctness)
- Evidence:
```markdown
| 8 | Default | STOP at T1 |
```
- Why: The coverage floor, the file-count limit and the density limit are tested only in row 1 (line 441). Rows 3 to 7 do not test them, so a run with confidence 0.85, coverage 0.85 and one domain fails rows 1 and 2, matches none of rows 3 to 7, and lands on this default row, which stops at T1 below the 0.90 floor. That contradicts line 282, which says the floor cannot be passed, and reflection-rubric.md line 98, which says more than 10 files exits the T1 STOP path.
- Fix: Make the default row escalate to T2, or add an explicit row that escalates when coverage is below the floor or scope exceeds the row 1 limits.
- Orchestrator check: SKILL.md:441-449: the coverage floor is tested only in row 1, and row 8 is an unconditional STOP at T1, so a run with C 0.86, 12 files, 2 domains and density 0.15 misses rows 1 to 7 and stops at T1, against refs/reflection-rubric.md:98 (more than 10 files exits the T1 STOP path). Two parts of the why are overstated: the reviewer's own example (C 0.85, coverage 0.85, one domain) matches row 2 when scope is 10 files or fewer and density 0.10 or less, so it stops at row 2 and not row 8; and line 282 speaks only of the zero-requirement case, not of the floor in general.

### primitives M20. The reflect skill says only its last wave writes outside the output folder, but an earlier wave writes a tracked file in the repository
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:603` (docs)
- Evidence:
```markdown
Write docs/memory/reflect/deviation-patterns-{slug}.md <merged>  # Wave 5 persist (tracked file: Read, merge, then Write whole)
```
- Why: Line 1517 states that Wave 7 is the only wave that changes repository state outside the output folder and that Waves 0 to 6 are read-only, and line 1577 repeats that the move in step 7.4 is the only write outside it. Section 6.3 makes Wave 5 write docs/memory/reflect/deviation-patterns-<slug>.md (a tracked file) and .superclaude/memory/reflect/last-pass-<slug>.md on every run. A caller that trusts the read-only claim, for example a review run on a branch that must stay clean, ends with a modified tracked file.
- Fix: Correct the two statements to name the memory writes of Wave 5, or move the deviation-pattern file under the output folder or the ignored .superclaude/ store.
- Orchestrator check: src/superclaude/skills/sc-reflect-protocol/SKILL.md:167-168, :1517 and :1577 each say Waves 0-6 write only under the output folder, yet :602-603 and :611 make Wave 5 write docs/memory/reflect/deviation-patterns-{slug}.md, and git ls-files shows such files are tracked (.superclaude/ is ignored by .gitignore:123). The same file admits the tracked write at :1860, so this is an internal contradiction with a real dirty-tree effect.

### primitives M21. Ref and skill disagree on whether a failed post-move check restores the moved folder
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md:128` (correctness)
- Evidence:
```markdown
**Auto-rollback deferral (§19.3).** v1.1 will add `--auto-rollback-on-verify-fail` (auto-revert when Wave 7.5 post-move SHA verification detects mismatch). v1.0 emits a verify-fail entry with `promotion_action: verify-failed` and surfaces the inverse `mv` command in the audit log for operator action, but does not execute the inverse automatically. Operators MUST treat verify-failed entries as urgent — both source and destination may exist in inconsistent states pending the rollback.
```
- Why: SKILL.md line 1497 gives the opposite instruction for the same event: on a SHA mismatch after the move, attempt the inverse `mv` to restore the source. Promotion moves a task folder, so whether the agent moves it back or leaves it is a question of where the user's work ends up. The same ref also says on line 120 that `rollback_command` is emitted on every log entry and on line 126 that rejected and failed entries carry none.
- Fix: Decide whether v1.0 restores automatically, state it once in SKILL.md, and align this paragraph and lines 120 and 126 with it.
- Orchestrator check: refs/promotion-adapters.md:128 says v1.0 does not run the inverse mv after a failed post-move check and records verify-failed; SKILL.md:1497 says to attempt the inverse mv and record failed with sha_mismatch. The conflict is also inside SKILL.md itself: line 1633 says reflect never rolls back automatically, which agrees with the ref, so line 1497 is the odd one out. Lines 120 and 126 of the ref do say 'every entry' and then exempt rejected and failed entries.

### primitives M22. Promotion ref lists outcome values that the skill's return contract does not allow
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md:149` (api-contract)
- Evidence:
```markdown
- `promotion_action`: `moved` | `already-promoted` | `resumed` | `skipped` | `rejected` | `failed` | `verify-failed` | `dry-run`.
```
- Why: SKILL.md line 884 gives the `promotion_action` enum without `verify-failed` (and with `not-applicable`, which the ref omits), and line 1497 says a SHA mismatch is recorded as `failed` with `promotion_fail_reason: sha_mismatch`. The ref also emits `skip_reason` values `no-adapter-match`, `adapter-ambiguity` (line 19) and `mode-none` (line 32) that are outside the skill's enum on line 890. The ref says a dry run writes no promotion-log entry (line 31) while the skill says the log is written on every run including dry runs. A consumer validating against the skill's enums rejects what the ref tells the agent to write.
- Fix: Pick one set of values, put it in SKILL.md section 9, and make the ref repeat it exactly.
- Orchestrator check: refs/promotion-adapters.md:149 lists verify-failed and omits not-applicable, while SKILL.md:884 and 1780 list not-applicable and no verify-failed; the ref's skip reasons no-adapter-match, adapter-ambiguity (line 19) and mode-none (line 32) are outside the enum at SKILL.md:890 (SKILL.md:1498 uses adapter-unresolved for the same case). The ref says a dry run writes no promotion-log entry (line 31) while SKILL.md:1639 and 1863 say the log is written on every run including dry runs.

### primitives M23. Troubleshoot skill gives two different stops for a self-review blocker
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:664` (docs)
- Evidence:
```markdown
| `self-review` flags blocker on adversarial merge | STOP at Wave 5 with `partial` status; report includes the blocker; recommend rerun with `--depth deep` or different focus | None |
```
- Why: Wave 4 step 4 on line 476 says that when self-review flags a blocker the run must surface it and stop without proceeding to Wave 5. This error-table row says the run stops at Wave 5 and writes a report that includes the blocker. An agent following line 476 writes no report and no return contract with `report_path`, while one following this row does.
- Fix: Reword line 476 to say the run goes to the Wave 5 report with status partial and skips remediation, matching this row.
- Orchestrator check: src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:476 says to surface the blocker and STOP without proceeding to Wave 5; the error table row at line 664 says STOP at Wave 5 with partial status and a report that includes the blocker. The two give different end states (no report versus a partial report), and the exit criteria at line 478 do not settle it.

### primitives M24. The validate-tests skill reads test files from a folder that does not exist in the repository or in any install
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md:47` (correctness)
- Evidence:
```markdown
| `--all` | Run all test files in `tests/sc-task/` |
```
- Why: The skill's default target and its --all flag point at tests/sc-task/ and seven named YAML files (lines 58 to 64). That folder is not tracked in this repository (git ls-files finds no path under sc-task/) and nothing installs it to ~/.claude, so /sc:validate-tests --all has no input in this checkout or in any other project. The failure advice at line 374 also names config/tier-keywords.yaml, which does not exist either.
- Fix: Ship the YAML test files inside the skill folder and read them from the installed skill path, or retire the skill and its command.
- Orchestrator check: src/superclaude/skills/sc-validate-tests-protocol/SKILL.md:47 and :58-64 point at tests/sc-task/ and seven YAML files; git ls-files has no path under sc-task/, and a repository search finds those file names and tier-keywords.yaml only in this skill and its command file, so --all has no input. Small correction: the default target is at src/superclaude/commands/validate-tests.md:22, not :21.

### primitives M25. QA agent template gives two conflicting rules for what fails a review
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/documents/agent_template_qa.md:157` (docs)
- Evidence:
```markdown
- **PASS** — No CRITICAL or IMPORTANT issues; any MINOR issues are listed as notes.
```
- Why: Lines 157-158 make the reviewer's label the grade: any IMPORTANT issue is a FAIL. Lines 140 and 161-162 of the same template say the label is 'information and never the grade' and that an IMPORTANT finding that is only wording is a Note that never fails a review. The completion message at line 268 again counts CRITICAL and IMPORTANT as blocking. An agent built from this template fails or passes the same finding depending on which paragraph it follows.
- Fix: Rewrite the Verdict bullets and the completion message in terms of blocking findings, as the live rf-qa agent does (src/superclaude/agents/rf-qa.md:478).
- Orchestrator check: src/superclaude/templates/documents/agent_template_qa.md:157-158 make any CRITICAL or IMPORTANT issue a FAIL, and line 268 calls CRITICAL/IMPORTANT blocking, while line 140 says 'the label is information, not the grade' and line 162 says only blocking findings produce FAIL and the label is 'never the grade'. The live agent's message at src/superclaude/agents/rf-qa.md:478 counts 'blocking / Medium / Note' instead, so the template contradicts both itself and the agent it models.

### primitives L1. Decide collector must write an evidence file but has no write tool and may not run a writing command
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/agents/decide-collector.md:5` (correctness)
- Evidence:
```markdown
tools: Read, Grep, Bash
```
- Why: Line 12 says the brief names the file to write, and line 17 says the collector changes no file except that evidence file. The same line 17 limits Bash to reading and forbids any command that writes, and the tools list has no Write or Edit. Followed as written, the collector cannot produce evidence.json or legend-map.json, the outputs the Decide stages table assigns to it; in practice it must break one of its own rules.
- Fix: Add Write to the tools list, or state that the collector returns its text and the orchestrator saves it, as the issue agents do.
- Orchestrator check: src/superclaude/agents/decide-collector.md:5 lists only Read, Grep, Bash; line 12 says the brief names the file to write; line 17 allows changing 'the evidence file the brief names' yet also says it never runs a command that writes, and skills/sc-decide-protocol/refs/stages.md:9-10 assigns legend-map.json and evidence.json to this agent with no step where the session saves them. Lowered: line 17 carves out the evidence file, so the agent can write it through Bash; the defect is self-contradicting wording, not an output that cannot be produced.

### primitives L2. Decide collector hardcodes one repository for every GitHub read
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/agents/decide-collector.md:17` (correctness)
- Evidence:
```markdown
- Read-only. Bash is for reading only: `git show`, `git log`, `git diff` and `gh` read commands, and `gh` only with `--repo IronbellyOrg/IronClaude`.
```
- Why: Agents are installed to ~/.claude and run in other projects. In any other repository this rule forces the collector to read issues and pull requests from IronbellyOrg/IronClaude, so a Decide run there quotes evidence from the wrong repository or gets none. The other agents in this folder take the repository from the orchestrator (for example issue-worker-t2.md line 28 uses the --repo value it is given).
- Fix: Replace the literal with the repository the brief names, resolved from the origin remote by the orchestrator.
- Orchestrator check: src/superclaude/agents/decide-collector.md:17 fixes gh reads to --repo IronbellyOrg/IronClaude, while agents/issue-worker-t2.md:28 uses the repository the orchestrator passes. Lowered: the Decide skill itself writes repo: IronbellyOrg/IronClaude into every request (skills/sc-decide-protocol/SKILL.md:28), so the whole Decide pipeline is tied to this one repository by design and the collector line is consistent with it; it is a portability limit, not a wrong read in the supported use.

### primitives L3. Qualitative QA agent cites its own lines 766-775 for a block that sits at line 966
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/agents/rf-qa-qualitative.md:1041` (docs)
- Evidence:
```markdown
(rf-qa-qualitative.md:766-775 Prohibited Behaviors block) exists to
```
- Why: Lines 766-775 of the file are part of a document checklist and a self-audit list; the Prohibited Behaviors heading is at line 966. The same wrong range is repeated at lines 1067 and 1148, where the text calls the block byte-identical and forbids moving it. A check that the block is unchanged, done by the cited range, compares the wrong text.
- Fix: Cite the heading name only, or correct the three ranges and add a test that pins them.
- Orchestrator check: src/superclaude/agents/rf-qa-qualitative.md:1041, 1067 and 1148 cite lines 766-775 of the same file as the Prohibited Behaviors block; lines 766-775 hold checklist items 4-8 and the start of a self-audit list, and the Prohibited Behaviors heading is at line 966.

### primitives L4. QA agents cite a dedup rule in a skill that does not exist
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/agents/rf-qa.md:83` (docs)
- Evidence:
```markdown
per the operational rule subsection at `~/.claude/skills/task-builder/SKILL.md`
```
- Why: There is no task-builder folder under src/superclaude/skills, so the installed path never exists. The sentence makes that file the source of the rule for combining duplicate synthetic findings within and across cycles, and rf-qa-qualitative.md line 84 repeats it. An orchestrator that tries to read the rule gets a missing file and has only the summary in this bullet.
- Fix: Move the dedup subsection into a file that ships (for example templates/modularization-template-review/synthetic-dnsp-finding.contract) and cite that path in both agents.
- Orchestrator check: src/superclaude/agents/rf-qa.md:83 and rf-qa-qualitative.md:84 cite ~/.claude/skills/task-builder/SKILL.md as the source of the dedup rule; src/superclaude/skills has no task-builder folder and cli/install_retired_data.py:98 lists task-builder among the skills the installer removes.

### primitives L5. socratic-mentor names /sc:socratic commands that do not exist
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/agents/socratic-mentor.md:174` (docs)
- Evidence:
```markdown
explicit_commands: ["/sc:socratic-clean-code", "/sc:socratic-patterns"]
```
- Why: No command file exists for /sc:socratic, /sc:socratic-clean-code or /sc:socratic-patterns, so the activation triggers the agent documents can never fire and a user who types them gets an unknown command. Also: The agent lists /sc:socratic-clean-code and /sc:socratic-patterns as its explicit triggers and, at lines 298-300, chains them and /sc:socratic with other commands. None of the three has a file under src/superclaude/commands, so the stated activation route and the suggested workflows cannot be run.
- Fix: Remove the command names or add the commands.
- Orchestrator check: src/superclaude/agents/socratic-mentor.md:174 and 298-300 name /sc:socratic-clean-code, /sc:socratic-patterns and /sc:socratic; a file search finds no socratic command in src/superclaude/commands and the names appear nowhere else in src/superclaude.

### primitives L6. cleanup promises rollback that the same file calls unverified
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/commands/cleanup.md:43` (docs)
- Evidence:
```markdown
- Safety-first approach with backup and rollback capabilities
```
- Why: Line 104 of the same file says every changed file is listed because the rollback mechanism is unverified. A user who trusts the promise may run a destructive cleanup without committing first.
- Fix: Replace the promise with the real safeguard: commit first and review git diff.
- Orchestrator check: src/superclaude/commands/cleanup.md:43 promises 'backup and rollback capabilities' and line 104 of the same file says artifacts lists every changed file 'because the rollback mechanism is unverified'.

### primitives L7. help and recommend speak of six process levels; the level table has three
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/commands/help.md:3` (docs)
- Evidence:
```markdown
description: "List the SuperClaude commands and skills installed here, show the six process levels, and point to the routing guide"
```
- Why: The level table in HOW-WE-WORK.md and in core/CLAUDE.md has three levels. /sc:help is told to show a six-level table that no longer exists, and /sc:recommend prints a line about a six-level scale.
- Fix: Change six to three in help.md and recommend.md.
- Orchestrator check: src/superclaude/commands/help.md:3, 65, 73 and 103 say six levels and recommend.md:74 says 'six-level scale'; the table between the level-table markers in core/HOW-WE-WORK.md:13-17 (and core/CLAUDE.md:76-80) has three rows. help.md prints the table verbatim, so only the count wording is wrong; the recommend.md line is inside an illustrative example.

### primitives L8. pm.md passes an --agent flag that /sc:implement does not accept
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/commands/pm.md:33` (api-contract)
- Evidence:
```markdown
/sc:implement "user profile" --agent backend
```
- Why: implement.md lists no --agent flag, and the implement skill treats unknown trailing tokens as prompt text, so the flag changes the request text instead of choosing a sub-agent. Line 112 repeats the claim as an override rule.
- Fix: Remove the flag from the example and from the override line.
- Orchestrator check: src/superclaude/commands/pm.md:33 and 112 use '--agent'; commands/implement.md lines 7 and 57-69 list no such flag and line 53 says a non-path remainder is an inline prompt. The skill (sc-implement-protocol/SKILL.md:65) names only four old flags as prompt text, so 'treated as prompt text' for --agent is the likely reading, not a stated rule.

### primitives L9. reflect says mixed legacy and new flags both stop the run and continue it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/commands/reflect.md:126` (api-contract)
- Evidence:
```markdown
Legacy callers do not need to be migrated. Mixing legacy + new flags (e.g., `--type task --analyze --mode post`) is a STOP condition — explicit `--mode` wins and `--type/--analyze/--validate` are reported as ignored in the contract.
```
- Why: One sentence calls the mix a STOP condition and then describes the run continuing with --mode winning. A caller cannot tell which happens. This was not checked against the reflect skill.
- Fix: State one behaviour: stop, or continue with the legacy flags ignored.
- Orchestrator check: src/superclaude/commands/reflect.md:126 calls mixing legacy and new flags 'a STOP condition' and in the same sentence says explicit --mode wins and the legacy flags are reported as ignored in the contract, which describes a run that continues. The reflect skill was only searched, not read, for which behaviour it applies.

### primitives L10. spec-panel gives Whittaker two different review positions
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/commands/spec-panel.md:84` (docs)
- Evidence:
```markdown
- **Review Order**: 11 (after Fowler at 4 and Nygard at 5)
```
- Why: The review sequence later in the same file lists James Whittaker at position 6, not 11. The file also uses a --downstream roadmap flag in step 6b that its Usage block does not list.
- Fix: State one position and add --downstream to Usage or remove it from step 6b.
- Orchestrator check: src/superclaude/commands/spec-panel.md:84 says 'Review Order: 11' while the fixed sequence at line 108 puts James Whittaker sixth and line 113 puts Kelsey Hightower eleventh. The '--downstream roadmap' flag is used at lines 38, 220, 288 and 296 and is missing from the Usage block at lines 22-23.

### primitives L11. spec-panel example uses a /sc:code-to-spec command that does not exist
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/commands/spec-panel.md:431` (docs)
- Evidence:
```markdown
/sc:code-to-spec ./authentication_service --type api --format yaml
```
- Why: There is no code-to-spec command file in src/superclaude/commands, so the documented workflow fails at its first step. The same example is in spec-panel-stoprule.md.
- Fix: Remove the example or replace it with a command that exists.
- Orchestrator check: src/superclaude/commands/spec-panel.md:430-431 and spec-panel-stoprule.md:436-437 use '/sc:code-to-spec'; no code-to-spec file exists in src/superclaude/commands.

### primitives L12. sweep says it writes only the one report but also rewrites and deletes other files
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/commands/sweep.md:72` (docs)
- Evidence:
```markdown
- Change anything in Orca, git or a worktree, or write any file except the one report
```
- Why: Line 14 of the same file says the run adds a JSON pair, rewrites latest.json, copies latest.json.bak and deletes its own reports older than one hour. The boundary line understates what the command changes on disk.
- Fix: List the files the sweep writes and deletes in the boundary line.
- Orchestrator check: src/superclaude/commands/sweep.md:72 says it will not 'write any file except the one report', while line 14 says it adds the report and its JSON pair, rewrites latest.json, copies latest.json.bak and deletes its own reports older than one hour.

### primitives L13. task.md classes commit and push as EXEMPT and runs them at once with no gate
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/commands/task.md:82` (security)
- Evidence:
```markdown
- Keywords: explain, search, commit, push, plan, discuss, brainstorm, what, how, why
```
- Why: EXEMPT is defined at line 101 as execute immediately with no Skill call and no verification, and it is described there as a read-only operation, yet commit and push are in its keyword list. Line 175 confirms these are real operations, refused only under --unattended. In an attended run /sc:task with the word push performs an outward action with no approval step, against the routing guide's rule to never push without approval.
- Fix: Remove commit and push from the EXEMPT keywords, or add an explicit rule that a commit or push always needs the person's go whatever the tier.
- Orchestrator check: src/superclaude/commands/task.md:82 lists commit and push as EXEMPT keywords, line 101 calls EXEMPT 'the read-only operation' with no Skill call, and line 175 refuses them only under --unattended (skills/sc-task-protocol/SKILL.md:61 and 124 agree). Lowered from medium and not a security hole: the person who types /sc:task with 'push' is the one asking for the push, so 'no approval' overstates it; what is true is that the tier text mislabels a push as read-only and adds no check.

### primitives L14. Business panel examples use flags and bare commands the command does not define
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md:169` (docs)
- Evidence:
```markdown
/sc:business-panel @doc.pdf --christensen-focus "disruption-potential"
```
- Why: The examples pass --christensen-focus, --porter-focus, --interaction, --symbols, --depth, --quick, --experts-max, --comprehensive and --budget; none of these appears in src/superclaude/commands/business-panel.md, whose flags are --experts, --focus, --mode, --all-experts, --questions, --structured, --synthesis-only, --verbose, --output and the unattended pair. Lines 73 and 81 also call /analyze and /design with a --business-panel flag that neither command has. A person or agent copying an example passes options that are silently ignored.
- Fix: Delete the Advanced Usage examples that use undefined flags, and write the integration examples with /sc:analyze and /sc:design and no --business-panel flag.
- Orchestrator check: src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md:169-199 uses --christensen-focus, --porter-focus, --interaction, --symbols, --depth, --quick, --experts-max, --comprehensive and --budget, and lines 73 and 81 use /analyze and /design with --business-panel; none of these flags appears in commands/business-panel.md, and commands/analyze.md and design.md never mention business-panel. That the extra options are 'silently ignored' was not tested.

### primitives L15. Routing guide says eight owner standing orders; the worker contract lists nine
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/core/HOW-WE-WORK.md:431` (docs)
- Evidence:
```markdown
- **Outward actions stay with the coordinator.** Every push, PR, merge, comment, install and paid run is done by the coordinator, on `IronbellyOrg/IronClaude` only, never on the SuperClaude upstream. The one exception is the governed Full Submit agent's own scoped commit, push and pull request (A5 in `~/.claude/WORKER-CONTRACT.md`, or a `/sc:pr-submit` run after the coordinator's O2 instruction; never a merge): the coordinator cannot reuse that go for its own push or merge, which need the person's go or an owner standing order. PRs go through `/sc:pr-submit --monitor 3` as section 4 says. The coordinator commits, pushes and opens the pull request for a guarded worker only under standing order O3. The eight owner orders live under `Owner standing orders` in `~/.claude/WORKER-CONTRACT.md`.
```
- Why: WORKER-CONTRACT.md lists orders O1 to O9, and closeout.md cites O9. A coordinator that trusts the count of eight may treat O9 as not an order.
- Fix: Say nine, or drop the count.
- Orchestrator check: src/superclaude/core/HOW-WE-WORK.md:431 says 'The eight owner orders'; core/WORKER-CONTRACT.md:336-344 lists nine, O1 to O9, and commands/closeout.md:77 cites O9. The claim that a coordinator would then ignore O9 is a guess; the wrong count is real.

### primitives L16. RULES.md recommends the retired MultiEdit tool and an MCP server the core table does not list
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/core/RULES.md:196` (docs)
- Evidence:
```markdown
- **Batch Operations**: Use MultiEdit over multiple Edits, batch Read calls, group operations
```
- Why: MultiEdit is no longer a Claude Code tool, so the rule cannot be followed; cleanup.md, spec-panel.md and business-panel.md name it too. Line 195 recommends morphllm for bulk edits, a server that the MCP table in core/CLAUDE.md does not list.
- Fix: Replace MultiEdit with Edit and drop or qualify the morphllm advice.
- Orchestrator check: src/superclaude/core/RULES.md:196 and 201 recommend MultiEdit, as do commands/cleanup.md:54, spec-panel.md:225 and business-panel.md:88; RULES.md:195 recommends morphllm, which core/CLAUDE.md never mentions. That MultiEdit is no longer a Claude Code tool is a fact about the outside tool, not something the repository shows.

### primitives L17. RULES.md sends reports to claudedocs/, against the output-path rule in CLAUDE.md
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/core/RULES.md:209` (docs)
- Evidence:
```markdown
- **Claude-Specific Documentation**: Put reports, analyses, summaries in `claudedocs/` directory
```
- Why: core/CLAUDE.md rule 5 says files go next to their source or to the command's --output directory. Both files are installed and both are named as binding, so an agent gets two different places for the same report.
- Fix: Remove the claudedocs rule or make it agree with rule 5.
- Orchestrator check: src/superclaude/core/RULES.md:209 and 218 send reports to 'claudedocs/', while core/CLAUDE.md:38 (rule 5) says files go next to their source or to the command's --output directory; core/CLAUDE.md:67 names RULES.md as the full behavioural rules.

### primitives L18. Never-as-worker list omits /sc:release-pipeline
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/core/WORKER-CONTRACT.md:24` (api-contract)
- Evidence:
```markdown
- **Never-as-worker list**: `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:iteration-clickup`, `/sc:iteration-plan`, `/sc:pm`, `/sc:post-release`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers. These are never dispatched as workers and get no `--unattended` mode. The list changes only when the coordinator-only command set or D3 changes, never per phase. If D3 adds a worker route for pr-submit, D3 also states how that route passes the brief guard. The one exception is a governed work agent at level `full-submit`, which runs `/sc:pr-submit --monitor 3` in its own session under the Full Submit go; every other worker still never runs it, and the coordinator runs it only under standing order O3. A governed work agent that finished /sc:implement and that the coordinator told to run it under standing order O2 is the same kind of exception; the coordinator never runs it as a worker.
```
- Why: release-pipeline.md says to reject any worker invocation and the routing guide says it never runs as a worker, but the contract's list, which the dispatch guard is written from, does not name it. The refusal then depends only on the command's own text.
- Fix: Add /sc:release-pipeline to the list.
- Orchestrator check: src/superclaude/core/WORKER-CONTRACT.md:24 lists sixteen commands and does not name /sc:release-pipeline (the name appears nowhere in that file), while commands/release-pipeline.md:21 rejects any worker invocation and core/HOW-WE-WORK.md:237 says never as a worker. The statement that the dispatch guard is written from this list was not checked.

### primitives L19. Worker contract tells the coordinator to build the worker brief with a Python module that no command exposes
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/core/WORKER-CONTRACT.md:471` (api-contract)
- Evidence:
```markdown
Build the brief with `superclaude.cli.issue_pipeline.brief` (`build` with `level` and the nonce; the `launch` row)
```
- Why: Step H8 (and the Status to command duty at line 459) names a Python module as the way to build the brief. The issue-pipeline command group registers 20 verbs and none of them builds a brief, brief.py has no command entry point, and no skill names the module. The contract is installed to ~/.claude and read in other projects, where the repository rule says package behaviour must be reached through the superclaude command, so the coordinator has to improvise an import or write the brief by hand, and a hand-written brief can miss the guard, nonce or level rows the start depends on.
- Fix: Add an issue-pipeline verb that prints the brief (for example brief-build with --level and --nonce) and name that verb in both places.
- Orchestrator check: src/superclaude/core/WORKER-CONTRACT.md:459 and 471 name the Python module superclaude.cli.issue_pipeline.brief; src/superclaude/cli/issue_pipeline/cli.py registers 19 issue-pipeline verbs plus one route-floor check and none builds a brief, and brief.py has only functions (build at line 139), no command entry point. Lowered and corrected: skills/sc-issue-protocol/refs/claim.md:162 does name brief.build, so 'no skill names the module' is wrong, and the module can still be imported where the package is installed; the hand-written-brief harm is a guess.

### primitives L20. Worker contract's fixed stop line names workflow flags and a stop word that appear nowhere else
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/core/WORKER-CONTRACT.md:491` (docs)
- Evidence:
```markdown
why=replan_failed: /sc:workflow --plan --remaining failed; no worker started
```
- Why: The coordinator writes this line word for word in its run note and sends it to the person. A search of src/superclaude/commands and src/superclaude/skills finds no --remaining flag and no replan_failed word, and commands/workflow.md declares no --plan flag. The person reading the stop line is told a command failed that cannot be typed, and the instruction the coordinator actually sends (same line) is a plain /sc:workflow run for the unmet criteria.
- Fix: Reword the stop line to name what ran (the worker's /sc:workflow run for the remaining criteria failed or was blocked).
- Orchestrator check: src/superclaude/core/WORKER-CONTRACT.md:491 fixes the stop line 'why=replan_failed: /sc:workflow --plan --remaining failed'; commands/workflow.md:41-47 declares --strategy, --depth, --handoff, --remediate, --revise with --review, --unattended and --report-dir only, and --remaining and replan_failed appear nowhere else under src/superclaude. The instruction actually sent on the same line is a plain /sc:workflow run.

### primitives L21. Research examples use strategy names the command does not accept
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/examples/deep_research_workflows.md:12` (docs)
- Evidence:
```markdown
/sc:research "Latest TensorFlow 3.0 features" --strategy planning-only --depth standard
```
- Why: src/superclaude/commands/research.md line 25 defines the option as `--strategy planning|intent|unified`. The examples at lines 12 and 42 pass `planning-only` and `intent-planning`, which are not in that list (the configuration file uses `planning_only` and `intent_planning` as internal names, with underscores). A user who copies the example passes a value the command does not document.
- Fix: Change the examples to `--strategy planning` and `--strategy intent`.
- Orchestrator check: examples/deep_research_workflows.md:12 and 42 pass '--strategy planning-only' and '--strategy intent-planning'; commands/research.md:25 defines only 'planning|intent|unified', and core/RESEARCH_CONFIG.md:18-19 uses planning_only and intent_planning with underscores as internal names. Lowered to low: a wrong value in an example file, with no code that parses the option.

### primitives L22. Research examples use eight options that the research command does not define
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/examples/deep_research_workflows.md:83` (docs)
- Evidence:
```markdown
/sc:research "Build AI startup competitive analysis" --strategy unified --hops 5
```
- Why: The examples pass `--hops` (lines 83, 376), `--memory enabled` (129), `--confidence` (170), `--scrape` and `--screenshots` (212, 252, 293, 334), `--interactive` (252, 334), `--auth` (293) and `--parallel` (376). The command's usage line (src/superclaude/commands/research.md lines 25-26) lists only `--depth`, `--strategy`, `--unattended` and `--report-dir`, and a search of src/superclaude for these option names finds them for /sc:research only in this examples file. The command also says an explicit `--strategy unified` is refused in some runs (line 124). Readers are shown nine commands that rely on options with no defined behaviour.
- Fix: Rewrite the example commands with the options research.md defines, or remove the examples that depend on undefined options.
- Orchestrator check: examples/deep_research_workflows.md uses --hops (83, 376), --memory (129), --confidence (170), --scrape (212, 252, 293, 334), --screenshots (212, 252, 334), --interactive (252, 334), --auth (293) and --parallel (376); commands/research.md:25-26 lists only --depth, --strategy, --unattended and --report-dir, and a search of src/superclaude finds --hops, --scrape, --screenshots, --memory, --confidence and --auth only in this file. Two details are overstated: eight commands are affected, not nine, and line 293 has no --screenshots; the refusal of '--strategy unified' at research.md:124 applies to unattended runs only.

