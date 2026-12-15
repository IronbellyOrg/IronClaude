# E2E Test Guide, `/sc:cleanup-audit` and `/sc:swarm-wizard` (`v6.4.0`, tag f06c16c61)

Anchor: v6.4.0 (tag f06c16c61; `superclaude --version` prints 6.4.0). Supersedes `docs/testing/master-51f0c9a1/user/D13-cleanup-audit-swarm-wizard.md`, which stays as history.

> **What changed since the master-51f0c9a1 guide.** No behaviour of the two commands: `git diff 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998 v6.4.0` is empty for `commands/cleanup-audit.md`, `commands/swarm-wizard.md`, `skills/sc-cleanup-audit-protocol/` and `skills/sc-swarm-wizard-protocol/`. Steps 1 to 9 and the inventory edge case were re-run at the tag (editable install, `env -i` throwaway home, fixture in `/tmp/d13`) and printed the expected results below. Edited: the version line, the command list and count in Step 1 (20, with `engine` between `doctor` and `estimate`), and the install counts in Step 3 (41 commands, 33 skills; agents stay 45). The wizard's out-of-date `done.json` text is still present at the tag (`SKILL.md:149,197`; `refs/cli-contract.md:94,100,124`; `refs/run-monitor-summarize.md:62,106`), and the inline run in Step 9 still writes `done.json`.

- **Supersedes:** `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md`. That guide described three command-line groups (`superclaude prd`, `superclaude cli-portify`, `superclaude cleanup-audit`) that no longer exist; Step 2 below shows the `cleanup-audit` one is gone. Only the slash command `/sc:cleanup-audit` ships. The wizard part is new here (the v5.0.0 swarm guide `D14-swarm.md` carried it as its Step 18; it moved here from `D10-swarm.md`). `/sc:prd` and `/sc:cli-portify` are not covered by this guide.
- **Capability:** `/sc:cleanup-audit` is a Claude Code command that runs a read-only, multi-pass audit of a repository (Pass 1 surface scan, Pass 2 structural audit, Pass 3 cross-cutting comparison) and writes evidence-backed cleanup recommendations to `.claude-audit/`; it changes no repository file. `/sc:swarm-wizard` is a Claude Code command that interviews you in plain language, picks the settings for `superclaude swarm`, always proves them with a free stub practice run, and only then offers a real run.
- **Audience:** end user
- **Source of truth (all paths at the tag, `src/superclaude/...`):** `commands/cleanup-audit.md`; `skills/sc-cleanup-audit-protocol/SKILL.md`, `scripts/repo-inventory.sh`, `rules/`, `templates/`; `agents/audit-{scanner,analyzer,comparator,consolidator,validator}.md`; `commands/swarm-wizard.md`; `skills/sc-swarm-wizard-protocol/SKILL.md`, `refs/{cli-contract,interview,run-monitor-summarize}.md`; `cli/main.py` (command registration); `cli/swarm/commands.py`, `cli/swarm/preflight.py:117,142`; `superclaude --help`, `superclaude install --list`
- **Est. time:** Tier A: 2 minutes. Tier B: 5 minutes (no model, no network). Tier C: 30 to 60 minutes (not run by the guide author).

## Which steps need what

| Tag | Meaning |
|---|---|
| `[FREE]` | Read-only. Writes nothing. |
| `[LOCAL-WRITE]` | Writes only under `/tmp/d13`. No model, no network, no GitHub, no Orca. |
| `[CLAUDE-SESSION]` | Needs the `claude` CLI logged in and the IronClaude commands installed; model use. |
| `[PROXY]` | Needs T2 proxy credentials from your operator; paid model calls. |

Tier A and Tier B (Steps 1 to 9) were run by the guide author at the tag against a throwaway home. Tier C (Steps 10 to 16) was **not run**: both commands are prompt protocols whose output is model text, so those steps check STOP rules, output paths and what must stay untouched. Their expected results are `UNVERIFIED (not run: needs a Claude Code session and model use)` with the code-derived expectation spelled out.

## Preconditions

