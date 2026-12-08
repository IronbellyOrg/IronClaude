bda2319f834dc1822a80d7326768f2b4d73194ab
A1 r1-1 F1.1 minor src/superclaude/hooks/scripts/freshness-subagent-start.sh:3-4 ac=scope n,n,n,n header comment names the rule over two lines where the task asks for one; same content
A1 r1-1 F1.2 minor src/superclaude/hooks/scripts/freshness-subagent-start.sh:39 ac=T1.AC1 n,n,n,n an agent_type value ending in a newline loses it in the command substitution and can then match the name pattern, so the copy is skipped; far-fetched and the agent file must also exist or the name be general-purpose
