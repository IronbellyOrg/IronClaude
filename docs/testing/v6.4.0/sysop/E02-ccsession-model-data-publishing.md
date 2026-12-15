# Sysop E2E Test Guide - `ccsession model data publishing` (`v6.4.0`)

Anchor: v6.4.0 (tag f06c16c61, `superclaude --version` prints 6.4.0)

Supersedes: `docs/testing/master-51f0c9a1/sysop/E02-ccsession-model-data-publishing.md` (anchor 51f0c9a1). That guide stays as a historical record. What changed since it was written: the model data is now version `2026-12-10.1` (it was `2026-11-30.1`); the `ccsession` line numbers moved by +36 and the README and test line numbers moved too; a release pull request now goes from the staging role to the release role (`--head <staging> --base <release>`; `docs/developer-guide/release-procedure.md:7,24,132`; `.github/branch-roles.conf`: development=`integration`, staging=`staging`, release=`master`), no longer from `integration` to `master`, and the `staging` branch did not exist on `origin` on 15 December 2026 (real `git ls-remote --heads origin staging integration master`: only `integration` and `master` answered); `.github/workflows/test.yml:5-7` now lists `staging` as well; a candidate that adds a tier slot (6.4.0 added `T4Model04`) passes `validate` but stops tier-mode launches in a workspace that lacks the slot (new Step 5b); and the guide's Tier B was re-run end to end against the v6.4.0 source on 15 December 2026.

- **Capability:** publishing a new `ccsession-models.json` (profiles, picker list, tier slot names) to every ccsession install. Every launch asks the fork's `master` branch for a newer copy, validates it (schema 2, 256 KiB cap, field patterns) and caches it. A check against a candidate file shows what installs would do with it before it is published.
- **Audience:** system operator / administrator
- **Gate:** installs fetch from the fork's `master` branch, `DEFAULT_URL` = `https://raw.githubusercontent.com/IronbellyOrg/IronClaude/master/src/superclaude/skills/ccsession-tag/ccsession-models.json` (`src/superclaude/skills/ccsession-tag/models.py:59-62`), on every launch unless `CCSESSION_MODELS_REFRESH=0` or the launch uses a private add-on profile (`src/superclaude/skills/ccsession-tag/ccsession:2409-2411`). Publishing therefore means getting a change to `master` of `IronbellyOrg/IronClaude`: a pull request into the development branch (`integration`), then the release pull request from the staging branch (`staging`) to the release branch (`master`), which `docs/developer-guide/release-procedure.md:24` says "a person promotes", and which needs one approving review (`docs/developer-guide/branch-protection.md:13-18`; roles in `.github/branch-roles.conf`). The staging branch did not exist on `origin` on 15 December 2026 (`git ls-remote --heads origin staging` printed nothing), so no release pull request from it could be opened yet: `UNVERIFIED (not run: needs GitHub access)` for how the first one will go. Who holds merge rights is a GitHub setting outside this repository, `UNVERIFIED (not run: needs GitHub access)`. Testing needs no privilege: `CCSESSION_MODELS_URL` points one command at a candidate file (`refresh`, `models.py:303`) and `XDG_CACHE_HOME` moves the cache to a throwaway folder (`cache_dir`, `models.py:134-136`).
- **Source of truth:** `src/superclaude/skills/ccsession-tag/models.py:58-69,134-136,147-319,1073-1108`; `src/superclaude/skills/ccsession-tag/ccsession:2343-2351,2409-2411,1429-1434`; `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:218-252`; `src/superclaude/skills/ccsession-tag/README.md:836-875`; `src/superclaude/skills/ccsession-tag/ccsession-models.json:2-3`; `tests/unit/test_ccsession_tag.py:1340,1396,1415`; `.github/workflows/test.yml:3-7`; `.github/branch-roles.conf:5-8`; `CHANGELOG.md:51`
- **Est. time:** Tier A: 2 minutes. Tier B: 10 to 15 minutes. Tier C: 30 minutes plus review time.

## What each tier needs

| Tier | Needs | Writes | Status of the expected results |
|---|---|---|---|
| A (Steps 1 and 2) | an installed ccsession | nothing | derived from code |
| B (Steps 3 to 7 including 5b, 9) | Linux with `bash`, `python3`, `grep`, `sed`, `cmp`, `wc`; Step 9 also needs a git clone of `IronbellyOrg/IronClaude` with history | files under `/tmp/e02` only | run for real against the v6.4.0 source on 15 December 2026; every output below was seen |
| B (Step 8) | network access to `raw.githubusercontent.com` (read only) | files under `/tmp/e02` only | run for real on 15 December 2026 |
| C (Steps 10 to 13) | a clone of the fork, `uv`, GitHub access, a Claude Code session for `/sc:pr-submit`, a person with merge rights | a branch, a pull request, a merge | Step 10 run for real on 15 December 2026 (5 passed); Steps 11 and 13 `UNVERIFIED (not run: needs GitHub access)`; Step 12: only the `HTTP 404` and the tag-commit fetch were run |

