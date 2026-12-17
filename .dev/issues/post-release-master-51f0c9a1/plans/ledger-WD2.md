# Ledger WD2
Writer WD2, guides D06, D07, D08, D12 under `docs/testing/master-51f0c9a1/user/`. Anchor 51f0c9a1 at `/tmp/pr-anchor-51f0c9a1`, CLI `/tmp/pr-anchor-venv/bin/{superclaude,ic}`.

## EDITED
| file | what changed (one line) | evidence (path:line at anchor, or command + result) |
|---|---|---|
| none | no existing file edited | n/a |

## CREATED
| file | purpose | evidence base |
|---|---|---|
| `docs/testing/master-51f0c9a1/user/D06-pr-submit.md` | `/sc:pr-submit` guide (supersedes v5.0.0 D07): defaults 4/6, `--merge-guard`, `--conflict-max-tier`, plan gate, head binding, push range | Tier A real runs of `fsm.parse_args`, `pr_head_ok`, `push_parent_ok`, `plan_gate_ok`, the script usage errors and `remediate.py gate` in a throwaway git repo (3 outcomes); `commands/pr-submit.md:46-55`; `SKILL.md:298-315,358-366`. Tier C written from those files, marked UNVERIFIED (not run: needs GitHub) |
| `docs/testing/master-51f0c9a1/user/D07-ccsession.md` | ccsession for users (supersedes v5.0.0 D08): lists, launch naming, `--ask`, origin rule, naming hook markers, `--classify`, `--mark`, `--agents`, `--prune` (dry run, refusals, typed confirmation, `--yes`), retention warning | whole Tier B built and run at `/tmp/d07` with a stand-in `claude` (incl. typed answers through `script`); Tier A in fresh HOME; `session_keep.py`, `retention.py`, `ccsession` functions cited by name/line |
| `docs/testing/master-51f0c9a1/user/D08-hooks-freshness-pragmatic.md` | hooks a user feels (supersedes v5.0.0 D09): 19 registrations, freshness gate, envelopes, auggie-first (new Augment proxy matcher), Pragmatic, Bash policy injection at SubagentStart, UV-only gate, session-init, Stop hook | `hooks.json` jq runs (19 commands, counts per event); Tier B script `/tmp/wd2-d08/test.sh` run against anchor scripts; UV-only gate matrix run; `git diff v5.0.0..anchor` of hook scripts |
| `docs/testing/master-51f0c9a1/user/D12-init-lite-ic.md` | `init-lite` and `ic` (supersedes v5.0.0 D16 for these two) | `/tmp/wd2-d12/test.sh` and `ic-steps.sh` run against anchor build (ic steps through a pseudo-terminal); `pyproject.toml:70-72`; `cli/ic.py`; `scripts/ic` |

