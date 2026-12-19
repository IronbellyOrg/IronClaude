# Proposal: trim the IronClaude project CLAUDE.md (rank 2)

Issue 757, 2026-11-24. Debate run inline by one agent, no sub-agent (owner-authorised); see `adversarial/debate-transcript.md`.

## 1. The part and who pays

`CLAUDE.md` at the checkout root: 27,339 characters. Loaded whole in every session in an IronClaude checkout: 1,007 main and 7,443 subagent sessions (8,450 of 11,733). Per session where present: p10 5,964, median 9,702, p90 10,094 tokens; fleet mean 6,521; 2.15 percent of the whole bill (0.73 main, 1.42 subagent). 82 percent of those sessions run on Claude models (2.72 characters per token), so the same text costs 1.6 times more than elsewhere. Subagents pay two thirds: 3,215 are general-purpose, 1,814 are read-only reviewers (confidence-calibrator 581, reflect-reviewer 472, troubleshoot-analyst 387, evidence-validator 295, others 79).

| Section | Chars | Class | Why |
|---|---|---|---|
| Preamble | 116 | keep | |
| Python/UV | 167 | keep | duplicated in user CLAUDE.md, but tiny; a hook also blocks it |
| ABSOLUTE: skill invocation | 617 | MUST STAY | |
| ABSOLUTE: never stage .claude | 1,859 | MUST STAY | |
| ABSOLUTE: .dev/tasks staged | 349 | MUST STAY | also in user file; keep both |
| ABSOLUTE: PR target = fork | 4,503 | MUST STAY | the rule that burned the owner (PR 558) |
| ABSOLUTE: no hardcoded src paths | 2,690 | MUST STAY (minus 330 chars "Required Commands") | that block duplicates the user-level UV rule |
| Project Structure | 1,395 | derivable, move to docs | `ls`, codegraph |
| Development Workflow | 1,555 | mostly derivable | `make help` exists (Makefile:530) |
| Component Sync | 792 | keep | edit-time rule, overlaps two rules |
| Plugin Override | 1,514 | condense | hook and .gitignore enforce it; `.dev/README.md` holds the detail |
| Core Architecture | 1,703 | duplicated/derivable | confidence and parallel are in the user file; README covers ConfidenceChecker |
| Testing example | 947 | derivable | |
| Git Workflow | 3,918 | worktree rule MUST STAY (about 2,900, test pinned); branch text STALE | says branch from `integration`; the PR rule says base `master` |
| Key Docs | 612 | keep | maintainer routing-guide copy rule |
| Core Principles | 655 | duplicated | user file rules 2, 3 |
| MCP Integration | 2,239 | stale/derivable | UNVERIFIED claims, user file has the MCP table |
| Install | 1,193 | derivable | README, docs/getting-started |
| Package info | 331 | derivable | pyproject.toml |

Docs (code.claude.com): a launch-loaded file is read whole; over 200 lines "may reduce adherence"; `@path` imports save nothing; `paths:` rules and subdirectory CLAUDE.md load on demand; custom subagents get CLAUDE.md unless `omitClaudeMd` is set. `.claude/rules/` cannot be tracked here (`.gitignore:127`).

## 2. Options

Saving = share of file cut, applied to the p10 / median / p90 session. Bill share = that share of 2.15 percent.

| Option | Cut | Saving per session (low / mid / high tokens) | Fleet mean | Share of whole bill |
|---|---|---|---|---|
| A. Do nothing | 0 | 0 | 0 | 0 |
| B. Conservative: delete duplicated and stale sections only, rules untouched | 7,400 chars (27%) | 1,614 / 2,625 / 2,731 | 1,765 | 0.58% |
| C. B plus Project Structure, Dev Workflow and Plugin Override condensed, docs pointer | 9,900 (36%) | 2,158 / 3,511 / 3,653 | 2,360 | 0.78% |
| D. C plus rewrite rule prose and Orca/pre-PR text | 12,800 (47%) | 2,792 / 4,543 / 4,726 | 3,053 | 1.01% |
| E. `omitClaudeMd: true` on read-only agents (separate lever, adds to C) | whole file for 1,814 sessions | about 5,964 / 9,700 / 10,094 on those sessions | 1,400 alone, 893 on top of C | 0.46% alone, 0.29% on top of C |
| F. Nested `src/superclaude/CLAUDE.md` for the two edit-time rules | 3,500 (13%) | | | about 0.28% |