## Preconditions

- IronClaude v6.4.0 installed (tag `f06c16c61`, `superclaude install` done for your user). The installed skill is the v6.4.0 build when Step 2 prints the lines shown there.
- Linux with `bash`, `python3`, `grep`, `sed`, `cmp` and `wc` in `/usr/bin` or `/bin`. Tier B runs every command with `PATH=/tmp/e02/bin:/usr/bin:/bin` and nothing else from your environment.
- Network access to `raw.githubusercontent.com` for Step 8, Step 12 and Step 13. Every other step works offline.
- `/tmp/e02` does not exist (`[ ! -e /tmp/e02 ] && echo OK` prints `OK`).
- For Tier C only: a clone of `IronbellyOrg/IronClaude` with a branch holding your edit to `src/superclaude/skills/ccsession-tag/ccsession-models.json`, `uv`, and the right to open a pull request on the fork.
- **Privilege/gate satisfied.** Tiers A and B need no privilege. Tier C ends with a release pull request from the staging branch (`staging`) to the release branch (`master`), merged by someone with the rights and the approving review that `master` requires (`docs/developer-guide/branch-protection.md:13-18`; `docs/developer-guide/release-procedure.md:24`).
- **Safety.**
  - A merge to `master` changes the model data of every install on its next launch (`ccsession:2409-2411`; `README.md:838-844`). Never push a candidate to `master` to try it out: Tiers A and B show exactly what installs would do with it.
  - Tier A only reads. Tier B writes only under `/tmp/e02`, with a throwaway `HOME` and cache (`/tmp/e02/home`, `/tmp/e02/cache*`), no workspace env file and `CLAUDE_BIN=/bin/false`: it never starts Claude Code, never starts a gateway shim and never touches your real `~/.cache/ccsession/` or `~/.claude`. The only launches it runs are ones that stop at an unknown profile, before Claude Code would start (`apply_profile`, `ccsession:1429-1434`).
  - No step in Tiers A and B starts a Claude Code session. Tier C Step 11 does, if you open the pull request with `/sc:pr-submit`: that session runs against your real `~/.claude`, and the installed hooks write `~/.claude/state/` and `~/.claude/logs/`.

## What you're verifying

- **Which URL forms work.** `_fetch` hands `CCSESSION_MODELS_URL` unchanged to `urllib.request.urlopen` (`models.py:270-272`) and checks no scheme, so `https://`, `http://` and `file://` URLs all work. A `file://` URL needs an absolute path (`file:///tmp/e02/candidate.json`); a plain path without `file://` fails with `failed: ValueError`. This guide therefore checks candidates as `file://` URLs and needs no local web server.
- A candidate is accepted only when it is schema 2 (`SUPPORTED_SCHEMA`, `models.py:58`; `validate`, `models.py:147-214`), at most 256 KiB (`_MAX_BYTES`, `models.py:64`; `_fetch`, `models.py:273-277`), and every version, profile, model id, label and tier name matches its pattern (`models.py:65-70,153-213`). A rejected, oversized, unreadable or older candidate leaves the install on its current copy (`models.py:275-298`).
- The active copy is the newest `version` among the downloaded cache and the copy shipped with the skill (`load`, `models.py:233-244`), so a published change must raise `version` (`README.md:874-875`). When the two versions are equal, the downloaded copy wins the tie.
- `refresh()` writes the result to `models.checked` and prints `[ccsession] model list updated to <version>: <+added, -removed>` when the active version changes (`models.py:252-257,301-319`).
- `CCSESSION_MODELS_REFRESH=0` skips the check at launch (`ccsession:2409`); `ccsession --refresh-models` checks anyway (`ccsession:2343-2347`).
- Against the real `master` URL, the second check is answered `not modified` through the saved ETag (`models.py:262-268,289-296`).
- An install older than the letter tiers rejects data with the letter-tier layout and keeps its own copy (`_TIER` before commit `fab74603`; Step 9).

---

## Steps

### Tier A - free smoke on your own install (read-only)

#### Step 1 - Which model data your install uses `[FREE]`

**Do:**

```bash
ccsession --models-status | sed -n 1,4p
```

**Expected result:** (`status`, `models.py:1073-1083`; `ccsession:2348-2351`)

