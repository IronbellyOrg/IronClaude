R14.01 OK
R14.02 MISMATCH The test (tests/docs/test_post_release_docs.py:700 and 853-870) checks only backtick paths starting src/superclaude/, tests/, docs/ or plugins/ outside code blocks, so a dead `~/.claude/...` or `refs/...` inline path of the guide does not fail it.
R14.03 OK
R14.04 MISMATCH The sentence is false: rows copy frontmatter lines verbatim (guide lines 1256, 1261, 1278, 1291, 1298, 1309), and the cited test (lines 839-850) only rejects fenced blocks that begin with ---.
R14.05 OK
R14.06 OK
R14.07 OK
R14.08 OK
R14.09 OK
R14.10 OK
R14.11 OK
R14.12 OK
R14.13 OK
R14.14 OK
R14.15 OK
R14.16 OK
R14.17 MISMATCH Section 1.6 (guide line 148) describes how the guide itself is written (changing facts are looked up in the source) and states no rule that a command or file should point at a detail's owner instead of copying it.
R14.18 MISMATCH The test (tests/commands/test_research_command.py:25-31) checks only `search_depth:`, `extract_depth:` and `max_results:`, so copying any other Tavily parameter would not fail it.
R14.19 OK
R14.20 OK
R14.21 OK
R14.22 OK
R14.23 OK
R14.24 OK
R14.25 OK
R14.26 OK
R14.27 OK
R14.28 OK
R14.29 OK
R14.30 OK
R14.31 OK
R14.32 OK
R14.33 OK
R14.34 OK
R14.35 OK
R14.36 OK
R14.37 OK
R14.38 OK
R14.39 OK
R14.40 OK
R14.41 OK
R14.42 OK
R14.43 OK
R14.44 OK
R14.45 OK
R14.46 OK
R14.47 OK
R14.48 OK
R14.49 OK
R14.50 OK
R14.51 OK
R14.52 OK
R14.53 OK
R14.54 OK
R14.55 OK
R14.56 OK
R14.57 MISMATCH Section 1.2 (guide line 63) says a command holds the interface only and the protocol does not belong in it; neither it nor lines 49-55 say a command holds "the first decision".
R14.58 MISMATCH The evidence cell gives the flag lines as 44-48, but sc-task-protocol/SKILL.md line 44 is the opening code fence and the invocation lines are 45-49 (flags on 46-49).
R14.59 OK
R14.60 OK
R14.61 OK
R14.62 OK
R14.63 OK
R14.64 OK
R14.65 OK
R14.67 OK
R14.68 OK
R14.69 OK
R14.70 OK
R14.71 OK
R14.72 OK
R14.73 OK
R14.74 OK
R14.75 OK
R14.76 OK
R14.77 OK
R14.78 OK
R14.79 OK
R14.80 OK
R14.81 OK
R14.82 OK
R14.83 OK
R14.84 OK
R14.85 OK
R14.86 OK
R14.87 OK
R14.88 OK
R14.89 OK
R14.90 OK
R14.91 OK
R14.92 OK
R14.93 OK
R14.94 OK
R14.95 OK
R14.96 OK
R14.97 OK
R14.98 OK
R14.99 OK
R14.100 OK
R14.101 OK
R14.102 OK
R14.103 OK
R14.104 OK
R14.105 OK
R14.106 OK
R14.107 OK
R14.108 OK
R14.109 OK
R14.110 OK
R14.111 OK
R14.112 OK
R14.113 OK
R14.114 OK
R14.115 OK
R14.116 OK
R14.117 OK
R14.118 OK
R14.119 OK
R14.120 MISMATCH "The `model:` line decides the model" is wider than the cited line 492, and guide line 482 says the Agent call's own `model` parameter wins over the frontmatter.
R14.121 OK
R14.122 OK
R14.123 OK
R14.124 OK
R14.125 OK
R14.126 OK
R14.127 OK
R14.128 OK
R14.129 OK
R14.130 OK
R14.131 OK
R14.132 OK
R14.133 OK
R14.134 OK
R14.135 OK
C91 OK
C92 OK
C93 MISMATCH "No source file calls it canonical" is a claim of absence with no search command in the row (it cites only guide line 714 and `wc -l` on SKILL.md).
C94 OK
C95 OK
C96 OK
C97 OK
UNROWED "This section does not copy files." 1248
UNROWED "Each example is a table of pointers: the first column is a real file, the second says what to read in it" 1248
UNROWED "A copy would be out of date as soon as the file changed." 1248
UNROWED "In a much older or newer checkout a file may have moved or changed" 1248
UNROWED "Where a row quotes a file, the quote is a sentence in prose with its path and line" 1248
UNROWED "The two files are tied together by names, not by a call" 1252
UNROWED "Read the command first, then the agent." 1252
UNROWED "the frontmatter line that names the agent" 1256
UNROWED "The file holds its own flow" 1257
UNROWED "and points at `RESEARCH_CONFIG.md`" 1258
UNROWED "The same rule, held by a test." 1259
UNROWED "then `description`, `category: analysis` (line 4), a `tools:` list (lines 5-28) and `model: inherit` (line 29)" 1261
UNROWED "the same value as line 29 of the source file" 1263
UNROWED "Read the command top to bottom, then open the skill at the lines named below." 1267
UNROWED "and the `--report-dir` row (line 50)" 1272
UNROWED "STANDARD and STRICT work loads the skill with the line `> Skill sc:task-protocol` (line 104)" 1275
UNROWED "with the override question in `blocked_question`" 1277
UNROWED "the name the command loads" 1278
UNROWED "the skill handles execution only; the keyword lists there are for context" 1279
UNROWED "with the report in `blocked_question`" 1282
UNROWED "Read the files in this order: command, skill, refs, agents." 1287
UNROWED "The `mcp-servers:` and `personas:` lines are notes for the reader" 1291
UNROWED "which is the name line 148 of the command loads" 1298
UNROWED "Section 5.4 says the main file names each ref, so do not copy the gap" 1307
UNROWED "the missing name in `SKILL.md` is the same gap" 1308
