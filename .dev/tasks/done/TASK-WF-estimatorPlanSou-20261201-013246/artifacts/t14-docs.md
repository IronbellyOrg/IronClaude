# Task 14: the three UNVERIFIED points of design sections 5.3 and 10

Read on 2026-12-01 with WebFetch of the Claude Code documentation (the pages are long; WebFetch
returned the first 100000 characters of each page plus, for the hooks page, the characters
100000 to 300000). Pages: https://code.claude.com/docs/en/hooks, https://code.claude.com/docs/en/sub-agents,
https://code.claude.com/docs/en/permission-modes and https://code.claude.com/docs/en/permissions
(the permissions page was saved whole and grepped).

## Finding 1: tool input field names in a PreToolUse hook (matches the design)

Hooks reference, section "PreToolUse", tool-input tables:

- Read: `file_path` ("Absolute path to the file to read"), optional `offset`, `limit`.
- Write: `file_path` ("Absolute path to the file to write"), `content`.
- Glob: `pattern` ("Glob pattern to match files against"), `path` ("Optional directory to search in. Defaults to current working directory").
- Grep: `pattern` ("Regular expression pattern to search for"), `path` ("Optional file or directory to search in"), `glob`, `output_mode`, `-i`, `multiline`.
- "For the file tools `Write`, `Edit`, and `Read`, `tool_input.file_path` is always absolute: Claude Code expands `~` and relative paths before hooks run". Nothing says this for the Grep and Glob `path`, so the script resolves a relative `path` against the `cwd` field.
- Common input fields: `session_id`, `transcript_path`, `cwd` ("Current working directory when the hook is invoked"), `permission_mode` (lists `"bypassPermissions"`), `hook_event_name`, `agent_id` ("Unique identifier for the subagent ... the hook fires in"), `agent_type`; PreToolUse adds `tool_name`, `tool_input`, `tool_use_id`.
- Exit code 2: "Exit with code 2 to block the action ... a `PreToolUse` hook blocks the tool call"; "The message that comes with the block is your hook's stderr."

Result: the expected names (`file_path` for Read and Write, `path` and `pattern` for Grep and Glob) are confirmed. The unit tests pin them.

## Finding 2: a frontmatter hook under bypassPermissions (UNVERIFIED, not contradicted)

No page says in so many words that a hook declared in an agent's frontmatter runs, or is skipped, when the
permission mode is `bypassPermissions`. What the pages say:

- Permissions page, "Extend permissions with hooks": "PreToolUse hooks run before the permission prompt."
  and "A call that a `PreToolUse` hook blocked stays blocked, whichever settings file the hook comes from."
- Sub-agents page, "Permission modes": "When the main conversation is in `bypassPermissions`, `acceptEdits`, or auto mode,
  your subagent runs in that same mode".
- Hooks reference: only `PreSkillShellCommand` is said to run "in `bypassPermissions` mode"; the permission-modes page says
  "Deny rules block in every mode, including `bypassPermissions`" (rules, not hooks).

The pages imply that a blocking PreToolUse hook holds in that mode (the mode only removes prompts) but never state it for a
frontmatter hook. The real spawn of this task (t14-spawn.md) records what the host did; the mode of that session is
recorded there too.

## Finding 3: plugin subagents ignore `hooks` (matches the design)

Sub-agents page, "Choose the subagent scope": "For security reasons, plugin subagents don't support the `hooks`, `mcpServers`,
or `permissionMode` frontmatter fields. These fields are ignored when loading agents from a plugin."

Also, section "Hooks in subagent frontmatter": "Frontmatter hooks in a project subagent run only after you accept the workspace trust
dialog for the folder the agent file came from. A `-p` session doesn't count as accepting it." and "Hooks from user-level subagents in
`~/.claude/agents/` and from definitions you pass with `--agents` run without this step"; "Until you trust the folder, the subagent still
runs, but Claude Code skips its frontmatter hooks". So in a plugin install and in an untrusted project folder the guard does not run
(design decision DD-3: the claim records `isolation: instruction-only`).

No finding contradicts the design.