- `Model data version: <version> (downloaded)` when your cache in `~/.cache/ccsession/` (or `$XDG_CACHE_HOME/ccsession/`) holds the newest valid copy, `(bundled)` when the copy shipped with the skill is newer or the cache is empty or invalid, `(built-in minimum)` when neither is usable (`cache_dir`, `models.py:134-136`; `load`, `models.py:233-244`).
- `Source URL:         https://raw.githubusercontent.com/IronbellyOrg/IronClaude/master/src/superclaude/skills/ccsession-tag/ccsession-models.json` (`models.py:59-62,1079`). Any other URL means `CCSESSION_MODELS_URL` is set in your shell or in `~/.claude/ccsession.env`, which ccsession sources first; your install then does not follow `master`.
- `Cache:` the `models.json` path in that cache folder.
- `Last check:         <date and time> <status>`, for example `not modified` or `downloaded`, or `never` (`models.py:311-313,1076,1082`). A status starting `rejected:`, `too large`, `failed:` or `HTTP` means `master` currently serves data your install refuses: a FAIL to report.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 2 - The installed code has the v6.4.0 limits `[FREE]`

**Do:**

```bash
SK="${SK:-$HOME/.claude/skills/ccsession-tag}"
M="$SK/models.py"
grep -n -E '^SUPPORTED_SCHEMA = |^_MAX_BYTES = |^_TIER = |"https://raw.githubusercontent.com/IronbellyOrg|urllib.request.urlopen\(' "$M"
grep -m1 -n '"version"' "$SK/ccsession-models.json"
```

**Expected result:** these lines, matching the v6.4.0 source (`models.py:58,60,64,69,270`; `ccsession-models.json:3`):

```text
58:SUPPORTED_SCHEMA = 2
60:    "https://raw.githubusercontent.com/IronbellyOrg/IronClaude/master/"
64:_MAX_BYTES = 256 * 1024
69:_TIER = re.compile(r"^tier([0-9]{1,2}[a-z]?)$")
270:        with urllib.request.urlopen(
3:  "version": "2026-12-10.1",
```

Other line numbers or values mean the install is not the v6.4.0 copy; the expected results below may not hold. (A copy from a later commit may differ in line numbers and version; compare the symbols, not the numbers.)

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

### Tier B - candidate checks with throwaway files under /tmp/e02

#### Step 3 - Build the throwaway env, the helpers and the test files `[LOCAL-WRITE]`

**Do:**

```bash
SK="${SK:-$HOME/.claude/skills/ccsession-tag}"
[ ! -e /tmp/e02 ] || { echo "/tmp/e02 exists: run Cleanup first"; false; }
mkdir -p /tmp/e02/home /tmp/e02/cache /tmp/e02/bin && chmod 700 /tmp/e02
ln -s "$SK/ccsession" /tmp/e02/bin/ccsession
cp "$SK/ccsession-models.json" /tmp/e02/shipped.json
cat > /tmp/e02/e2.sh <<'EOF'
e2() {  # clean environment: throwaway HOME and cache, no workspace env file, no Claude
  env -i PATH=/tmp/e02/bin:/usr/bin:/bin HOME=/tmp/e02/home XDG_CACHE_HOME=/tmp/e02/cache \
    AIDEV_AI_DEFAULTS_PATH=/tmp/e02/no-defaults.sh CLAUDE_BIN=/bin/false PYTHONDONTWRITEBYTECODE=1 "$@"
}
check() {  # check <name or URL>: fetch that copy now into the cache ${C:-/tmp/e02/cache}
  case "$1" in *://*) u=$1 ;; /*) u=$1 ;; *) u=file:///tmp/e02/$1.json ;; esac
  e2 XDG_CACHE_HOME="${C:-/tmp/e02/cache}" CCSESSION_MODELS_URL="$u" ccsession --refresh-models |
    sed -n -e '/model list updated/p' -e '/model data check/p' -e '/^Model data version/p'
}
EOF
source /tmp/e02/e2.sh
python3 - <<'EOF'
import copy, json
base = json.load(open("/tmp/e02/shipped.json"))
def new(version):
    d = copy.deepcopy(base)
    d["version"] = version
    return d
def save(name, d):
    with open(f"/tmp/e02/{name}.json", "w") as f:
        json.dump(d, f, indent=2)
d = new("9999-01-01.1"); d["profiles"]["e02test"] = dict(d["profiles"]["claude"], aliases=[]); save("candidate", d)
save("older", new("9999-01-01.0"))
save("lower", new("2000-01-01.1"))
d = new("9999-01-02.1"); d["schema"] = 1; save("schema1", d)
save("badversion", new("9999 01"))
d = new("9999-01-02.2"); d["profiles"]["claude"]["model"] = "$(rm -rf ~)"; save("badmodel", d)
d = new("9999-01-02.3"); d["profiles"]["claude"]["label"] = "Opus `x`"; save("badlabel", d)
d = new("9999-01-02.4"); d["tiers"]["tier1A"] = d["tiers"]["tier1a"]; save("badtier", d)
d = new("9999-01-02.5"); d["picker"]["remove"] = []; save("oldpicker", d)
d = new("9999-01-02.6"); d["pad"] = "x" * 262144; save("big", d)
with open("/tmp/e02/broken.json", "w") as f:
    f.write('{"schema": 2,')
EOF
e2 ccsession --models-status
```

