# Ledger WA2a
Anchor: 51f0c9a1 (untagged, version metadata 6.1.0). Evidence commands ran against `/tmp/pr-anchor-venv/bin/superclaude` with a throwaway HOME per command. Captured `--help` text is in `/tmp/wa2a-help.PWZZrClt/` (temp, not deleted). Stub swarm runs wrote only under `/tmp/wa2a-swarm.jzOPZMjy/`.

## EDITED
| file | what changed (one line) | evidence (path:line at anchor, or command + result) |
|---|---|---|
| docs/user-guide/cli-groups.md | Dropped the 6.0.0-only title and intro; wording now says `master` (51f0c9a1) vs the `v6.1.0` tag; added an Audience column (User / Operator only) and legend; added rows for `asks`, `contract`, `estimate` | `superclaude --help` lists 19 commands incl. asks, contract, estimate; `git cat-file -e v6.1.0:src/superclaude/cli/{asks/commands.py,contract.py,estimate/cli.py,sweep/ledger.py}` all absent, so master only |
| docs/user-guide/cli-groups.md | `sweep`: `--run` default now says Run ledger fallback; added `sweep ledger` paragraph with all five flags, env var, exits 1 and 3 | `sweep ledger --help`; cli/sweep/commands.py:548-566 (fallback, BindingError exit 2 at :613-615); cli/sweep/ledger.py:388-407 (path), :595 `EXIT_LOCK = 3` |
| docs/user-guide/cli-groups.md | `observe`: added `--sweep-dir` and `--sweep-max-age` rows (default 1200, > 0) | `observe --help`; commands.py:104 `SWEEP_MAX_AGE_DEFAULT = 1200.0`; run `observe --sweep-max-age 0` gives a usage error |
| docs/user-guide/cli-groups.md | `issue-watch`: `--config` scope corrected (6 single-repo subcommands; `run-all` has `--config-dir`/`--state-dir`), added `slo`, `run-all`, `check-config --roles` | `issue-watch --help`, `slo --help`, `run-all --help`, `check-config --help`, and `--help` of init-state/once/status/reset (all carry `--config`) |
| docs/user-guide/cli-groups.md | `issue-pipeline`: listed all 19 subcommands (10 old + 9 new) and `route-floor check` with exit codes; one line per new verb | `issue-pipeline --help`; each of advance, claim-status, complete, handoff-create/-mark/-show, pending-list, publish-ok, steps-check, route-floor check `--help`; v6.1.0 tag has 10 `issue_pipeline_group.command(` |
| docs/user-guide/cli-groups.md | New sections `superclaude asks`, `superclaude contract`, `superclaude estimate` with subcommands, flags, defaults, exit codes read from code | `asks/commands.py:1-91`, `asks/net.py:50-121`, `asks/relay.py:1-60`, `contract.py:80-284`, `estimate/cli.py`; all `--help` outputs |
| docs/user-guide/orchestrator-mode.md | Added `asks` and `contract keep` rows to "The pieces" | WORKER-CONTRACT.md:153-157, :300-301 |
| docs/user-guide/orchestrator-mode.md | Fixed `--run` default row (Run ledger fallback; exit 2 only with no ledger) | cli/sweep/commands.py:548-566, :613-615 |
| docs/user-guide/orchestrator-mode.md | Allowlist stated as 12 templates over 7 verbs | cli/sweep/probes.py:61-86 (12 tuples, comment "12 templates, 7 verbs") |
| docs/user-guide/orchestrator-mode.md | "Twelve sections" became thirteen with the always-printed asks section, header ledger source line and `Last complete ask scan` line | cli/sweep/report.py:767-781 (`SECTIONS`, 13 entries), :87 `ASKS_HEADING`, :264, :293 |
| docs/user-guide/orchestrator-mode.md | `working` limit rewritten: it is produced under four conditions; non-null agentWait is waiting-on-a-person and its meaning stays UNVERIFIED | cli/sweep/classify.py:289-312 (waiting_signal), :339-356 (`_rule_working`); report.py:78 (stalled/fenced still not observed, bullet left as is) |
| docs/user-guide/orchestrator-mode.md | New subsections "Ask relay", "Keeping the return contract", "`/sc:coordinator`" pointer; never-as-worker list extended | WORKER-CONTRACT.md:24, :145-157, :300-301; commands/coordinator.md:14-16, :67 (no flags, Wave 0 only). Link to `commands.md` has no anchor on purpose |
| docs/user-guide/observer.md | Orca CLI discovery: `orca-ide` then `orca`, validated by `skills list` containing `orca-cli`; sweep uses `orca-ide` or `ORCA_CLI_COMMAND`; troubleshooting row updated | install_user_setup.py:42 `_ORCA_CLIS`, :291-314 `_find_orca`; observe/adapter.py:21,352; sweep/probes.py:291-292 |
| docs/user-guide/observer.md | Fixture example: added the real extra window lines (`sweep file: age ..., stale`, `source counts`, baseline line) with a note | `observe --once --fixture base --width 116 --ascii` output; observe/view.py:140, :1048-1059, :1436-1438 |
| docs/user-guide/run-ledger.md | Safe-failure guard wording made exact; added the `last_scan_at` field written by `asks relay` | cli/sweep/ledger.py:360-372 (guard), :516-518, :524-551 |
| docs/swarm/command-reference.md | Replaced the failing `scaffold ... \| swarm validate -` example with `--output job.json` then `validate job.json`; fixed the `--output` flag row | Ran it: `Error: Invalid value for 'JOBSPEC_PATH': File '-' does not exist.` exit 2; `scaffold --output job.json` then `validate job.json` printed `validate: job.json OK` exit 0 |
| docs/swarm/README.md | Removed wrong line cites `__init__.py:172-179` / `main.py:430` | `swarm/__init__.py` is 170 lines; registration is `main.add_command(swarm_group, name="swarm")` at cli/main.py:563-564 |
| docs/swarm/lens-catalog.md | Added a caution under the lens table: `/sc:reflect --merge`, `/sc:research --extend`, `/sc:troubleshoot --merge-hypotheses`, `/sc:document --apply` are not listed in those commands at master | lenses/{spec_completeness,feasibility_probe,troubleshoot_hypothesis,doc_completeness}.py print them; `grep` of those flags in commands/{reflect,research,troubleshoot,document}.md returns 0 hits |

