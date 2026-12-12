# Variant-generation brief (shared by the three advocates; written by the orchestrator)

You are writing ONE competing requirements spec (a variant) for a brainstorm. Another two agents with other lenses write their own;
a debate and merge follow. Take your own position, do not hedge, and do not try to guess what the others will say.

## Read first (in this order)
1. `/home/coder/workspaces/worktrees/IronClaude/release-packaging/.dev/brainstorms/20261211-release-packaging/seed-brief.md` (the question and constraints)
2. `.../enrichment/design-facts.md` and `.../enrichment/codebase-context.md` (same folder as the seed brief; facts with citations)
3. The brief itself: `/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/05-release-packaging.md` and `00-SHARED-CONTEXT.md` in that folder.
4. Verify, do not trust: open the closed designs where your argument leans on them. Roots (all under `/home/coder/workspaces/worktrees/IronClaude/`):
   - release-testing: `release-testing-skill/.dev/designs/20261210-release-testing/design.md` (sections 1 to 3, 9, 12, 19) and `summary.md`
   - release: `release-skill/.dev/designs/20261210-release/design.md` (sections 1 to 3, 7, 8, 14, 18) and `prep-facts.md` in the same folder
   - post-release update: `release-post-release-update/.dev/designs/20261210-post-release-update/design.md` (sections 0, 1, 7)
   - the page: `release-packaging/docs/developer-guide/release-procedure.md`
   Existing skills for comparison are under `~/.claude/skills/` and `~/.claude/commands/sc/`.

## The question to decide
How should PREP, TEST (`/sc:release-testing`), RELEASE (`/sc:release`) and POST-RELEASE (`/sc:post-release`) be packaged? Candidates:
(A) one skill `/sc:release` with modes (`prep`, `test`, `ship`);
(B) `/sc:release` as a pipeline that runs prep, nests release-testing as a Skill call, waits for PASS and the owner's go, releases, hands to post-release,
    stops where the owner must act and resumes when run again;
(C) separate skills per phase (today's designs) plus a thin pipeline command, or no pipeline at all.
You may add others (for example: prep only as a documented section; prep as its own small skill; a read-only status view). Pick ONE packaging and defend it.
Also decide where PREP lives and how big it is.

## Output: write your variant to the file named in your own prompt, with these sections in this order (the diff engine compares by heading)
1. `## Decision` (one short paragraph: the packaging, the prep placement, the one-line reason)
2. `## Why the other candidates lost` (one short paragraph each for A, B, C and any you add; cite a fact with file and section or line)
3. `## One whole release, command by command` (numbered, exact command lines, who acts at each step, owner acts marked OWNER)
4. `## Phase table` (columns: phase | skill or mode that runs it | what stops it | what resumes it | what it hands on)
5. `## Prep` (what it is, what is a script and what is typed lines, size, what it reuses, how the version is proposed and confirmed)
6. `## Edits to the four designs and three issues` (a list per item: release-testing design, release design, post-release design, identity-file design, issues 1267, 1269, 1270; "none" is allowed; list, do not make)
7. `## Reuse` (what is reused from existing skills, commands and scripts)
8. `## Registration` (what must be registered or kept in step if something new is added; say what is UNVERIFIED)
9. `## Deliberately left out` (considered and cut, with the reason and what reverses it)
10. `## Assumed answers` (open questions: recommendation first, then what flipping does)
11. `## Risks and invariants` (what breaks first; resume after a restart; the never-as-worker rule; a wrong-mode typo; context size of a long run)
12. `## UNVERIFIED`

## Rules (binding)
- Smallest design that does the job. Every part must trace to a need in the brief. No over-engineering. Size ceilings: SKILL.md at most 127 lines, command at most about 100 lines, a script only where a step must be deterministic.
- Use role words (development, staging, release) for branches, never real branch names. Plain English. No em dashes and no en dashes (use commas, colons, parentheses; hyphens for ranges).
- Cite file and line or design section for every fact. Mark anything you did not read in this run UNVERIFIED. Docs are not proof; read the code where it exists.
- Read only: post nothing to GitHub, no commits, no pushes, no branch changes. The only file you may write is your variant file.
- Do not set a model on any agent you start (you should start none). Do not ask Clay or the user anything.
- Write the file stub-first: first write the 12 headings with a `TODO` line under each, then fill each section in turn (edit in place). Keep the final file between 120 and 220 lines.
- Your final message: only the output path and one line of status.