**Expected result:**

- The candidate is the shipped data with `version` `9999-01-01.1` and one added profile, `e02test`. Each other file breaks one rule, or carries a lower version. (`badmodel` holds the text `$(rm -rf ~)` only as a string inside a JSON file; nothing runs it, and the validator refuses it.)
- The status block (`models.py:1073-1108`; seen when this guide was written):

```text
Model data version: 2026-12-10.1 (bundled)
Source URL:         https://raw.githubusercontent.com/IronbellyOrg/IronClaude/master/src/superclaude/skills/ccsession-tag/ccsession-models.json
Cache:              /tmp/e02/cache/ccsession/models.json
Last check:         never
Profiles:           claude, gpt, grok, muse, wonderfull, wonder, qwen, glm
Tier mode:          off (no T<N>_WINDOW in the workspace env)
```

- `bundled` and `never`: the empty throwaway cache leaves the shipped copy in use (`load`, `models.py:233-244`; `ccsession-models.json:2-3`). The version is the one in `ccsession-models.json` of your build; `2026-12-10.1` is v6.4.0's. Tier mode is off because the test points `AIDEV_AI_DEFAULTS_PATH` at a file that does not exist; the model data check does not depend on tier mode.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 4 - A valid candidate through a `file://` URL `[LOCAL-WRITE]`

**Do:**

```bash
check candidate
e2 CCSESSION_MODELS_URL=file:///tmp/e02/candidate.json ccsession --models-status
cmp /tmp/e02/candidate.json /tmp/e02/cache/ccsession/models.json && echo "cache holds the candidate"
wc -c < /tmp/e02/cache/ccsession/models.etag
check candidate
```

**Expected result:**

- The first check prints (`models.py:252-257,294,317-318`; `ccsession:2343-2347`):

```text
[ccsession] model list updated to 9999-01-01.1: +profile e02test
[ccsession] model data check: downloaded
Model data version: 9999-01-01.1 (downloaded)
```

- The status shows `Source URL:         file:///tmp/e02/candidate.json`, `Last check:         <date and time> downloaded` and `e02test` at the end of `Profiles:` (`models.py:311-313,1077-1083`).
- `cache holds the candidate`: the accepted bytes are cached unchanged (`models.py:288-293`).
- `0`: a `file://` response carries no ETag, so the saved ETag is empty (`models.py:274,289`).
- The second check prints `[ccsession] model data check: downloaded` and `Model data version: 9999-01-01.1 (downloaded)`, with no `model list updated` line: the version did not change (`models.py:317-318`). A `file://` URL never answers `not modified`; only a server that sends an ETag does (Step 8).

This step proves the URL form: `_fetch` accepted a `file://` URL because it passes the URL straight to `urllib.request.urlopen` (`models.py:270-272`).

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 5 - Bad candidates are refused and the install keeps its copy `[LOCAL-WRITE]`

**Do:**

```bash
for f in schema1 badversion badmodel badlabel badtier oldpicker big broken missing older; do
  echo "== $f"; check "$f"
done
echo "== plain path"; check /tmp/e02/candidate.json
```

**Expected result:** after each `== <name>` line, one `[ccsession] model data check: <status>` line, then `Model data version: 9999-01-01.1 (downloaded)`: the Step 4 copy stays active every time.

| File | Status after `model data check:` | Source |
|---|---|---|
| `schema1` | `rejected: unsupported schema 1` | `models.py:58,151-152` |
| `badversion` | `rejected: missing or invalid version` | `models.py:66,153-154` |
| `badmodel` | `rejected: profile 'claude' has an invalid model` | `models.py:65,166-167` |
| `badlabel` | `rejected: profile 'claude' has an invalid label` | `models.py:67,178-181` |
| `badtier` | `rejected: invalid tier 'tier1A'` | `models.py:69,185-187` |
| `oldpicker` | `rejected: picker.remove was replaced by picker.show` | `models.py:202-204` |
| `big` | `too large` (the file is over 256 KiB) | `models.py:64,273-277` |
| `broken` | `failed: JSONDecodeError` | `models.py:278,297-298` |
| `missing` | `failed: URLError` | `models.py:297-298` |
| `older` | `older than cached` (`9999-01-01.0` is below the cached `9999-01-01.1`) | `models.py:283-287` |
| plain path | `failed: ValueError` (no `file://`) | `models.py:270-272,297-298` |

The `older` row is why a rollback must not lower `version`: installs that already hold the newer copy keep it. Publish the earlier content with a higher version instead.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 5b - A candidate that adds a tier slot passes the check and stops launches in a workspace without the slot `[LOCAL-WRITE]`