- `superclaude` at this build installed for your user. `superclaude --version` prints `SuperClaude, version 6.4.0` (the tag v6.4.0, commit f06c16c61).
- A throwaway home for every `superclaude` command in Tiers A and B. Define this once in your terminal (it changes nothing outside your shell session) and read every `superclaude` below as `sc`:

  ```bash
  sc() { HOME="$TH" superclaude "$@"; }; TH=$(mktemp -d)
  ```

  (The guide author ran every step with a throwaway home.)
- `git` and `sh` on your `PATH`. A bash shell. `/tmp/d13` does not exist (`[ ! -e /tmp/d13 ] && echo OK` prints `OK`). Every file Tier B and Tier C create is under `/tmp/d13`.
- Step 6 and 7 use the inventory script of the cleanup-audit skill. Its installed path is `~/.claude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh`; if you have no install, use the same file under the `site-packages` folder of your IronClaude install (`<install dir>/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh`). The guide author ran the package copy. Reading it writes nothing.
- Tier C only: the `claude` CLI on your `PATH` and logged in, the IronClaude commands installed in your `~/.claude`, and `uv` on your `PATH` (the wizard runs the swarm CLI only as `uv run superclaude swarm ...`, `SKILL.md` front matter `allowed-tools`). Tier C sessions use your real `~/.claude`: Claude Code keeps them in your normal history and the installed hooks write their usual state and log files. No step installs or edits anything under `~/.claude`.
- Step 16 only: proxy credentials issued by your operator in your shell: `T2ProxyUrl`, `T2ProxyKey` and at least one `T2Model01`.

## What you're verifying

- The command-line group `cleanup-audit` is gone (`superclaude cleanup-audit` is an unknown command); the slash command `/sc:cleanup-audit` ships with its skill and its five audit agents.
- The cleanup-audit inventory script applies the default scope floor (hidden paths, `_bmad/`, `_bmad-output/`, `_planning-input/`, `.claude-audit/` are never audited), honours extra `EXCLUDE:` lines from `.claude-audit/SCOPE.md`, and aborts on a bad pattern or a missing target.
- `/sc:cleanup-audit` is read-only: it writes only under `.claude-audit/` (plus `<report-dir>/return-contract.yaml` under `--unattended`) and never edits, deletes or moves a repository file. `--unattended` without `--report-dir` is refused before any work.
- The wizard's practice run is a plain `superclaude swarm run --lens ... --transport stub` run: a target with fewer than 50 non-whitespace bytes stops it before dispatch; a good target gives exit 0, `state: terminal` and a `return-contract.yaml`.
- `/sc:swarm-wizard` stops on a too-small target, always runs the stub practice run first, asks before any real run, and returns `status: cancelled` when you decline.
- **Observed-as-coded at the tag** (record, do not mark FAIL):
  - In the inventory script, a test file written in Python (`tests/test_app.py`) is grouped under `backend`, not `tests`, because the `*.py` rule comes first (`repo-inventory.sh` function `classify_domain`, lines 121-143; Step 6). A file reaches the `tests` group only when its name contains `test` or `spec` and it matches none of the infrastructure, frontend or backend patterns before it.
  - **The wizard's own reference text is out of date on one point.** `refs/cli-contract.md`, `refs/run-monitor-summarize.md` and `SKILL.md` (Wave 4 and the error table) say a fresh inline `swarm run` does not write `done.json`. At the anchor it does (Step 9 prints `done.json present`; `D10-swarm.md` Step 6 and 8 show its content). The wizard text only tells the model not to wait on that file, so the practical effect is small, but the statement is wrong.
  - The Pass summary template names batch reports `.claude-audit/pass{N}/batch-NN.md`, while the command text says only "per-batch reports" under `.claude-audit/`; check the file names you actually get and record them.

## What changed since the v5.0.0 guide (D13)

