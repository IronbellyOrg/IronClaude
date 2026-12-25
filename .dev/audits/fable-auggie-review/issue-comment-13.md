**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 13 of 17. The auggie pass did not run.**

### primitives L23. Release spec template's list of spec types disagrees with itself, with its copy, and with the command that fills it
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/examples/release-spec-template.md:27` (api-contract)
- Evidence:
```markdown
spec_type: {{SC_PLACEHOLDER:new_feature_or_refactoring_or_portification_or_migration_or_infrastructure_or_security_or_performance_or_docs}}
```
- Why: Line 27 allows eight types, but line 5 says only four are supported and lines 9-12 give section guidance for only those four, so a migration, security, performance or docs spec has no rule for which conditional sections to keep. The second copy of this template (src/superclaude/templates/documents/release-spec-template.md line 26) allows only four. The command that fills the template, src/superclaude/commands/spec-panel.md line 296, sets `spec_type: "product-requirements"`, a value in neither list.
- Fix: Define the allowed spec types once, add conditional-section guidance for every type, and make spec-panel use a listed value.
- Orchestrator check: examples/release-spec-template.md:27 allows eight spec types while line 5 says four are supported and lines 9-12 give section guidance for those four only; templates/documents/release-spec-template.md:26 allows four; commands/spec-panel.md:296 sets spec_type to 'product-requirements', which is in neither list. Lowered from medium: a search of the Python code finds nothing that reads spec_type, so the effect is unclear guidance for an agent, not a failing check.

### primitives L24. The header fields spec-panel reads from a design document exist only in the copy that is not installed
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/examples/tdd_template.md:70` (api-contract)
- Evidence:
```markdown
- `feature_id`, `spec_type`, `target_release`: Consumed by sc:spec-panel `--downstream roadmap` (Step 6b) when generating scoped release specs.
```
- Why: The examples copy has `feature_id`, `spec_type`, `target_release` and `quality_scores` in its header (lines 15-26), and src/superclaude/commands/spec-panel.md line 288 builds the scoped release spec from `target_release` in the design document's header. The other copy, src/superclaude/templates/documents/tdd_template.md, is the one installed to ~/.claude/templates/ and has none of these fields (a search for them at the start of a line finds 0). A design document written from the installed template gives spec-panel nothing to read for these fields. The two copies also disagree on which sections a small document needs (line 89 here says 21 and 22; line 64 of the installed copy says 20 and 22).
- Fix: Keep one design document template, with the pipeline fields, and install that one.
- Orchestrator check: examples/tdd_template.md:15-21 has feature_id, spec_type, target_release and quality_scores; templates/documents/tdd_template.md (the folder install_templates.py installs) has none of them at the start of a line, and spec-panel.md:288 fills the release spec from the design document's header. Small-document sections differ (examples line 89: 21, 22; installed line 64: 20, 22). Lowered and narrowed: spec-panel.md:23 and 37 accept '--target-release' and otherwise ask the question, so a missing header field does not leave the command without a value.

### primitives L25. Example design document template links to two sibling files that are not in its folder
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/examples/tdd_template.md:1344` (docs)
- Evidence:
```markdown
> - [prd_template.md](prd_template.md) — Product requirements template (defines *what* to build)
```
- Why: The links at lines 1344 and 1345 are relative to the file's own folder, but src/superclaude/examples/ holds only deep_research_workflows.md, release-spec-template.md and tdd_template.md. prd_template.md and technical_reference_template.md live in src/superclaude/templates/documents/, so both links are broken in this copy.
- Fix: Point the links at the templates/documents copies, or remove this duplicate.
- Orchestrator check: examples/tdd_template.md:1344-1345 link to 'prd_template.md' and 'technical_reference_template.md' as siblings, but src/superclaude/examples/ holds only deep_research_workflows.md, release-spec-template.md, tdd_template.md and __init__.py; both targets are in templates/documents/.

### primitives L26. Review-loop rule says the cap is 2 fix cycles in one sentence and 3 in the next
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/output-styles/pragmatic.md:356` (docs)
- Evidence:
```markdown
and then runs one final review outside the cap of 2 fix cycles
```
- Why: Line 357 of the same file says a review loop runs at most 3 fix cycles (4 reviews). The worker contract says the cap was changed to 3 fix cycles (src/superclaude/core/WORKER-CONTRACT.md line 343, changed 2026-12-16), and the workflow skill says the Medium pass sits outside the cap of 3 fix cycles (skills/sc-workflow-protocol/refs/remediation.md line 73). The stale 2 is in the session-wide output style and is copied into ten other files, so a reviewer can stop one cycle early or argue either number.
- Fix: Change 2 to 3 in this sentence and in each copy (rf-qa.md:109, rf-qa-qualitative.md:109, reflect-reviewer.md:120, the four QA prompts under rules/prompts, and the three templates).
- Orchestrator check: src/superclaude/output-styles/pragmatic.md:356 says 'outside the cap of 2 fix cycles' and line 357 says 'at most 3 fix cycles (4 reviews)'; core/WORKER-CONTRACT.md:343 and skills/sc-workflow-protocol/refs/remediation.md:73 say 3, and the same stale 2 is in the ten other files named. Lowered to low: the stale number sits in a side clause about the Medium pass and the very next bullet states the real cap as 3, so stopping a cycle early because of it is unlikely.