New since the older guide. Version 6.4.0 added a fourth Tier 4 slot (`T4Model04`, `ccsession-models.json:124`), and `CHANGELOG.md:51` documents the merge-order rule it caused: the slot must exist in every workspace env file before the model data reaches `master`. The validity check does not look at the workspace, so this step shows what it misses.

**Do:**

```bash
python3 - <<'EOF'
import json
d = json.load(open("/tmp/e02/shipped.json"))
d["version"] = "9999-01-03.1"
d["tiers"]["tier4"]["models_env"].append("T4Model05")
with open("/tmp/e02/slot5.json", "w") as f:
    json.dump(d, f, indent=2)
EOF
{
  echo 'export CCSESSION_DEFAULT_TIER=tier2'
  for t in 0:2 1a:2 1b:3 2:6 2b:4 3:2 4:4; do
    n=${t%:*}; echo "export T${n}_WINDOW=400000"
    for i in $(seq 1 "${t#*:}"); do
      printf 'export T%sModel%02d=e02-t%s-m%d\nexport T%sModel%02d_WINDOW=400000\n' "$n" "$i" "$n" "$i" "$n" "$i"
    done
  done
} > /tmp/e02/tiers.sh
e2 AIDEV_AI_DEFAULTS_PATH=/tmp/e02/tiers.sh XDG_CACHE_HOME=/tmp/e02/cache5 ccsession --models-status | tail -n 2
C=/tmp/e02/cache5 check slot5
e2 AIDEV_AI_DEFAULTS_PATH=/tmp/e02/tiers.sh XDG_CACHE_HOME=/tmp/e02/cache5 ccsession --models-status | sed -n '1p;$p'
e2 AIDEV_AI_DEFAULTS_PATH=/tmp/e02/tiers.sh XDG_CACHE_HOME=/tmp/e02/cache5 ccsession e02-check --tier tier2; echo "launch exit=$?"
```

**Expected result:** (seen on 15 December 2026 against the v6.4.0 source)

```text
Tier mode:          on (settings from /tmp/e02/tiers.sh); tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4
Access:             owner unknown (no CODER_WORKSPACE_OWNER_NAME): not listed; default tier, every tier
[ccsession] model list updated to 9999-01-03.1
[ccsession] model data check: downloaded
Model data version: 9999-01-03.1 (downloaded)
Model data version: 9999-01-03.1 (downloaded)
Tier mode:          on (settings from /tmp/e02/tiers.sh); tiers: invalid (T4Model05 is not set (needed by tier4))
ccsession: T4Model05 is not set (needed by tier4)
launch exit=2
```

- The candidate is accepted: `validate` takes any slot name that matches the slot pattern (`models.py:182-198`), so the check in Step 4 cannot see that the workspace lacks the slot. The `model list updated` line has no `+profile` text because only profiles and `picker.show` ids are listed (`models.py:247-257`).
- The first two lines are the same workspace with the shipped data: tier mode is on and nothing is wrong. After the candidate is cached, the status shows `tiers: invalid (T4Model05 is not set (needed by tier4))` and a launch in tier mode stops with that message, `exit=2` (`_all_tiers`, `models.py:666-669`; `ccsession:1138-1140`).
- This is what a real workspace without `T4Model04` would show once v6.4.0's data reached `master` (`CHANGELOG.md:51`). Before publishing a candidate that names a new slot, confirm the slot exists in the real env file (E01 Step 1 prints a count of `T4Model04` lines for this purpose). The test file here is made up, so nothing real is touched.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 6 - The version must be raised `[LOCAL-WRITE]`

**Do:**

```bash
C=/tmp/e02/cache2 check lower
```

**Expected result:**

```text
[ccsession] model data check: downloaded
Model data version: 2026-12-10.1 (bundled)
```

The candidate is valid and cached, but its version `2000-01-01.1` is below the shipped copy's (`2026-12-10.1` in v6.4.0), so the shipped copy stays active (`load`, `models.py:233-244`; `README.md:874-875`). A change published without raising `version` above every shipped and cached copy does nothing on installs.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 7 - The check at launch, and `CCSESSION_MODELS_REFRESH=0` `[LOCAL-WRITE]`

**Do:** each launch names a profile that does not exist, so it stops before Claude Code would start (`ccsession:1431-1434`), after the launch-time check (`ccsession:2409-2411`):

```bash
L="XDG_CACHE_HOME=/tmp/e02/cache3 CCSESSION_MODELS_URL=file:///tmp/e02/candidate.json"
e2 $L CCSESSION_MODELS_REFRESH=0 ccsession e02-check --profile e02nosuch; echo "exit=$?"
ls -A /tmp/e02/cache3 2>/dev/null | wc -l
e2 $L ccsession e02-check --profile e02nosuch; echo "exit=$?"
ls /tmp/e02/cache3/ccsession
e2 $L CCSESSION_MODELS_REFRESH=0 ccsession --refresh-models | sed -n '/model data check/p'
find /tmp/e02/home -mindepth 1 | wc -l
```