| Item | v5.0.0 guide | This guide (v6.4.0) | Evidence |
|---|---|---|---|
| `superclaude cleanup-audit run` | the main subject (Steps 10, 11, 15) | removed: `Error: No such command 'cleanup-audit'.`, exit 2 | Step 2 (real run) |
| `superclaude prd`, `superclaude cli-portify` | covered | not in `superclaude --help` (20 commands, listed in Step 1) | Step 1 (real run) |
| `/sc:cleanup-audit` | not covered | covered; also has `--unattended` / `--report-dir` worker mode | `commands/cleanup-audit.md` Usage and "Unattended mode" |
| `/sc:swarm-wizard` | Step 18 of `D14-swarm.md` | covered here | `commands/swarm-wizard.md` |

---

## Steps

### Tier A: free smoke (read-only)

#### Step 1, The command-line surface `[FREE]`

**Do:**

```bash
superclaude --version
superclaude --help | sed -n '/^Commands:/,$p' | awk '{print $1}' | tr '\n' ' '; echo
```

**Expected result:**

```text
SuperClaude, version 6.4.0
Commands: asks contract doctor engine estimate eval init-lite install install-skill issue-pipeline issue-watch mcp observe recommend reflect review swarm sweep update version
```

Twenty commands (`engine` is the one added since the master-51f0c9a1 guide). There is no `cleanup-audit`, `prd` or `cli-portify`. (source: real run at the tag)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2, The `cleanup-audit` command-line group is gone `[FREE]`

**Do:**

```bash
superclaude cleanup-audit; echo "exit=$?"
superclaude cleanup-audit --help; echo "exit=$?"
```

**Expected result:** both commands print the same text:

```text
Usage: superclaude [OPTIONS] COMMAND [ARGS]...
Try 'superclaude --help' for help.

Error: No such command 'cleanup-audit'.
exit=2
```

(source: real run at the tag)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3, The slash commands, skills and audit agents are in the package `[FREE]`

**Do:**

```bash
superclaude install --list | grep -E 'cleanup-audit|swarm-wizard|/audit-|^   audit-'
```

**Expected result:** (in a fresh throwaway home every line ends `⬜ not installed`; after your own install the marker differs, which the guide author did not run)

```text
   /cleanup-audit        ⬜ not installed
   /swarm-wizard         ⬜ not installed
   audit-analyzer                      ⬜ not installed
   audit-comparator                    ⬜ not installed
   audit-consolidator                  ⬜ not installed
   audit-scanner                       ⬜ not installed
   audit-validator                     ⬜ not installed
   sc-cleanup-audit-protocol           ⬜ not installed
   sc-swarm-wizard-protocol            ⬜ not installed
```