### primitives L27. Directory map rule describes a layout, commands, hooks and scripts that the product does not have
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:57` (docs)
- Evidence:
```markdown
and is auto-loaded into LLM context via session hooks
```
- Why: The file lists .claude/commands/rf/ with four commands, two hooks (ibtask_prompt.py, load-context2.py), a .claude/scripts/ folder with 13 scripts, .claude/docs/guides/ and .claude/tests/; none of these exist in the repository or are created by an installer, and the file is not auto-loaded (the installer excludes it). ib_agent_core.md line 977 calls this file the authoritative reference for script and template paths, so an agent looking for a path gets one that is not there.
- Fix: Rewrite the map from the installed layout (~/.claude/commands/sc, skills, agents, rules, templates) or remove the file and the pointer to it.
- Orchestrator check: src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:57 says the file is auto-loaded by session hooks, lines 90-94 list commands/rf with four commands, lines 104-106 list ibtask_prompt.py and load-context2.py, and lines 166 onward list a scripts folder; none of these exist in the checkout and the installer excludes rules from auto-loading (cli/install_user_setup.py:198). ib_agent_core.md:977-979 calls the file the authoritative reference. The count of 13 scripts was not checked.

### primitives L28. Core rule forbids background runs and time limits that the worker contract requires
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/rules/core/ib_agent_core.md:195` (docs)
- Evidence:
```markdown
2. **NEVER use `run_in_background: true`** unless EXPLICITLY requested
```
- Why: The worker contract (WC-10, WORKER-CONTRACT.md line 49) says a Bash call that starts a long job makes the job the background task with run_in_background true, and that no single Bash wait may exceed 4 minutes. This rule says never to run in the background and to let one call run for hours, and at line 255 claims a 4-hour Bash timeout is set in .claude/settings.json; the shipped settings defaults (src/superclaude/cli/user_settings_defaults.json) hold no BASH_DEFAULT_TIMEOUT_MS key. A worker that reads both files gets opposite orders for the same long job.
- Fix: Remove the timeout and background section together with the script it protects, or scope it in words to that script only and correct the settings claim.
- Orchestrator check: src/superclaude/rules/core/ib_agent_core.md:189-198 forbids timeouts and run_in_background and lines 255-258 and 957-964 claim a 4-hour Bash timeout in settings; neither .claude/settings.json nor src/superclaude/cli/user_settings_defaults.json holds BASH_DEFAULT_TIMEOUT_MS, and core/WORKER-CONTRACT.md:49 requires run_in_background true and waits of at most 4 minutes. Note: the ban sits under the heading for the missing workflow script, so the clash is narrower than a general order.

### primitives L29. Core rule cites an Incremental Writing rule in CLAUDE.md that is not in that file
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/rules/core/ib_agent_core.md:424` (docs)
- Evidence:
```markdown
CLAUDE.md's Incremental Writing rule has since been updated to name this same exception explicitly, so both files now agree.
```
- Why: The installed src/superclaude/core/CLAUDE.md has no rule or section with that name and never mentions stub-first reports, and neither does the repository's own CLAUDE.md. The paragraph says the two files agree, but the second half of the agreement does not exist, so the stated precedence between stub-first reports and header-then-append writing rests on a missing text.
- Fix: Point to the text that holds the rule today (the General artifact rules of the pragmatic output style, pragmatic.md lines 317-319) or drop the sentence.
- Orchestrator check: src/superclaude/rules/core/ib_agent_core.md:424 cites CLAUDE.md's Incremental Writing rule and says it was updated to match; a search for 'Incremental Writing' and for stub-first wording in the repository CLAUDE.md and in src/superclaude/core/*.md finds no such rule (the only 'incremental' hit is RULES.md:177 about commits).

### primitives L30. Quality gates rule defines a gate for a command that does not exist
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/rules/core/quality_gates.md:119` (docs)
- Evidence:
```markdown
### Anti-Sycophancy Opinion Analysis Outputs (/rf:opinion command)
```
- Why: No opinion command exists under src/superclaude/commands and there is no rf command group; the only other mention is the directory map in DIRECTORY_STRUCTURE.md line 93, which describes files that are not shipped. The gate table can never apply.
- Fix: Delete the section, or rename it to the command that produces this output today if one exists.
- Orchestrator check: src/superclaude/rules/core/quality_gates.md:119 and 132 define a gate for /rf:opinion; src/superclaude/commands has no opinion file and no rf group, and the only other mention is the directory map at rules/core/DIRECTORY_STRUCTURE.md:93.

### primitives L31. Agent library points to a task builder command that another rule says was removed
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/rules/prompts/agent_library.md:288` (docs)
- Evidence:
```markdown
- **Task Creation**: See `.claude/commands/rf/taskbuilder.md` for interactive task creation with agent selection
```
- Why: No rf command folder and no taskbuilder file exists in the repository, and ib_agent_core.md line 460 says the interactive builders were removed in 6.1.0. The same dead command is still given as the first step in context_embedding.md line 140 and as the quick start in DIRECTORY_STRUCTURE.md line 222. A reader sent to it finds nothing.
- Fix: Replace each mention with /sc:workflow followed by /sc:implement, as ib_agent_core.md line 460 already does.
- Orchestrator check: src/superclaude/rules/prompts/agent_library.md:34 and 288 point to .claude/commands/rf/taskbuilder.md, rules/contextual/context_embedding.md:140 and rules/core/DIRECTORY_STRUCTURE.md:222 name /rf:taskbuilder; no such file exists in the checkout and ib_agent_core.md:460 says the builders were removed in 6.1.0.

### primitives L32. Invariant probe table schema lists five categories while the probe emits six
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:1310` (docs)
- Evidence:
```markdown
format: "One of: state_variables, guard_conditions, count_divergence, collection_boundaries, interaction_effects"
```
- Why: The fault-finder prompt and its output format (lines 1265 and 1282) include a sixth category, sufficiency_challenge. The table schema used to assemble invariant-probe.md still allows only the first five, so a sufficiency finding is invalid under the assembly rules that validate each row.
- Fix: Add sufficiency_challenge to the Category format at line 1310.
- Orchestrator check: SKILL.md:1265 and 1282 list six categories including sufficiency_challenge; the table schema at 1310 lists five. Overstated in one point: the assembly steps at 1326-1332 validate field presence, Status and Severity only, not the Category value, so a sufficiency row is not actually rejected; it is a stale schema line.

