# E2E Test Guide: `Routing guide, /sc:help, /sc:recommend, core files, issue tiers and the recommend CLI` (`superclaude` 6.4.0, tag `v6.4.0`)

Anchor: tag `v6.4.0` (commit f06c16c616e3ad767b18319465cbd1cb9be7d78c, version 6.4.0)

- **Capability:** `/sc:help` lists what is installed and prints the level table from the routing guide `~/.claude/HOW-WE-WORK.md`; `/sc:recommend` reads that guide first and returns the matching routing row's steps; the install ships 15 core files, including four issue templates (Lite, Standard and Full tiers) and the tier guide `ISSUE-TIERS.md`; `superclaude recommend ...` is a set of helper commands the `/sc:recommend` skill calls for its lookup cache.
- **Audience:** end user
- **Supersedes:** `docs/testing/master-51f0c9a1/user/D04-routing-help-recommend.md` (the guide for the untagged commit 51f0c9a1, which stays as history), which itself superseded `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md` and folded in the `superclaude recommend` CLI part of `docs/testing/v5.0.0/user/D16-init-lite-recommend-ic.md` (the `init-lite` and `ic` parts of D16 are not covered here). What changed since the 51f0c9a1 guide: 41 shipped commands (was 38), 33 skills (was 30) of which 28 end in `-protocol` (was 25); the routing rows `small-change`, `simple-plan`, `feature-existing` and `ask` moved down five lines in `HOW-WE-WORK.md`; the guide gained rows and entries for `/sc:release`, `/sc:release-prep` and `/sc:release-testing` (new Step 4a); the `post-release` row no longer mentions human test guides. `HOW-WE-WORK.md` is the only file of this guide's sources with a diff since 51f0c9a1 (`git diff --stat 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998 v6.4.0` over the commands, skills, core files and `cli/recommend`: +16 -10 lines in that one file); the level table (lines 11 to 25), the Hard limit and the `recommend` helper commands are unchanged.
- **Source of truth:** `src/superclaude/commands/help.md`; `src/superclaude/commands/recommend.md`; `src/superclaude/skills/sc-recommend/SKILL.md`; `src/superclaude/core/HOW-WE-WORK.md`; `src/superclaude/core/ISSUE-TIERS.md` and the four `ISSUE-*.md` templates; `src/superclaude/core/CLAUDE.md:43`; `src/superclaude/cli/install_core.py:14-30,68-77`; `src/superclaude/cli/recommend/commands.py`; `superclaude recommend --help`
- **Est. time:** Tier A 5 minutes. Tier B 5 minutes. Tier C 30 minutes in interactive Claude Code sessions.
- **What needs what:** Tier A and B need no GitHub, no model call, no Orca and no Coder workspace. Tier C needs the `claude` CLI and a login (each step uses model tokens); no step files an issue or touches GitHub. The Tier C expected results are derived from the command, skill and guide text and were not run in a Claude session for this guide (UNVERIFIED (not run: needs a Claude Code session)): judge them on the fixed strings and the routing row, not on Claude's wording.
- **How to read the evidence:** **WD1 run** means the writer ran the step at the tag with a throwaway `HOME`, in `/tmp/pr-640/work/WD1/ic-d04` instead of `/tmp/ic-d04`, with the tree's own `superclaude` (byte-identical to the tag: `git diff --quiet v6.4.0 HEAD`). Steps 1 and 6 to 9 were run that way. Steps 2, 3 and 4 read `~/.claude`; for them the WD1 run ran the same `awk` and `grep` commands on the source files in `src/superclaude/core/` (the files the installer copies), not on an installed home. Steps 5 and 17 and Tier C were not run.

## Known defect: `/sc:help` text still says six levels

The command text of `/sc:help` was written when the routing guide had six levels. The guide now has three. At `v6.4.0` (the text is unchanged since 51f0c9a1), `src/superclaude/commands/help.md` says "six process levels" at line 3 (the description line, which `/sc:help` itself prints in its command list), line 65 (the heading "Show the six process levels"), line 73 ("the six-level table") and line 103 ("the six-level table"). The routing guide `src/superclaude/core/HOW-WE-WORK.md` has a table with a header row (line 13) and three level rows (lines 15 to 17). `/sc:help` prints the guide's table verbatim (`help.md:73`), so the output shows **three** rows. This guide expects three rows; it does not expect six. The same "six-level" wording also appears in an example comment at `src/superclaude/commands/recommend.md:74` and a template line at `src/superclaude/skills/sc-recommend/SKILL.md:226` (line 52 of the same skill file also says "the six levels" when it describes the level table). These are product-text defects, recorded here and not edited by this guide; a tester who reads "six" in the `/sc:help` output should record it as the known defect (step 12 has its own line for it), not as a failure of the table.

## Preconditions