Risk register (likelihood / severity / detection):

- A: no break risk; keeps the full 2.15 percent cost.
- B: a removed fact was in fact needed (low / low; the content is also in docs or the user file; detection: archive doc plus a before/after grep of agent behaviour). A cut breaks a guard test (low / low; CI).
- C: Project Structure helps a new agent orient (medium / low; it can run `ls` or codegraph). Condensed Plugin Override is followed less (low / low; the PreToolUse hook and .gitignore still block it, detected as hook denials in transcripts).
- D: rewording changes a rule's meaning (medium / HIGH; a hash test cannot prove equivalence; detection only by human review or a violation). Reject unless the owner reviews every sentence.
- E: the read-only reviewer loses a rule it needs, such as the no-hardcoded-path rule that reflect-reviewer may audit against (medium / medium; detection: reviewer output diff). UNVERIFIED that 2.1.331 honours `omitClaudeMd` (docs say so; the string is not in the `claude` launcher file, which may be a stub).
- F: nested rule does not load when an agent creates a new file under `src/superclaude/` without reading one (UNVERIFIED / HIGH; this silently weakens an ABSOLUTE RULE). Reject.

Rollback: B, C, D are one revert of CLAUDE.md plus the archive doc; E is removing one frontmatter line per agent.

## 3. Recommendation: B, then C (two stages), then E only on the owner's word

It wins on the risk-first rule: every ABSOLUTE RULE section and the worktree section stay byte-identical, so no guard is weakened, and a new test proves it. It still cuts 36 percent of the file (0.78 percent of the bill), over three quarters of what the riskiest option (D) gets.

Exact cuts, stage 1 (B): delete Core Architecture, Testing with PM Agent, Core Development Principles, MCP Server Integration, Development & Installation, Package Information, the "Required Commands" block, the "Plugin System" note, and the "Standard workflow" / "Branch structure" lines of Git Workflow (stale, pending owner confirmation, decision 1; if not confirmed, keep those 560 characters). Append the removed text verbatim under a heading "Moved from CLAUDE.md" in `docs/developer-guide/technical-architecture.md`. Add one pointer line in CLAUDE.md: architecture, commands, testing patterns and install steps are in `docs/developer-guide/` (read on demand).
Stage 2 (C): replace Project Structure and Development Workflow by a 6-line essentials list (`make sync-dev`, `make verify-sync`, `make test`, `make lint`, `uv run pytest`); cut Plugin Override to its destination rule plus the pointer to `.dev/README.md`; keep Component Sync and Key Docs.
Stage 3 (E, owner gated): `omitClaudeMd: true` only on agents whose `tools:` line has no Bash, Write or Edit: confidence-calibrator, evidence-validator, implement-retry-adviser, audit-scanner, audit-validator, audit-analyzer, audit-comparator, plus reflect-reviewer, troubleshoot-analyst and reuse-auditor if the owner accepts decision 3.

Ordered rollout:
1. PR 1, tests only (merge before any cut): new `tests/core/test_project_claude_md_absolute_rules.py` that (a) asserts the five ABSOLUTE RULE headings and the worktree heading exist; (b) pins the sha256 of each of those section bodies, so a later edit must change the hash deliberately in a reviewed PR; (c) asserts key phrases (`--repo IronbellyOrg/IronClaude`, `git add -f`, `--agent claude`, `/sc:pr-submit --monitor 3`, `src/superclaude`); (d) a size ratchet: at most 28,000 characters now, lowered to 18,500 after stage 2. The existing `tests/core/test_claude_md_worktree_rule.py` stays unchanged and must pass.
2. PR 2: stage 1 cuts plus the archive doc, then a tight set of checks: `uv run pytest tests/core tests/skills -q`, `make verify-sync`, and a grep that every removed heading's text exists in the archive doc.
3. Wait 3 days of sessions, measure (below), then PR 3: stage 2.
4. Stage 3 as a separate PR after the owner decides.
All PRs go through `/sc:pr-submit --monitor 3`. Edits touch the root `CLAUDE.md` only, never `.claude/`.