### primitives L33. Pipeline artifact routing looks for variants where Mode A and Mode B never write them
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:2609` (correctness)
- Evidence:
```markdown
path_pattern: "<pipeline_output>/<phase_id>/variant-*.md"
```
- Why: A phase is run as a normal Mode A or Mode B call with the phase folder as its output, and those modes write variants to <output>/adversarial/variant-N-<model>-<persona>.md (lines 77 and 376) and a merged file whose name is not fixed (line 374). Routing globs <phase_id>/variant-*.md and reads <phase_id>/merged-output.md, one level above where the files are. A compare phase that follows a generate phase then finds zero variants and hits its own STOP 'requires >= 2 variant inputs, found 0'.
- Fix: Make the routing patterns match the real layout (<phase_id>/adversarial/variant-*.md) and fix the merged output file name in one place.
- Orchestrator check: Mode A and B write variants to <output>/adversarial/variant-N-... (SKILL.md:61, 77, 374-376, 622-636) with an unnamed merged file, while routing reads <phase_id>/variant-*.md and <phase_id>/merged-output.md (2604-2619) and the executor says it runs Mode A/B with the phase folder as output (2584). The contradiction is real, but the pipeline section shows its own flat layout at 2564-2577 that matches the routing, so the 'finds 0 variants and stops' outcome only follows if the agent uses the Mode A/B layout; lowered for that reason.

### primitives L34. Blind mode replaces every model-name word in artifact text, which rewrites real content
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:2801` (correctness)
- Evidence:
```markdown
patterns: ["opus", "haiku", "sonnet", "claude", "gpt", "gemini"]
```
- Why: The rule is case-insensitive, applies to prose text, and the acceptance test demands zero matches in the merged output. A document whose subject is one of these products (for example a spec about Claude Code, or a model comparison) has those words replaced with variant-N, so the merged output no longer says what the source said.
- Fix: Limit stripping to attribution lines, metadata headers and file names, and leave body prose alone.
- Orchestrator check: SKILL.md:2800-2810 replaces opus, haiku, sonnet, claude, gpt, gemini case-insensitively, with 'Model name references in prose text' as a scan target, and the test at 2827-2829 wants zero matches in the merged output. The originals are kept (2818-2821) and only the copies given to compare phases are changed, but the merged result is built from those copies, so real subject-matter mentions are rewritten.

### primitives L35. Skill relies on --force and --resume flags that the command does not define
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:40` (api-contract)
- Evidence:
```markdown
- `--depth deep` requested but the diff exceeds 5000 lines without `--force` (too large to be useful)
```
- Why: The command file src/superclaude/commands/auggie-review.md lists no --force and no --resume flag (its argument hint at line 8 and its option table have neither; a search for 'force' and 'resume' finds nothing). The skill tells the user to rerun with --force (line 400), and the remediation ref tells them to re-invoke with --resume <output_dir> (remediation-handoff.md line 153) and returns a remediation_status field that the output contract does not have (line 113).
- Fix: Add the two flags to the command file, or remove them from the skill and the ref; add remediation_status to the output contract or drop it.
- Orchestrator check: A case-insensitive search of src/superclaude/commands/auggie-review.md for 'force' and 'resume' finds nothing (argument hint at line 8 has neither), while SKILL.md:40, 140, 383 and 400 rely on --force and refs/remediation-handoff.md:153 on --resume <output_dir>. remediation-handoff.md:113 returns remediation_status, which is not in the output contract table at SKILL.md:53-62.

### primitives L36. Chunking thresholds overlap and the 5000-line stop is stated two different ways
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:138` (correctness)
- Evidence:
```markdown
- ≤ 1500 diff lines OR ≤ 15 files: single Auggie invocation
```
- Why: Because the rows use OR, a 4000-line diff in 10 files matches both 'single invocation' and 'chunk by directory', and a 1000-line diff across 40 files matches the first row although the warning list calls more than 30 files too many. The STOP list at line 40 stops an over-5000-line diff only for --depth deep, while line 140 and line 383 stop it at every depth.
- Fix: Write the rows as exclusive ranges (AND for the first row) and state the 5000-line rule once.
- Orchestrator check: SKILL.md:138-139 join the line and file limits with OR, so a 4000-line, 10-file diff matches both the single-call row and the chunk-by-directory row. Line 40 stops an over-5000-line diff only for --depth deep, while 140, 383 and 400 stop it with no depth condition.

### primitives L37. Skill and severity rubric disagree on which findings get inline pull request comments
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:330` (docs)
- Evidence:
```markdown
- Inline comments for each Critical and High finding (in `--depth deep` mode also for Medium):
```
- Why: The skill posts inline comments for Critical and High at every depth and adds Medium in deep mode. The rubric it loads in Wave 3 says High findings get inline comments only in deep mode and only a summary listing at standard depth, and gives Medium none (severity-rubric.md line 35). The number of comments posted on a real pull request depends on which file the agent follows.
- Fix: Keep the inline-comment rule in one file and delete it from the other.
- Orchestrator check: sc-auggie-review-protocol/SKILL.md:330 posts inline comments for Critical and High at every depth and for Medium in deep mode (371 and commands/auggie-review.md:51 also say Critical and High). refs/severity-rubric.md:35 says High gets inline comments only in deep mode and the summary listing only at standard depth, and gives Medium no inline rule; line 22 covers Critical.

### primitives L38. Enrichment token cap is 30000 in the skill and 3000 in its ref
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:201` (docs)
- Evidence:
```markdown
3. **Token budget for enrichment**: ~30000 tokens total cap. Priority order if exceeded: codebase > research-light > research-deep. Truncate by priority.
```
- Why: The skill sets a total cap of about 30000 tokens and a 5000 to 8000 token summary in the seed brief. The ref loaded in the same wave sets the combined summary cap to 3000 tokens (handoff-routing.md line 77). The agent gets two different limits for the same text.
- Fix: State the cap once and remove the other number.
- Orchestrator check: sc-brainstorm-protocol/SKILL.md:201 caps enrichment at about 30000 tokens and line 203 puts a 5000-8000 token summary into seed-brief.md; refs/handoff-routing.md:77 caps the combined summary in seed-brief.md at 3000 tokens. The direct clash is 5000-8000 against 3000 for the same summary; 30000 is a cap on a different quantity (all enrichment), so the title's 30000-vs-3000 pairing is loose.