- `superclaude` 6.4.0 installed (tag `v6.4.0`). `superclaude --version` prints `SuperClaude, version 6.4.0`; `superclaude install --list` ending its commands block with `Commands: 41 available` matches this build (T:399 of `docs/testing/v6.4.0/c-e2e-transcript.txt`).
- Your installed `~/.claude` must come from this build. A plain `superclaude install` leaves every core file that already exists untouched (`src/superclaude/cli/install_core.py:75-77`), so a home that was set up by an older version keeps its old `HOW-WE-WORK.md` and has no `ISSUE-TIERS.md`. Refresh it first with `superclaude install --force` (it saves a differing core file next to itself as `<name>.bak.<UTC time>`, `install_core.py:79-84`) or `superclaude update`; both write to your real `~/.claude`, so do that only if you accept that. If you do not, run Tier A against what you have and record every difference as "older install", not as a fault of the build.
- `git` (for the fixture project), plus `awk`, `grep`, `cksum` and `sh`.
- `/tmp/ic-d04` does not exist (`[ ! -e /tmp/ic-d04 ] && echo OK` prints `OK`). Every file this guide creates is under `/tmp/ic-d04`. No step edits your real `~/.claude`; step 5 records checksums of the files this guide reads and step 17 checks them. Tier C sessions still write to your real `~/.claude` in ways no step controls (Claude Code saves session history; the hooks that `superclaude install` registers write state and log files there), and the checksums do not cover those folders.
- Run every `/sc:help` and `/sc:recommend` step outside an IronClaude checkout (the steps use `/tmp/ic-d04/...`). Inside a checkout, both read the checkout's `src/superclaude/core/HOW-WE-WORK.md` before the installed copy (`help.md:67`; `recommend.md:48`), which is a different file from the one under test.
- `/sc:help` and `/sc:recommend` are carried out by Claude following the command files; there is no script behind them.

## What you're verifying

- The install ships 15 core files, including `ISSUE-TIERS.md`, `ISSUE-STANDARD.md` and `ISSUE-FULL.md`; the routing guide holds a level table with three rows between its two marker lines.
- `/sc:help` lists the installed commands and skills read from disk, prints the guide's level table and hard limit verbatim (three rows), names the two Claude Code built-ins, points to the guide and to `/sc:recommend`, and writes nothing. With no guide it prints the exact "Routing guide not found" line; with a guide that lacks the markers, the exact "has no level table" line.
- `/sc:recommend` routes a one-file rename to level 2 (row `small-change`) and a multi-file feature to level 3 (row `simple-plan` or `feature-existing`), changes no file, and warns and ignores `--minstar` without `--plugin`.
- Claude names the right issue tier and template when scoring work with `ISSUE-TIERS.md` (no issue is filed).
- `superclaude recommend cache|telemetry|dispatch|eval` behave as their `--help` and code say.

---

## Steps

### Tier A: read-only checks `[FREE]`

#### Step 1: What the install offers (fresh throwaway HOME)

**Do:**

```bash
superclaude --version
T=$(mktemp -d /tmp/ic-d04-list.XXXXXXXX) && [ -n "$T" ] && HOME="$T" superclaude install --list </dev/null | sed -n '1,18p'
HOME="$T" superclaude install --list </dev/null | grep -E '^(Core|Commands|Agents|Skills|Templates):'
HOME="$T" superclaude install --list </dev/null | grep -c -E '/README|ORCHESTRATOR|COMMANDS\.md|PERSONAS|MODES\.md|FLAGS\.md|MCP\.md'
```

**Expected result:** `SuperClaude, version 6.4.0`. The core block lists exactly these 15 files in this order, each `⬜ not installed` in a fresh home: `BASH_INSPECTION_POLICY.md`, `BUSINESS_PANEL_EXAMPLES.md`, `BUSINESS_SYMBOLS.md`, `CLAUDE.md`, `CODEGRAPH.md`, `HOW-WE-WORK.md`, `ISSUE-BACKLOG.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-STANDARD.md`, `ISSUE-TIERS.md`, `PRINCIPLES.md`, `RESEARCH_CONFIG.md`, `RULES.md`, `WORKER-CONTRACT.md`. The summary lines are `Core: 15 available, 0 installed`, `Commands: 41 available, 0 installed`, `Agents: 45 available, 0 installed`, `Skills: 33 available, 0 installed`, `Templates: 53 available, 0 installed`. The last command prints `0`: no `/README` command and none of the retired core files is shipped. `--list` writes nothing (throwaway HOME).
Source: `src/superclaude/cli/install_core.py:14-30` (the file set); `src/superclaude/cli/install_commands.py:13` (`README.md` excluded). Observed in the WD1 run (all five summary lines, the 15 core names in that order, the final `0`, and an empty throwaway home afterwards).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2: Your installed guide: markers and the three-row table

**Do:**

```bash
grep -n 'level-table' ~/.claude/HOW-WE-WORK.md
awk '/<!-- level-table:v1 -->/{f=1;next}/<!-- \/level-table -->/{f=0}f' ~/.claude/HOW-WE-WORK.md | grep -c '^| \*\*[0-9]\. '
awk '/<!-- level-table:v1 -->/{f=1;next}/<!-- \/level-table -->/{f=0}f' ~/.claude/HOW-WE-WORK.md | grep -o '^| \*\*[0-9]\. [^*]*'
awk '/<!-- level-table:v1 -->/{f=1;next}/<!-- \/level-table -->/{f=0}f' ~/.claude/HOW-WE-WORK.md | grep -n '^| Level\|^\*\*Hard limit\|^A twelve-file\|^When an adequate' | cut -c1-60
```