**Expected result:**

- With `CCSESSION_MODELS_REFRESH=0`: no check runs (`ccsession:2409`). `ccsession: unknown profile 'e02nosuch'`, then `Valid profiles: claude, gpt, grok, muse, wonderfull, wonder, qwen, glm, plus any in /tmp/e02/home/.config/ccsession/profiles.d`, `exit=2` (`ccsession:1431-1434`), and `0`: no cache folder was created.
- Without it: `[ccsession] model list updated to 9999-01-01.1: +profile e02test` comes first, then the same refusal with `e02test` in the valid list (`... glm, e02test, plus any in ...`), `exit=2`. The launch checked the candidate and used it at once (`ccsession:2409-2411`; `models.py:301-319`). Only the change line prints; the status line needs `CCSESSION_MODELS_VERBOSE` (`models.py:912-913`).
- `models.checked`, `models.etag`, `models.json`: the launch-time check filled the cache (`models.py:288-293,309-315`).
- `[ccsession] model data check: downloaded`: `--refresh-models` checks even with `CCSESSION_MODELS_REFRESH=0`, because it runs before that setting is read (`ccsession:2343-2347,2409`).
- `0`: nothing was written to the throwaway `HOME`.

**Pass/Fail:** ☐ PASS ☐ FAIL - notes: `______`

#### Step 8 - The real `master` URL, and `not modified` `[LOCAL-WRITE]`

Needs network access to `raw.githubusercontent.com` (a read only); mark N/A without it.

**Do:**

```bash
M=https://raw.githubusercontent.com/IronbellyOrg/IronClaude/master/src/superclaude/skills/ccsession-tag/ccsession-models.json
C=/tmp/e02/cache4 check "$M"
C=/tmp/e02/cache4 check "$M"
cat /tmp/e02/cache4/ccsession/models.etag; echo
```

**Expected result:**

- First check: `[ccsession] model data check: downloaded` and `Model data version: <master's version> (downloaded)`, with a `model list updated` line first when `master`'s version is above the shipped copy's. On 15 December 2026 `master` served `2026-12-10.1`, the same as the v6.4.0 shipped copy (`master` is at the tag commit `f06c16c61`), so there was no `model list updated` line and the active copy was the downloaded one (the downloaded copy wins an equal-version tie, `load`, `models.py:233-244`). `(bundled)` instead of `(downloaded)` means `master`'s version is below the shipped copy's: a FAIL to report, since installs would ignore `master`.
- Second check: `[ccsession] model data check: not modified`: the saved ETag went out as `If-None-Match` and GitHub answered 304 (`_fetch`, `models.py:262-268,295-296`).
- A quoted ETag, for example `"08a58386fe1...` on 15 December 2026 (the value changes with the file; the earlier run saw a quoted 64-character hex string).
- `rejected: ...`, `too large` or `HTTP <code>` on the first check: `master` serves data installs refuse. Every install then keeps its current copy (`models.py:275-298`): a FAIL to report.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ N/A - notes: `______`

#### Step 9 - An install older than letter tiers keeps its copy `[LOCAL-WRITE]`

Needs a clone of `IronbellyOrg/IronClaude` that has the history before commit `fab74603`; mark N/A without one.

**Do:**

```bash
REPO=<path to your IronClaude clone>
git -C "$REPO" show fab74603^:src/superclaude/skills/ccsession-tag/models.py > /tmp/e02/old-models.py
grep -n '^_TIER = ' /tmp/e02/old-models.py
e2 XDG_CACHE_HOME=/tmp/e02/cache-old CCSESSION_MODELS_VERBOSE=1 CCSESSION_MODELS_URL=file:///tmp/e02/candidate.json \
  python3 /tmp/e02/old-models.py refresh --wait 10
```

**Expected result:**

- `62:_TIER = re.compile(r"^tier([0-9]{1,2})$")`: before commit `fab74603` (the letter-tier change) a tier name had no letter. v6.4.0 has `_TIER` with an optional letter (`models.py:69`).
- `[ccsession] model data check: rejected: invalid tier 'tier1a'`. Data with the letter-tier layout is refused by older installs, which keep their own copy and keep working. Plan any change that older installs must receive with this in mind: they will not receive it.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ N/A - notes: `______`

### Tier C - publish a real change through pull requests

Run Tier C only when you are publishing a change; otherwise mark Steps 10 to 13 N/A. Run it after Tier B and before Cleanup, in a shell where `source /tmp/e02/e2.sh` has been run. Publishing affects every install.

#### Step 10 - Check your edited file before you push `[LOCAL-WRITE]`

