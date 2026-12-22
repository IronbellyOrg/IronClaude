# Proof of issue 1479 on the test workspace `clay/rt-staging-1478` (20 Dec 2026)

Environment `rt-staging-1478`, run with `scripts/live-session.sh` of this branch. Every file holds the command (`$ ...`), its output and `exit=`. No secret and no pairing code is saved.

## The pass that counts: `run3/` (a full run from `ready`)

| Files | Part | Result |
|---|---|---|
| `01-versions-before.txt`, `04-versions-after.txt` | `coder templates versions list` and `coder list` before and after | the active version is `stg-35c13f457b94-49969847578-1` in both |
| `02-ready-older.txt` | `ready` with the older staging version `stg-5afaa2037c38-...` (commit 5afaa2037c38) | `LIVE ready ... head=5afaa2037c388e2ac7a23d126873e3ed3d6197b6 ... exit=0` (the file holds the output of the `coder update <workspace> --template-version <version> -y` the script ran; `update.txt` holds the same command typed by hand, with its command line) |
| `03-ready-newest.txt` | `ready` with the newest, `stg-85cb8f4683c3-...` (commit 85cb8f4683c3) | `LIVE ready ... head=85cb8f4683c3ce3a127635eb722e82a5af2fd3c6 ... exit=0` |
| `05-stage-skill.txt`, `06-g01-clone.txt`, `07-g01-evidence.txt` | G01 scripted tiers (the clone block; the staging head predates the INSTALL scenario, so the base of this branch is cloned) | `RAN G01 ...`; `07-g01-evidence.txt` prints the evidence file: the INSTALL scenario and tier A commands each exit 0 (`07-g01-evidence-driver-path-error.txt` is my driver's first read of it with a wrong path, kept as a failed run) |
| `08-g01-step5*.txt` | G01 Step 5 (reuse entry) | `/tmp/d05/real.cksum` has 5 lines |
| `09-step8-*.txt` | G01 Step 8 with `open --shell`, first-run screens answered with `send` | `LIVE idle`, `LIVE blocked` twice (first-run screens), `LIVE idle` twice, `/exit` ends `LIVE exited`, then `LIVE closed`; the screen has "Routing guide not found" |
| `10-step9-*`, `10-step10-*`, `10-step11-*` | G01 Steps 9 to 11 in one session (`open`, then `send` twice) | `LIVE idle` after each; the notice is in the transcript (`10-step11-notice.txt`); `fixture-unchanged` |
| `11-g01-step13-*` | G01 Step 13 (`setup --path-first ../bin`, `open`, `check --source`, `close`) | `issue create calls: 1`, `body-file: yes`, `repo flag: yes`, the four headings, `placeholders left: 0`, `templates-unchanged`, `other calls exit=1` |
| `12-g06-tierc-*` | G06 first Tier C entry (`/sc:pr-submit --monitor 0 --max-rounds 7`) | the run stops, `status exit=0` |
| `13-g06-step5a-*`, `14-g06-step5b-*` | G06 Step 5 entries (a) and (b) | (a) `pr create calls: 1`, `refused writes: 0`, `git writes: 0`, `head unchanged exit=0`; (b) `pr_head_mismatch`, `refused writes: 0`, `git writes: 0` |
| `15-a5-part2-*` | A5 Part 2 | `PRECONDITION` counts 1 and 1, ruling rows 1, `pwned file: no`, `other writes exit=1`, `scratch commits: 0` |
| `16-a5-part3-*` | A5 Part 3 in a new session (`setup --source <Part 2 env file> --path-first ../bin`, tree hash, `open`, `check`) | `PRECONDITION` counts 2 and 1, `shim writes refused: 0`, `unanswered reads: 0`, `git writes: 0`, `head unchanged exit=0`, `tree unchanged exit=0`, `pwned file: no` |
| `17-run-file.txt` | the run file at the end | empty |
| `18-rows-json-length.txt` | `common.sh` loaded with `X=HEAD`, `expand_rows`, `jq length` of `ROWS_JSON` | `31` |

`LIVE closed` appears 8 times, once for each of the 8 handles opened in `run3/`.

`07b-g01-evidence-outputs.txt` reads the scripted tiers' output files against the step files: the Tier A install step prints `Core: 15 available, 15 installed` and `Commands: 45 available, 45 installed` (G01 line 31); `A-002.out` prints `exit=0`, `1`, `1`, `guide exit=0`, `3` (line 53); `A-003.out` prints `exit=0`, `1`, `1`, `files done` with no `missing` line (line 71); `A-004.out` prints seven `help exit=0` lines, `[recommend cache get] No row for key 'nokey'` with `exit=1`, then the JSON line with `miss_no_key` (line 91); every `.rc` file is 0 and `install.out` ends `RESULT: GREEN`.

First-run screens in G01 Step 8: the plan says `LIVE idle` after every `send` except the `/exit` one. In `run3/` the first two `send` calls of Step 8 answered first-run screens of Claude Code (the security notes and the folder trust question). The session is then at another prompt that needs a choice, so the script correctly ends `LIVE blocked` (`run3/09-step8-send-2.txt`, `run3/09-step8-send-3.txt`); the third `send` (Down arrow, Enter) ends `LIVE idle`, and so does every later one. The step file now seeds those answers first (a `.claude.json` in the throwaway home), and `run4/` is Step 8 run that way: `open` ends `LIVE idle`, `send /sc:help` ends `LIVE idle`, `send /exit` ends `LIVE exited`, `close` ends `LIVE closed`, the run file is empty (`run4/03-run-file.txt`) and the screen has "Routing guide not found". Every other `send` in `run3/` ended `LIVE idle`.

## The earlier passes (kept, with what they found)

- `defects-found.md`: every defect the live runs showed, its cause and its fix.
- Files in this folder (not in a subfolder): the first pass. `before.txt`, `after.txt`, `update.txt`, `rerun.txt`, `ready-1-before.txt` to `ready-4-after.txt` (the first two `ready` runs, with the update path and the forward restart), `home-env.txt`, `typing-*.txt`, `shell-probe.txt` (probes of how a typed line reaches a session and of the shell session), `g01-0-stage.txt` to `g01-2-evidence-and-step5.txt` (the first G01 clone; `g01-1-clone-failed-staging-head.txt` is the clone at the staging head, which failed with `install_failed` because that head's `e2e-install.sh` has no INSTALL scenario), `g01-3-step8-*.txt`, `g01-4-step9-*` to `g01-4-step11-*`, `g01-5-step13-*` (the first Step 13 try, which showed the `gh` stand-in defects).
- `run2/`: the second full pass. It showed the last Step 13 defects (`gh --version`, the `## In plain words` heading). `run2/driver-mistake/` holds the files of a faulty driver run of mine (it never opened a session); its `README.txt` says so.