## CREATED
| file | purpose | evidence base |
|---|---|---|
| (none) | | |

## GAPS (found, not fixed; why)
| item | evidence | why not fixed |
|---|---|---|
| docs/swarm/release-notes-v1.md:184,190,195,210,222,230,305 shows `superclaude swarm run --custom-prompt-dir <dir> ...` as a valid command and "mixing `--lens` with `--custom-prompt-dir`" | `swarm run --help` has no such flag (anchor); command-reference.md already says the directory is the JobSpec field `custom_prompt_dir` with `"lens": "custom"` | Historical release note, report only (brief) |
| Lens next-command templates point at flags the target commands do not document: `/sc:reflect --merge`, `/sc:research --extend`, `/sc:troubleshoot --merge-hypotheses`, `/sc:document --apply` | cli/swarm/lenses/{spec_completeness.py:52,feasibility_probe.py:52,troubleshoot_hypothesis.py:57,doc_completeness.py:52}; zero hits in the four command files | Product code under src/ (read-only). Docs carry a caution note instead |
| `swarm validate-lenses --help` says "five-assertion" while the validator runs six; `swarm run --help` says `--transport` "openai_compat (default, FR-022)" while `--lens` text says default is stub | `/tmp/wa2a-help.PWZZrClt/swarm-validate-lenses.txt`, `swarm-run.txt`; cli/swarm/lenses/_validate.py:4-6 | Help text is product code; docs (command-reference.md, lens-catalog.md:170) already state the right behaviour |
| docs/swarm/observability-procedure.md:94 cites `logging_.py:167,186` | Lines 165-170 and 184-188 of logging_.py are docstring text describing the Markdown line shape, not the renderer (`_render_markdown`) | Cite is close and describes the right behaviour; not worth a line-number edit that would rot |
| `superclaude estimate rebuild --projects` help prints the caller's HOME in its default | `/tmp/wa2a-help.PWZZrClt/est-rebuild.txt` | Cosmetic help behaviour; docs say `$HOME/.claude/projects` |
| `issue-watch run-all --worktrees-dir` default is the hard-coded `/home/coder/workspaces/worktrees` | `run-all --help`; scan S1 cites issue_watch/generate.py:42 | Product code; docs say to pass your own path elsewhere |
| README.md and commands.md still carry the stale sweep text (`twelve sections`, no-bound-Run message, `working` never produced, 10 allowlist commands) | S1 section 2: commands.md:611,618,622,630 | Not my files (WA2b owns commands.md; WA1 owns README.md). Orchestrator-mode.md now has the correct description to link to |
| `docs/user-guide/commands.md` has a `/sc:coordinator` section already, so the pointer could link to its anchor | `### \`/sc:coordinator\` - Project Coordinator Session (Skeleton)` at commands.md:432 | Brief says not to invent an anchor; link is to the page only |

## UNVERIFIED (claims left out or marked, and why)
- `asks relay --send` against a live Orca, `asks install-net` (creates an Orca automation), `contract keep` writes and exit codes beyond `--check`, and all `estimate` verbs (read GitHub and the owner's transcripts): not run. Pages say UNVERIFIED where the exit codes or outputs are not read from code.
- What a non-empty Orca `agentWait` value means: never captured (classify.py:289-293 comment). Page says so.
- `observe --sweep-dir`: whether a folder other than `<checkout>/.dev/sweeps` is accepted was not tested; page keeps the existing wording.
- observer.md time-bound sentence about the owner's host crontab on 2026-12-03 was left as written (not checkable here).
- Anchor-less link to `commands.md` for `/sc:coordinator`, by design.
- Not edited because they matched the anchor or were unchanged: docs/swarm files other than the three above (flag and command grep found no `swarm` flag the real `--help` rejects; stub runs of scaffold, run `--lens`/spec file/`--stdin`/`--resume`/`--force-relens`, status (incl. `--watch`), logs (`--md`, `--jsonl`, `--tail`), kill and attach exited 0 as documented; `validate-lenses` printed `registry OK (9 entries inspected, 8 validated)`).
- Side effect to disclose: `superclaude observe --once` (live, no `--fixture`) reached a real Orca on this host and read worker counts only; it wrote nothing.
