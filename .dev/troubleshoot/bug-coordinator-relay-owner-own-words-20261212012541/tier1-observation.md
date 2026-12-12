# Tier 1 observation (captured 2026-12-12T01:27:00Z)

Source: this worktree, HEAD 8ba750f631da73649eb2a96c7ad57ed77edd7308 (10 merges behind origin/integration; none of them changes WC-3, `ledger.md`, `qa.md` or the pin test: `git log HEAD..origin/integration -- <those paths>` lists only issue 1263 and closeout commits that touch other lines of `src/superclaude/core/WORKER-CONTRACT.md`).

## Observations (command output, run: this checkout, arm: HEAD)

1. `timeout 120 uv run pytest tests/skills/test_confirmation_channels.py -q` printed `collected 11 items` and `11 passed in 0.07s`.
2. `grep -n "reply or relay|relay of a message|relay is never the provenance|never the provenance|never relayed|not relayed"` over `src/ plugins/ docs/ tests/` returned only: `src/.../refs/ledger.md:68` and its plugin mirror (the new sentence "A coordinator's own word, or a relay that does not quote the person's words and name the exact scope, is never the provenance"), `tests/paid/test_harness.py:2246` (unrelated: "skipped is not relayed") and `tests/skills/test_confirmation_channels.py:56` (the test's own regex).
3. Installed copies on this host: `~/.claude/WORKER-CONTRACT.md`, `~/.claude/skills/sc-implement-protocol/refs/ledger.md`, `refs/qa.md` and `SKILL.md` (all mtime 2026-12-08 20:33) are `cmp`-identical to the `src/superclaude/` copies and hold the relay wording; `plugins/superclaude/skills/sc-implement-protocol/{SKILL.md,refs/ledger.md,refs/qa.md}` are `cmp`-identical to `src/`.
4. `git diff HEAD origin/integration -- WORKER-CONTRACT.md` changes only lines about Run binding, asks relay, closeout and terminal release; no WC-3 line.

## Behaviour definitions

None needed: no primitive behaviour is asserted; the subject is rule text.

## Reproduction

None possible: the refusal of 2026-12-02 happened in a worker session of issue 1009 under the pre-PR-1227 text; that text no longer exists at HEAD (observation 2). A live worker run that records a Ruling from a relay was not run and is not claimed.

5. Command (run 2026-12-12T01:43Z in this checkout, arm HEAD 8ba750f63): `git log -3 --format=%h %s -- tests/skills/test_confirmation_channels.py` printed:
   ecea0ba3a feat(confirmation): a coordinator's specific relay of the person's confirmation counts (three-channel rule)
   9f048cc63 Merge origin/master into integration (replaces direct sync PR 1223)
   14cbf5dcc fix(tests): the confirmation test also checks that a confirmation names the exact scope; correct the archived follow-up list