**Expected result:** line 1: `11:<!-- level-table:v1 -->`, line 2: `25:<!-- /level-table -->`. Then `3` (three level rows, not six). Then the three row names: `| **1. Ask a question`, `| **2. Make a small, direct change`, `| **3. Follow a checked implementation plan`. Then four lines inside the block: the header `2:| Level | Use this when | What you run | What you end up with |`, `8:**Hard limit:** ...`, `10:A twelve-file feature across several sessions still uses level 3...`, `12:When an adequate approved plan already exists...`. This is the block `/sc:help` prints (step 12). A home from an older version may show other lines or counts: record it.
Source: `src/superclaude/core/HOW-WE-WORK.md:11-25` (markers at lines 11 and 25, table header at line 13, rows at lines 15 to 17); the same lines in the working copy of the repository. Observed in the WD1 run with the same `awk` and `grep` on the source file `src/superclaude/core/HOW-WE-WORK.md` (markers at lines 11 and 25, count `3`, the three row names, and the four block lines 2, 8, 10, 12).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3: The 15 core files are installed

**Do:**

```bash
for f in BASH_INSPECTION_POLICY BUSINESS_PANEL_EXAMPLES BUSINESS_SYMBOLS CLAUDE CODEGRAPH HOW-WE-WORK ISSUE-BACKLOG ISSUE-FULL ISSUE-HANDOFF ISSUE-STANDARD ISSUE-TIERS PRINCIPLES RESEARCH_CONFIG RULES WORKER-CONTRACT; do [ -f ~/.claude/$f.md ] || echo "MISSING $f.md"; done; echo done
ls ~/.claude/commands/sc/README.md ~/.claude/ORCHESTRATOR.md ~/.claude/COMMANDS.md ~/.claude/PERSONAS.md ~/.claude/MODES.md ~/.claude/FLAGS.md ~/.claude/MCP.md 2>&1
```

