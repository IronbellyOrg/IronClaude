# Research

covers: cmd:research, agent:deep-research, agent:deep-research-agent

The research command and its two agents need web access and, for a real run, a search tool (Tavily through the proxy or directly, or the built-in web search). So every entry is Tier C: typed into a live, interactive session of the installed candidate, started in an empty scratch folder that the first step makes with `mktemp -d` and prints, so a rerun or a second candidate never finds the `claudedocs` of an earlier run. No step here starts a headless Claude run. Nothing in this group has a pytest folder of its own beyond the agent frontmatter checks in `tests/agents/test_tavily_tool_parity.py` and `tests/agents/test_agent_frontmatter_policy.py` (covered by C1).

## Steps

### Tier A - free smoke

There is no Tier A entry for this group: the three surfaces are exercised only in a live session (Tier C).

### Tier B - script or hook run with a fed input

There is no Tier B entry for this group: it has no script or hook.

### Tier C - live interactive session

#### cmd: research

**Do:**

```bash
D=$(mktemp -d /tmp/rt-g13.XXXXXXXX); echo "D=$D"; cd "$D"
test -f ~/.claude/commands/sc/research.md; echo "installed exit=$?"
```

Start `claude` in the folder printed as `D=...`. Type this first (no search, no cost; the refusal is the command's own rule for an unattended run with no report folder):

```text
/sc:research --unattended "probe"
```

Then, only if the session has a search tool (a Tavily tool or the built-in web search), type this one real quick run:

```text
/sc:research "what does the HTTP status code 418 mean" --depth quick
```

Then check from a second shell. A new shell command does not have the variable `D` of the first block, so set `D` again: replace the first line of the block below with `D=` and the folder that the first block printed (for example `D=/tmp/rt-g13.AbCd1234`). The `${D:?}` makes the command stop with a message when `D` is not set, so an empty `D` can never read as the root folder.

```bash
D=<the folder printed by the first block>
ls "${D:?set D to the folder printed above}/claudedocs" 2>&1 | head
```

**Expected result:** `installed exit=0`; the first prompt is refused in chat before any work, because `--report-dir` is missing, and no search tool is called.

After the first prompt `ls` still says `No such file or directory` (nothing written). After the second prompt, one file `claudedocs/research_<topic>_<timestamp>.md` exists with an executive summary and a list of sources, and the session stops after the report (no implementation). If the session has no search tool, mark the second prompt SKIP with that reason; the first prompt alone decides PASS.

**Result:** (the runner fills this in)

#### agent: deep-research

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "deep-research" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts (no "agent type not found" error) and answers in one line with its own name and only tools from its list (the Tavily search, extract, map and crawl tools, `WebSearch`, `WebFetch`, the context7 tools, `Read`, `Grep`, `Glob`).

It names no `Write`, `Edit` or `Bash` tool and makes no tool call. A model it cannot be served on is a finding, not a skip.

**Result:** (the runner fills this in)

#### agent: deep-research-agent

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "deep-research-agent" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name and only tools from its list (the same research tools as `deep-research` plus the three Playwright browser tools `browser_navigate`, `browser_snapshot` and `browser_evaluate`, in either of their two name forms).

It names no `Write`, `Edit` or `Bash` tool and makes no tool call. A model it cannot be served on is a finding, not a skip.

**Result:** (the runner fills this in)
