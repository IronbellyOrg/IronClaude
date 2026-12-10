# Ledger WD3
## EDITED
| file | what changed (one line) | evidence (path:line at anchor, or command + result) |
|---|---|---|
| (none) | no existing file was edited | n/a |

## CREATED
| file | purpose | evidence base |
|---|---|---|
| docs/testing/master-51f0c9a1/user/D09-reflect.md | `superclaude reflect` (contract-status, run with stub transport and a stand-in `claude`) and `/sc:reflect`; supersedes v5.0.0 D12 | Steps 1-17 and edge rows run at the anchor (`/tmp/pr-anchor-venv/bin/superclaude`, throwaway HOME, sandbox repo on branch `integration`); the guide's Tier B bash blocks were extracted and re-run in order; code cites `cli/reflect/{commands,config,runner,contract,models}.py`, `ensemble.py` (unchanged since v5.0.0), `commands/reflect.md`, `SKILL.md` |
| docs/testing/master-51f0c9a1/user/D10-swarm.md | `superclaude swarm` incl. the free `--transport stub` path (default and explicit); supersedes v5.0.0 D14 (wizard part moved to D13) | Steps 1-16 and edge rows run at the anchor; guide blocks extracted and re-run in order (Step 13 TUI checked separately under `script`); cites `cli/swarm/commands.py`, `tmux.py`, `tui.py`, `preflight.py` |
| docs/testing/master-51f0c9a1/user/D11-eval-harness.md | `superclaude eval` and `/sc:cli-eval`; supersedes v5.0.0 D15 | Steps 1-14 and edge rows run at the anchor against two throwaway homes (empty `.claude`; `.claude/settings.json` built from `hooks.json`); guide blocks diffed identical to the run script; real summary files read: reports land in `<output-dir>/.dev/eval-runs/<date>/<run-id>/`; cites `cli/eval/commands.py`, `config.py`, `artifact_layout.py` |
| docs/testing/master-51f0c9a1/user/D13-cleanup-audit-swarm-wizard.md | `/sc:cleanup-audit` and `/sc:swarm-wizard`; replaces v5.0.0 D13 (removed CLI groups) | Steps 1-9 run at the anchor (CLI surface, removed group, `install --list`, `repo-inventory.sh` on a fixture repo, wizard stub practice run replayed by hand); Tier C steps derived from `commands/{cleanup-audit,swarm-wizard}.md`, the two SKILL.md files and refs, marked UNVERIFIED |

## GAPS (found, not fixed; why)
| item | evidence | why not fixed |
|---|---|---|
| `superclaude reflect run --isolate-reviewers` misses a lone unstaged edit when it is the first line of `git status --short` | `cli/reflect/config.py:78` (`_git` returns `.strip()`ped stdout) and `:141` (`line[3:]`): ` M app.txt` becomes `M app.txt`, path read as `pp.txt`. Real runs: unstaged `app.txt` only gives `audit_tree_dirty: false`, verdict pass; staged edit gives `blocked (dirty)`; two unstaged files (`app.txt`, `b.txt`) give `blocked (dirty)` | product code (`src/**`) is out of scope for edits; guide Step 13 uses a staged edit and records the defect |
| Wizard skill text says fresh inline `swarm run` writes no `done.json` | `skills/sc-swarm-wizard-protocol/SKILL.md:149-150,197`; `refs/cli-contract.md:94-95,100,124`; `refs/run-monitor-summarize.md:61-62,106`. Real run at the anchor: `done.json` present after a fresh `--lens` run (`cli/swarm/commands.py:2272-2284`) | installed primitive text; out of scope. Effect is small (it only tells the model not to wait on the file) |
| `eval run --help` says `--output-dir` "Defaults to `.dev/eval-runs/<run-id>/`" | `cli/eval/commands.py:1603` vs `:1331-1340` (real folder has the `<YYYY-MM-DD>` level; Step 14 of D11) | product text; out of scope |
| `eval run` leaves an empty run folder with `homes/` when the suite or `--eval` id is unknown | `commands.py:1753-1811`; real run D11 Step 11 and edge row | observed-as-coded (also noted in v5.0.0 guide); product behaviour |
| Scan S6 said D15:22 puts eval output "directly in `--output-dir`" | D15 line 22 already says `<output-dir>/.dev/eval-runs/<date>/<id>/`; real run of D11 Step 8 confirms the nested path | scan note was wrong; no doc defect. D11 states the real location |
| cleanup-audit templates name batch reports `.claude-audit/pass{N}/batch-NN.md`; the command text says only "per-batch reports" under `.claude-audit/` | `skills/sc-cleanup-audit-protocol/templates/pass-summary.md:97-98` vs `commands/cleanup-audit.md:127-132` | prompt-protocol text; D13 asks the tester to record the real names |
| Inventory script groups `tests/test_app.py` under `backend` | `scripts/repo-inventory.sh:121-143` (`*.py` rule before `*test*`) | product script; recorded as observed-as-coded in D13 |
| Em dashes remain in the four guides | the guide template's title, `### Step N — ...` headings and `Pass/Fail ... — notes:` lines use them; real program output quoted in code blocks also contains them (`_NullLifecycleExecutor active — ...`, `coverage gate FAILED — ...`, `(none — no SCOPE.md ...)`) | brief rule 6 says no em dashes; heading and Pass/Fail lines follow the template. A mechanical pass over prose (not code blocks) could convert them if the orchestrator wants; I did not use `sed -i` on freshly written files |