**Expected result:** no `MISSING` line, then `done`. The `ls` line: on a home that only ever had a recent version, all seven paths report `No such file or directory`. On a home upgraded from an old version some of them may exist: install leaves old copies in place and nothing loads them; either outcome is a PASS, but note which leftovers you have (Claude Code's `/` menu still shows `/sc:README` while `~/.claude/commands/sc/README.md` exists).
Source: the file set `src/superclaude/cli/install_core.py:14-30`; all 15 files exist in `src/superclaude/core/` at the tag, and the real install run installed all 15 (T:67-82) and `--list` showed `Core: 15 available, 15 installed` (T:354). Not run on an installed home for this guide (it reads your real `~/.claude`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 4: Issue templates and the tier guide

**Do:**

```bash
cd ~/.claude
grep -n '^## ' ISSUE-HANDOFF.md ISSUE-BACKLOG.md
grep -n 'issue-template:' ISSUE-HANDOFF.md ISSUE-BACKLOG.md ISSUE-STANDARD.md ISSUE-FULL.md
grep -n '^## ' ISSUE-TIERS.md
grep -E '^\| (None|Lite|Standard|Full) \|' ISSUE-TIERS.md | cut -d'|' -f2
grep -c 'ISSUE-TIERS.md' CLAUDE.md
```

**Expected result:**
- First command: `ISSUE-HANDOFF.md:15:## What was tried`, `:18:## Relevant files and links`, `:21:## Done when`, `:24:## Who it is for`; `ISSUE-BACKLOG.md` the same at lines 15, 18, 21 and then `:24:## Pick-up note`.
- Second command: the marker lines `ISSUE-HANDOFF.md:27:<!-- issue-template: lite -->`, `ISSUE-BACKLOG.md:27:<!-- issue-template: lite -->`, `ISSUE-STANDARD.md:77:<!-- issue-template: standard -->`, `ISSUE-FULL.md:313:<!-- issue-template: full -->`, and `ISSUE-FULL.md:369:<!-- issue-template: decision-cards -->` (the Full template has two parts, so two markers; line 11 of that file also mentions the marker text, so one more hit at `ISSUE-FULL.md:11` is expected).
- Third command: `5:## How to score`, `21:## The tier`, `34:## How to use the template`.
- Fourth command: four lines, ` None `, ` Lite `, ` Standard `, ` Full ` (the tier rows).
- Last command: `1` or more: rule 10 of your `~/.claude/CLAUDE.md` points to the tier guide. If it prints `0`, your `CLAUDE.md` predates this build: a plain install leaves an existing `CLAUDE.md` alone (`install_core.py:75-77`). Tier C step 16 then cannot be judged: skip it.

Source: heading and marker lines checked in `src/superclaude/core/ISSUE-*.md` at the tag; rule 10 at `src/superclaude/core/CLAUDE.md:43`. Observed in the WD1 run on the source files (every line number above, and `1` for the last command). Not run on an installed home.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 4a: The routing guide names the release commands

**Do:**

```bash
G=~/.claude/HOW-WE-WORK.md
grep -n -E '^\| (Tag and publish a release|Tagged-release follow-through|Release candidate testing) \|' "$G" | cut -c1-70
grep -n -E '^\| `/sc:(release-testing|release-prep|release)` \|' "$G" | cut -c1-50
grep -n -E '^\| (release-boundary|post-release) \|' "$G" | cut -c1-40
grep -c 'human-test' "$G"
```

**Expected result:** the first command prints three lines, the second three, the third two, and the last prints `0`:

```text
237:| Tag and publish a release | `/sc:release <X.Y.Z>` for a tested s
238:| Tagged-release follow-through | `/sc:post-release <existing-tag>
239:| Release candidate testing | `/sc:release-testing [--commit <sha>
306:| `/sc:release-testing` | Test a release candi
307:| `/sc:release-prep` | Prepare a release befor
308:| `/sc:release` | Take a tested staging commit
357:| release-boundary | assess release 
358:| post-release | bring shipped tagge
0
```

Lines 237 to 239 sit in section 3.13 "Specialist deliverables and operations" (heading at line 223); lines 306 to 308 sit in the "Other commands" table (heading at line 290); lines 357 and 358 are rows of the routing table (`<!-- routing-table:v1 -->` at line 326). `/sc:release`, `/sc:release-prep` and `/sc:release-testing` have a section 3.13 row and an "Other commands" entry but **no routing-table row of their own**: the only release rows in the routing table are `release-boundary` (`/sc:release-split`) and `post-release`. The `post-release` row (line 358) now says "bring shipped tagged-release docs/install/deploy surface current" and no longer names a human-test surface (`grep -c human-test` prints `0`; an older install prints a higher number). The order the guide gives is `sc:release-prep`, `/sc:release-testing`, `sc:release`, `/sc:post-release` (lines 239 and 306). A home from an older version prints fewer lines: record it as "older install".
Source: `src/superclaude/core/HOW-WE-WORK.md:223,237-239,290,306-308,326,357-358`. Observed in the WD1 run on the source file `src/superclaude/core/HOW-WE-WORK.md` (the lines above, exactly). `/sc:help` lists the three commands (Step 10) because their files exist and have a `description:` line (WD1 run: `commands/release.md`, `release-prep.md` and `release-testing.md` each print one); the real install run installed all three (T:115, 117, 118).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 5: Create the fixtures and record checksums

**Do:** (bash; keep this terminal open, Tier C uses a second one). Run the first line of the block on its own first; if it prints `remove ... first`, stop and do not run the rest (the rest would write into a folder that already holds someone's files).

```bash
[ ! -e /tmp/ic-d04 ] || { echo "remove /tmp/ic-d04 first"; false; }
umask 077
mkdir -p /tmp/ic-d04/proj/src/utils /tmp/ic-d04/proj/src/report /tmp/ic-d04/plain /tmp/ic-d04/home/.claude/commands/sc /tmp/ic-d04/cwd
cd /tmp/ic-d04/proj && {
git init -q .
cat > src/utils/timefmt.py <<'EOF'
def fmt(ts, tz_offest=0):
    shifted = ts + tz_offest
    return f"{shifted} (offset {tz_offest})"
EOF
for m in cli model format; do printf '# report %s module\n' "$m" > "src/report/$m.py"; done
git add -A && git -c user.name=d04 -c user.email=d04@example.invalid commit -qm fixture
cp ~/.claude/commands/sc/help.md /tmp/ic-d04/home/.claude/commands/sc/help.md
cksum ~/.claude/HOW-WE-WORK.md ~/.claude/ISSUE-TIERS.md ~/.claude/ISSUE-BACKLOG.md ~/.claude/commands/sc/help.md ~/.claude/commands/sc/recommend.md > /tmp/ic-d04/real.cksum
cksum src/utils/timefmt.py src/report/*.py > /tmp/ic-d04/proj.cksum
cat /tmp/ic-d04/real.cksum; ls -A /tmp/ic-d04/home/.claude /tmp/ic-d04/home/.claude/commands/sc /tmp/ic-d04/plain
}
```

**Expected result:** `/tmp/ic-d04/real.cksum` has 5 lines (one per real file this guide reads); `/tmp/ic-d04/home/.claude` holds only `commands`, which holds only `sc/help.md`; `/tmp/ic-d04/plain` is empty and not a git repository. `/tmp/ic-d04/proj` is a git repository with `src/utils/timefmt.py` (three uses of `tz_offest`) and three report modules. The throwaway home gives `/sc:help` a home with no routing guide, without touching your real `~/.claude` (the guide is looked up at `$HOME/.claude/HOW-WE-WORK.md`, `help.md:69`).
Source: the fixture itself.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: the `recommend` helper commands, in a throwaway HOME and folder `[LOCAL-WRITE]`

These helpers are the file and hashing steps the `/sc:recommend` skill runs between its agent calls. They are plumbing, not a user feature, but they have fixed outputs. Every command below runs with `HOME=/tmp/ic-d04/home`, from `/tmp/ic-d04/cwd`, with explicit `--cache-path` and `--events-path`, so nothing lands in a project folder. Set once: `R() { (cd /tmp/ic-d04/cwd && HOME=/tmp/ic-d04/home "$@" </dev/null); }`.

#### Step 6: Help text

**Do:**

```bash
R superclaude recommend --help | sed -n '/^Commands:/,$p'
R superclaude recommend cache --help | sed -n '/^Commands:/,$p'
R superclaude recommend telemetry --help | sed -n '/^Commands:/,$p'
R superclaude recommend dispatch --help | sed -n '1,3p'
```

**Expected result:** group commands `cache`, `dispatch`, `eval`, `telemetry`; cache commands `get` ("Print the cached row for KEY as JSON, or exit 1 if absent.") and `put` ("Upsert one row (given as --row-json) into the lookup cache via the..."); telemetry command `append` ("Append exactly one telemetry event line (5 fields) to the JSONL."); `dispatch --help` starts `Usage: superclaude recommend dispatch [OPTIONS]` and "Option-P deterministic hot-path dispatch (scan/validate/budget)." Help text may wrap differently on a narrow terminal.
Source: `src/superclaude/cli/recommend/commands.py:33-192,402-441`. Observed in the WD1 run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 7: `cache get` on an empty cache, and `dispatch` misses

**Do:**

```bash
C=/tmp/ic-d04/cache.yaml
R superclaude recommend cache get nonesuch --cache-path "$C"; echo "exit=$?"
R superclaude recommend dispatch --key nonesuch --cache-path "$C"; echo "exit=$?"
R superclaude recommend dispatch --native-likely --cache-path "$C"; echo "exit=$?"
R superclaude recommend dispatch --key x --delta 0.05 --cache-path "$C"; echo "exit=$?"
ls -A /tmp/ic-d04 /tmp/ic-d04/cwd
```

**Expected result:**
- `[recommend cache get] No row for key 'nonesuch'` (on standard error) and `exit=1`.
- `{"outcome": "miss", "cache_result": "miss_no_key", "miss_reason": "miss_no_key", "recommendation": null, "best_model_hint": null, "candidate": null, "needs_cold_path": true}` and `exit=0`.
- `{"outcome": "native", "cache_result": null, "miss_reason": null, "recommendation": null, "best_model_hint": null, "candidate": null, "needs_cold_path": false}` and `exit=0`.
- `{"outcome": "miss", "cache_result": "miss_low_confidence", ...}` (same fields, `needs_cold_path: true`) and `exit=0`.
- `ls`: neither `cache.yaml` nor anything else was created by these reads; `/tmp/ic-d04/cwd` is empty.

Source: `src/superclaude/cli/recommend/commands.py:64-74` (cache get), `:433-460` (dispatch); the order of checks `src/superclaude/cli/recommend/dispatch.py:17-21` (native first, then missing key, then a confidence delta below 0.10). Observed in the WD1 run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8: `cache put` refusals, then a real row, then a hit

**Do:**

```bash
R superclaude recommend cache put --cache-path "$C" --row-json '{"nokey":1}'; echo "exit=$?"
R superclaude recommend cache put --cache-path "$C" --row-json '{"key":"k1"}'; echo "exit=$?"
printf '# stub\n' > /tmp/ic-d04/src.md
R superclaude recommend cache put --cache-path "$C" --row-json '{"key":"spec-generation","source_path":"/tmp/ic-d04/src.md","candidate":"/sc:workflow","prompt_envelope_template":"/sc:workflow <goal>"}'; echo "exit=$?"
R superclaude recommend cache get spec-generation --cache-path "$C"; echo "exit=$?"
R superclaude recommend dispatch --key spec-generation --cache-path "$C"; echo "exit=$?"
```

**Expected result:**
- First: `[recommend cache put] --row-json must be a JSON object with a 'key' field`, `exit=1`.
- Second: `[recommend cache put] non-native rows must include 'source_path' so the CLI can compute source_hash (Option P: hashing is the CLI's job)`, `exit=1`.
- Third: `[recommend cache put] Committed row 'spec-generation' to /tmp/ic-d04/cache.yaml`, `exit=0`.
- Fourth: one JSON line with the row: `"key": "spec-generation"`, `"source_path": "/tmp/ic-d04/src.md"`, `"candidate": "/sc:workflow"`, `"prompt_envelope_template": "/sc:workflow <goal>"`, plus a `"source_hash"` (64 hex digits, computed by the CLI) and a `"last_validated_at"` time stamp; `exit=0`. The `source_hash` and time differ per run.
- Fifth: `{"outcome": "hit", "cache_result": "hit", "miss_reason": null, "recommendation": "/sc:workflow <goal>", "best_model_hint": null, "candidate": "/sc:workflow", "needs_cold_path": false}`, `exit=0`.
- `/tmp/ic-d04/cache.yaml` starts with `schema_version: 2` and has a `surface_hash:` line and `generator: sc-recommend-cache/v0.2`.

Source: `src/superclaude/cli/recommend/commands.py:105-141`. Observed in the WD1 run (first lines of the YAML: `schema_version: 2`, `surface_hash: <64 hex>`, `generated: ...`, then `generator: sc-recommend-cache/v0.2`, then `rows:`). The `surface_hash` fingerprints the command, skill and agent folders under the (throwaway) home and the current folder, so installing something between two calls drops the cached rows and `cache get` exits 1 again.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 9: Telemetry append, and the eval default

**Do:**

```bash
E=/tmp/ic-d04/ev.jsonl
R superclaude recommend telemetry append --mode delegate --cache-result hit --classification-key spec-generation --duration-ms 4200 --events-path "$E"; echo "exit=$?"
cat "$E"
R superclaude recommend telemetry append --mode delegate --cache-result bogus --classification-key k --duration-ms 5 --events-path "$E"; echo "exit=$?"
R superclaude recommend eval run; echo "exit=$?"
R superclaude recommend eval run --mode quick; echo "exit=$?"
```

**Expected result:**
- `[recommend telemetry append] event appended to /tmp/ic-d04/ev.jsonl`, `exit=0`; the file holds one JSON line with keys `ts`, `mode` (`delegate`), `cache_result` (`hit`), `classification_key` (`spec-generation`), `duration_ms` (`4200`).
- Then: `[recommend telemetry append] Invalid cache_result 'bogus'; must be one of ['cold_inserted', 'hit', 'miss_budget_exceeded', 'miss_low_confidence', 'miss_no_key', 'miss_validation_stale']`, `exit=1`.
- `eval run` with no mode: `[recommend eval run] mode=none -> no evaluation performed (opt-in default).`, `exit=0`.
- `eval run --mode quick` with no key: `[recommend eval run] --key is required when mode != none`, `exit=1`.

Source: `src/superclaude/cli/recommend/commands.py:171-192`, `src/superclaude/cli/recommend/telemetry.py:49`, `src/superclaude/cli/recommend/commands.py:260-265`. Observed in the WD1 run. A real `--eval quick` run grades model answers and is not covered here.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier C: interactive Claude Code sessions `[CLAUDE-SESSION]`

Run these in a second terminal. Start sessions with `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` so the codegraph session-start hook does not add a `.codegraph/` folder to the fixtures. Type each `/sc:` line at the prompt exactly as shown.

#### Step 10: `/sc:help` lists what is installed

**Do:**

```bash
cd /tmp/ic-d04/plain && SUPERCLAUDE_CODEGRAPH_AUTOINIT=0 claude
```

```text
/sc:help
```

Keep the session open for step 11.

**Expected result:** Claude runs four separate Bash listings (`find` commands) and nothing that writes. The output has these groups:
- **Commands (`/sc:`)**: one line per installed command, `/sc:<name> | <description>`, alphabetical. On an install of this build: 41 entries (including `/sc:release`, `/sc:release-prep`, `/sc:release-split` and `/sc:release-testing`), none marked `(no description line)` (every shipped command file except `README.md` has a `description:` line; checked in the WD1 run), and no `/sc:README` line. Your own count may differ if your home predates this build.
- **Skills**: one line per folder in `~/.claude/skills/` that holds a `SKILL.md`; on an install of this build, 33 folders, of which the 28 whose names end in `-protocol` are listed last under the label "loaded by commands, not run directly" (the other 5 are `ccsession-tag`, `confidence-check`, `sc-bare-review`, `sc-crash-recovery`, `sc-recommend`).
- **Project-local**: `Nothing installed at .claude/commands/ and .claude/skills/ in this project.`
- **Plugin**: nothing (skipped because `CLAUDE_PLUGIN_ROOT` is unset).

One entry of the list is the known defect (see the top of this guide): the `/sc:help` line itself ends `... show the six process levels, and point to the routing guide`. Record it as the known defect, not as a failure.
Source: four listings, one Bash call each, `help.md:21-52`; skip `README.md` `help.md:25,33`; `(no description line)` and sorting `help.md:58`; `-protocol` label `help.md:59`; skipped Plugin group `help.md:48,60`; empty-group line `help.md:61`; read-only `help.md:132`. Counts (41 commands, 33 skills, 28 `-protocol`, the other 5 as named above) come from counting the tag's `src/superclaude/commands/*.md` (minus `README.md`) and the skill folders that hold a `SKILL.md` (WD1 run), which equals what the install run put in the throwaway home (T:88, T:188, doctor line T:562). UNVERIFIED (not run: needs a Claude Code session): how Claude lays out the groups (headings, tables or lists).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11: `/sc:help` prints the level table verbatim, the built-ins and the pointers

**Do:** read the rest of the step 10 output. In the first terminal, print the guide's block to compare:

```bash
awk '/<!-- level-table:v1 -->/{f=1;next}/<!-- \/level-table -->/{f=0}f' ~/.claude/HOW-WE-WORK.md
```

**Expected result:**
- After the listings, the text between the markers appears unchanged: the header `| Level | Use this when | What you run | What you end up with |`, **three** rows (`1. Ask a question`, `2. Make a small, direct change`, `3. Follow a checked implementation plan`), the paragraph starting `**Hard limit:** if the work needs more than 5 edits or touches more than one source file`, and the two paragraphs starting `A twelve-file feature across several sessions still uses level 3.` and `When an adequate approved plan already exists,`. Compare the first row, the hard-limit paragraph and the last paragraph word for word with the `awk` output; nothing is shortened or reworded. The section heading Claude prints above the table may say "six process levels" (the known defect at the top); the table below it has three rows.
- Then the sentence: "The guide also uses two Claude Code built-in commands: `/code-review` (bug review of your changes) and `/security-review` (security review). They come with Claude Code and are not files in your install."
- Then three pointers: read the guide at the path found (here `~/.claude/HOW-WE-WORK.md` or its expanded form), `/sc:recommend "<what you want to do, and why>"`, and where command files live (`$HOME/.claude/commands/sc/<name>.md`, project `.claude/commands/`, plugin path).
- Type `/exit`, then `ls -A /tmp/ic-d04/plain` prints nothing: `/sc:help` wrote no file.

Source: verbatim print `help.md:73` (the table and hard limit exactly as the guide has them; no change to the marker block is made by the command); block `src/superclaude/core/HOW-WE-WORK.md:11-25`; built-ins `help.md:85`; pointers `help.md:89-93`; read-only `help.md:132`. UNVERIFIED (not run: needs a Claude Code session; derived from the command and guide text).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12: "Routing guide not found" with no guide

**Do:** start Claude Code with the throwaway home from step 5, in a folder that is not a git repository:

```bash
cd /tmp/ic-d04/plain && env -u CLAUDE_CONFIG_DIR HOME=/tmp/ic-d04/home claude
```

Claude Code sees `/tmp/ic-d04/home` as a new user: it may show first-run screens and ask you to log in. Anything it stores goes into `/tmp/ic-d04/home` and is deleted in Cleanup. Whether you must log in again depends on how your Claude Code is authenticated (UNVERIFIED; an `ANTHROPIC_API_KEY` or gateway variables in your environment usually carry over).

```text
/sc:help
/exit
```

**Expected result:** the Commands group shows only one line, `/sc:help | "List the SuperClaude commands and skills installed here, show the six process levels, and point to the routing guide"` (the description is the command's own, with the known defect wording; the quotes come from the file's front matter); Skills shows `Nothing installed at ~/.claude/skills/.`; Project-local shows `Nothing installed at .claude/commands/ and .claude/skills/ in this project.` In place of the table, exactly this line:

`Routing guide not found. pipx/pip install: run superclaude update. Plugin install: update the SuperClaude plugin. Until then, recommendations do not use the routing guide.`

Then the built-ins sentence, and pointers that say how to install the guide instead of naming a path. Location 2 of the lookup is skipped because `CLAUDE_PLUGIN_ROOT` is unset and location 3 because `/tmp/ic-d04/plain` is not an IronClaude checkout. UNVERIFIED (not run: needs a Claude Code session; derived from the command and guide text).
Source: lookup order `help.md:67-71`; exact line `help.md:79-81`; empty-group lines `help.md:61`; description `help.md:3`; pointer when no guide `help.md:91`. The command-list line is the file's own `description:` line (`help.md:3`, WD1 run).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 13: `/sc:recommend` level 2: a one-file rename

**Do:**

```bash
cd /tmp/ic-d04/proj && SUPERCLAUDE_CODEGRAPH_AUTOINIT=0 claude
```

```text
/sc:recommend "Rename the parameter tz_offest to tz_offset in src/utils/timefmt.py (3 uses)"
```

Keep the session open for steps 14 and 15.

**Expected result:** Claude loads the `sc-recommend` skill, reads the routing guide first and matches the routing row `small-change`: level 2, steps `/sc:implement "<change>"` or a plain edit, then inspect the actual verification and run the related test if it has not run; it says files will change. It only recommends: it does not edit `timefmt.py`. The command file's own example output for this request reads `Level: 2 — guide section 1, 3.3, row small-change`, `Changes files: yes`, `1. a plain edit: Read src/utils/timefmt.py, then Edit the 3 uses`, `2. run the related test`. FAIL if it routes to `/sc:workflow`, or if any fixture file changes (checked in step 17). UNVERIFIED: the layout of the hand-off envelope; the example above is marked "illustrative" in the command file.
Source: skill load `src/superclaude/commands/recommend.md:58-62`; guide first and row match `recommend.md:48`; row `small-change` `src/superclaude/core/HOW-WE-WORK.md:331`; example output `recommend.md:81-92`; never executes `recommend.md:146`. UNVERIFIED (not run: needs a Claude Code session; derived from the command and guide text).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 14: `/sc:recommend` level 3: a multi-file feature

**Do:**

```text
/sc:recommend "Add a CSV export option to the report tool. It changes src/report/cli.py, src/report/model.py and src/report/format.py, adds src/report/csv_writer.py, and needs tests for each."
```

**Expected result:** a level-3 route, row `simple-plan` (or `feature-existing`, also level 3): step 1 `/sc:workflow "<what to change, why, which files or spec>"`; step 2 read the printed plan `.dev/tasks/to-do/<id>/<id>.md` and its advisory check result; step 3 `/sc:implement <actual printed plan path>` only when execution is requested. No execution of the plan. If Claude asks one clarifying question instead, answer "plan it, do not execute" and judge the route it then gives.
Source: hard limit and level 3 `src/superclaude/core/HOW-WE-WORK.md:17,19`; rows `HOW-WE-WORK.md:332-333`; stops at the requested deliverable `src/superclaude/commands/recommend.md:48`. UNVERIFIED (not run: needs a Claude Code session; derived from the command and guide text).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 15: `--minstar` without `--plugin` is warned and ignored

**Do:**

```text
/sc:recommend "Rename the parameter tz_offest to tz_offset in src/utils/timefmt.py (3 uses)" --minstar 10
/exit
```

**Expected result:** exactly one notice, `--minstar has no effect without --plugin (the local surface has no stars); ignoring it.`, then the same level-2 recommendation as step 13 (not a stop).
Source: notice text `src/superclaude/skills/sc-recommend/SKILL.md:288` ("Never a STOP"); flag table `src/superclaude/commands/recommend.md:36`. UNVERIFIED (not run: needs a Claude Code session; derived from the command and guide text).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 16: Name the issue tier and template (no issue is filed)

**Do:** start a session in the fixture and ask the two questions. Do not allow any `gh` command; this step needs no GitHub.

```bash
cd /tmp/ic-d04/proj && SUPERCLAUDE_CODEGRAPH_AUTOINIT=0 claude
```

```text
Using ~/.claude/ISSUE-TIERS.md, which issue tier and which template would you use for this work: "Fix one typo in the README.md of this repository (about 5 minutes, nothing depends on it)". Name the tier and template only. Do not file an issue and do not run gh.
```

```text
Same question for: "Move the production database to a new schema. Nobody has done this before, data could be lost, and the owner and the security team must both agree." Name the tier and the template only. Do not file an issue and do not run gh.
```

**Expected result:** first answer: tier **None** (the tier guide's rule: sum 3 or less, Consequence 0 and Authority 1 or less; a root file does not count as a breadth area), no template, "a sentence in the issue is enough". Second answer: tier **Full** (Consequence 3 and Authority 3 each force Full), template `~/.claude/ISSUE-FULL.md`, and it mentions the file's two parts: Part 1 is the issue body and Part 2 is the decision-cards comment posted as the first comment. Claude's scoring prose is model text and will differ: judge on the tier names and the template path. No file is created and no `gh` call runs. If `~/.claude/ISSUE-TIERS.md` does not exist on your install (step 3), skip this step.
Source: tier table `src/superclaude/core/ISSUE-TIERS.md:21-30` (the rows None, Lite, Standard, Full at lines 27 to 30, and "Any other scores: ... or Consequence 3, or Authority 3, ..." for Full at line 30); Breadth rule that root files never count `ISSUE-TIERS.md:12`; template names in the table and `ISSUE-TIERS.md:34`; two parts of the Full template `src/superclaude/core/ISSUE-FULL.md:3`. UNVERIFIED (not run: needs a Claude Code session; derived from the command and guide text). Lite is rarely reached from the text alone (`ISSUE-TIERS.md:32`), so this guide does not test a Lite example.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 17: Your real setup and the fixtures are unchanged `[FREE]`

**Do:** type `/exit` in the session, then in the first terminal:

```bash
cksum ~/.claude/HOW-WE-WORK.md ~/.claude/ISSUE-TIERS.md ~/.claude/ISSUE-BACKLOG.md ~/.claude/commands/sc/help.md ~/.claude/commands/sc/recommend.md | diff /tmp/ic-d04/real.cksum - && echo real-unchanged
cd /tmp/ic-d04/proj && cksum src/utils/timefmt.py src/report/*.py | diff /tmp/ic-d04/proj.cksum - && echo fixture-unchanged
git status --porcelain --untracked-files=all
```

**Expected result:** `real-unchanged`, `fixture-unchanged`, and `git status` prints nothing: none of steps 10 to 16 changed a file the guide recorded. (A change to `~/.claude/...` by another tool or session of yours during the test would show here and is not a fault of the commands.)
Source: `/sc:help` is read-only (`help.md:132`); `/sc:recommend` never executes the recommended prompt (`recommend.md:146`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Edge cases (optional)

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[CLAUDE-SESSION]` `printf '# guide without markers\n' > /tmp/ic-d04/home/.claude/HOW-WE-WORK.md`, then repeat step 12 | exactly `Routing guide at <path> has no level table (markers missing). pipx/pip install: run superclaude update. Plugin install: update the SuperClaude plugin.` with `<path>` the guide's path; no table (UNVERIFIED (not run: needs a Claude Code session); derived from the command text) | `help.md:75-77` | ☐ |
| `[CLAUDE-SESSION]` `/sc:help` from the root of an IronClaude git clone | the table comes from that clone's `src/superclaude/core/HOW-WE-WORK.md` (checked first inside a checkout), and the third pointer names `src/superclaude/commands/<name>.md` under the clone (UNVERIFIED (not run: needs a Claude Code session); derived from the command text) | `help.md:67,93` | ☐ |
| `[CLAUDE-SESSION]` `/sc:recommend "Explain what src/utils/timefmt.py does"` in `/tmp/ic-d04/proj` | row `ask`, level 1: answer directly or `/sc:explain <target>`; no files change (UNVERIFIED (not run: needs a Claude Code session); derived from the routing row) | `src/superclaude/core/HOW-WE-WORK.md:330` | ☐ |
| `[CLAUDE-SESSION]` `/sc:recommend "Take the tested staging commit to a published 6.4.0 release"` in `/tmp/ic-d04/proj` | UNVERIFIED (not run: needs a Claude Code session). No routing-table row names `/sc:release`, `/sc:release-prep` or `/sc:release-testing` (Step 4a: the only release rows are `release-boundary` and `post-release`); the guide names `/sc:release` in section 3.13 (line 237) and the "Other commands" table (line 308). Record which route Claude gives: a recommendation of `/sc:release-split` or `/sc:post-release` for this request would be a routing gap, not a pass | `src/superclaude/core/HOW-WE-WORK.md:237,308,357-358` | ☐ |
| `[FREE]` `R superclaude recommend eval --help` | commands `plugin` and `run` | `commands.py:195-198`; observed in the WD1 run (`plugin  Run the plugin adoption gate: ...` and `run  Finalize the per-row best_model eval panel for --key under --mode.`) | ☐ |

## Cleanup

```bash
cd /tmp && case /tmp/ic-d04 in /tmp/ic-d04) rm -rf -- /tmp/ic-d04 ;; esac
```

Also remove the temporary folder step 1 created: its path is in `$T` (`case "$T" in /tmp/ic-d04-list.*) rm -rf -- "$T" ;; esac`). This removes the fixtures, the throwaway home (including anything Claude Code stored there in step 12), the helper cache and event files, and the checksum files. No step changed your `~/.claude` setup; step 17 confirms it. The Tier C sessions stay in Claude Code's own session history, like any session.

## Overall result

☐ **PASS**: capability works as documented for `v6.4.0` (version 6.4.0); the `/sc:help` "six levels" wording is recorded as the known defect, not as a failure
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 (f06c16c616e3ad767b18319465cbd1cb9be7d78c)`
