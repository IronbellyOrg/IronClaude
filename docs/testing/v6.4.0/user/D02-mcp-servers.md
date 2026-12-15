# E2E Test Guide: `MCP server management` (`superclaude` 6.4.0, tag `v6.4.0`)

Anchor: tag `v6.4.0` (commit f06c16c616e3ad767b18319465cbd1cb9be7d78c, version 6.4.0)

- **Capability:** `superclaude mcp` lists, previews and registers the optional MCP servers (small helper programs Claude Code can call) for Claude Code: context7, playwright, morphllm-fast-apply, tavily, auggie, codegraph and the opt-in litellm gateway, plus the AIRIS gateway. It refuses the retired `serena` server and has no `--uninstall`.
- **Audience:** end user / operator
- **Supersedes:** `docs/testing/master-51f0c9a1/user/D02-mcp-servers.md` (the guide for the untagged commit 51f0c9a1, which stays as history). What changed: the version and count lines only. `install_mcp.py` is byte-identical to its 51f0c9a1 version (`git diff --stat 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998 v6.4.0` lists only `main.py`, +4 lines, the `engine` group registration at `main.py:597-599`), so every step and every source line below holds at 6.4.0. All Tier A and Tier B steps and both edge cases were run again for this guide (see "How to read the evidence"); the steps with Claude Code in them ran with Claude Code 2.1.347 (wording of `claude mcp get` is Claude Code's, not IronClaude's).
- **Source of truth:** `src/superclaude/cli/main.py:299-347` (the `mcp` command); `src/superclaude/cli/install_mcp.py:43-116` (server registry), `:489` (terminal check), `:1110-1314` (one-server install), `:1317-1351` (list), `:1362-1458` (menu, selection, previews); `superclaude mcp --help`
- **Est. time:** Tier A 5 minutes. Tier B 5 minutes. Tier C 10 minutes and only with a gateway you were given access to.
- **What needs what:** Tier A and B need only the `claude` CLI, `node`/`npx` (Tier B), `git` (Tier B) and `jq`; no GitHub, no paid model call, no Orca, no Coder workspace. Tier C needs a LiteLLM gateway and a key from its operator (step 16) and a Claude Code login (step 17); their expected results are marked UNVERIFIED because they depend on that outside system.

## How to read the evidence

- **WD1 run** means the writer ran the step with the recipe of Step 1 in a throwaway `HOME` (`/tmp/pr-640/work/WD1/d02`, `superclaude` from the working tree, which is byte-identical to the tag: `git diff --quiet v6.4.0 HEAD`) and Claude Code 2.1.347. Steps 1 to 14 and the two edge cases were run this way and every expected result below was seen. The two edge cases need a terminal; the run gave them a pseudo-terminal with `script -qec "superclaude mcp" /dev/null` and typed the answers.
- **Source** lines are read at the tag. **UNVERIFIED (not run: ...)** means nobody has seen it happen.

## Preconditions

- `superclaude` 6.4.0 installed (tag `v6.4.0`). `superclaude --version` prints `SuperClaude, version 6.4.0`. A cross-check that matches this build: `superclaude install --list` ends its commands block with `Commands: 41 available` (WD1 run; also the transcript `docs/testing/v6.4.0/c-e2e-transcript.txt` line 399). If yours differs you may be testing another build: record it and mark UNVERIFIED.
- The `claude` CLI (Claude Code) on your `PATH`. Every `superclaude mcp` action calls it (`claude mcp list`, `claude mcp get`, `claude mcp add`). The steps here ran with Claude Code 2.1.347. On the host of the WD1 run, `claude` printed `claude: ccsession-orca not found, starting claude without session naming` before the output of each `claude mcp get` call (its origin was not checked further); that line is not part of the expected results below.
- Tier B also needs `node` 18 or newer with `npx`, and `git`, on `PATH`.
- `jq` on `PATH` (steps 1, 13 and 15: it reads MCP server names and one header from JSON files).
- No step writes to your real `~/.claude.json` or `~/.claude/`. Every command runs with a throwaway `HOME` that step 1 creates (`env -i HOME=...` also drops `CLAUDE_CONFIG_DIR`, so Claude Code cannot reach your real config). Steps 1 and 15 only read your real server names; steps 16 and 17 are the only ones that use your real setup and are marked.

## What you're verifying