### primitives L39. Persona availability check looks for agent files that do not exist for any default persona
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md:27` (correctness)
- Evidence:
```markdown
**Persona availability**: Verify each selected persona has a corresponding agent file at `.claude/agents/<persona>.md` (project) or `~/.claude/agents/<persona>.md` (installed); either satisfies (or known persona alias). If a persona is unknown, substitute the next from the priority list and emit INFO log.
```
- Why: The persona names in the matrix are architect, refactorer, qa, backend, frontend, analyzer, devops, performance, scribe and mentor. src/superclaude/agents has no file with any of those names (the files are backend-architect.md, refactoring-expert.md, quality-engineer.md and so on). Taken as written, every persona is 'unknown' and the substitution loop has nothing to substitute; only the undefined phrase 'known persona alias' saves the run.
- Fix: Drop the agent-file check or define the alias list (persona name to agent file) next to it.
- Orchestrator check: refs/agent-spec-builder.md:27 requires an agent file named <persona>.md, and the personas at lines 11-16 are architect, refactorer, qa, backend, frontend, analyzer, devops, performance, scribe, mentor. The glob of src/superclaude/agents/*.md has none of those names (it has backend-architect.md, refactoring-expert.md, quality-engineer.md and so on), and 'known persona alias' is not defined in the file.

### primitives L40. Scope count uses a shell default that never applies, so it counts the wrong path
- Severity: **low** (reviewer grade low; claude-only, verifier uncertain)
- File: `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:47` (correctness)
- Evidence:
```markdown
- Files in scope: !`find ${0:-.} -type f -not -path '*/.git/*' -not -path '*/node_modules/*' | wc -l`
```
- Why: In a shell, $0 is always set (it is the shell's own name), so ${0:-.} never falls back to '.'; find is then run on a path such as 'bash' and reports an error and a count of 0. If the first argument is substituted instead, an invocation like '/sc:cleanup-audit --pass all' (one of the skill's own examples) hands '--pass' to find as the path. The 'Files in scope' and 'File types' lines shown to the agent are wrong in both cases.
- Fix: Compute the scope count in the Discover step from the parsed target path, or call repo-inventory.sh, instead of the inline find.
- Orchestrator check: sc-cleanup-audit-protocol/SKILL.md:47-48 do use ${0:-.} inside the inline shell lines, and in a plain shell $0 is always set, so the default would never apply. What the repository cannot tell me is how Claude Code rewrites ${0:-.} before the shell sees it (it has an argument shorthand written $0) and what $0 is in the shell it starts, so I cannot establish which wrong or right path find receives.

### primitives L41. Pass summary template has no row for REVIEW, the main Pass 1 category
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-cleanup-audit-protocol/templates/pass-summary.md:14` (docs)
- Evidence:
```markdown
| DELETE | N | % |
```
- Why: Pass 1 classifies every file as DELETE, REVIEW or KEEP (rules/pass1-surface-scan.md lines 31 to 33). The aggregate table of the one pass-summary template has rows for DELETE, CONSOLIDATE, MOVE, FLAG, KEEP and BROKEN REF only, so the REVIEW count of a Pass 1 summary has no place and the rows cannot add up to the total.
- Fix: Add a REVIEW row (or a per-pass category list) to the template.
- Orchestrator check: sc-cleanup-audit-protocol/templates/pass-summary.md:12-20 has rows DELETE, CONSOLIDATE, MOVE, FLAG, KEEP, BROKEN REF and a Total, with no REVIEW row. rules/pass1-surface-scan.md:31-33 classifies every Pass 1 file as DELETE, REVIEW or KEEP, and SKILL.md:114 says the same.

### primitives L42. Crash recovery hard-codes one user's folder layout for the fleet sweep and its tool permission
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-crash-recovery/SKILL.md:25` (correctness)
- Evidence:
```markdown
- `--all` — sweep every project under `~/workspace/`. Default is current cwd only.
```
- Why: The sweep root is fixed to ~/workspace (lines 25, 36 and 53), and the frontmatter pre-approves scripts under ~/workspace/IronClaude/.claude/skills (line 4). On a machine that keeps projects elsewhere (this one uses ~/workspaces), --all stops with 'zero project directories' or sweeps nothing. Step 2 also names the scan script by the relative path scripts/bootstrap_scan.sh, which does not resolve from the project directory the skill runs in.
- Fix: Take the sweep root from an argument or an environment variable, drop the machine-specific permission entry, and name the script by its installed path with the project copy second.
- Orchestrator check: sc-crash-recovery/SKILL.md:25, 36 and 53 fix the --all sweep root to ~/workspace, line 4 pre-approves scripts under ~/workspace/IronClaude/.claude/skills/sc-crash-recovery/scripts, and line 60 names the scan script by the relative path scripts/bootstrap_scan.sh. This checkout lives under ~/workspaces, so the fixed root does not match this machine; the zero-directories STOP at line 36 is what the skill itself says happens.

### primitives L43. The project manager skill tells the agent to load an MCP server named magic that the installer does not know
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-pm-protocol/SKILL.md:98` (docs)
- Evidence:
```markdown
- Design: [magic] → Architecture planning
```
- Why: src/superclaude/cli/install_mcp.py lists the servers airis-mcp-gateway, context7, playwright, morphllm-fast-apply, tavily, auggie, codegraph and litellm; there is no magic server. Lines 88 to 100 also describe loading and unloading tools per phase through a gateway, which no tool in the skill's allowed-tools can do, so the Design and Implementation phases name a capability that is never available.
- Fix: Remove magic and the load and unload steps, or replace the section with the servers the installer really offers.
- Orchestrator check: src/superclaude/skills/sc-pm-protocol/SKILL.md:98-99 name a 'magic' server; a case-insensitive search of src/superclaude/cli/install_mcp.py finds no 'magic' and its server table (from line 43) holds context7, playwright, morphllm-fast-apply, tavily, auggie, codegraph and litellm. The load and unload steps at :88-93 have no matching tool in the allowed-tools line at :4.

