# Blind map (not opened by the debate, scoring or merge steps; read only to fill the return contract)

| Blind label | Original file | Agent spec |
|---|---|---|
| A | variant-1-opus-architect.md | opus:architect |
| B | variant-2-sonnet-analyzer.md | sonnet:analyzer |
| C | variant-3-haiku-backend.md | haiku:backend |

Blind handling: the three originals contain no model names (grep for opus, sonnet, haiku, gpt, gemini found none). The word "claude" appears only inside paths such as `.claude/` and `~/.claude/`, which are content and were left unchanged; stripping them would corrupt the quoted paths.