- `superclaude mcp --list` shows the AIRIS gateway box and seven individual servers; `--dry-run` shows the Install/Cancel menu and the server choices, and with `--servers` the exact `claude mcp add` command, without changing anything.
- `serena` is refused (exit 1) and `--uninstall` is an unknown option (exit 2).
- Without a terminal and without `--servers` the command refuses (exit 1) instead of prompting.
- `litellm` is opt-in: menu choice `0` leaves it out, but you can register it by name; its registration keeps the literal text `${LITELLM_API_KEY}`, never a key.
- `--scope project` writes a `.mcp.json` file in the current project; `codegraph` accepts user scope only.

---

## Steps

### Tier A: free checks (read-only; a throwaway HOME)

#### Step 1: Build the throwaway environment and record your real server names `[FREE]`

**Do:** (bash; keep this terminal open until step 15, because `T` and `run` exist only in it)

```bash
umask 077
T=$(mktemp -d /tmp/ic-d02.XXXXXXXX) && [ -n "$T" ] && mkdir -p "$T/home" "$T/shims" "$T/proj" || echo "mktemp failed"
for t in superclaude claude node npx npm git; do
  p=$(command -v "$t") && ln -s "$p" "$T/shims/$t" || echo "MISSING $t"
done
run() { env -i HOME="$T/home" PATH="$T/shims:/usr/bin:/bin" LANG=C.UTF-8 TERM=dumb "$@"; }
jq -r '(.mcpServers // {}) | keys[]' ~/.claude.json 2>/dev/null | tee "$T/before.txt"
echo "T=$T"; run superclaude --version
```