### primitives L44. A pr-submit ref cites line numbers in the troubleshoot skill that now point at unrelated text
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-pr-submit-protocol/refs/troubleshoot-dispatch.md:55` (docs)
- Evidence:
```markdown
`sc-troubleshoot-protocol/SKILL.md:445-448`, `refs/remediation-handoff.md:78-92`). Therefore
```
- Why: The citation is offered as proof that troubleshoot never applies edits itself. Lines 445 to 448 of the troubleshoot skill are now rows of an error table about failed agents and failed MCP calls, and lines 78 to 92 of its remediation-handoff ref are a document template. The second path is also written as if the file belonged to pr-submit, which has no refs/remediation-handoff.md. An agent that follows the citation to check the rule finds nothing that supports it.
- Fix: Cite the section by name (Wave 6, Phase C, and the Will Not Do list) with the full skill path, and remove the line numbers.
- Orchestrator check: src/superclaude/skills/sc-pr-submit-protocol/refs/troubleshoot-dispatch.md:55 cites sc-troubleshoot-protocol/SKILL.md:445-448, which are rows of a failure table about failed agents and MCP calls, and refs/remediation-handoff.md:78-92, which is the body of a source-file template; pr-submit has no refs/remediation-handoff.md. The rule itself does exist in troubleshoot at SKILL.md:641 and remediation-handoff.md:101, so only the line numbers are stale.

### primitives L45. The recommend skill says the routing guide has six levels, but the guide has three
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-recommend/SKILL.md:52` (docs)
- Evidence:
```markdown
- **Level table:** the text between `<!-- level-table:v1 -->` and `<!-- /level-table -->` (the six levels and the hard limit).
```
- Why: The marked level table in src/superclaude/core/HOW-WE-WORK.md (lines 11 to 25) has three rows: ask a question, small direct change, checked plan. The output template at line 229 of the skill also tells the agent to write that a row is not on the six-level scale, so the printed recommendation names levels that do not exist.
- Fix: Say three levels in both places, or drop the count so the text cannot drift from the guide again.
- Orchestrator check: src/superclaude/skills/sc-recommend/SKILL.md:52 says 'the six levels' and :229 says 'six-level scale'; the marked block in src/superclaude/core/HOW-WE-WORK.md:11-25 has exactly three level rows.

### primitives L46. The recommend skill reads Python package source through a src/superclaude path instead of the CLI
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-recommend/SKILL.md:76` (layering)
- Evidence:
```markdown
1. **Classify (ONE Haiku subagent).** Spawn exactly **one** `model: haiku` subagent via the Agent tool. Read `src/superclaude/cli/recommend/prompts.py` under the repository root (`git rev-parse --show-toplevel`) and use the text of the string assigned to `CLASSIFIER_PROMPT` (without the quote marks) as the subagent prompt. Pass the verbatim user request. It returns `{classification_key, native_likely, confidence_top2_delta}` — nothing else. Do not classify in the parent.
```
- Why: The repository rule for installed primitives says package code under src/superclaude/cli/ is not installed and that a primitive must reach package behaviour through the superclaude CLI. This step, and the cold-path step at line 321, have the agent open prompts.py and pull a string constant out of it by hand. The skill limits it to an IronClaude checkout (line 72), so nothing breaks elsewhere, but the cache path can never work for an installed user and a rename of the constant breaks the skill with no test to notice.
- Fix: Add a CLI subcommand that prints the two prompts (for example superclaude recommend prompt classifier) and call that, or ship the prompt text as a ref file of the skill.
- Orchestrator check: sc-recommend/SKILL.md:76 tells the agent to Read src/superclaude/cli/recommend/prompts.py and lift CLASSIFIER_PROMPT, which is package code the repository rule says to reach through the CLI; it is gated to a checkout at :72, so nothing breaks elsewhere. The 'no test to notice' claim is overstated: tests/skills/test_sc_recommend_routing_contract.py:22 imports CLASSIFIER_PROMPT and :91 pins the prompts.py gate text, so a rename would fail that test.

### primitives L47. Promote-anyway text counts 7 other gate conditions; the gate has 9
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:95` (docs)
- Evidence:
```markdown
- `--promote-anyway` — override `status: partial` gate condition (all other 7 conditions still apply). No effect on `status: failed`.
```
- Why: The promotion gate has nine numbered conditions (line 1546 is condition 9, and line 1007 says all 9 must pass), so overriding one leaves eight. refs/input-resolution.md line 26 repeats the stale count. A reader can conclude that one of the later conditions is also waived. Also: Section 14.5.2 (line 1528) defines a gate of 9 conditions and line 1548 says conditions 1 and 3 to 9 still apply under --promote-anyway, which is 8, not 7. The same wrong number is repeated in refs/input-resolution.md line 26. A reader of the flag list alone cannot tell which condition is thought to be dropped.
- Fix: Say that the other 8 conditions still apply, here and in refs/input-resolution.md line 26.
- Orchestrator check: SKILL.md:95 and refs/input-resolution.md:26 both say 'all other 7 conditions still apply'; the gate at SKILL.md:1532-1546 has 9 numbered conditions and lines 1548 and 1584 say conditions 1 and 3 to 9 still apply, which is 8.

### primitives L48. Budget table has no row for 52 to 64 turns
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:270` (docs)
- Evidence:
```markdown
| `6 ≤ N < 52` (inclusive 6 — N=6 enters this band, NOT the previous) | Allow T1; if rubric escalates to T2 and `N < 65` (i.e., 52 × 1.25), downgrade to T1 with WARN | `budget_forced_tier_downgrade: true` *(only if downgrade applied)* |
```
- Why: This row covers N below 52 and the next row (line 271) starts at 65, so a budget of 52 to 64 turns matches no row. The inner test `N < 65` is always true inside this band, which suggests the band was meant to end at 65.
- Fix: Change the band to `6 ≤ N < 65` and remove the redundant inner test.
- Orchestrator check: SKILL.md:270 covers 6 <= N < 52 and line 271 starts at N >= 65, so the table has no row for 52 to 64, and the inner test N < 65 is always true in the third row. Partly softened elsewhere: SKILL.md:333 notes the mismatch itself ('its row label stops at N < 52, its text at N < 65') and treats 6 <= N < 65 as the third row, but the step 0.9 table it defers to is still unfixed.

### primitives L49. Fallback F1 is defined two ways
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:374` (docs)
- Evidence:
```markdown
- **F1**: retry the probe once after a short backoff.
```
- Why: The error matrix on line 1462 defines F1 as retrying the adversarial call once with reduced depth after an empty return, and line 1461 sends a failed probe straight to F3 with no retry. Step 5.0 and the matrix therefore prescribe different actions for the same failed probe.
- Fix: Keep one definition of F1, F2 and F3 and have the other place refer to it.
- Orchestrator check: SKILL.md:374 defines F1 as retrying the existence probe once; line 1462 defines F1 as retrying the adversarial call once with reduced depth after an empty return, and line 1461 sends a failed probe straight to F3. Step 5.0 (lines 374-376) and the error matrix give different actions for the same failed probe.

