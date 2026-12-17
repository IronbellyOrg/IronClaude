# Final position, rank 4 (user CLAUDE.md and the doubled Bash policy)

## 1. S1 to S9

- S1 agree, with one addition: my hook test lives in `tests/hooks/` and must read the same table, so that every agent the table marks `omitClaudeMd: true` is asserted to get the full policy copy.
- S2 agree; step 4 as stated.
- S3, S4, S6, S7 agree (CLAUDE.md has no cap: the whole file loads).
- S5 agree; Tier 2 also keeps the policy copy.
- S8 agree.
- S9 agree; my 0.25 percent is not additive with rank 2's omitClaudeMd saving.

## 2. Final recommendation (ready to paste)

**Title: stop sending the Bash inspection policy twice to subagents**

**What.** `~/.claude/CLAUDE.md` imports `BASH_INSPECTION_POLICY.md`, and `freshness-subagent-start.sh` injects it again into every subagent. Measured in 10,577 stored subagent first requests: 9,379 carry both copies, 195 only the hook copy, 0 only the import. Built-in Explore (35 of 35) and Plan (11 of 11) get no CLAUDE.md, so for them the hook is the only copy.

**Change (one script, no rule text).** In `src/superclaude/hooks/scripts/freshness-subagent-start.sh` read `agent_type` from the input and print no policy copy only when ALL hold: the type is `general-purpose` or has `~/.claude/agents/<type>.md`; that file's frontmatter has no `omitClaudeMd: true` line; the type is not Explore or Plan; `~/.claude/CLAUDE.md` contains the exact line `@BASH_INSPECTION_POLICY.md`; the policy file is readable. Any doubt prints the full copy as today. The counter still increments; file name, registration and `timeout: 1` unchanged. Then trim the codegraph paragraph (line 29 of `src/superclaude/core/CLAUDE.md`) to about 560 bytes, keeping the `pgrep` warning and the pointer to `~/.claude/CODEGRAPH.md`.

**Saving.** Per applicable subagent session 1,070 / 1,365 / 1,780 tokens (non-Claude / fleet mean / Claude); about 0.25 percent of the whole bill (0.2 to 0.35). The paragraph trim adds 155 / 210 / 260 tokens in every session, about 0.08 percent. Main sessions gain only from the trim.

**Risk.** Low: a wrong skip loses efficiency guidance only (the policy is not a security boundary); a wrong contract guess gives no saving, never a missing copy.

**Gate.** After the combined agent-frontmatter change set; before any `omitClaudeMd`. Ships via the Coder template.

**Tests.** In `tests/hooks/test_freshness_subagent_start_policy.py` keep all existing tests; add general-purpose with and without the import, `omitClaudeMd: true` (full copy), Explore, Plan, unknown type, missing `agent_type`, malformed JSON; plus a test that core CLAUDE.md keeps the `pgrep` warning.

**Measure.** Re-run `s8_detail.py`, `m1_dup.py`, `m2_types.py` after release: copies per subagent fall from 2 to 1 for listed types; zero-copy sessions unchanged; Explore and Plan keep the hook copy.

**Rollback.** Revert the two files, `make sync-dev`, re-release the template.

## 3. Open owner decisions, ranked

1. May read-only reviewers run without your CLAUDE.md files (`omitClaudeMd`)? Yes: they lose the freshness rules and need the hook copy. No: they keep both.
2. Approve the hook change and its release through the Coder template.
3. Approve the codegraph paragraph trim before the next install.
4. Routing-table cell trim (about 1,000 bytes): yes or install as is (+1,070 tokens per session).
5. Does the output-style hook belong in this release? (Below.)

## Extra (a): the second SubagentStart hook

`pragmatic-subagent.js` prints the whole style (33,908 bytes). In 9,573 stored subagent requests the harness kept only a preview: 1,891 characters (median) plus a 307-character note that the rest is in a file, about 810 Claude tokens, roughly 0.2 percent of the bill. Ponytail text: 2,916 characters in 6,545 subagents, about 1,070 tokens, roughly 0.14 percent. Sizes: `enrichment/m3-hooks-result.txt`. Whether subagents benefit from a truncated style start is unknown; removing it changes reply format, so keep both out of this release.

## Extra (b): hook input contract and test

Relied on (https://code.claude.com/docs/en/hooks): JSON on stdin with `session_id`, `transcript_path`, `cwd`, `hook_event_name: "SubagentStart"`, `agent_id`, `agent_type`. Test without a live session: run the script as a subprocess with a temporary `HOME` and fixtures of that shape, as the existing tests do. Absent, empty or odd `agent_type` prints the full copy. A fixture proves the logic, not the real payload: UNVERIFIED that general-purpose arrives as `general-purpose`; a disposable session with a temporary logging hook would settle it.
