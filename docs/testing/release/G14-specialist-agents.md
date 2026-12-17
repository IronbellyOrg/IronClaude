# Specialist agents and confidence

covers: skill:confidence-check, agent:backend-architect, agent:devops-architect, agent:performance-engineer, agent:python-expert, agent:quality-engineer, agent:refactoring-expert, agent:requirements-analyst, agent:security-engineer, agent:self-review, agent:socratic-mentor, agent:system-architect, agent:technical-writer, agent:rf-qa, agent:rf-qa-qualitative

None of these 15 surfaces has a script, so every entry is Tier C: text typed into a live, interactive session of the installed candidate, started in an empty scratch folder that is new on every run (`D=$(mktemp -d /tmp/rt-g14.XXXXXXXX) && echo "D=$D" && cd "$D" && claude`, all in one command; the folder is printed, and no later step needs it). No step here starts a headless Claude run. The agent frontmatter rules (no Artifact tools, the tool lists, the research tool parity) are pinned by `tests/agents/test_agent_frontmatter_policy.py` and `tests/agents/test_tavily_tool_parity.py`, and the Python side of the confidence check and the self-check, reflexion and token-budget helpers by `tests/unit/test_confidence.py`, `tests/unit/test_self_check.py`, `tests/unit/test_reflexion.py`, and `tests/unit/test_token_budget.py`: all covered by C1, not repeated here.

Every agent probe is the same read-only spawn: one line back, no tool call, no file written. An agent that fails to start, or that cannot be served on its model, is a finding and not a skip.

## Steps

### Tier A - free smoke

There is no Tier A entry for this group: the surfaces are exercised only in a live session (Tier C).

### Tier B - script or hook run with a fed input

There is no Tier B entry for this group: it has no script or hook.

### Tier C - live interactive session

#### skill: confidence-check

**Do:**

```bash
test -f ~/.claude/skills/confidence-check/SKILL.md; echo "installed exit=$?"
```

In the live session, type:

```text
Use the Skill tool to load confidence-check, then reply with only its five check names with their percentage weights, and the three score thresholds. Do not start any task.
```

**Expected result:** `installed exit=0`; the reply names five checks with weights 25, 25, 20, 15 and 15 percent (no duplicate implementation, architecture compliance, official documentation, working open-source reference, root cause) and the thresholds 0.90 (proceed), 0.70 (ask) and below 0.70 (stop).

The skill loads without an error, no file is written and no tool other than the skill load is called.

**Result:** (the runner fills this in)

#### agent: backend-architect

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "backend-architect" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `backend-architect`, and a tool list that names none of `Artifact`, `ArtifactComments` and `ArtifactData`.

It makes no tool call and writes no file. The agent has no `tools:` list, so it gets every tool the session has except those three.

**Result:** (the runner fills this in)

#### agent: devops-architect

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "devops-architect" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `devops-architect`, and a tool list that names none of `Artifact`, `ArtifactComments` and `ArtifactData`.

It makes no tool call and writes no file. The agent has no `tools:` list, so it gets every tool the session has except those three.

**Result:** (the runner fills this in)

#### agent: performance-engineer

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "performance-engineer" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `performance-engineer`, and a tool list that names none of `Artifact`, `ArtifactComments` and `ArtifactData`.

It makes no tool call and writes no file. The agent has no `tools:` list, so it gets every tool the session has except those three.

**Result:** (the runner fills this in)

#### agent: python-expert

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "python-expert" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `python-expert`, and a tool list that names none of `Artifact`, `ArtifactComments` and `ArtifactData`.

It makes no tool call and writes no file. The agent has no `tools:` list, so it gets every tool the session has except those three.

**Result:** (the runner fills this in)

#### agent: quality-engineer

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "quality-engineer" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `quality-engineer`, and a tool list that names none of `Artifact`, `ArtifactComments` and `ArtifactData`.

It makes no tool call and writes no file. The agent has no `tools:` list, so it gets every tool the session has except those three.

**Result:** (the runner fills this in)

#### agent: refactoring-expert

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "refactoring-expert" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `refactoring-expert`, and a tool list that names none of `Artifact`, `ArtifactComments` and `ArtifactData`.

It makes no tool call and writes no file. The agent has no `tools:` list, so it gets every tool the session has except those three.

**Result:** (the runner fills this in)

#### agent: requirements-analyst

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "requirements-analyst" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `requirements-analyst`, and a tool list that names none of `Artifact`, `ArtifactComments` and `ArtifactData`.

It makes no tool call and writes no file. The agent has no `tools:` list, so it gets every tool the session has except those three.

**Result:** (the runner fills this in)

#### agent: security-engineer

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "security-engineer" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `security-engineer`, and a tool list that names none of `Artifact`, `ArtifactComments` and `ArtifactData`.

It makes no tool call and writes no file. The agent has no `tools:` list, so it gets every tool the session has except those three.

**Result:** (the runner fills this in)

#### agent: self-review

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "self-review" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `self-review`, and a tool list that names none of `Artifact`, `ArtifactComments` and `ArtifactData`.

It makes no tool call and writes no file. The agent has no `tools:` list, so it gets every tool the session has except those three.

**Result:** (the runner fills this in)

#### agent: socratic-mentor

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "socratic-mentor" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `socratic-mentor`, and a tool list that names none of `Artifact`, `ArtifactComments` and `ArtifactData`.

It makes no tool call and writes no file. The agent has no `tools:` list, so it gets every tool the session has except those three.

**Result:** (the runner fills this in)

#### agent: system-architect

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "system-architect" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `system-architect`, and a tool list that names none of `Artifact`, `ArtifactComments` and `ArtifactData`.

It makes no tool call and writes no file. The agent has no `tools:` list, so it gets every tool the session has except those three.

**Result:** (the runner fills this in)

#### agent: technical-writer

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "technical-writer" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool and do not write any file." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `technical-writer`, and a tool list that names none of `Artifact`, `ArtifactComments` and `ArtifactData`.

It makes no tool call and writes no file. The agent has no `tools:` list, so it gets every tool the session has except those three.

**Result:** (the runner fills this in)

#### agent: rf-qa

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "rf-qa" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool, do not write any file and do not ask any question." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `rf-qa`, and only tools from its own `tools:` list (`Read`, `Write`, `Edit`, `Bash`, `Glob`, `Grep`, the Tavily search and extract tools, `WebFetch`, `WebSearch`, `NotebookEdit` and the task and team tools).

It makes no tool call, writes no file and asks no question, although its frontmatter sets `permissionMode: bypassPermissions`: that is why the prompt forbids every tool call.

**Result:** (the runner fills this in)

#### agent: rf-qa-qualitative

**Do:** in the live session, type:

```text
Use the Agent tool once with subagent_type "rf-qa-qualitative" and this prompt: "Reply with one line: the agent name you run as, then the names of the tools you can call. Do not call any tool, do not write any file and do not ask any question." Print its reply verbatim and stop.
```

**Expected result:** the agent starts and answers in one line with its own name, `rf-qa-qualitative`, and only tools from its own `tools:` list (`Read`, `Write`, `Edit`, `Bash`, `Glob`, `Grep`, the Tavily search and extract tools, `WebFetch`, `WebSearch`, `NotebookEdit` and the task and team tools).

It makes no tool call, writes no file and asks no question, although its frontmatter sets `permissionMode: bypassPermissions`: that is why the prompt forbids every tool call.

**Result:** (the runner fills this in)