### primitives L50. Line-number citations into other files point at unrelated lines
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:706` (docs)
- Evidence:
```markdown
Empty-response / partial-parse / missing-file guards apply per `sc-brainstorm-protocol/SKILL.md:280-285` — no synthetic 0.5 fallback; FAIL if response is unparseable or merged_output_path file does not exist on disk. Convergence routing: ≥0.75 PASS, ≥0.60 PARTIAL, <0.60 FAIL.
```
- Why: Lines 280 to 285 of the brainstorm skill are an argument block, not parse guards, so the cited rule cannot be found there. The same drift affects line 708 (three adversarial-skill line numbers that do not show `artifacts_dir`), line 1229 (the quoted sentence is on line 23 of the agent file, not 21), refs/ops-integration.md lines 58 and 72 (`Makefile:109`; the `sync-dev` target is on line 125) and refs/promotion-adapters.md line 154 (cites L1213-1224 for a section that sits near line 1637).
- Fix: Cite section headings instead of line numbers in these places.
- Orchestrator check: sc-brainstorm-protocol/SKILL.md:280-285 is the end of an argument block and an unattended note, not parse guards; artifacts_dir in sc-adversarial-protocol/SKILL.md is on lines 439, 457, 2074 and 2121, not 435, 453, 2097; Makefile:109 is inside the translate target and sync-dev is at line 125; section 14.5.6 is at SKILL.md:1637, not L1213-1224. One slip in the finding: the quoted evidence-validator sentence is on line 22 of src/superclaude/agents/evidence-validator.md, not 23, but it is still not on the cited line 21.

### primitives L51. Contract field name differs from the name the gate reads
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:838` (naming)
- Evidence:
```markdown
adversarial_convergence_score: <float> | null
```
- Why: The return contract names the field `adversarial_convergence_score`, and this is its only occurrence in the file. The consumer map (line 1007) and promotion gate condition 9 (line 1546) read `convergence_score`. A gate or eval written literally from either place looks up a key the other does not produce.
- Fix: Use one name in the contract block, the consumer map and the gate.
- Orchestrator check: SKILL.md:838 is the only place in the file that writes adversarial_convergence_score; the consumer map (1007), the gate (1546) and the null-handling text (710-715) all say convergence_score. The Python side (cli/reflect/contract.py:298, panel_lint.py:105) reads adversarial_convergence_score, so the contract block is the correct name and the prose is the part that is off.

### primitives L52. Reflect skill and refs rely on flags that the command and the skill's own input list do not define
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1078` (api-contract)
- Evidence:
```markdown
**Default remediation.** Surface in report with `Documentation note` recommendation — propose updating the spec/tasklist so future runs match reality. No tier-3 task unless `--remediate-docs` is set.
```
- Why: `--remediate-docs` is not in the skill's inputs section (lines 77 to 98), not in src/superclaude/commands/reflect.md and not in the reflect CLI; a grep finds it only here and in two refs. The same holds for `--no-escalate` (line 317 and three more), `--strategy` (line 448), `--resume-from` (line 1484) and `--recursive` (line 1872), and `--executor-model` exists only on the `superclaude reflect run` CLI. Behaviour is made conditional on flags a user cannot learn about and the argument parser of the command does not list.
- Fix: Either add each flag to the inputs section and the command's argument hint with its semantics, or remove the conditional text that depends on it.
- Orchestrator check: SKILL.md:1078 conditions behaviour on --remediate-docs, which a grep finds only there, in refs/deviation-taxonomy.md:54 and refs/remediation-handoff.md:176; --no-escalate (317, 326, 419, 453), --strategy (448, 664), --resume-from (1484) and --recursive (1872) are absent from the inputs list (SKILL.md:77-98), from commands/reflect.md and from cli/reflect. One detail is off: --executor-model is described with its meaning at SKILL.md:656 and is passed into the slash command by cli/reflect/runner.py:490, so it is documented in the skill, just not in the inputs list. Lowered to low: this is missing documentation of flags, not a broken contract.

### primitives L53. Will Not list says missing skills stop the run, while the body says fall back
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1877` (docs)
- Evidence:
```markdown
- Silently downgrade missing skills (sc-adversarial, sc-workflow-protocol) — STOP with explicit install instruction (per sc-brainstorm Wave 0 pattern).
```
- Why: The error matrix on line 1461 says a missing sc-adversarial-protocol skill takes fallback F3: set `adversarial_unavailable: true` and continue with a single-reviewer verdict. That is a recorded downgrade, not a stop with an install instruction. The two rules cannot both be followed. Also: The error table says the opposite for both skills: line 1461 falls back to a single-reviewer verdict when sc-adversarial-protocol is missing, and line 1464 reports the findings without a plan when sc-workflow-protocol is missing. Neither row stops or prints an install instruction, so the same missing-skill state has two contradictory instructions.
- Fix: Change this bullet to say the downgrade is never silent and point to the F1 to F3 fallbacks.
- Orchestrator check: src/superclaude/skills/sc-reflect-protocol/SKILL.md:1877 says a missing sc-adversarial or sc-workflow-protocol skill means STOP with an install instruction; line 1461 routes a missing sc-adversarial-protocol to the single-reviewer fallback and line 1464 says a missing sc-workflow-protocol only surfaces findings without remediation. Neither row stops with an install instruction.

