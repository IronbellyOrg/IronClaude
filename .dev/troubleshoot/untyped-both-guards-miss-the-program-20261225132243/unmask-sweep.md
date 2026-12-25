# Sibling sweep card (hardening check HC3)

Status: FAIL. The fixtures pass, but the sweep does not cover the whole family of names, so full coverage cannot be asserted.

| Field | Value |
|---|---|
| anchor_failure | A call of the Orca program under the name `orca-ide` passes both guards (Run 1; Run 5 column `old`) |
| sibling_family_discovery_method | Exact search for the second name across `src`, `plugins`, `scripts` and `docs`; reading of the hits in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`; file search for installed program files in `/usr/local/bin`, `/usr/bin` and `~/.local/bin` |
| K_true | 4 names: `orca`, `orca-ide`, `orca-dev`, `orca.cmd`. Sources: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:294` ("Orca CLI (names: orca \| orca-ide \| orca-dev)"), `:1696` (the recorded defect lists `orca-ide`, `orca-dev` or `orca.cmd`), `:1585` (`orca-dev` in a development checkout of Orca, `orca-ide` on Linux, `orca` elsewhere). A fifth, open-ended member: any name set in the environment variable `ORCA_CLI_COMMAND`, which the sibling hook `src/superclaude/hooks/scripts/run-ledger-record.sh:40` accepts |
| K_swept | 2 names: `orca` (unchanged) and `orca-ide` (added by the chosen fix) |
| coverage_proof | Not available. Run 5 shows `orca-dev agent launch`, `orca.cmd agent launch`, `orca-dev worktree create --name x` and `orca.cmd worktree create --name x` exit 0 before and after the fix. On this machine the file search found only `~/.local/bin/orca`; no `orca-dev` or `orca.cmd` file was found in the three folders searched, which lowers the practical exposure here but is not a proof for other machines |
| positive_fixture | `orca-ide agent launch` and `/opt/Orca/resources/bin/orca-ide agent launch`: launch guard exit 2 with the fix. `orca-ide worktree create --name x` and its path form: worktree guard exit 2 with the fix (probe5.out) |
| sibling_negative_fixture | `orca-idex agent launch`, `cat notes/orca-ide.md`, `orca-idex worktree create --name x`: exit 0 with the fix. The match is on the whole base word, never on a part of a word |
| full_artifact_mixed_fixture | `orca-idex status; cat notes/orca-ide.md; orca-ide agent launch`: exit 2 with the fix. The same without the real call (`...; orca-ide status`): exit 0. `orca-idex worktree create --name x; orca-ide worktree create --name y`: exit 2; with `--agent claude --prompt t` on the real call: exit 0 |
| severity_assertions_by_consumer | Launch guard to Claude Code: refuse (exit 2) for a forbidden call under either swept name, continue (exit 0) otherwise. Worktree guard to Claude Code: refuse (exit 2) for a create without `--agent` under either swept name, continue (exit 0) otherwise, never exit 1 (`src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:11`) |
| heuristic_cost_rationale | Both guards judge a command by its words, which is a heuristic over shell text. The chosen fix keeps today's heuristic and adds one exact name; the cost is new refusals for harmless commands that name the second program (`which orca-ide`), the same cost the first name already has |

## Why the status is FAIL and not PASS

The rule for this check asks that the sweep cover the full family of sibling names. Issue 1853 and its acceptance criteria name only `orca-ide`, and the issue's own analysis lists the other names as a low-severity item left unseen (`.dev/issues/1853/analysis/analyze-scripts.md:22`). The chosen fix follows that scope. Two documented names stay unseen by both guards after it.

What would turn this into PASS: adding `orca-dev` and `orca.cmd` to both guards with the same two mechanisms (it widens the issue's scope and needs a way to hold more than one second name in the launch guard pattern without a new bracket), or a written decision by the owner that those names are outside what the guards must see.

Also unseen, by design of a guard that reads names (stated in the chosen fix's Risks): other letter case, a renamed copy, a name built from a variable, and a command passed through `bash -c`, `eval` or `xargs`.