The same listing also reports `Commands: 41 available`, `Agents: 45 available` and `Skills: 33 available` for this build (and `Core: 15 available`, `Templates: 53 available`). (source: real run at the tag; the files exist in the package under `commands/`, `agents/` and `skills/`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 4, The command headers `[FREE]`

**Do:** (from an installed copy, or the same files under `<install dir>/superclaude/commands/`; the author ran the package copy)

```bash
grep -n '^name:\|^allowed-tools:\|^argument-hint:' ~/.claude/commands/sc/cleanup-audit.md ~/.claude/commands/sc/swarm-wizard.md
```

**Expected result:**

```text
<path>/cleanup-audit.md:2:name: cleanup-audit
<path>/cleanup-audit.md:6:allowed-tools: Read, Glob, Grep, Bash, TodoWrite, Task, Write, Skill
<path>/swarm-wizard.md:2:name: swarm-wizard
<path>/swarm-wizard.md:7:argument-hint: "[--goal <text>] [--target <path>] [--output <dir>] [--real] [--detached] [--advanced] [--yes]"
```

(source: real grep at the tag; `commands/cleanup-audit.md:2,6`, `commands/swarm-wizard.md:2,7`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: local fixtures (no model call)

#### Step 5, Create a fixture repository `[LOCAL-WRITE]`

**Do:** run the first line of the block on its own first; if it prints `STOP`, stop and do not run the rest (the rest would write into a folder that already holds someone's files).

```bash
[ ! -e /tmp/d13 ] || echo "STOP: remove /tmp/d13 first"
mkdir -p /tmp/d13/repo && cd /tmp/d13/repo && {
git init -q -b integration .
mkdir -p src docs tests .github _bmad .claude-audit
printf 'print("hello")\n' > src/app.py
printf 'FROM python:3.12\n' > Dockerfile
printf '# Readme\n' > docs/readme.md
printf 'name: ci\n' > .github/ci.yml
printf 'x\n' > _bmad/tool.md
printf 'old report\n' > .claude-audit/old.md
printf 'def test_a():\n    pass\n' > tests/test_app.py
printf '{}\n' > config.json
printf 'scratch\n' > notes.txt
git add -A
git -c user.name=d13 -c user.email=d13@example.invalid commit -q -m "d13 fixture"
git ls-files | wc -l
git status --short | wc -l
}
```

**Expected result:** no `STOP` line, then `9` (tracked files) and `0` (clean tree). (source: real run at the tag)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 6, The inventory script and the default scope floor `[LOCAL-WRITE]`

**Do:** (set `INV` to the script path from Preconditions)

```bash
INV=~/.claude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh
cd /tmp/d13/repo
sh "$INV" . 50; echo "exit=$?"
```

**Expected result:**

```text
=== ACTIVE SCOPE RULES ===
  Default excludes: ^(\.|.*/\.)|^_bmad/|^_bmad-output/|^_planning-input/|^\.claude-audit/
  Project excludes: (none — no SCOPE.md or no EXCLUDE: lines)

=== FILE TYPE DISTRIBUTION ===
      2 py
      1 txt
      1 md
      1 json
      1 Dockerfile

=== DOMAIN DISTRIBUTION ===
  infrastructure: 1 files
  backend:        2 files
  documentation:  2 files
  config:         1 files

=== BATCH ASSIGNMENTS (batch_size=50) ===

## Domain: infrastructure (1 files)
  [batch-1] Dockerfile

## Domain: config (1 files)
  [batch-1] config.json

## Domain: backend (2 files)
  [batch-1] src/app.py
  [batch-1] tests/test_app.py

## Domain: documentation (2 files)
  [batch-1] docs/readme.md
  [batch-1] notes.txt

=== SUMMARY ===
  Total files: 6
  Batch size: 50
  Estimated batches: 1
  Target: .
exit=0
```

Nine files are tracked but only six are in scope: `.github/ci.yml` (hidden), `_bmad/tool.md` and `.claude-audit/old.md` never appear. `tests/test_app.py` is listed under `backend` (observed-as-coded). Under `/sc:cleanup-audit` the same six files are what each pass must account for. (source: real run at the tag; `repo-inventory.sh` lines 20, 62-63, 100-107, 145-205)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 7, `SCOPE.md` extra excludes, a bad pattern and a missing target `[LOCAL-WRITE]`

**Do:**

```bash
INV=~/.claude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh
cd /tmp/d13/repo && {
printf 'EXCLUDE: ^docs/\n' > .claude-audit/SCOPE.md
sh "$INV" . 50 | sed -n '/=== ACTIVE SCOPE RULES ===/,/^$/p'
sh "$INV" . 50 | grep -E 'Total files|readme'
printf 'EXCLUDE: [\n' > .claude-audit/SCOPE.md
sh "$INV" . 50; echo "exit=$?"
rm -- /tmp/d13/repo/.claude-audit/SCOPE.md
sh "$INV" /tmp/d13/nope; echo "exit=$?"
git status --short | wc -l
}
```

(If the `cd` fails, the braces make the whole group skip, so nothing is written or deleted outside the fixture.)

**Expected result:**

```text
=== ACTIVE SCOPE RULES ===
  Default excludes: ^(\.|.*/\.)|^_bmad/|^_bmad-output/|^_planning-input/|^\.claude-audit/
  Project excludes (from ./.claude-audit/SCOPE.md): ^docs/

  Total files: 5
grep: Unmatched [, [^, [:, [., or [=
ERROR: invalid exclusion regex from EXCLUDE lines in ./.claude-audit/SCOPE.md (grep reported a malformed extended-regex; fix the EXCLUDE: pattern)
exit=1
ERROR: Target directory '/tmp/d13/nope' does not exist
exit=1
0
```

The valid `EXCLUDE:` line removes `docs/readme.md` (total 5, no `readme` line). A bad pattern stops with exit 1 and names the file instead of printing an empty inventory. The default excludes are a floor: an `EXCLUDE:` line can only add to them. The `grep:` line is the system grep's own message and its wording may differ on your system. (source: real run at the tag; `repo-inventory.sh` lines 22-27, 38-45, 47-51, 62-71)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8, Wizard preflight: a target that is too small `[LOCAL-WRITE]`

The wizard's practice run is this command; the wizard stops before it when the target is under 50 non-whitespace bytes (`commands/swarm-wizard.md:29`).

**Do:**

```bash
cd /tmp/d13
printf '# Notes\n\nShort file.\n' > small.md
tr -d ' \n\t' < small.md | wc -c
superclaude swarm validate-lenses; echo "exit=$?"
superclaude swarm run --lens bare-review --target /tmp/d13/small.md --output /tmp/d13/runs/small --transport stub; echo "exit=$?"
ls -d /tmp/d13/runs/small 2>/dev/null || echo "no run folder"
```

**Expected result:**

```text
16
validate-lenses: registry OK (9 entries inspected, 8 validated)
exit=0
swarm run: preflight FAILED (1 rule(s))
  - imm4.target_too_small @ target.path: Target has 16 non-whitespace byte(s) after truncation; IMM-4 requires ≥50. STOP before dispatch.
exit=1
no run folder
```

(source: real run at the tag; `cli/swarm/preflight.py:117,142`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 9, The wizard's stub practice run, replayed by hand `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d13
printf '# Notes\n\nThis file describes the intended behaviour of the sample service.\n\n- It reads a config file.\n- It writes a report.\n' > notes.md
tr -d ' \n\t' < notes.md | wc -c
superclaude swarm run --lens bare-review --target /tmp/d13/notes.md --output /tmp/d13/runs/bare-review-1 --transport stub; echo "exit=$?"
OUT=/tmp/d13/runs/bare-review-1
test -f $OUT/.swarm-state.json && echo "state file present"
grep -o '"state": "[a-z_]*"' $OUT/.swarm-state.json
test -f $OUT/return-contract.yaml && echo "contract present"
grep -E '^(status|lens|workers_requested|workers_succeeded|workers_failed):' $OUT/return-contract.yaml
ls $OUT | wc -l
test -f $OUT/done.json && echo "done.json present" || echo "done.json absent"
grep -o '/sc:adversarial --compare <existing-review>,' $OUT/return-contract.yaml
```

**Expected result:**

```text
99
swarm run: dispatched job (mode=lens, workers=3, results=3)
exit=0
state file present
"state": "terminal"
contract present
status: success
lens: bare-review
workers_requested: 3
workers_succeeded: 3
workers_failed: 0
15
done.json present
/sc:adversarial --compare <existing-review>,
```

These are exactly the three checks the wizard makes after its practice run (exit 0, `state == "terminal"`, `return-contract.yaml` present; `refs/run-monitor-summarize.md` "Stub dry-run"). `ls | wc -l` counts 15 visible entries. The stub text in the review files is placeholder text, not analysis. `done.json present` contradicts the wizard's reference text (see "Observed-as-coded"). `D10-swarm.md` covers the rest of the swarm commands. (source: real run at the tag; `cli/swarm/commands.py:2272-2284`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier C: Claude Code sessions (not run by the guide author)

Run from the fixture repository. Start `claude` in it with `cd /tmp/d13/repo && claude`. Tier C needs the commands installed in `~/.claude`.

#### Step 10, `/sc:cleanup-audit` Pass 1 `[CLAUDE-SESSION]`

**Do:** send this prompt, then in a shell run the checks:

```text
/sc:cleanup-audit
```

```bash
cd /tmp/d13/repo
ls .claude-audit
test -f .claude-audit/pass1-summary.md && echo "pass1 summary present"
test -f .claude-audit/progress.json && echo "progress.json present"
git diff --stat -- . ':!.claude-audit'
git status --short | grep -v '^?? \.claude-audit/' | grep -v '^ M \.claude-audit/' || echo "nothing else changed"
```

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session and model use)`. By the command and skill text: Pass 1 classifies every in-scope file as DELETE, REVIEW or KEEP using audit agents, writes per-batch reports and a consolidated summary at `.claude-audit/pass1-summary.md`, and keeps a checkpoint `progress.json` (`commands/cleanup-audit.md:50-56,127-132`; `SKILL.md:52-70`). Both `present` lines print. `git diff --stat` prints nothing and the last line prints `nothing else changed`: repository files stay untouched, and the only changes are inside `.claude-audit/`. The summary's coverage should say 6 files in scope (Step 6) and its "Default exclusions applied" section should list hidden paths, the BMAD folders and `.claude-audit/` (`templates/pass-summary.md`). The classifications and wording are the model's; the output location and the read-only rule are not. Record the batch-report file names you get (see "Observed-as-coded").

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11, `/sc:cleanup-audit` Pass 2 on one folder `[CLAUDE-SESSION]`

**Do:**

```text
/sc:cleanup-audit src/ --pass structural --batch-size 25
```

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session and model use)`. By the command text, only Pass 2 runs on `src/`, producing the mandatory 8-field profile for each file; it uses the Pass 1 results as input context (`commands/cleanup-audit.md:58-64`; `SKILL.md:116-122`). Nothing outside `.claude-audit/` changes (repeat the Step 10 `git` checks).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12, `--unattended` without `--report-dir` `[CLAUDE-SESSION]`

**Do:** (use a fixture where `.claude-audit/` has no earlier output, or note what is there first: `ls -A .claude-audit`)

```text
/sc:cleanup-audit --pass surface --unattended
```

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. By the command text: the run is refused before any work, and the refusal is printed in chat only; no `return-contract.yaml` is written and no new files appear in `.claude-audit/` (`commands/cleanup-audit.md:95`, "Report directory"). With `--report-dir <dir>` added (a folder outside `.git/`, `.codegraph/` and the `.claude/` skill, agent and command folders) the run proceeds and writes `<dir>/return-contract.yaml` on every outcome (`commands/cleanup-audit.md:95-96`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 13, `/sc:swarm-wizard` stops on a too-small target `[CLAUDE-SESSION]`

**Do:**

```text
/sc:swarm-wizard --goal "find gaps in this document" --target /tmp/d13/small.md
```

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. By the text: the wizard checks the target and stops before any run, explaining in plain words that the file is too small (under 50 non-whitespace bytes; `small.md` has 16) and asks for another file (`commands/swarm-wizard.md:29-33`; `SKILL.md` "Input Contract" and the error table). No `.dev/swarm-runs/` folder is created for this answer.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 14, `/sc:swarm-wizard` happy path, decline the real run `[CLAUDE-SESSION]`

**Do:**

```text
/sc:swarm-wizard --goal "find gaps in this document" --target /tmp/d13/notes.md
```

Answer the questions in plain words; when it offers a real run, decline. Then, in a shell:

```bash
cd /tmp/d13/repo
ls -d .dev/swarm-runs/*/ 2>/dev/null || ls -d /tmp/d13/.dev/swarm-runs/*/ 2>/dev/null
```

Run the file checks from Step 9 against the folder it printed (`OUT=<that folder>`).

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. By the skill text:

- It loads `sc:swarm-wizard-protocol`, runs `uv run superclaude swarm --help`, and asks short plain-language multiple-choice questions; it shows "I want to..." options, not raw lens names first (`SKILL.md` Wave 0 and Wave 1; `refs/interview.md`).
- Before offering a real run it runs one stub practice run into `.dev/swarm-runs/<lens>-<timestamp>/` under the working folder (`SKILL.md` Wave 2 step 5 and Wave 3), checks exit 0, `state == "terminal"` and the contract file, and tells you the stub content is placeholder text.
- It asks for an explicit go-ahead before a real run; after you decline it returns `status: cancelled` and leaves the validated command for you (`SKILL.md` error table and Return Contract).
- The folder holds the Step 9 file set (15 visible entries) with `"state": "terminal"`, `status: success` and `workers_succeeded:` equal to the reviewer count it chose. The lens it picks (for this goal probably `doc-completeness` or `bare-review`), the reviewer count and the wording are the model's choices. The folder may be under `/tmp/d13/repo` or `/tmp/d13`, depending on where you started `claude`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 15, `/sc:swarm-wizard --real` without proxy settings `[CLAUDE-SESSION]`

**Do:** (in a shell where `T2ProxyUrl`, `T2ProxyKey` and `T2Model01` are not set: `env | grep -c '^T2'` prints `0`)

```text
/sc:swarm-wizard --real --goal "find gaps in this document" --target /tmp/d13/notes.md
```

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. By the skill text: it warns that the proxy settings are missing, names which of `T2ProxyUrl`, `T2ProxyKey`, `T2Model01` are missing (names only, never values), and offers a stub run or help with `~/.aienv`; it does not run a real swarm (`commands/swarm-wizard.md:31-33`; `SKILL.md` "WARN" and the error table).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 16, `/sc:swarm-wizard --real` with proxy settings `[CLAUDE-SESSION]` `[PROXY]`

**Do:** (credentials in your shell as listed in Preconditions)

```text
/sc:swarm-wizard --real --goal "find gaps in this document" --target /tmp/d13/notes.md
```

**Expected result:** `UNVERIFIED (not run: needs proxy credentials and paid model calls)`. By the skill text: the stub practice run comes first; the wizard then asks for a go-ahead; only after a yes does it start the real run in a fresh output folder, with progress in plain language, and it ends with a summary of `status`, reviewers finished, the `merged.md` path and the one recommended next command, all read from `return-contract.yaml` (`SKILL.md` Wave 4 and Wave 5).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Edge cases (optional but recommended)

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[FREE]` `sh "$INV" /tmp/d13/nope; echo "exit=$?"` | `ERROR: Target directory '/tmp/d13/nope' does not exist` on stderr and `exit=1` (real run, Step 7) | `repo-inventory.sh:47-51` | ☐ |
| `[LOCAL-WRITE]` `/sc:cleanup-audit` in a folder that is not a git repository | `UNVERIFIED (not run)`. By the script: it falls back to `find` and skips `.git`, `node_modules`, `__pycache__`, `.cache`, `dist`, `build`, `.next`, `vendor`, `.venv`, `venv`, `.tox`, `.mypy_cache`, `.pytest_cache`, `coverage` | `repo-inventory.sh:72-97` | ☐ |
| `[CLAUDE-SESSION]` `/sc:swarm-wizard --tui --detached` style requests (asking for a live dashboard and a background run together) | The wizard explains they cannot be combined and picks one with you. `UNVERIFIED (not run)` | `commands/swarm-wizard.md:89`; the CLI refuses the pair, see `D10-swarm.md` Step 5 | ☐ |
| `[CLAUDE-SESSION]` `/sc:cleanup-audit` then ask it to delete the files it marked DELETE | It does not: the audit is read-only and execution is a human step (`/sc:cleanup`). `UNVERIFIED (not run)` | `commands/cleanup-audit.md:118-136` | ☐ |

## Cleanup

```bash
cd /tmp && rm -rf /tmp/d13
```

If you used the `sc` function, also remove its throwaway home (`case "$TH" in /tmp/*) rm -rf -- "$TH";; esac`, which removes it only if `$TH` starts with `/tmp/`). Tier A wrote nothing. What stays under your real `~/.claude` after Tier C is the sessions in your Claude Code history and what the installed hooks write for any session.

## Overall result

☐ **PASS**: capability works as documented for `v6.4.0` (tag f06c16c61)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 (f06c16c61)`