**Expected result:** no `MISSING` line (`node`, `npx` and `npm` may report `MISSING` if you skip Tier B; Tier A still works). The `jq` line prints your own user-scope server names or nothing. It is only a baseline: any list passes. If you set `CLAUDE_CONFIG_DIR`, your real file is `$CLAUDE_CONFIG_DIR/.claude.json`; change the path in the `jq` line to match. The last line is `SuperClaude, version 6.4.0`.
Source: user-scope servers live under `mcpServers` in `~/.claude.json` (Claude Code's file; read by `install_mcp.py` through `claude mcp`); version string `pyproject.toml:7`. Observed in the WD1 run: the same `env -i` recipe printed `SuperClaude, version 6.4.0`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2: Help text `[FREE]`

**Do:**

```bash
run superclaude mcp --help; echo "exit=$?"
```

**Expected result:** `Usage: superclaude mcp [OPTIONS]`, the line `Install and manage MCP servers for Claude Code.`, the line `No selection opens an action menu on a terminal.`, and exactly these options: `-s, --servers TEXT` (repeatable), `--list`, `--scope [local|project|user]`, `--dry-run`, `--help`. There is no `--uninstall` and no `--yes`. `exit=0`.
Source: `src/superclaude/cli/main.py:299-329`; real `--help` run in the WD1 run (the help text reflows the three example lines into one paragraph; judge the option lines).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3: Dry-run menu `[FREE]`

**Do:**

```bash
run superclaude mcp --dry-run </dev/null; echo "exit=$?"
```

**Expected result:** exactly these lines, then `exit=0`:

```text
1. Install MCP servers (default)
2. Cancel
g. AIRIS MCP Gateway (recommended): airis-mcp-gateway; requires Docker
1. context7: Official library documentation and code examples
2. playwright: Cross-browser E2E testing and automation
3. morphllm-fast-apply: Fast Apply capability for context-aware code modifications (requires MORPH_API_KEY)
4. tavily: Web search and real-time information retrieval for deep research (requires TAVILY_API_KEY)
5. auggie: Augment Code semantic codebase search (codebase-retrieval, ask_question)
6. codegraph: Code graph: symbols, callers, impact, file outlines (pinned, installed by superclaude install)
7. litellm: LiteLLM MCP gateway: hosted Augment search, Tavily and Context7 behind one endpoint
0. Install all individual servers (except opt-in ones such as litellm)
[DRY RUN] Available choices only; select servers explicitly to preview an operation.
```

No `serena` line. Nothing is asked and nothing changes.
Source: `src/superclaude/cli/install_mcp.py:1377-1384` (menu and the dry-run line), `:43-116` (the seven entries, in this order), `:1355` (gateway line). Observed in the WD1 run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 4: The retired server `serena` is refused `[FREE]`

**Do:**

```bash
run superclaude mcp --dry-run --servers serena </dev/null; echo "exit=$?"
run superclaude mcp --dry-run --servers context7 --servers serena </dev/null; echo "exit=$?"
```

**Expected result:** both runs print `Unknown MCP server selection: serena` and `exit=1`. The second run does not preview `context7` either, because the whole selection is checked first.
Source: `src/superclaude/cli/install_mcp.py:1422-1428`; exit 1 from `src/superclaude/cli/main.py:345-347`. Observed in the WD1 run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 5: The flag `--uninstall` does not exist `[FREE]`

**Do:**

```bash
run superclaude mcp --uninstall </dev/null; echo "exit=$?"
```

**Expected result:** `Usage: superclaude mcp [OPTIONS]`, `Try 'superclaude mcp --help' for help.`, `Error: No such option '--uninstall'.` and `exit=2`.
Source: the command defines only `--servers`, `--list`, `--scope`, `--dry-run` (`main.py:299-319`); exit 2 is the usage-error code of Click (the command-line library the tool uses). Observed in the WD1 run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 6: No terminal and no selection `[FREE]`

**Do:**

```bash
run superclaude mcp </dev/null; echo "exit=$?"
```

**Expected result:** `Explicit server selection is required; use --servers.` and `exit=1`. No menu appears because standard input is not a terminal.
Source: `src/superclaude/cli/install_mcp.py:489`, `:1385-1389`; `main.py:345-347`. Observed in the WD1 run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 7: Preview the opt-in `litellm` server `[FREE]`

**Do:**

```bash
run superclaude mcp --dry-run --servers litellm </dev/null; echo "exit=$?"
```

**Expected result:**

```text
📦 Installing MCP server: litellm
   [DRY RUN] Would run: claude mcp add --transport http --scope user litellm http://ibcore:4000/mcp/ --header x-litellm-api-key: Bearer ${LITELLM_API_KEY}
Successfully previewed 1 MCP server(s).
exit=0
```

The text `${LITELLM_API_KEY}` is printed as is: Claude Code fills it in from your environment when it connects, so no key is stored.
Source: `src/superclaude/cli/install_mcp.py:104-115` (URL, header, `opt_in_only`), `:1268-1272` (URL and `--header`), `:1292` (dry-run line), `:1458`. Observed in the WD1 run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8: Preview `tavily` (key prompt is described, not asked) `[FREE]`

**Do:**

```bash
run superclaude mcp --dry-run --servers tavily </dev/null; echo "exit=$?"
```

**Expected result:** with `TAVILY_API_KEY` unset in your shell (`env -i` also hides it from this command, so the result does not depend on your shell):

```text
📦 Installing MCP server: tavily
[DRY RUN] Would request TAVILY_API_KEY during installation; no prompt or key change now.
   [DRY RUN] Would run: claude mcp add --transport stdio --scope user tavily -e DEFAULT_PARAMETERS=<JSON value, shortened here; the canonical value is in src/superclaude/mcp/MCP_Tavily.md> -- npx -y tavily-mcp@0.2.22
Successfully previewed 1 MCP server(s).
exit=0
```

Source: `src/superclaude/cli/install_mcp.py:66-75` (entry), `:1228` (the key line), `:1240-1247` (`DEFAULT_PARAMETERS`), `:1292`. Observed in the WD1 run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 9: `codegraph` accepts user scope only `[FREE]`

**Do:**

```bash
run superclaude mcp --dry-run --servers codegraph --scope project </dev/null; echo "exit=$?"
run superclaude mcp --dry-run --servers codegraph </dev/null; echo "exit=$?"
```

**Expected result:** first run: `codegraph is registered at user scope only; use --scope user.`, then `Partially completed: 0/1 previewed. Failed servers: codegraph`, `exit=1`. Second run: one line starting `[DRY RUN] Would reuse a codegraph 1.6.2 found on PATH or in ~/.local/bin, otherwise download the pinned v1.6.2 release for this platform and verify its SHA-256, then ensure the exact user-scope registration (claude mcp add-json codegraph ... --scope user). No changes made.`, then `Successfully previewed 1 MCP server(s).`, `exit=0`. Nothing is downloaded in a dry run.
Source: `src/superclaude/cli/install_mcp.py:927` (the user-scope message), `:931` (the dry-run line), `:1456-1458`. Observed in the WD1 run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 10: List the servers `[FREE]`

**Do:**

```bash
time run superclaude mcp --list </dev/null; echo "exit=$?"
```

**Expected result:** `📋 Available MCP Servers:`, a box titled `🚀 AIRIS MCP Gateway (Recommended)` with a `Status:` line and `Install: superclaude mcp --servers airis-mcp-gateway`, then `Individual Servers (legacy):` with seven entries in this order, each followed by its description: `context7`, `playwright`, `morphllm-fast-apply` (`(requires MORPH_API_KEY)`), `tavily` (`(requires TAVILY_API_KEY)`), `auggie`, `codegraph`, `litellm`. In this throwaway home every entry reads `⬜ not installed` and the gateway status is `⬜ not installed`. The last line is `Total: 7 individual servers + AIRIS Gateway available` and `exit=0`. It finished in a few seconds here; with many servers registered in a real home it can take much longer, because it asks Claude Code for the server list once per entry.
Source: `src/superclaude/cli/install_mcp.py:1317-1351` (layout and the total line), `main.py:332-338`. Observed in the WD1 run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11: `--list` cannot be combined with other options `[FREE]`

**Do:**

```bash
run superclaude mcp --list --dry-run </dev/null; echo "exit=$?"
run superclaude mcp --dry-run --scope bogus </dev/null; echo "exit=$?"
```

**Expected result:** first run: `Error: --list cannot be combined with selections, --dry-run or another scope` and `exit=2`. Second run: `Error: Invalid value for '--scope': 'bogus' is not one of 'local', 'project', 'user'.` and `exit=2`.
Source: `src/superclaude/cli/main.py:332-336`, `:309-314`. Observed in the WD1 run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: real registration inside the throwaway HOME and a temp project

#### Step 12: Project-scope install, then a second install `[LOCAL-WRITE]`

**Do:**

```bash
cd "$T/proj" && git init -q .
run superclaude mcp --dry-run --servers context7 --scope project </dev/null; echo "exit=$?"
run superclaude mcp --servers context7 --scope project </dev/null; echo "exit=$?"
cat .mcp.json; run claude mcp get context7
run superclaude mcp --servers context7 --scope project </dev/null; echo "exit=$?"
```

**Expected result:**
- Dry run: `[DRY RUN] Would run: claude mcp add --transport stdio --scope project context7 -- npx -y @upstash/context7-mcp`, `Successfully previewed 1 MCP server(s).`, `exit=0`.
- Real run: `Running: claude mcp add --transport stdio --scope project context7 -- npx -y @upstash/context7-mcp`, `✅ Successfully installed: context7`, `Successfully installed 1 MCP server(s).`, `exit=0`.
- `.mcp.json` in `$T/proj` holds `mcpServers.context7` with `"type": "stdio"`, `"command": "npx"`, `"args": ["-y", "@upstash/context7-mcp"]` and `"env": {}`.
- `claude mcp get context7` shows `Scope: Project config (shared via .mcp.json)`, `Type: stdio`, `Command: npx`, `Args: -y @upstash/context7-mcp` and a status line that says the server is waiting for approval (Claude Code 2.1.347 wrote ``⏸ Pending approval (run `claude` to approve)``, the same text as 2.1.337 did for the 51f0c9a1 guide; other Claude Code versions can word it differently, so judge on "pending approval").
- Second real run: `✅ Already installed and up to date: context7`, `Successfully installed 1 MCP server(s).`, `exit=0`; `.mcp.json` unchanged.

Source: `src/superclaude/cli/install_mcp.py:43-49` (the context7 command), `:1150-1180` (the already-installed branch), `:1255-1303` (command built and printed), `:1458`. Observed in the WD1 run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 13: Register `litellm` and check that no key is stored `[LOCAL-WRITE]`

**Do:**

```bash
run superclaude mcp --servers litellm </dev/null; echo "exit=$?"
run claude mcp get litellm
jq -r '.mcpServers.litellm.headers' "$T/home/.claude.json"
```

**Expected result:** `Running: claude mcp add --transport http --scope user litellm http://ibcore:4000/mcp/ --header x-litellm-api-key: Bearer ${LITELLM_API_KEY}`, `✅ Successfully installed: litellm`, `Successfully installed 1 MCP server(s).`, `exit=0`. It needs neither Node.js nor a key. `claude mcp get litellm` shows `Scope: User config (available in all your projects)`, `Type: http`, `URL: http://ibcore:4000/mcp/` and the header `x-litellm-api-key: Bearer ${LITELLM_API_KEY}` as that placeholder text. The `jq` line prints an object with the one key `x-litellm-api-key` whose value is `Bearer ${LITELLM_API_KEY}` (the literal placeholder, not a key). The status line comes from Claude Code (2.1.347 printed `! Needs authentication`, as 2.1.337 did); it does not change the exit code and is not judged.
Source: `src/superclaude/cli/install_mcp.py:104-115` (placeholder kept), `:1268-1272` (URL and header). Observed in the WD1 run: the throwaway `.claude.json` held `"x-litellm-api-key": "Bearer ${LITELLM_API_KEY}"`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 14: Missing Node.js stops an npm server install `[LOCAL-WRITE]`

**Do:**

```bash
mkdir -p "$T/nonode" && ln -s "$(command -v claude)" "$T/nonode/claude"
env -i HOME="$T/home" PATH="$T/nonode" "$(command -v superclaude)" mcp --servers playwright </dev/null; echo "exit=$?"
```

**Expected result:** `Prerequisites not met:`, `Node.js 18+ required for selected npm servers`, `npx/npm is required for selected npm servers`, `exit=1`; nothing is registered. This assumes `node` is not in `/usr/bin` or `/bin`. If `node` is there, you will see a different result: record it.
Source: `src/superclaude/cli/install_mcp.py:528` (the `npx/npm` line), `:1430-1433` (the "Prerequisites not met" text). Observed in the WD1 run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 15: Your real MCP setup is unchanged `[FREE]`

**Do:**

```bash
jq -r '(.mcpServers // {}) | keys[]' ~/.claude.json 2>/dev/null > "$T/after.txt"; diff "$T/before.txt" "$T/after.txt" && echo REAL_MCP_UNCHANGED
```

**Expected result:** `REAL_MCP_UNCHANGED`. Everything above ran against `$T/home`. (If another Claude Code session of yours changed your servers meanwhile, the diff shows that change: not a fault of this guide.)
Source: all registrations used `HOME=$T/home` (step 1).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier C: your real setup or a Claude session

#### Step 16: Use the LiteLLM gateway from Claude Code `[EXTERNAL]`

Only if an operator gave you access to the gateway and a key. This registers `litellm` in your real user config.

**Do:**

```bash
export LITELLM_API_KEY='<key from your operator>'
superclaude mcp --servers litellm; echo "exit=$?"
claude mcp get litellm
claude   # in the session, type /mcp
```

**Expected result:** the install prints `✅ Successfully installed: litellm` (or `✅ Already installed and up to date: litellm` if it was registered before) and `exit=0` (source: `install_mcp.py:1150-1180,1296-1303`). `claude mcp get litellm` shows the `${LITELLM_API_KEY}` placeholder. Whether `/mcp` lists litellm as connected, and which tools it offers: UNVERIFIED (not run: needs the operator's gateway; the registry only describes it as hosted Augment search, Tavily and Context7, `install_mcp.py:109`). To undo: `claude mcp remove litellm -s user`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 17: Approve the project server in a Claude session `[CLAUDE-SESSION]`

**Do:**

```bash
cd "$T/proj" && claude   # approve the context7 server when asked, then type /mcp
```

**Expected result:** UNVERIFIED (not run: needs a Claude Code login and a session). Step 12 showed the server pending approval; the approval prompt and `/mcp` wording come from Claude Code, not from IronClaude code. Starting the server downloads `@upstash/context7-mcp` through `npx` (network). This session uses your real login and real `HOME`, so it may record the approval in your real Claude config: skip it if you do not want that.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Edge cases (optional)

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[FREE]` On a real terminal: `run superclaude mcp`, answer `2` | `Action (1, 2) [1]:` then `Cancelled; no changes made.`, exit 0 (WD1 run through a pseudo-terminal: the output was `1. Install MCP servers (default)`, `2. Cancel`, `Action (1, 2) [1]: Cancelled; no changes made.`, and exit 0) | `install_mcp.py:1390-1393` | ☐ |
| `[FREE]` On a real terminal: `run superclaude mcp`, answer `1`, then `9` | the choice list, then `Select g for gateway, 0 for all, or comma-separated numbers [g]:`, then `Invalid selection; no changes made.`, exit 1. Do not answer `g`, `0` or a valid number there: those install for real (WD1 run through a pseudo-terminal: it printed exactly that, then exit 1) | `install_mcp.py:1394-1421` | ☐ |

## Cleanup

```bash
cd /tmp && case "$T" in /tmp/ic-d02.*) rm -rf -- "$T" ;; *) echo "refusing to delete $T" ;; esac
```

This removes the throwaway `HOME` (its `.claude.json` with the test `litellm` registration) and the temp project. If you ran step 16 and want `litellm` gone from your real setup, run `claude mcp remove litellm -s user`.

## Overall result

☐ **PASS**: capability works as documented for `v6.4.0` (version 6.4.0)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 (f06c16c616e3ad767b18319465cbd1cb9be7d78c)`