### primitives L54. Testability row asserts an implication the contract says can be false
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1942` (tests)
- Evidence:
```markdown
| §6.1 step 5.6 unreachable → real-boot-proven Regression | `yaml_field` | `return-contract.yaml reachability_unreachable > 0 ⟹ reachability_real_boot_ran == true AND regression_present == true` |
```
- Why: The contract comment starting on line 935 says `reachability_real_boot_ran` is true only on the real-boot path and may be false when unreachable surfaces were found by the static path. An eval built from this row fails a correct static-path run.
- Fix: Limit the assertion to runs where the real-boot path set the count, or drop the `reachability_real_boot_ran` clause.
- Orchestrator check: SKILL.md:1942 asserts reachability_unreachable > 0 implies reachability_real_boot_ran == true; the contract invariant at lines 928-936 says the unreachable verdict can come from the static step 5.6a path with no boot, in which case reachability_real_boot_ran may be false. An eval written from the row fails a correct static-path run.

### primitives L55. Input-resolution ref is out of step with the skill's flag list
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/refs/input-resolution.md:7` (docs)
- Evidence:
```markdown
The skill accepts 20 flags. Semantics:
```
- Why: The list under this line has 21 bullets and leaves out `--t2-engine`, `--no-verify` and `--no-reachability`, which SKILL.md uses. Line 11 of the ref says `--tasklist` is required for the post-implementation use case, while SKILL.md's input list says it is strongly recommended and does not stop the run when omitted.
- Fix: Regenerate the flag list from SKILL.md section 3.1 and drop the count.
- Orchestrator check: refs/input-resolution.md:7 says 20 flags; lines 9 to 29 are 21 bullets, and none names --t2-engine or --no-verify (both in SKILL.md:87 and 91) or --no-reachability (used at SKILL.md:560 and 918). Line 11 of the ref says --tasklist is required for the post-execution mode while SKILL.md:79 says strongly recommended and no stop when omitted.

### primitives L56. Reflection rubric names deviation classes that the skill does not define
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md:39` (docs)
- Evidence:
```markdown
**Measures:** Whether each deviation from spec is classified unambiguously as one of `{Aligned, Refinement, Drift, Regression}` with a single defensible category — not split-categorized or hedged.
```
- Why: SKILL.md section 10 defines the four classes as Authorized expansion, Necessary deviation, Drift and Regression, and the return contract counts deviations under those names. The rubric that the confidence calibrator scores against uses Aligned and Refinement, which appear nowhere in the taxonomy. A calibrator following the ref scores dimension 3 against category names the reviewers never emit.
- Fix: Replace the set on this line with the four class names from SKILL.md section 10.
- Orchestrator check: src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md:39 lists {Aligned, Refinement, Drift, Regression}; SKILL.md sections 10.1 and 10.2 (lines 1050, 1064) name the first two classes Authorized expansion and Necessary deviation, and a grep of the skill folder finds Aligned and Refinement nowhere else. Lowered to low: the dimension scores whether each deviation has one clear category, so the wrong names mislead but do not change routing.

### primitives L57. Calibrator selection rule depends on an ordering and a ref file that do not exist
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md:177` (docs)
- Evidence:
```markdown
The spec specifies "highest-capability calibrator class from the disjoint set" but does not publish the **capability ordering** across the six classes `{opus, sonnet, haiku, qwen, kimi, deepseek}`. For deterministic resolution of Example B and similar mixed-vendor cases, an explicit capability-tier table is required. This is under-specified in the spec sections cited (§5.2, §11.3) and should be resolved either by a separate `refs/model-capability-tiers.md` reference or by an explicit ordering line added to §11.3 of the merged requirements.
```
- Why: The shipped ref records an open design gap: the skill tells the agent to pick the highest-capability calibrator class, yet no ordering is published and `refs/model-capability-tiers.md` is not in the skill folder. Two runs with the same mixed-vendor reviewer set can pick different calibrators.
- Fix: Add the ordering line to the skill and delete this open-question paragraph.
- Orchestrator check: refs/reflection-rubric.md:177 is an open-question paragraph left in the shipped ref; the skill's refs folder holds 12 files and none is model-capability-tiers.md, and a grep of the skill folder finds no capability ordering beyond 'highest-capability' at SKILL.md:1249 and the examples at rubric lines 153-157 (only opus is named as highest). The pick among qwen, kimi and deepseek is undefined.

### primitives L58. The release-testing skill states two different lists of scripts that take no role values
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:168` (docs)
- Evidence:
```markdown
- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/preflight.sh` and `scripts/build-template.sh`.
```
- Why: Line 17 of the same file says the exceptions are preflight.sh, build-template.sh and live-session.sh (no role flag) and run-test.sh (only --staging), and line 113 runs record.sh check with --staging, --repo and --head only. An agent that follows line 168 passes three role flags to live-session.sh and run-test.sh, which line 17 says do not take them.
- Fix: Make line 168 repeat the exception list of line 17, and add record.sh check to it.
- Orchestrator check: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:168 excepts only preflight.sh and build-template.sh, while :17 also excepts live-session.sh (no role flag) and run-test.sh (only --staging), and :113 runs record.sh check with --staging, --repo and --head only.

### primitives L59. The swarm wizard runs the CLI only through uv run, which another skill forbids outside this repository
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:35` (anti-pattern)
- Evidence:
```markdown
1. The **live CLI**: `uv run superclaude swarm --help` and `uv run superclaude swarm run --help`.
```
- Why: The skill is installed to ~/.claude and runs in other projects, and its tool list at line 7 allows only the uv run form of the swarm command. The recommend skill (line 72) says not to run uv run in another project because it creates or syncs that project's own environment. In a user's uv project every wizard step therefore syncs that project first, and the sweep skill shows the safer pattern: the bare superclaude command first, uv run only as a fallback.
- Fix: Call superclaude swarm directly first and keep uv run as the labelled fallback for a development checkout; add the bare form to allowed-tools.
- Orchestrator check: src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:7 allows only Bash(uv run superclaude swarm *) and :35 and :69 use that form, while sc-recommend/SKILL.md:72 says not to run uv run in another project and sc-sweep-protocol/SKILL.md:23-24 runs the bare command first. That uv run actually syncs a foreign project's environment is taken from the recommend skill's own sentence; it cannot be proven from the repository.

### primitives L60. Wave 0 flag list omits two flags the skill uses
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:151` (docs)
- Evidence:
```markdown
1. Parse flags. Required: issue description OR `--scope`. Optional: `--type`, `--depth`, `--fix`, `--no-escalate`, `--models`, `--output-dir`, `--no-mcp`, `--no-diagnosability-audit`, `--diagnosability-handoff`, `--reset-diagnosability-rounds`, `--context`, `--caller`.
```
- Why: The skill acts on `--no-doc-discovery` and `--unattended` in later sections and the command file src/superclaude/commands/troubleshoot.md defines both, but the parse step does not list them. An agent that parses only the listed flags treats them as part of the issue description.
- Fix: Add `--no-doc-discovery`, `--unattended` and `--report-dir` to this list.
- Orchestrator check: src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:151 lists the optional flags without --no-doc-discovery, --unattended or --report-dir, while the same file acts on them (lines 233, 474, 589, 660) and src/superclaude/commands/troubleshoot.md:57, 61 and 62 define them. The claim that an agent would then read them as part of the issue description is a guess, not something the file shows.