**Do:** in your clone, on the branch with your edit, after `git fetch origin`:

```bash
REPO=<path to your IronClaude clone>
F="$REPO/src/superclaude/skills/ccsession-tag/ccsession-models.json"
git -C "$REPO" show origin/master:src/superclaude/skills/ccsession-tag/ccsession-models.json > /tmp/e02/master.json
grep -m1 '"version"' /tmp/e02/master.json "$F"
cp "$F" /tmp/e02/mine.json
C=/tmp/e02/cache-mine check master
C=/tmp/e02/cache-mine check mine
(cd "$REPO" && PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/unit/test_ccsession_tag.py -k "shipped_model_data_is_valid or refresh" -q -p no:cacheprovider)
```

**Expected result:**

- Your `version` is higher than `master`'s (`README.md:874-875`; `load`, `models.py:233-244`).
- `check master` accepts `master`'s copy; `check mine` then prints `[ccsession] model list updated to <your version>`, followed by `: <+added, -removed>` when your change adds or removes profiles or `picker.show` ids (the change line lists only those, `_summary`, `_change_line`, `models.py:247-257`), then `[ccsession] model data check: downloaded` and `Model data version: <your version> (downloaded)`.
- `5 passed`: the validity gate and the refresh tests pass on your file (`tests/unit/test_ccsession_tag.py:1340,1396,1415,1474,1896`). Seen on 15 December 2026 with the v6.4.0 file: `5 passed, 503 deselected`.
- `rejected: ...`, `too large` or `older than cached`: fix the file before pushing (Step 5).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ N/A - notes: `______`

#### Step 11 - Open the pull request on the fork `[EXTERNAL]`

`UNVERIFIED (not run: needs GitHub access and a Claude Code session)`. The target branch is `integration`: ordinary pull requests go there (`docs/developer-guide/release-procedure.md:24`).

**Do:** push your branch to `origin` (`IronbellyOrg/IronClaude`) and, in Claude Code in your clone, run:

```text
/sc:pr-submit --monitor 3 --head <branch> --title "chore(ccsession): model data <your version>" --body "<what changed and why>"
```

When `/sc:pr-submit` cannot run, use the fallback:

```bash
gh pr create --repo IronbellyOrg/IronClaude --base integration --head <branch> --title "chore(ccsession): model data <your version>" --body "<what changed and why>"
```

`/sc:pr-submit` runs in a Claude Code session against your real `~/.claude`. Besides that session's history, the installed hooks write `~/.claude/state/` and `~/.claude/logs/`.

**Expected result:**

- A pull request at `https://github.com/IronbellyOrg/IronClaude/pull/<N>`. Any other owner in the URL: close it at once and reopen it with `--repo IronbellyOrg/IronClaude`.
- The `Tests` workflow runs on pushes and pull requests to `master`, `integration` and `staging` (`.github/workflows/test.yml:3-7`: `branches: [master, integration, staging]`) and runs the full test suite, which includes `test_shipped_model_data_is_valid` (`tests/unit/test_ccsession_tag.py:1340`). UNVERIFIED (not run: needs GitHub access): whether branch protection requires that check to pass before a merge (a GitHub setting; the ruleset table at `docs/developer-guide/branch-protection.md:11-16` lists `deletion`, `non_fast_forward` and `pull_request` for the branches, no status-check rule).
- One approving review is needed before the merge (`docs/developer-guide/branch-protection.md:18`; `docs/developer-guide/release-procedure.md:24`).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ N/A - notes: `______`

#### Step 12 - Fetch the pushed copy over HTTPS, before the merge `[LOCAL-WRITE]`

Needs your branch pushed. The `HTTP 404` check below and the fetch of the v6.4.0 tag commit were run on 15 December 2026; the fetch of your own commit is `UNVERIFIED (not run: needs your pushed commit)`.

**Do:**

```bash
SHA=$(git -C "$REPO" rev-parse HEAD)
C=/tmp/e02/cache-pr check "https://raw.githubusercontent.com/IronbellyOrg/IronClaude/$SHA/src/superclaude/skills/ccsession-tag/ccsession-models.json"
```

**Expected result:** the same lines as `check mine` in Step 10, now fetched over HTTPS the way installs fetch `master` (`_fetch`, `models.py:260-298`). A commit SHA in place of `master` serves that commit's file: for the v6.4.0 tag commit `f06c16c616e3ad767b18319465cbd1cb9be7d78c` (`git rev-parse v6.4.0^{commit}` in your clone) the check printed `downloaded` and `Model data version: 2026-12-10.1 (downloaded)`. `HTTP 404` means the commit is not pushed yet (seen on 15 December 2026 with an all-zero SHA, followed by `Model data version: 2026-12-10.1 (bundled)`).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ N/A - notes: `______`

#### Step 13 - Merge, release, then confirm `master` serves the new copy `[EXTERNAL]`

