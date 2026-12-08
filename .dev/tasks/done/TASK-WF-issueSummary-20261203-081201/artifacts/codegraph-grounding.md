# Codegraph grounding

## Run state

- index_state: stale (token graph:stale). `codegraph_status` reported "286360 references from an interrupted index run", so caller edges may be missing. Floor used: Grep, Read.
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-918

## Resolved symbols

- `src/superclaude/core/WORKER-CONTRACT.md:394` adoption bullet "Adopt from sources that exist after a `--pipeline none` claim"; H3 step at line 402.
- `src/superclaude/cli/issue_watch/cycle.py:1785` `PROMPTS_FILE = "launch-prompts.json"`, `_read_prompts`, `_remember_prompt` (best effort, mode 0600). Entry for 534 is the string `/sc:issue --claim 534 --pipeline full --submit --stage spec`.
- `tests/skills/test_worker_contract.py:4264` `_adoption_bullet`, `_check_adoption_sources`; `:4780` `test_the_adoption_bullet_reads_claim_status_and_keeps_stage_status_for_the_plan_hash`.

## Dependents

- Tests pinning the bullet by its start `- **Adopt from sources`: both above; they require `dispatch.json`, `.dev/issues/<N>/issue-summary.md`, `claim-status --repo <the issue's repo> <N>`, and the sentence "`stage-status` stays for the plan-hash approval only"; they forbid `worktree.json`. The new text must keep all of these.
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md:98-103` writes `next-steps.md` (Wave 5): not edited.
- No plugin mirror of WORKER-CONTRACT.md exists (issue body, fact 8).

## Pre-check

Filled after Wave 4.
