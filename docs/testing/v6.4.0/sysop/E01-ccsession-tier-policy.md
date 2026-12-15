# Sysop E2E Test Guide - `ccsession tier policy` (`v6.4.0`)

Anchor: v6.4.0 (tag f06c16c61, `superclaude --version` prints 6.4.0)

Supersedes: `docs/testing/master-51f0c9a1/sysop/E01-ccsession-tier-policy.md` (anchor 51f0c9a1). That guide stays as a historical record. What changed since it was written: `tier4` now has FOUR slots, in the order `T4Model01`, `T4Model04`, `T4Model02`, `T4Model03` (Muse Ember 1.1 is slot 04, listed second); the bundled model data version is `2026-12-10.1`; the Step 3 test fixture must define four Tier 4 slots (a fixture with three makes every later step fail with `T4Model04 is not set (needed by tier4)`); new Step 7 rows and a negative row show that stop; Step 9 gains request 8 (Tier 4). Carried from the older guide: the tier layout has `tier2b` (4 models) and `tier3` has 2 models; a request made for an agent is served outside the person's tier limit (issue 932); `model-resolve` and `in-my-tiers` are helper commands; Step 9 runs the real gateway shim against a local fake gateway, so the shim rules need no Claude Code session to be checked.

- **Capability:** the per-user tier policy of ccsession in Coder workspaces (a Coder workspace is the managed developer machine this team uses). `CCSESSION_TIER_RULES` (or the older `CCSESSION_ACCESS`) in the workspace env file sets, per Coder username, Coder role or everyone else, the tier a person starts on, the tiers they are offered and whether `/model` lists each model. Letter tiers (`tier1a`, `T1a_WINDOW`, `claude-gw-tier1a`) are part of the layout.
- **Audience:** system operator / administrator
- **Gate:** the policy is read from the workspace env file `/etc/aidev02/aienv.d/defaults.sh` (`DEFAULTS_FILE`, `src/superclaude/skills/ccsession-tag/models.py:109`; `defaults_path`, `models.py:325-333`), a file pushed from the Coder template and changed only through review (`src/superclaude/skills/ccsession-tag/README.md`, "Per-user tiers", last paragraph). ccsession applies it to the workspace owner named by `CODER_WORKSPACE_OWNER_NAME` and `CODER_WORKSPACE_OWNER_ROLES` (`owner_name`, `owner_roles`, `models.py:504-524`), set by the Coder agent and template. `user_access` picks the owner's entry and stops the launch on a broken one (`models.py:527-625`). The limit is advisory: only a gateway key limited to those models enforces it (`README.md`, "The limit is advisory"). On the Coder workspace used to run this guide the file was `-rw-r--r-- root root` and not writable by the workspace user (real `ls -l`, 15 December 2026; owner and mode are set by the Coder template, outside this repository).
- **Source of truth:** `src/superclaude/skills/ccsession-tag/models.py:58-109,325-333,381-484,504-660,850-1108`; `src/superclaude/skills/ccsession-tag/ccsession:1137-1140,1458-1500,2318-2336,2343-2351,2409-2411`; `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:218-252,443-466,648-725,841-858`; `src/superclaude/skills/ccsession-tag/README.md` ("Tiers (Coder workspaces)", `README.md:613-780`); `src/superclaude/skills/ccsession-tag/ccsession-models.json` (`tiers`, `version`, lines 3 and 120-128); `CHANGELOG.md:181-183` (issue 932, section "ccsession: agent requests are served outside the role tier limit (#932)"), `CHANGELOG.md:339-343` (issue 488, the tier layout, section "ccsession tiers: Tier 2b, ..."), `CHANGELOG.md:51` (the `T4Model04` slot and its merge-order dependency, section "ccsession: Muse Ember 1.1 joins Tier 4 (issue 523)"). The CHANGELOG line numbers are those of the tree this pull request produces (this release's own edits shifted them: at the tag `git show v6.4.0:CHANGELOG.md` the first two sit at 141-143 and 293-297); if they have moved again, find the section by its heading
- **Est. time:** Tier A: 3 minutes. Tier B: 20 to 25 minutes. Tier C: 15 to 25 minutes (optional).

## What each tier needs

| Tier | Needs | Writes | Status of the expected results |
|---|---|---|---|
| A (Steps 1 and 2) | a Coder workspace in tier mode | nothing | derived from code, and run on a Coder workspace on 15 December 2026 (Step 2 ran against the tag's `ccsession` in a throwaway `HOME`) |
| B (Steps 3 to 9) | Linux with `bash`, `python3`, `curl` in `/usr/bin` or `/bin`; loopback ports 5191 and 5192 free | files under `/tmp/e01` only | run for real against the v6.4.0 source on 15 December 2026; every output below was seen |
| C (Step 10) | a Coder workspace, a Claude Code session and a real gateway | files under `/tmp/e01` and a model call | `UNVERIFIED (not run: needs a Claude Code session and a gateway)`, derived from code; the non-Claude parts of it were run |

No step needs GitHub or Orca.

## Preconditions

- IronClaude v6.4.0 installed (tag `f06c16c61`, `superclaude install` done for your user). The installed skill is the v6.4.0 build when these four commands print `2`, `1`, `1` and `1` (the last one checks the fourth Tier 4 slot; run at the tag, they print exactly that):

  ```bash
  SK="${SK:-$HOME/.claude/skills/ccsession-tag}"
  grep -c 'x-claude-code-agent-id' "$SK/local-gateway-alias-proxy.py"
  grep -c '^def in_my_tiers' "$SK/models.py"
  grep -c '"tier2b"' "$SK/ccsession-models.json"
  grep -c '"T4Model04"' "$SK/ccsession-models.json"
  ```

  Anything else means an older ccsession: the expected results below may not hold. To test a checkout instead of the installed copy, set `SK=<checkout>/src/superclaude/skills/ccsession-tag` before the commands.
- A Coder workspace whose env file `/etc/aidev02/aienv.d/defaults.sh` defines tier windows (`T<N>_WINDOW`), so ccsession runs in tier mode (`tier_mode`, `models.py:474-484`). Tier A and Tier C need it; Tier B does not.
- **Privilege/gate satisfied.** Changing the real policy needs write access to `/etc/aidev02/aienv.d/defaults.sh`, which a workspace user does not have, and a reviewed change to the Coder template that pushes it. Coder role assignment (the roles that reach `CODER_WORKSPACE_OWNER_ROLES`) is a Coder admin action outside this repository. This guide needs neither: it tests the policy from repository code by pointing `AIDEV_AI_DEFAULTS_PATH` at a test env file (`defaults_path`, `models.py:325-333`) and setting `CODER_WORKSPACE_OWNER_NAME` and `CODER_WORKSPACE_OWNER_ROLES` per command in a throwaway shell environment.
- `/tmp/e01` does not exist (`[ ! -e /tmp/e01 ] && echo OK` prints `OK`).
- **Safety.**
  - Never edit the real `/etc/aidev02/aienv.d/defaults.sh` for this test. A broken rules line there stops ccsession for every Coder user until it is fixed (`README.md`, "Per-user tiers": "stops ccsession for every Coder user until it is fixed"). Every rule in this guide lives in a file under `/tmp/e01`.
  - Tier A only reads. Tier B writes only under `/tmp/e01`, with a throwaway `HOME` and cache (`/tmp/e01/home`, `/tmp/e01/cache`), `CLAUDE_BIN=/bin/false` and `CCSESSION_MODELS_REFRESH=0`: it never starts Claude Code and never fetches model data. Every Tier B launch through `ccsession` is one the policy refuses, which ends before the shim and the session folder (`apply_tier_selection`, `ccsession:1477,1485`). Step 9 starts one gateway shim and one fake gateway on loopback ports 5191 and 5192 and stops both again; they never talk to a real gateway.
  - Tier C copies your real env file into `/tmp/e01/live.sh` (it may hold gateway settings; `/tmp/e01` is made readable only by you, and Cleanup removes it) and runs one Claude Code session with a second throwaway `HOME` (`/tmp/e01/c-home`). That `HOME` has no `settings.json`, so no SuperClaude hooks run and your real `~/.claude` is not written.
  - Never run `pkill -f local-gateway-alias-proxy.py`: one shim serves every ccsession session of yours with the same settings, so that command cuts all of them. Cleanup stops only the processes this guide started, by the process ids it saved.
  - `ccsession` starts Claude Code with `--dangerously-skip-permissions --allowedTools=Grep` unless `CC_CLAUDE_FLAGS` is set or `CCSESSION_PERMISSIONS=default` is exported (then only `--allowedTools=Grep` is added) (`ccsession:158-165`). In Tier C, type only the prompts this guide gives.

## What you're verifying

- The rules grammar `<who>=<start tier>[:<tier>,...][+models]`, where `<who>` is a Coder username, `role:<coder role>` or `*` (`_ACCESS_ENTRY`, `models.py:77-83`).
- Precedence: the owner's username entry, then the first `role:` entry (in file order) matching one of their roles, then `*`; with no match, `CCSESSION_DEFAULT_TIER` and every tier (`user_access`, `models.py:568-589`).
- `CCSESSION_ACCESS` is read only when the file has no `CCSESSION_TIER_RULES` line (`models.py:86-90,550-551`).
- A broken or repeated entry that applies to the owner stops the launch with the reason instead of opening every tier; a malformed piece of the value, or a second line naming the setting, stops every launch (`models.py:381-439,562-586`).
- A limited user's `--help`, `--models-status`, `--tier`, `--model` and the shim's `/model` list and routing cover only the allowed tiers (`models.py:635-642,919-993`; `local-gateway-alias-proxy.py:218-252`).
- Requests made for an agent are served from any defined tier; the person's own requests keep the limit (issue 932; `local-gateway-alias-proxy.py:715,841-858`). This is carried from the master-51f0c9a1 guide (new there since v5.0.0).
- Letter tiers and `tier2b`: `tier1a` / `1A` / `T1a_WINDOW` / `claude-gw-tier1a` (`_TIER`, `models.py:69`; `tier_number`, `models.py:494-501`); the bundled data defines `tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4` (`ccsession-models.json`, key `tiers`).
- Tier 4 has four slots, listed in the order `T4Model01`, `T4Model04`, `T4Model02`, `T4Model03` (`ccsession-models.json:120-128`; `README.md:631-634`): ccsession orders a tier by the slot names in its list, not by slot number, so the slot numbers read out of order. A workspace env file (or a test fixture) that lacks `T4Model04` stops every tier-mode launch with `T4Model04 is not set (needed by tier4)` (`_all_tiers`, `models.py:666-669`; `CHANGELOG.md:51`).
- The limit is advisory: the owner can undo it from their own environment. That is expected behaviour, not a FAIL (`README.md`, "The limit is advisory").

---

## Steps

### Tier A - free smoke on your workspace (read-only)

#### Step 1 - The gate: the real env file and its policy lines `[FREE]`

**Do:**

```bash
F=/etc/aidev02/aienv.d/defaults.sh
ls -l "$F"
[ -w "$F" ] && echo "WRITABLE by $(id -un)" || echo "not writable by $(id -un)"
grep -n -E 'CCSESSION_.*(TIER_RULES|ACCESS)|CCSESSION_DEFAULT_TIER|CCSESSION_MODEL_ORDER' "$F" | cut -c1-120
grep -c -E '^[[:space:]]*export[[:space:]]+T[0-9]{1,2}[a-z]?_WINDOW=' "$F"
grep -c -E '^[[:space:]]*export[[:space:]]+T4Model04=' "$F"
```

**Expected result:**

- `ls` lists the file; `not writable by <you>`. The file is pushed from the Coder template and changed only through review (`README.md`, "Per-user tiers"). UNVERIFIED (not run: owner and mode are set by the Coder template, outside this repository); on the workspace where this guide was run (15 December 2026) they were `-rw-r--r-- 1 root root` and the command printed `not writable by <you>`. `WRITABLE` is a finding for the Coder admin: any workspace user could then change everyone's policy.
- Each of `CCSESSION_TIER_RULES` and `CCSESSION_ACCESS` appears on at most one line, as one `export NAME="..."` (or the guarded `[ -z "${NAME:-}" ] && export NAME=...` form), and nowhere else, comments included (`read_defaults_file`, `models.py:381-439`; `_RULES_GUARD`, `models.py:103-108`). A second line naming either one is a FAIL of the real file: it stops ccsession for every Coder user. (On the workspace where this guide was run, `CCSESSION_ACCESS=""` and `CCSESSION_TIER_RULES="role:owner=tier1b+models ..."` each had one line.)
- The first count (`T<N>_WINDOW` lines) is 1 or more: tier mode is on (`tier_mode`, `models.py:474-484`). `0`: tier mode is off in this workspace; Step 2 and Tier C do not apply (mark them N/A). (It printed `8` on the workspace where this guide was run.)
- The second count (`T4Model04`) is `1`. `0` means the workspace env file lacks the fourth Tier 4 slot, so every tier-mode launch with the v6.4.0 model data stops with `T4Model04 is not set (needed by tier4)`: a finding for the Coder admin (`CHANGELOG.md:51`). It printed `1` on the workspace where this guide was run (the slot named `muse-ember-1.1` there).

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 2 - Your own access as ccsession sees it `[FREE]`

**Do:**

```bash
echo "owner=${CODER_WORKSPACE_OWNER_NAME:-<unset>} roles=${CODER_WORKSPACE_OWNER_ROLES:-<unset>}"
ccsession --models-status | tail -n 2
ccsession --help | sed -n '/^Tiers in this workspace/,$p'
```

**Expected result:**

- Your Coder username and comma-separated roles. A plain member holds `member` (Coder also sends `organization-member`); site-wide roles such as `owner`, `user-admin`, `template-admin`, `auditor` appear when you hold them (`owner_roles`, `models.py:514-524`; `README.md`, "Per-user tiers").
- `Tier mode:          on (settings from /etc/aidev02/aienv.d/defaults.sh); tiers: <every defined tier>`, then an `Access:` line (`status`, `models.py:1073-1108`; `ccsession:2348-2351`). On the workspace where this guide was run the tier list was `tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4` (the line was produced by the tag's `ccsession --models-status` in a throwaway `HOME`, with `CCSESSION_SKIP_ENV_FILE=1`). The `Access:` line is one of:
  - `Access:             <you> starts on <tier>; tiers: <your tiers>[; models listed] (CCSESSION_TIER_RULES[, <role:... or *>])` when an entry applies to you; the part after the comma names the role or `*` entry that matched, and is absent for a username entry (`models.py:1094-1100`). Example seen: `Access:             <user> starts on tier1b; tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4; models listed (CCSESSION_TIER_RULES, role:user-admin)`.
  - `Access:             <you>: not listed; default tier, every tier` when none does (`models.py:1101-1105`).
  - `Tier mode:          on (...); tiers: invalid (<reason>)` when the file is broken for you: a FAIL of the real file (`models.py:1091-1092`).
- The help ends with `Tiers in this workspace (* = default):` and one `ccsession --tier <tier>` entry per tier on your `Access:` line, with `*` on your start tier (`show_help`, `ccsession:2318-2329`; `tiers`, `models.py:997-1009`).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ N/A - notes: `______`

### Tier B - the policy from repository code, with throwaway files under /tmp/e01

#### Step 3 - Build the throwaway env, the helpers and a test env file `[LOCAL-WRITE]`

**Do:**

```bash
SK="${SK:-$HOME/.claude/skills/ccsession-tag}"
[ ! -e /tmp/e01 ] || { echo "/tmp/e01 exists: run Cleanup first"; false; }
mkdir -p /tmp/e01/home /tmp/e01/cache /tmp/e01/bin && chmod 700 /tmp/e01
ln -s "$SK/ccsession" /tmp/e01/bin/ccsession
printf 'E1_SK=%q\nE1_MODELS=%q\n' "$SK" "$SK/models.py" > /tmp/e01/e1.sh
cat >> /tmp/e01/e1.sh <<'EOF'
e1() {  # clean environment: throwaway HOME and cache, the test env file, no Claude, no network
  env -i PATH=/tmp/e01/bin:/usr/bin:/bin HOME=/tmp/e01/home XDG_CACHE_HOME=/tmp/e01/cache \
    AIDEV_AI_DEFAULTS_PATH=/tmp/e01/defaults.sh CCSESSION_MODELS_REFRESH=0 \
    CLAUDE_BIN=/bin/false PYTHONDONTWRITEBYTECODE=1 "$@"
}
rule() {  # rule <name> <line>...: /tmp/e01/<name>.sh = the tier settings plus the given lines
  local f="/tmp/e01/$1.sh"; shift
  cp /tmp/e01/tiers.sh "$f" && printf '%s\n' "$@" >> "$f"
}
EOF
source /tmp/e01/e1.sh
{
  echo 'export CCSESSION_DEFAULT_TIER=tier2'
  for t in 0:2 1a:2 1b:3 2:6 2b:4 3:2 4:4; do
    n=${t%:*}; echo "export T${n}_WINDOW=400000"
    for i in $(seq 1 "${t#*:}"); do
      printf 'export T%sModel%02d=e01-t%s-m%d\nexport T%sModel%02d_WINDOW=400000\n' "$n" "$i" "$n" "$i" "$n" "$i"
    done
  done
} > /tmp/e01/tiers.sh
rule defaults 'export CCSESSION_TIER_RULES="alice=tier1b:tier1b,tier2 role:auditor=tier1a+models *=tier2:tier2,tier2b,tier3,tier4"'
e1 python3 "$E1_MODELS" tier-mode; echo "exit=$?"
e1 ccsession --models-status
```

**Expected result:**

- `exit=0`: the test file defines tier windows, so tier mode is on (`tier_mode`, `models.py:474-484`). The slot counts follow the bundled layout: tier0 2 models, tier1a 2, tier1b 3, tier2 6, tier2b 4, tier3 2, tier4 4 (`ccsession-models.json`, key `tiers`, `models_env`). The loop in the command takes `4:4` on purpose: it writes `T4Model01` to `T4Model04`, and the fixture model of slot `T4Model0M` is `e01-t4-mM`. A missing slot stops the launch with `T<N>Model0M is not set (needed by tier<N>)` (`_all_tiers`, `models.py:666-669`): a fixture written with `4:3` (the layout of the older guide) makes Steps 3 to 9 print `T4Model04 is not set (needed by tier4)` instead of the lines below (Step 7 shows that failure on purpose).
- The status block (`models.py:1073-1108`; seen on 15 December 2026 against the v6.4.0 source):

```text
Model data version: 2026-12-10.1 (bundled)
Source URL:         https://raw.githubusercontent.com/IronbellyOrg/IronClaude/master/src/superclaude/skills/ccsession-tag/ccsession-models.json
Cache:              /tmp/e01/cache/ccsession/models.json
Last check:         never
Profiles:           claude, gpt, grok, muse, wonderfull, wonder, qwen, glm
Tier mode:          on (settings from /tmp/e01/defaults.sh); tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4
Access:             owner unknown starts on tier2; tiers: tier2, tier2b, tier3, tier4 (CCSESSION_TIER_RULES, *)
```

- `bundled` and `never`: the empty throwaway cache leaves the copy shipped with the skill in use (`load`, `models.py:233-244`). The model data version is the one in `ccsession-models.json` of your build (`"version"`, line 3); `2026-12-10.1` is v6.4.0's. With no owner name, only the `*` entry of `CCSESSION_TIER_RULES` applies, because it was meant to limit exactly such a terminal (`models.py:562-567`).

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 4 - Precedence: username, then the first matching role, then `*` `[LOCAL-WRITE]`

**Do:**

```bash
s() { e1 "$@" python3 "$E1_MODELS" status | tail -n 1; }
s CODER_WORKSPACE_OWNER_NAME=alice CODER_WORKSPACE_OWNER_ROLES=member,auditor
s CODER_WORKSPACE_OWNER_NAME=Alice
s CODER_WORKSPACE_OWNER_NAME=bob CODER_WORKSPACE_OWNER_ROLES=member,auditor
s CODER_WORKSPACE_OWNER_NAME=carol CODER_WORKSPACE_OWNER_ROLES=member
rule order 'export CCSESSION_TIER_RULES="role:auditor=tier1a role:user-admin=tier3:tier3"'
s AIDEV_AI_DEFAULTS_PATH=/tmp/e01/order.sh CODER_WORKSPACE_OWNER_NAME=dan CODER_WORKSPACE_OWNER_ROLES=user-admin,auditor
s AIDEV_AI_DEFAULTS_PATH=/tmp/e01/order.sh CODER_WORKSPACE_OWNER_NAME=dan CODER_WORKSPACE_OWNER_ROLES=user-admin
s AIDEV_AI_DEFAULTS_PATH=/tmp/e01/order.sh CODER_WORKSPACE_OWNER_NAME=erin CODER_WORKSPACE_OWNER_ROLES=member
e1 AIDEV_AI_DEFAULTS_PATH=/tmp/e01/order.sh CODER_WORKSPACE_OWNER_NAME=erin python3 "$E1_MODELS" default-tier
```

**Expected result:** in this order (`user_access`, `models.py:568-625`; `status`, `models.py:1094-1105`):

```text
Access:             alice starts on tier1b; tiers: tier1b, tier2 (CCSESSION_TIER_RULES)
Access:             Alice starts on tier1b; tiers: tier1b, tier2 (CCSESSION_TIER_RULES)
Access:             bob starts on tier1a; tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4; models listed (CCSESSION_TIER_RULES, role:auditor)
Access:             carol starts on tier2; tiers: tier2, tier2b, tier3, tier4 (CCSESSION_TIER_RULES, *)
Access:             dan starts on tier1a; tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4 (CCSESSION_TIER_RULES, role:auditor)
Access:             dan starts on tier3; tiers: tier3 (CCSESSION_TIER_RULES, role:user-admin)
Access:             erin: not listed; default tier, every tier
tier2
```

- `alice` holds `auditor` but her username entry wins; usernames match without regard to case (`models.py:575,581`).
- `bob` matches `role:auditor`; with no tier list he gets every tier, and `+models` shows as `models listed` (`models.py:589-598`).
- `dan` holds both roles: the `role:auditor` entry comes first in the file, so it wins whatever the order of his roles (`models.py:587-589`).
- `erin` matches nothing in a file without `*`: `CCSESSION_DEFAULT_TIER` (`tier2`) with every tier (`default-tier`, `models.py:1010-1048`).

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 5 - A limited user sees and may use only the allowed tiers; letter tiers `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/e01
C="CODER_WORKSPACE_OWNER_NAME=carol CODER_WORKSPACE_OWNER_ROLES=member"
e1 $C ccsession --help | sed -n '/^Tiers in this workspace/,$p'
e1 $C ccsession e01-check --tier tier1a; echo "exit=$?"
e1 $C ccsession e01-check --model e01-t1a-m1; echo "exit=$?"
e1 $C ccsession e01-check --model claude-gw-tier1a; echo "exit=$?"
e1 $C python3 "$E1_MODELS" tier-resolve tier3; echo "exit=$?"
e1 CODER_WORKSPACE_OWNER_NAME=alice python3 "$E1_MODELS" tier-resolve 1B; echo "exit=$?"
e1 $C python3 "$E1_MODELS" tier-resolve tier4 | tail -n 1
e1 $C python3 "$E1_MODELS" in-my-tiers e01-t3-m1; echo "in-my-tiers e01-t3-m1 exit=$?"
e1 $C python3 "$E1_MODELS" in-my-tiers e01-t1a-m1; echo "in-my-tiers e01-t1a-m1 exit=$?"
find /tmp/e01/home /tmp/e01/cache -mindepth 1 | wc -l
```

**Expected result:**

- The help lists four entries, `* ccsession --tier tier2`, `ccsession --tier tier2b`, `ccsession --tier tier3`, `ccsession --tier tier4`, each followed by `Tier <n>, 400000 token window: <its e01-... models>` (`show_help`, `ccsession:2318-2329`). `tier2b` has four models, `tier3` two, `tier4` four, listed in slot order of the list, not by slot number: `Tier 4, 400000 token window: e01-t4-m1, e01-t4-m4, e01-t4-m2, e01-t4-m3` (`T4Model01`, `T4Model04`, `T4Model02`, `T4Model03`; `ccsession-models.json:120-128`).
- `ccsession: tier1a is not available to carol (available: tier2, tier2b, tier3, tier4)`, `exit=2` (`unavailable`, `models.py:635-642`; `tier-resolve`, `models.py:919-929`; `ccsession:1485`).
- `ccsession: e01-t1a-m1 is not in a tier available to carol (available: tier2, tier2b, tier3, tier4)`, `exit=2` (`model-resolve`, `models.py:965-973`; `ccsession:1477`).
- `ccsession: tier1a is not available to carol (available: tier2, tier2b, tier3, tier4)`, `exit=2`: naming a tier by its picker id (`claude-gw-tier1a`) with `--model` is refused the same way. This is new since v5.0.0 (`models.py:957-959`).
- `tier-resolve tier3` is what a launch with `--tier tier3` runs first (`ccsession:1485`): `PROFILE_MODEL=claude-gw-tier3[1m]`, `PROFILE_CONTEXT=400000`, `PROFILE_COMPACT_WINDOW=400000`, `PROFILE_REQUIRES_SHIM=1`, `PROFILE_LABEL=Tier 3: e01-t3-m1, e01-t3-m2`, `exit=0` (`models.py:931-939`).
- `1B` is the letter tier `tier1b`: `PROFILE_MODEL=claude-gw-tier1b[1m]`, `PROFILE_LABEL=Tier 1b: e01-t1b-m1, e01-t1b-m2, e01-t1b-m3`, `exit=0` (`tier_number`, `models.py:494-501`).
- `tier-resolve tier4` ends with the line `PROFILE_LABEL=Tier 4: e01-t4-m1, e01-t4-m4, e01-t4-m2, e01-t4-m3`: the fourth slot is second in the label because the data lists it second (`models.py:931-939`; `ccsession-models.json:123-126`). Seen on 15 December 2026, v6.4.0 source.
- `in-my-tiers e01-t3-m1 exit=0` and `in-my-tiers e01-t1a-m1 exit=1`: the helper that decides whether the workspace's own default model (`ANTHROPIC_MODEL`) may start a session is silent and answers by exit code (`in_my_tiers`, `models.py:893-904`; `ccsession:1471-1474`).
- `0`: the refused launches wrote nothing into the throwaway `HOME` or cache.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 6 - `CCSESSION_ACCESS` is read only when there is no `CCSESSION_TIER_RULES` line `[LOCAL-WRITE]`

**Do:**

```bash
rule access 'export CCSESSION_ACCESS="alice=tier3:tier3,tier4"'
rule both 'export CCSESSION_ACCESS="alice=tier3:tier3,tier4"' 'export CCSESSION_TIER_RULES="alice=tier1a"'
s AIDEV_AI_DEFAULTS_PATH=/tmp/e01/access.sh CODER_WORKSPACE_OWNER_NAME=alice
s AIDEV_AI_DEFAULTS_PATH=/tmp/e01/both.sh CODER_WORKSPACE_OWNER_NAME=alice
s AIDEV_AI_DEFAULTS_PATH=/tmp/e01/access.sh
e1 AIDEV_AI_DEFAULTS_PATH=/tmp/e01/access.sh python3 "$E1_MODELS" tier-resolve tier0 2>&1 | head -n 2
```

**Expected result:**

```text
Access:             alice starts on tier3; tiers: tier3, tier4 (CCSESSION_ACCESS)
Access:             alice starts on tier1a; tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4 (CCSESSION_TIER_RULES)
Access:             owner unknown (no CODER_WORKSPACE_OWNER_NAME): not listed; default tier, every tier
[ccsession] NOTE: workspace owner unknown (no CODER_WORKSPACE_OWNER_NAME); CCSESSION_ACCESS not applied
PROFILE_MODEL=claude-gw-tier0[1m]
```

- With a `CCSESSION_TIER_RULES` line, `CCSESSION_ACCESS` is ignored (`user_access`, `models.py:550-551`; `README.md`, "`CCSESSION_ACCESS` is the older form").
- `CCSESSION_ACCESS` has no `*` meaning for a terminal that does not know its owner: it is not applied, and the launch says so (`models.py:566-567`; `_note_owner_unknown`, `models.py:862-876`).
- Keep `CCSESSION_ACCESS` in the real file only for workspaces still on an older ccsession, and put `role:` and `*` entries only in `CCSESSION_TIER_RULES`: older copies understand only username entries in `CCSESSION_ACCESS` and stop on any other (`models.py:86-90`; `README.md`, "`CCSESSION_ACCESS` is the older form").

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 7 - A broken or duplicate entry stops the launch with the reason `[LOCAL-WRITE]`

**Do:** each `ccsession e01-check` line is a launch the policy must refuse; each `default-tier` line is what a launch runs for another user (`ccsession:1483`):

```bash
rule dup 'export CCSESSION_TIER_RULES="alice=tier2 alice=tier3 *=tier2"'
rule undef 'export CCSESSION_TIER_RULES="alice=tier9 *=tier2"'
rule startout 'export CCSESSION_TIER_RULES="alice=tier1a:tier2,tier3"'
rule emptylist 'export CCSESSION_TIER_RULES="alice=tier2:"'
rule stray 'export CCSESSION_TIER_RULES="alice=tier2 :tier3 *=tier2"'
rule twostar 'export CCSESSION_TIER_RULES="*=tier2:tier2 *=tier3"'
rule comment 'export CCSESSION_TIER_RULES="alice=tier2"' '# CCSESSION_TIER_RULES was tier3 before'
for f in dup undef startout emptylist stray comment; do
  e1 AIDEV_AI_DEFAULTS_PATH=/tmp/e01/$f.sh CODER_WORKSPACE_OWNER_NAME=alice ccsession e01-check; echo "$f alice exit=$?"
done
for f in dup undef stray comment; do
  e1 AIDEV_AI_DEFAULTS_PATH=/tmp/e01/$f.sh CODER_WORKSPACE_OWNER_NAME=bob python3 "$E1_MODELS" default-tier; echo "$f bob exit=$?"
done
e1 AIDEV_AI_DEFAULTS_PATH=/tmp/e01/twostar.sh ccsession e01-check; echo "twostar no-owner exit=$?"
```

**Expected result:** for alice, each launch prints one line and exits 2 (`ccsession:1483`):

| File | Message (after the `ccsession:` prefix and a space) | Source |
|---|---|---|
| `dup` | `CCSESSION_TIER_RULES has 2 entries for alice` | `models.py:583-584` |
| `undef` | `CCSESSION_TIER_RULES entry 'alice=tier9': tier9 is not a defined tier (defined: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4)` | `models.py:606-611` |
| `startout` | `CCSESSION_TIER_RULES entry 'alice=tier1a:tier2,tier3': start tier tier1a is not in its tier list` | `models.py:612-615` |
| `emptylist` | `CCSESSION_TIER_RULES entry 'alice=tier2:': empty tier list after ':'` | `models.py:595-605` |
| `stray` | `CCSESSION_TIER_RULES: ':tier3' is not <username>=<start tier>[:<tier>,...], role:<coder role>=... or *=...` | `models.py:569-574` |
| `comment` | `CCSESSION_TIER_RULES must be set by one line, export CCSESSION_TIER_RULES="...", and named nowhere else, comments included (found: [...both lines...])` | `models.py:421-438,562-565` |

For bob, who has no entry of his own:

- `dup bob` and `undef bob` print `tier2`, `exit=0`: an entry for another user is checked only when it is the one that applies, so alice's broken entry does not stop bob (`models.py:575-589`).
- `stray bob` and `comment bob` print the same message as for alice, `exit=3` (the launch would exit 2): a malformed piece of the value, or a second line naming the setting, could be anyone's, so it stops every launch (`models.py:562-574`; `README.md`, "Per-user tiers").
- `twostar`: `ccsession: CCSESSION_TIER_RULES has 2 entries for *`, `exit=2`, even with no owner name (`models.py:562-567,585-586`).

**Do (new since the older guide; a workspace without the fourth Tier 4 slot):** this copies the Step 3 test file without its `T4Model04` lines, which is what a workspace that has not received the slot looks like to v6.4.0 (`CHANGELOG.md:51`):

```bash
grep -v 'T4Model04' /tmp/e01/defaults.sh > /tmp/e01/noslot4.sh
M="CODER_WORKSPACE_OWNER_NAME=carol CODER_WORKSPACE_OWNER_ROLES=member"
e1 AIDEV_AI_DEFAULTS_PATH=/tmp/e01/noslot4.sh $M ccsession e01-check; echo "noslot4 launch exit=$?"
e1 AIDEV_AI_DEFAULTS_PATH=/tmp/e01/noslot4.sh $M python3 "$E1_MODELS" status | tail -n 1
e1 AIDEV_AI_DEFAULTS_PATH=/tmp/e01/noslot4.sh $M python3 "$E1_MODELS" tier-resolve tier2; echo "noslot4 tier-resolve exit=$?"
```

**Expected result:** (seen on 15 December 2026 against the v6.4.0 source; the launch prints one line, the status line shows the same reason, and `tier-resolve` fails for a tier that is not Tier 4 as well, because every tier is checked together)

```text
ccsession: T4Model04 is not set (needed by tier4)
noslot4 launch exit=2
Tier mode:          on (settings from /tmp/e01/noslot4.sh); tiers: invalid (T4Model04 is not set (needed by tier4))
ccsession: T4Model04 is not set (needed by tier4)
noslot4 tier-resolve exit=3
```

The cause is `_all_tiers` (`models.py:666-669`): it raises when a slot the model data names has no value in the env file. The status text follows `models.py:1091-1092`. A real workspace in this state is a finding for the Coder admin (add `T4Model04` and `T4Model04_WINDOW`), not a defect of the policy rules.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 8 - The advisory-limit bypass is expected `[LOCAL-WRITE]`

**Do:**

```bash
s CODER_WORKSPACE_OWNER_NAME=carol CODER_WORKSPACE_OWNER_ROLES=member,auditor
s CODER_WORKSPACE_OWNER_NAME=alice2
rule own 'export CCSESSION_DEFAULT_TIER=tier0'
s AIDEV_AI_DEFAULTS_PATH=/tmp/e01/own.sh CODER_WORKSPACE_OWNER_NAME=carol
e1 CODER_WORKSPACE_OWNER_NAME=carol CCSESSION_TIERS=0 python3 "$E1_MODELS" tier-mode; echo "exit=$?"
e1 CODER_WORKSPACE_OWNER_NAME=carol CCSESSION_TIERS=0 python3 "$E1_MODELS" status | tail -n 1
s
```

**Expected result:** each line shows a way the workspace owner can widen their own access. This is designed behaviour: record it as PASS when it behaves as below (`README.md`, "The limit is advisory").

- `carol` claiming `auditor` in her own environment: `Access:             carol starts on tier1a; tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4; models listed (CCSESSION_TIER_RULES, role:auditor)`. The roles come from the environment (`owner_roles`, `models.py:514-524`).
- Any other name: `Access:             alice2 starts on tier2; tiers: tier2, tier2b, tier3, tier4 (CCSESSION_TIER_RULES, *)`; a name that has an entry would get that entry instead (`owner_name`, `models.py:504-511`).
- Her own env file without a rules line: `Access:             carol: not listed; default tier, every tier` (`defaults_path`, `models.py:325-333`; `models.py:1101-1105`).
- `CCSESSION_TIERS=0`: `exit=1` (tier mode off) and `Tier mode:          off (no T<N>_WINDOW in the workspace env)`. The status text names the missing-window case even though the file has windows: that is how the code words it (`models.py:481-482,1106-1107`); ccsession then uses its profiles, outside the policy (`ccsession:1137-1139`).
- No owner name: `Access:             owner unknown starts on tier2; tiers: tier2, tier2b, tier3, tier4 (CCSESSION_TIER_RULES, *)`. Under `CCSESSION_TIER_RULES` with a `*` entry, dropping the owner name does not widen access; under `CCSESSION_ACCESS` alone it does (Step 6, `models.py:562-567`).
- Not testable here: calling a model directly with the gateway key. Only a gateway key limited to the allowed models enforces the policy (`README.md`, "The limit is advisory"); that key scoping is LiteLLM configuration outside this repository.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 9 - The real shim: own requests keep the limit, agent requests do not (issue 932) `[LOCAL-WRITE]`

This runs the real gateway shim (`local-gateway-alias-proxy.py`) against a fake gateway you start in this step. The fake gateway answers every POST with the model name it was asked for, so you see which model the shim routed to. No Claude Code and no real gateway are used. Needs `curl`, and loopback ports 5191 (shim) and 5192 (fake gateway) free.

**Do:**

```bash
source /tmp/e01/e1.sh
cd /tmp/e01
for p in 5191 5192; do (exec 3<>/dev/tcp/127.0.0.1/$p) 2>/dev/null && echo "port $p is busy: stop what uses it first"; done
cat > /tmp/e01/fake-gateway.py <<'EOF'
import http.server, json, sys

class Handler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        size = int(self.headers.get("Content-Length", 0) or 0)
        body = json.loads(self.rfile.read(size) or b"{}")
        out = json.dumps({"fake_gateway_saw_model": body.get("model")}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    def log_message(self, *args):
        pass

http.server.HTTPServer(("127.0.0.1", int(sys.argv[1])), Handler).serve_forever()
EOF
python3 /tmp/e01/fake-gateway.py 5192 & echo $! > /tmp/e01/gw.pid
rule shim 'export CCSESSION_TIER_RULES="carol=tier2:tier2,tier2b,tier3,tier4 *=tier2"'
env -i PATH=/usr/bin:/bin HOME=/tmp/e01/home XDG_CACHE_HOME=/tmp/e01/cache PYTHONDONTWRITEBYTECODE=1 \
  AIDEV_AI_DEFAULTS_PATH=/tmp/e01/shim.sh CODER_WORKSPACE_OWNER_NAME=carol CODER_WORKSPACE_OWNER_ROLES=member \
  GW_PROXY_UPSTREAM=http://127.0.0.1:5192/cli GW_PROXY_PORT=5191 GW_PROXY_LOGFILE=/tmp/e01/shim.log \
  python3 "$E1_SK/local-gateway-alias-proxy.py" 2> /tmp/e01/shim.err &
echo $! > /tmp/e01/shim.pid
for i in 1 2 3 4 5 6 7 8 9 10; do curl -s -o /dev/null http://127.0.0.1:5191/__ccsession_shim && break; sleep 0.5; done
cat /tmp/e01/shim.err
post() {  # post <model> [extra curl arguments]: one request through the shim
  m=$1; shift
  curl -s -w ' [HTTP %{http_code}]\n' -X POST http://127.0.0.1:5191/v1/messages -H 'content-type: application/json' \
    -d "{\"model\":\"$m\",\"max_tokens\":1,\"messages\":[]}" "$@"
}
echo "-- 1 own request, allowed tier";            post claude-gw-tier2
echo "-- 2 own request, tier outside the limit";  post claude-gw-tier1a
echo "-- 3 agent request, same tier";             post claude-gw-tier1a -H 'x-claude-code-agent-id: a1'
echo "-- 4 agent request, undefined tier";        post claude-gw-tier9 -H 'x-claude-code-agent-id: a1'
echo "-- 5 own request, named model outside";     post e01-t1a-m1
echo "-- 6 agent request, named model outside";   post e01-t1a-m1 -H 'x-claude-code-agent-id: a1'
echo "-- 7 empty agent header";                   post claude-gw-tier1a -H 'x-claude-code-agent-id;'
echo "-- 8 own request, Tier 4 allowed";         post claude-gw-tier4
echo "-- shim log"; cat /tmp/e01/shim.log
curl -s http://127.0.0.1:5191/__ccsession_shim | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["tier_mode"], list(d["tiers"]))'
```

**Expected result:** (seen on 15 December 2026 against the v6.4.0 source; `_post`, `local-gateway-alias-proxy.py:677-725`; `_forward_tier`, `local-gateway-alias-proxy.py:841-858`)

- The first line of the command prints nothing. A line `port <n> is busy: stop what uses it first` means something already listens there: stop here, free the port and start the step again. The shim is started with `env -i ... python3 ... &` directly, not through `e1`: `$!` must be the process id of the shim itself, or the stop command at the end of the step would miss it.
- `cat /tmp/e01/shim.err` prints `[proxy] listening on http://127.0.0.1:5191  ->  http://127.0.0.1:5192/cli` (`local-gateway-alias-proxy.py:1109`).
- 1: `{"fake_gateway_saw_model": "e01-t2-m1"} [HTTP 200]`. The first slot of `tier2` is used.
- 2: HTTP 400 with `{"type": "error", "error": {"type": "invalid_request_error", "message": "ccsession tier1a: tier1a is not available to carol (available: tier2, tier2b, tier3, tier4)"}}`. The person's own request keeps the limit (`local-gateway-alias-proxy.py:849-854`).
- 3: `{"fake_gateway_saw_model": "e01-t1a-m1"} [HTTP 200]`. A request carrying the header `x-claude-code-agent-id` is served from a tier outside the person's role (`local-gateway-alias-proxy.py:715,847`; `curation(agent=True)`, `local-gateway-alias-proxy.py:249`).
- 4: HTTP 400, message `ccsession tier9: tier9 is not defined`. An agent request is not served from a tier that does not exist.
- 5: `{"fake_gateway_saw_model": "e01-t1a-m1"} [HTTP 200]`. A person's own request naming a model outside their tiers is forwarded as it is, with no fallback and no limit at the shim: the README says "A model outside all allowed tiers ... keeps plain forwarding with no fallback" (`named_fallback`, `local-gateway-alias-proxy.py:443-466`; `_post`, `local-gateway-alias-proxy.py:720-725`; `README.md`, "A named model starts with the requested model"). The limit on this path is ccsession's own `--model` check (Step 5), which is advisory. Record it as PASS; it is how the code works, not a bug in the guide.
- 6: `{"fake_gateway_saw_model": "e01-t1a-m1"} [HTTP 200]`, served from `tier1a` by the agent rule.
- 7: HTTP 400 as in 2. A header with an empty value does not count as an agent request (`local-gateway-alias-proxy.py:715`).
- 8: `{"fake_gateway_saw_model": "e01-t4-m1"} [HTTP 200]`. Tier 4 is in carol's list, and the first slot of its list (`T4Model01`) is used; the fourth slot `T4Model04` is second in the list and is reached only when the first is cooling down (`ccsession-models.json:120-128`).
- The shim log holds one line per request. For 1: `TIER tier2: T2Model01 -> e01-t2-m1; answered status=200 count=0`. For 2: `TIER tier1a: cannot route (tier1a is not available to carol (available: tier2, tier2b, tier3, tier4))`. For 3 and 6: `TIER tier1a: agent request (x-claude-code-agent-id); role limit not applied`, then `TIER tier1a: T1aModel01 -> e01-t1a-m1; answered status=200 count=0`. For 4: `TIER tier9: cannot route (tier9 is not defined)`. For 8: `TIER tier4: T4Model01 -> e01-t4-m1; answered status=200 count=0`. Each line starts with a time stamp (`local-gateway-alias-proxy.py:851,857-859`). Request 5 writes no log line, so the log holds nine lines for the eight requests: requests 3 and 6 write two lines each, and request 7 writes the same `cannot route` line as request 2.
- The last line prints `True ['tier2', 'tier2b', 'tier3', 'tier4']`: the health answer lists only the tiers this owner may use (`_handle_health`, `local-gateway-alias-proxy.py:648-672`).

Stop what this step started before going on:

```bash
kill "$(cat /tmp/e01/shim.pid)" "$(cat /tmp/e01/gw.pid)"; sleep 1
for f in shim gw; do kill -0 "$(cat /tmp/e01/$f.pid)" 2>/dev/null && echo "$f still running" || echo "$f stopped"; done
```

Both lines must say `stopped`.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

### Tier C - one Claude Code session under a test policy, in a throwaway HOME (optional)

`UNVERIFIED (not run: needs a Claude Code session and a gateway)`. The session part of Step 10 uses code-derived expectations; its setup and the refused launch were run without Claude on 8 December 2026 against the older anchor 51f0c9a1 and were NOT re-run for v6.4.0 (the setup reads your real `~/.claude/ccsession.env`, which the v6.4.0 run did not touch); only the line numbers in this Step were updated and checked against the source. Skip Tier C (mark N/A) when Step 1 counted `0` tier windows. Run it in a new terminal tab, after Tier B. Every command starts with `c1`, which sets `HOME=/tmp/e01/c-home`; a command without it would use your real `HOME`.

#### Step 10 - Build the Tier C throwaway HOME, then use the limited tiers in a session `[CLAUDE-SESSION]`

**Do:** set `T` to a tier from your Step 2 `Access:` line and `U` to another defined tier from the `Tier mode:` line, for example `T=tier2 U=tier3`. `U` must differ from `T`: with `U` equal to `T` the launch is allowed, and `ccsession` would start Claude Code with `--dangerously-skip-permissions` against the real gateway (`ccsession:158-165`). Two guards in the block stop that. The first line after the two variables stops unless `U` differs from `T`. The refused launch at the end runs only when the throwaway `HOME` differs from your real `HOME` and the launcher is the stand-in `/bin/false` (`CLAUDE_BIN`, `ccsession:158`, set inside `c1`, the same stand-in Tier B uses), so the block cannot start a real Claude Code session by a typo, unless your env file sets `CLAUDE_BIN` or `CC_CLAUDE_FLAGS` (`ccsession` sources that file after `CLAUDE_BIN` is set, `ccsession:158,1121`; the `grep` in the block counts those lines and any count other than `0` means mark Tier C N/A). Only the numbered session part after the block, which you type by hand, uses the real `claude`.

```bash
T=tier2 U=tier3
[ "$U" != "$T" ] || { echo "U must differ from T: stop and set another tier"; false; }
ME="$CODER_WORKSPACE_OWNER_NAME"; [ -n "$ME" ] || { echo "no CODER_WORKSPACE_OWNER_NAME: mark Tier C N/A"; false; }
SK="${SK:-$HOME/.claude/skills/ccsession-tag}"
[ -d /tmp/e01 ] && [ ! -e /tmp/e01/c-home ] || { echo "run Step 3 first; /tmp/e01/c-home must not exist"; false; }
grep -s -c '^[^#]*\(CC_SHIM_PORT\|CLAUDE_BIN\|CC_CLAUDE_FLAGS\)=' ~/.claude/ccsession.env
curl -s -o /dev/null -w '5197:%{http_code}\n' http://127.0.0.1:5197/
mkdir -p /tmp/e01/c-home/.claude/skills /tmp/e01/c-home/.local/bin /tmp/e01/c-repo
cp -r "$SK" /tmp/e01/c-home/.claude/skills/ccsession-tag
rm -rf /tmp/e01/c-home/.claude/skills/ccsession-tag/__pycache__
ln -s /tmp/e01/c-home/.claude/skills/ccsession-tag/ccsession /tmp/e01/c-home/.local/bin/ccsession
printf 'C1_ENV_FILE=%q\nME=%q\nT=%q\nU=%q\n' "$HOME/.claude/ccsession.env" "$ME" "$T" "$U" > /tmp/e01/c1.sh
cat >> /tmp/e01/c1.sh <<'EOF'
c1() {  # Tier C: throwaway HOME, the limited env copy, a test shim port and log; ccsession.env is only read; CLAUDE_BIN=/bin/false is the stand-in launcher (the session part overrides it by hand)
  env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u XDG_CONFIG_HOME -u XDG_DATA_HOME -u XDG_STATE_HOME \
    HOME=/tmp/e01/c-home PATH="/tmp/e01/c-home/.local/bin:$PATH" CC_SHIM_PORT=5197 CLAUDE_BIN=/bin/false \
    AIDEV_AI_DEFAULTS_PATH=/tmp/e01/live.sh GW_PROXY_LOGFILE=/tmp/e01/shim.log \
    CCSESSION_ENV_FILE="$C1_ENV_FILE" CCSESSION_MODELS_REFRESH=0 DISABLE_AUTOUPDATER=1 "$@"
}
live() {  # live <tier list>: your real env file without its policy lines, plus a rule for you
  { grep -v -E 'CCSESSION_.*(TIER_RULES|ACCESS)' /etc/aidev02/aienv.d/defaults.sh
    echo "export CCSESSION_TIER_RULES=\"$ME=$T:$1\""; } > /tmp/e01/live.sh
}
EOF
source /tmp/e01/c1.sh
live "$T"
cd /tmp/e01/c-repo
c1 ccsession --models-status | tail -n 2
c1 ccsession --help | sed -n '/^Tiers in this workspace/,$p'
[ "$U" != "$T" ] && [ "$(c1 sh -c 'echo "$HOME"')" != "$HOME" ] && [ "$(c1 sh -c 'echo "$CLAUDE_BIN"')" = /bin/false ] \
  && { c1 ccsession e01-limited --tier "$U"; echo "exit=$?"; } \
  || echo "GUARD: U equals T, or HOME is not the throwaway one, or the launcher is not /bin/false: no launch run; fix c1 or U"
```

**Expected result:**

- `0`, or no output when you have no `~/.claude/ccsession.env`: that file sets none of `CC_SHIM_PORT`, `CLAUDE_BIN` and `CC_CLAUDE_FLAGS`. ccsession sources it after reading those three, so a value set there would replace `5197`, the `/bin/false` stand-in or the launch flags (`ccsession:158-171,1118-1133`). Any other number: mark Tier C N/A.
- `5197:000`: nothing listens on the test shim port. Any other code: pick another day.
- `Tier mode:          on (settings from /tmp/e01/live.sh); tiers: <every defined tier>` and `Access:             <you> starts on <T>; tiers: <T> (CCSESSION_TIER_RULES)` (`models.py:1093-1100`). A line like `CCSESSION_TIER_RULES must be set by one line ...` means your real file names the setting in a form the `grep` did not remove; mark Tier C N/A and note it for the Coder admin. Seen with `T=tier2` (8 December 2026 at 51f0c9a1, not re-run at v6.4.0): the setup ran cleanly and `Access:` named only `tier2`.
- The help lists one entry, `* ccsession --tier <T>` (`ccsession:2318-2329`).
- The last launch prints `ccsession: <U> is not available to <you> (available: <T>)` and `exit=2` (`models.py:635-642`; `ccsession:1485`). Seen with `T=tier2 U=tier3` (8 December 2026 at 51f0c9a1, not re-run at v6.4.0); no Claude Code started. A line starting `GUARD:` means the guard stopped the launch (nothing ran): fix the cause it names. `exit=1` instead of `exit=2` means `U` was allowed and only the stand-in `/bin/false` ran: `U` is one of your tiers, so mark Tier C N/A or choose another `U`; do not go on to the session part.

Then, in a session (needs Claude Code and a gateway, `UNVERIFIED (not run: needs a Claude Code session and a gateway)`):

Part 1 is the only command in this Step that starts a real Claude Code session: it overrides the stand-in with `CLAUDE_BIN=claude`, and `ccsession` then runs `claude --dangerously-skip-permissions` against the real gateway (`ccsession:158-165`). Type it by hand, never paste it together with the block above, and only after the block's output matched and `U` differed from `T`.

1. `c1 env CLAUDE_BIN=claude ccsession e01-limited`, and in the session type `/model`, note the list, press Esc.
2. Type `Reply with the single word OK. Do not use any tools.` and wait for the reply.
3. Type `/model claude-gw-<U>` (your `U`, for example `/model claude-gw-tier3`), then `Reply with OK. Do not use any tools.`
4. In a second terminal: `source /tmp/e01/c1.sh && live "$T,$U"` (the rule becomes `<you>=<T>:<T>,<U>`). Back in the session, type `Reply with OK. Do not use any tools.` again, then `/exit`.
5. `grep -E "TIER $U" /tmp/e01/shim.log`

Expected, derived from code:

- 1: `[ccsession] <T> (<label>: <models>): model claude-gw-<T>[1m], context <window>, auto-compact window <window>`, then `[ccsession] Starting model-alias shim on 127.0.0.1:5197` (or another port when a shim with other settings holds `5197`), then `[ccsession] Starting new session labeled 'e01-limited'` (`export_selection`, `ccsession:1544`; `ccsession:1288,2562`). `/model` offers only `<T>` among the tiers (`curation`, `local-gateway-alias-proxy.py:218-252`). UNVERIFIED: the exact labels Claude Code shows, and any first-run screens Claude Code shows in a fresh `HOME` (answer them; they write only under `/tmp/e01/c-home`).
- 2: a reply arrives through the shim.
- 3: no reply from a model: the shim answers HTTP 400 with `ccsession <U>: <U> is not available to <you> (available: <T>)` (`local-gateway-alias-proxy.py:849-854`, the same message Step 9 showed for request 2). UNVERIFIED: how Claude Code displays that error.
- 4: a reply arrives on `<U>` without restarting the session or the shim: the shim re-reads the env file on every request (`curation`, `local-gateway-alias-proxy.py:218-252`; `tier_env`, `models.py:459-471`).
- 5: a line `<time> TIER <U>: cannot route (<U> is not available to <you> (available: <T>))` from part 3 (`local-gateway-alias-proxy.py:851`), and after part 4 a line `<time> TIER <U>: T<n>Model01 -> <model>` (a later slot when the first one is cooling down) (`local-gateway-alias-proxy.py:867-875`).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ N/A - notes: `______`

---

## Negative / gate check (recommended)

Verify the policy is **not** widened without the privilege. A row that behaves otherwise is a finding.

| Try this (without privilege) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[FREE]` Write to the real env file: `[ -w /etc/aidev02/aienv.d/defaults.sh ] && echo WRITABLE \|\| echo denied` | `denied`: a workspace user cannot change the central policy | `models.py:109`; `README.md`, "Per-user tiers" (owner and mode: UNVERIFIED, set by the Coder template; seen `-rw-r--r-- root root`) | ☐ |
| `[LOCAL-WRITE]` A limited user asks for another tier (after Step 5, with `C` set): `e1 $C ccsession x --tier 0; echo "exit=$?"` | `ccsession: tier0 is not available to carol (available: tier2, tier2b, tier3, tier4)`, `exit=2` | `models.py:635-642`; `ccsession:1485` | ☐ |
| `[LOCAL-WRITE]` A limited user names a model of another tier: `e1 $C ccsession x --model e01-t0-m1; echo "exit=$?"` | `ccsession: e01-t0-m1 is not in a tier available to carol (available: tier2, tier2b, tier3, tier4)`, `exit=2` | `models.py:965-973`; `ccsession:1477` | ☐ |
| `[LOCAL-WRITE]` A terminal with no owner name under `CCSESSION_TIER_RULES`: `e1 ccsession x --tier 0; echo "exit=$?"` | `ccsession: tier0 is not available to  (available: tier2, tier2b, tier3, tier4)` (empty name), `exit=2`: the `*` entry still limits it | `models.py:562-567,635-642` | ☐ |
| `[LOCAL-WRITE]` A broken rules line with no owner name: `e1 AIDEV_AI_DEFAULTS_PATH=/tmp/e01/stray.sh ccsession x; echo "exit=$?"` | The `':tier3' is not <username>=...` message, `exit=2`: a broken line never opens every tier | `models.py:562-574` | ☐ |
| `[LOCAL-WRITE]` A workspace env file without the fourth Tier 4 slot (Step 7, `noslot4`): `e1 AIDEV_AI_DEFAULTS_PATH=/tmp/e01/noslot4.sh ccsession x; echo "exit=$?"` | `ccsession: T4Model04 is not set (needed by tier4)`, `exit=2`: the policy never opens with a half-defined tier layout | `models.py:666-669`; `CHANGELOG.md:51` | ☐ |
| `[LOCAL-WRITE]` The person's own request for a tier outside the role (Step 9, request 2) | HTTP 400 from the shim, no model reply | `local-gateway-alias-proxy.py:849-854` | ☐ |
| `[LOCAL-WRITE]` An agent request for a tier outside the role (Step 9, request 3) | Served: **expected** since issue 932, and logged as `role limit not applied`; record PASS, not a finding | `local-gateway-alias-proxy.py:715,856-859`; `CHANGELOG.md:181-183` (issue 932 section; at the tag 141-143) | ☐ |
| `[LOCAL-WRITE]` Owner widens their own access (Step 8: claimed role, other name, own file, `CCSESSION_TIERS=0`) | Access widens: **expected**, the limit is advisory; record PASS, not a finding | `README.md`, "The limit is advisory" | ☐ |

## Cleanup

Nothing in the real env file or your real `~/.claude` was changed. Stop only what this guide started, by the saved process ids, and remove the test files:

```bash
for f in shim gw; do [ -f /tmp/e01/$f.pid ] && kill "$(cat /tmp/e01/$f.pid)" 2>/dev/null; done; sleep 1
for f in shim gw; do [ -f /tmp/e01/$f.pid ] && { kill -0 "$(cat /tmp/e01/$f.pid)" 2>/dev/null && echo "$f still running" || echo "$f stopped"; }; done
pgrep -af '^python3 /tmp/e01/' || echo "no test process left"
```

The two `kill -0` lines must say `stopped` (or print nothing when Step 9 was skipped). The `pgrep` line catches the Tier C shim, which `ccsession` starts detached and which has no idle exit, running as `python3 /tmp/e01/c-home/.claude/skills/ccsession-tag/local-gateway-alias-proxy.py` (`ccsession:169,1298`); it must print `no test process left`. If it prints a line, check that the line starts with `python3 /tmp/e01/c-home/`, `kill` only that one process id (never `pkill -f local-gateway-alias-proxy.py`, which would also stop your own shim), and run the `pgrep` line again. Only when it prints `no test process left`, run the last command:

```bash
cd /tmp && D=/tmp/e01 && case "$D" in /tmp/e01) rm -rf -- "${D:?}" ;; esac
```

It removes the throwaway `HOME`s, the test env files, the copy of your env file (`live.sh`), the shim log and the Tier C session. Your own shims and sessions were not touched. A real policy rollout is a reviewed change to the Coder template's env file by a Coder admin, outside this guide.

## Overall result

☐ **PASS** - admin capability works and is correctly gated for `v6.4.0`
☐ **FAIL** - see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `v6.4.0 (tag f06c16c61)`
