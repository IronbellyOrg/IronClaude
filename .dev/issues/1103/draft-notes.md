# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. -->

- Worktree discovery takes the root plus every distinct canonical path from `orca worktree ps` (src/superclaude/cli/sweep/probes.py, `_worktree_paths` around line 1309), and transcripts are read as the last 256 KiB of every discovered session transcript (`read_transcript_tail`, line 865) — the two collection points the filter must gate.
- The captured `orca worktree ps` fixture already mixes IronClaude and Coder worktrees in one answer (tests/sweep/fixtures/captured-worktree-ps.json, entries for /home/user/workspaces/worktrees/IronClaude/... and /home/user/workspaces/worktrees/Coder/...), so it can seed the two-project test fixture.
- WC-19's origin/integration text explicitly says "The sweep command's own collection still reads every worktree it discovers, because the sweep CLI has no project filter ... a project filter inside the sweep CLI is a separate follow-up" (git show origin/integration:src/superclaude/core/WORKER-CONTRACT.md).
- No WC-19 or "no project filter" text exists in the current checkout's tests (grep of tests/ found no match); the checkout is older than origin/integration, so WC-19-related tests are pinned only after a rebase.
- Existing flag surface and its validation live in the `run` command of src/superclaude/cli/sweep/commands.py (`_check_root`, `_check_run_ids`, lines 73-99 and 222-302).
- The Run ledger also reads `worktree list --json` rows (src/superclaude/cli/sweep/ledger.py), relevant to the repo-id identifier option.
- User-facing docs to update: src/superclaude/commands/sweep.md (flag table), src/superclaude/skills/sc-sweep-protocol/SKILL.md (flags passed through unchanged), docs/user-guide/commands.md and docs/user-guide/orchestrator-mode.md (sweep sections).
- Related issues beyond the description's #1094: #757, #939, #954, #755, #770, #771, #989, #409, #769, #603, #980 (from .dev/issues/draft-20261202-205600-project-filter-on-sweep-command/scout.md; listed as related, not duplicates).
- Assumption: the quick brainstorm may settle on a combination (worktree folder prefix of the `--root` checkout as the primary filter, Orca Run ids as already scoped); the design step locks the identifier choice.
- Assumption: a contract-wording test suite for WORKER-CONTRACT.md sentences exists on integration or is added next to the sweep tests; the implementer locates the exact home for the WC-19 sentence pin.
- Assumption: "the filter is on by default for a coordinator's run" is implemented as the command's default behaviour (the CLI cannot detect a coordinator; it has no Orca detection by contract rule D1), so the default applies to every `sweep run` and the host-wide read, if kept, is the explicit opt-in flag.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category, the user's own words in quotes, and the conflicting evidence. -->

- None