## GAPS (found, not fixed; why)
| item | evidence | why not fixed |
|---|---|---|
| `ic` is not in `superclaude --help` and `superclaude ic` fails. Not a defect: `ic` is a separate console script | `pyproject.toml:70-72` (`ic = "superclaude.cli.ic:main"`); run: `superclaude --help | grep -c -w ic` prints 0, `superclaude ic` prints `Error: No such command 'ic'.` exit 2. Any doc that calls it `superclaude ic` or a CLI group is wrong | D12 states it up front. Docs owned by other writers: check for "ic group" wording |
| In a HOME with no `~/.claude/projects` folder, `ccsession --classify` and `--prune` print "a saved-name list could not be read" and "Some saved conversations could not be read" instead of saying the folder is missing | real run in empty HOME (Tier A Step 3 of D07 notes it); `session_keep.py:283-288,1002-1006` | product text, `src/**` out of scope |
| `ic` unknown-preset error names `~/.aienv` even when `AIENV` points elsewhere | real run: `ic: unknown preset 'nope' (expected $IC_PRESET_nope in ~/.aienv)` with `AIENV=/tmp/d12/aienv`; `scripts/ic:66` | product text, out of scope |
| `ccsession --help` ends with a "Tiers in this workspace" block only in Coder tier mode; output depends on the workspace | real `--help` run on this host shows it; the guide greps single lines so it is unaffected | not a defect; noted for the user page writer |
| `ccsession --prune`/`--list` retention text depends on managed settings (`/etc/claude-code/managed-settings.d/10-retention.json` on this host); guide D07 sets `CCSESSION_MANAGED_SETTINGS_DIR` to an empty folder to make it deterministic | `retention.py:68-112`; `session_keep.py:368-387` | by design; guide handles it |
| `hooks.json` registers `~/.claude/hooks/session-init.sh`, which `install_hooks.py:106` calls a "legacy script" (still copied from `src/superclaude/scripts/`) | `install_hooks.py:32-33,106,275-281`; `hooks.json:8` | naming only, works; out of scope |
| `/sc:pr-submit` merge-guard behaviour on reviewers and CI (design gates G4, G5) is stated by the command file itself to be unverified until the owner's disposable-PR run | `commands/pr-submit.md:94` | needs GitHub; recorded in D06 Step 13 |
| D06 sandbox reviewers: whether Augment or Codex review a fresh private repository is unknown; with neither the run ends `terminal_augment_no_response` | `SKILL.md:77,366` | needs GitHub apps; D06 says so |
| `docs/user-guide/ccsession.md` is being written by another writer; D07 does not read it and may differ in wording | brief | owner of that page should cross-check D07 outputs |

## UNVERIFIED (claims left out or marked, and why)
- D06 Tier C (Steps 7 to 13) and the Step 1 `diff` against a checkout, the Step 5 `plan_gate_refused` HALT in a session, all edge rows marked `[EXTERNAL]`: need GitHub and/or a Claude Code session. Written from `commands/pr-submit.md`, `SKILL.md`, `refs/merge-guard.md`.
- D06 Step 7 `gh repo create ... --source . --remote origin` wording and default-branch behaviour: standard `gh`/`git`, not run.
- D07 Step 1 passing doctor form (`✅ ccsession installed`): only the failing form was seen (empty HOME); passing text derived from `doctor.py:126-131`.
- D07 Tier C (real Claude session saved under its name), `ccsession-orca`, Orca tab titles, tier mode (`--tier`, `--model`, `--models-status`, `--refresh-models`, shim): not written; see "Not covered" in the guide.
- D07 edge-case rows (`--name` without value, `--mark ... agent` on a person's session, `CCSESSION_PERMISSIONS=bogus`, `CCSESSION_AGENT_KEEP_DAYS=45`): derived from code, not run. macOS: not run.
- D08 Tier C (Steps 15 to 17), Step 11 git variants of `session-init.sh`, Step 14 edge calls, and Claude Code's behaviour on exit 1 from the Pragmatic hook: not run.
- D12 Tier C Step 14 (`/sc:init-lite` in a session); bash 3.2 behaviour of `ic`.

## Notes on method
- Throwaway folders (left for the orchestrator): `/tmp/d07`, `/tmp/d08`, `/tmp/d12`, `/tmp/wd2-d07`, `/tmp/wd2-d08`, `/tmp/wd2-d12`, `/tmp/wd2-d12r.*`, `/tmp/wd2-sbx.*`, `/tmp/wd2-gate*`, `/tmp/d07-a.*`, `/tmp/d07-steps`, plus `mktemp -d` folders under `/tmp`. I removed `/tmp/d07` once myself (my own earlier test, guarded to `/tmp/*`) before the final run.
- I ran `git init`, `git add` and `git commit` only inside throwaway repositories under `/tmp` (plan-gate test, ccsession scratch repo, sandbox project); nothing in WT or the anchor was touched with git, and no GitHub, Orca or paid model call was made.
- Real `~/.claude` was not read or written by any run; the Pragmatic and installed-hook checks use stand-in files in throwaway HOMEs.
- Line numbers for `ccsession` and `session_keep.py` were taken from the anchor files as read in this session.