### primitives L61. Handoff ref Phase A omits the impact step the skill requires
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md:67` (docs)
- Evidence:
```markdown
1. Write `<output-dir>/remediation-source.md` (the `sc:workflow` source), built from the report:
```
- Why: SKILL.md line 592 makes Phase A start with a call to the impact skill and requires its `report_path` under References in `remediation-source.md`. This ref, which the skill names as the place for phase detail, starts Phase A at writing the source file and never mentions the impact call. Line 21 of the ref also speaks of a four-token verdict while the skill lists five values.
- Fix: Add the impact step as step 0 of Phase A in the ref and correct the verdict count.
- Orchestrator check: src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:592 starts Phase A with a call to the impact skill and requires its report_path under References; refs/remediation-handoff.md Phase A starts at line 67 with writing remediation-source.md, its References block (lines 88-91) has no impact report, and a grep for 'impact' in the ref returns nothing. Ref line 21 says 'four-token verdict' while SKILL.md:498 lists five values (adds blocked-on-authorization).

### primitives L62. The validate-tests skill offers a flag that saves a report but has no tool that can write a file
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md:52` (docs)
- Evidence:
```markdown
| `--report [path]` | Save detailed report to file |
```
- Why: The frontmatter at line 4 allows only Read, Glob, Grep and TodoWrite. With --report the skill is told to save a file (example at line 411) but Write is not in its tool list, so the save either fails or asks the person for permission on every run.
- Fix: Add Write to allowed-tools, or drop the --report flag from the skill and its command.
- Orchestrator check: SKILL.md:4 lists only Read, Glob, Grep, TodoWrite while :52 and :411 promise a saved report; the command file's line 6 has no Write either (it has Bash). In practice the result is a permission prompt on each run, not a hard failure, so low is right.

### primitives L63. QA agent template says 'copy verbatim from rf-qa.md lines N' but the lines moved and the text differs
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/documents/agent_template_qa.md:207` (docs)
- Evidence:
```markdown
<!-- CLASSIFICATION: BOILERPLATE — Verbatim from rf-qa.md lines 316-355. Copy character-for-character to every QA agent. Only the Phase field's allowed values list changes per agent (inline documentation, not structural). -->
```
- Why: In src/superclaude/agents/rf-qa.md the Output Format section now starts at line 424 and the Confidence Gate Protocol at line 486, not 316 and 376 as lines 207 and 276 say. The text is also not verbatim: the template's output format has a 'Confidence Gate' section (lines 246-250) that rf-qa.md lines 424-463 do not have, and the template's Step 5 lacks the web-research tool line that rf-qa.md line 521 requires. Someone following 'copy character-for-character' gets a different agent depending on which file they copy from. The template also asks at line 43 for the sentence 'A QA pass that finds 0 issues is suspect' while line 92 says a review that finds none is valid.
- Fix: Drop the line numbers and name the section headings instead, and bring the boilerplate blocks in line with the current rf-qa.md.
- Orchestrator check: agent_template_qa.md:207 and 276 cite rf-qa.md lines 316-355 and 376-417, but in src/superclaude/agents/rf-qa.md the Output Format section is at 424-463 and the Confidence Gate Protocol starts at 486. The template's output format adds a 'Confidence Gate' section (246-250) that rf-qa.md 424-463 lacks, and the template's Step 5 (301-306) lacks the web-research line at rf-qa.md:521. Line 43 requires the '0 issues is suspect' sentence while line 92 says a review that finds none is valid.

### primitives L64. Roadmap template still gives instructions for a skill it says was removed
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/documents/roadmap_template.md:300` (docs)
- Evidence:
```markdown
- Phase details in S4 must be specific enough for /task-builder consumption
```
- Why: Line 42 of the same file says the skills /task, /task-builder and /roadmap were removed in 6.1.0 and that /sc:workflow and /sc:implement replace them. Lines 162, 195, 298 and 300 still tell the author to shape phases and the task tracker for /task-builder. The note admits the mismatch but the working instructions were left as they were, so the template's content rules target a consumer that is gone.
- Fix: Reword lines 162, 195, 298 and 300 for /sc:workflow, or remove the task-tracker section.
- Orchestrator check: roadmap_template.md:42 says /task, /task-builder and /roadmap were removed in 6.1.0, while lines 162, 195, 298 and 300 still shape content for /task-builder. The note at line 42 itself states the steps 'are kept as written until the templates are reworked', so this is a known and labelled leftover.

### primitives L65. Supplemental document checklist describes a header format and section names its template does not have
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md:35` (docs)
- Evidence:
```markdown
## Frontmatter (TOML format with +++ delimiters)
```
- Why: The checklist tells the agent to copy the header 'through the closing +++ delimiter (approximately lines 1-33)' and later to check for 'matching +++ delimiters' (lines 38, 39, 83). The template it points to, supplemental_doc_template.md, has a YAML header between `---` lines that ends at line 42 and contains no `+++`. The checklist also cites '## Section 1: [Section Title]' at lines 66-96 and '## Completeness Status' at lines 43-52, but the template has '## 1. [Section Title]' at line 111 and Completeness Status at line 77. An agent that follows the checklist either writes a header in the wrong format or cannot pass its own validation step.
- Fix: Change the checklist to YAML with `---` delimiters, and refer to template sections by their current headings without line numbers.
- Orchestrator check: supplemental-doc-creation-checklist.md:35, 38, 39 and 83 require TOML with '+++' delimiters at 'lines 1-33', but supplemental_doc_template.md opens with '---' at line 1 and closes at line 42 and has no '+++'. Line 64 cites '## Section 1: [Section Title]' at 66-96 and line 53 cites Completeness Status at 43-52; the template has '## 1. [Section Title]' at line 111 and Completeness Status at line 77. Lowered because nothing in the product calls this checklist.