## UNVERIFIED (claims left out or marked, and why)
| item | why |
|---|---|
| D09 Steps 18, 19, 20 (real `claude` scorer, live T2 proxy reviewers, `/sc:reflect` session) | needs `claude` and paid model/proxy; expected results marked UNVERIFIED with code-derived part |
| D10 Step 17 (real proxy run) and the interactive `attach` of Step 15 | needs proxy credentials, paid model calls; interactive tmux attach needs a hand-held terminal |
| D10 Step 13 on a hand-held terminal | run only under a pseudo-terminal (`script`); two frames observed; text says so |
| D11 Step 15 (`/sc:cli-eval run` session), edge rows for Ctrl-C, non-Linux host, `/sc:cli-eval` with no argument or with `--unattended` and no `--report-dir` | needs a Claude Code session or a non-Linux host; marked UNVERIFIED |
| D13 Steps 10-16 (both slash commands in Claude Code), non-git `find` fallback edge row | model-text protocols; marked UNVERIFIED with the text rule that should hold |
| D13 Step 3 installed-marker glyph after a real install | author ran `install --list` only in a fresh home (all `not installed`) |
| D13 Step 4 and Step 6 installed paths (`~/.claude/commands/sc/...`, `~/.claude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh`) | author ran the package copies under `site-packages`; no install was run (brief forbids it). Fallback path is given in the guide |

## Process notes
- Throwaway homes were used for every `superclaude` call. One early read-only `grep -c 'mcp__auggie__' ~/.claude/settings.json` (D15 Step 7 text) ran once against the real home before I noticed it; it printed only a count.
- Before the coordinator's /tmp-guard rules arrived I removed my own scratch (`/tmp/d09`, `/tmp/d10`, `/tmp/d11`, `/tmp/eval-runs/t1..t7` from earlier runs) with `rm -rf`. After the rule, all runs used scripts under `/tmp/wd3` with the guard.
- Scratch left for the orchestrator to remove: `/tmp/wd3` (scripts, outputs, `d13/`, `home-d13/`), `/tmp/d09`, `/tmp/d10`, `/tmp/d11`, `/tmp/eval-runs/t1..t7` (including `t7/*` subfolders), and the `mktemp -d` homes `/tmp/tmp.*` created by my early commands (for example `/tmp/tmp.4SBi0bAHJi`, `/tmp/tmp.DNrPDUTHaa`, `/tmp/tmp.vbKi4su8ds`). Do not remove other people's folders under `/tmp/eval-runs` (for example `t04_11_...`).