Tests that pin text I would change: only `tests/core/test_claude_md_worktree_rule.py` (worktree section, untouched) and `tests/core/test_how_we_work_routing_table.py:340` (no `@HOW-WE-WORK` import, still true). The other CLAUDE.md test hits read `src/superclaude/core/CLAUDE.md` (rank 4).

Measure: re-run `s5_measure.py` and `s8_detail.py` on sessions after the merge date; read `instr_files` for the IronClaude `/CLAUDE.md` (median now 27,270 characters; expect about 20,000 after stage 1, 17,400 after stage 2) and compare `s0` and `units` for the same agent types (general-purpose subagents, 3,215 sessions, are the control). Convert at 2.72 characters per token.

Verify no regression: (1) the new hash test in CI; (2) count rule violations in Bash tool inputs of transcripts before and after, using the same `rg` pass as `s15-tool-use-counts.txt`: `git add -f` on `.claude`, `gh pr create` without `--repo`, `git worktree add`, `orca worktree create` without `--agent`, `python -m`/bare `pip`, and `src/superclaude/` paths written into installed primitives; the counts must not rise (hooks `require-orca-worktree-agent.sh` and `block-bare-python.sh` also log denials); (3) spot-check one general-purpose subagent run on a PR-flow task per stage.

## 4. Interactions with the other parts

- Rank 1 (Artifact tools): no overlap in content. Overlap in files: the `tools:` allowlists for the 20 agents with no `tools:` line are in the same agent files as stage 3 (`omitClaudeMd`). One PR on agent frontmatter, coordinated, avoids merge conflicts.
- Rank 3 (skills listing): independent; the skill-invocation rule here stays whatever happens to the listing.
- Rank 4 (user CLAUDE.md): duplicates of UV, confidence, parallel, token efficiency, MCP table and the `.dev/tasks` and skill rules live in both. My stage 1 removes the project copy of the first four, so rank 4 must not also remove them from the user file without a replacement (other repos need them there); the `.dev/tasks` and skill-invocation rules stay in both files on purpose. BASH_INSPECTION_POLICY duplication is rank 4's alone.
- Rank 5 (agent prompt bodies): stage 3 edits their frontmatter, not bodies; same files, so coordinate.

## 5. Decisions only the owner can make

1. Is the `integration` branch workflow in Git Workflow still real? The PR rule bases on `master`. If not real, delete (stage 1); if real, keep and fix the PR rule instead.
2. Is the Orca project-id paragraph (dated 2026-11-02) still true? I keep it until the owner confirms.
3. Allow `omitClaudeMd` on reflect-reviewer, troubleshoot-analyst and reuse-auditor, which may judge rule compliance? Safe for pure lookup agents; a trade-off for these three.
4. Allow rewriting rule prose (option D) with the owner reading every sentence? Not recommended.
5. Approve `docs/developer-guide/technical-architecture.md` as the archive for removed text.

## 6. UNVERIFIED

- That Claude Code 2.1.331 honours `omitClaudeMd` (docs say it exists; not found in the local `claude` launcher; `claude` must not be run).
- Whether a Write into a subdirectory triggers a nested CLAUDE.md (reason option F is rejected).
- Whether the savings carry linearly into the bill (cost weights are the breakdown's assumption; cache behaviour may differ).
- That agents behave the same with a shorter file (not measured).
- That `plugins/superclaude/` holds no mirror of this root file (not checked).