`UNVERIFIED (not run: needs GitHub access and merge rights)`.

**Do:** after review, merge the pull request into `integration`. Installs do not see it yet: they read `master`. A release owner then promotes the staging branch to the release branch with the release pull request (`/sc:pr-submit --monitor 3 --frozen-head --head <staging> --base <release> ...`, `docs/developer-guide/release-procedure.md:24,132`, Step 2 and Step 4; `<staging>` is `staging` and `<release>` is `master`, `.github/branch-roles.conf`). The `staging` branch did not exist on `origin` on 15 December 2026, so this path has not been walked: `UNVERIFIED (not run: needs GitHub access, merge rights and the staging branch)`. After that merge:

```bash
M=https://raw.githubusercontent.com/IronbellyOrg/IronClaude/master/src/superclaude/skills/ccsession-tag/ccsession-models.json
C=/tmp/e02/cache-live check "$M"
C=/tmp/e02/cache-live check "$M"
```

**Expected result:**

- Before the release pull request merges, both checks show the old version (`master` has not changed).
- After it: first check: the `model list updated to <your version>` line, `downloaded`, `Model data version: <your version> (downloaded)`. Second check: `not modified` (Step 8). UNVERIFIED: how long `raw.githubusercontent.com` keeps serving the previous copy after a merge (a GitHub cache outside this repository); if the old version appears, repeat after a few minutes.
- From then on every install on this code downloads the new copy on its next launch, waiting at most about 2 seconds (`CCSESSION_MODELS_WAIT`, `ccsession:2410`), and prints the change line once (`models.py:317-318`). Running shims re-read the model data on every model-list request, so they need no restart (`curation`, `local-gateway-alias-proxy.py:218-252`; `README.md:844`). Installs older than letter tiers keep their own copy (Step 9).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ N/A - notes: `______`

---

## Negative / gate check (recommended)

Verify that nothing reaches every install without the merge to `master`, and that bad data never replaces a good copy. A row that behaves otherwise is a finding.

| Try this (without privilege) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[LOCAL-WRITE]` Point one command at your own file: `check candidate` (Step 4) | Only that command's cache changes. Every other launch still fetches `master`, because `CCSESSION_MODELS_URL` is read per process and the cache is per user | `models.py:134-136,303` | ☐ |
| `[LOCAL-WRITE]` Serve invalid, oversized, unreadable or unparsable data (Step 5) | Refused with the reason; the install keeps its current copy | `models.py:147-214,273-298` | ☐ |
| `[LOCAL-WRITE]` Roll back by publishing a lower version (Step 5, `older`) | `older than cached`: installs that hold the newer copy keep it; a rollback needs a higher version | `models.py:283-287` | ☐ |
| `[LOCAL-WRITE]` Publish valid data without raising the version (Step 6) | Cached but not used: the shipped or cached copy with the higher version stays active | `models.py:233-244` | ☐ |
| `[LOCAL-WRITE]` Publish data that names a tier slot the workspace env file lacks (Step 5b) | Passes the validity check, then every tier-mode launch in a workspace without the slot stops with `<slot> is not set (needed by <tier>)`: the check cannot see the workspace, so confirm the slot first. **Expected** (documented merge-order dependency), record PASS when it behaves so | `models.py:182-198,666-669`; `CHANGELOG.md:51` | ☐ |
| `[EXTERNAL]` A pull request whose `ccsession-models.json` fails validation | The `Tests` workflow fails at `test_shipped_model_data_is_valid`. UNVERIFIED (not run: needs GitHub access): whether branch protection then blocks the merge | `.github/workflows/test.yml:3-7`; `tests/unit/test_ccsession_tag.py:1340` | ☐ |
| `[EXTERNAL]` Push straight to `master`, `integration` or (once it exists) `staging` | Refused by GitHub: pull requests only. UNVERIFIED (not run: needs GitHub access; do not test it on the real branches, `docs/developer-guide/branch-protection.md:55`) | `docs/developer-guide/branch-protection.md:13-18` | ☐ |

## Cleanup

Nothing in your real `~/.claude` or `~/.cache/ccsession/` was changed by Tiers A and B. Remove the test files:

```bash
cd /tmp && D=/tmp/e02 && case "$D" in /tmp/e02) rm -rf -- "${D:?}" ;; esac
[ ! -e /tmp/e02 ] && echo "clean"
```

The command removes the throwaway `HOME`, every test cache, the candidate and test files, the copies of `master`'s and your file, and the old `models.py`. A Tier C publish is not undone by Cleanup: to undo it, publish the earlier content with a higher `version` through another pull request (Step 5, `older` row).

## Overall result

☐ **PASS** - admin capability works and is correctly gated for `v6.4.0`
☐ **FAIL** - see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `v6.4.0 (tag f06c16c61)`
