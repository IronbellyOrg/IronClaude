c821906faa43b246b9c82d224b418c8288d38491
family=archetype-structure
defect form: a sentence says a command file ends with a section while the example file it names continues after it.
command: grep -n 'ends with\|ends in\|last section' in the section 3 block of the guide
before-output: (the fixer writes it)
coupled sites: ledger row R07.39
after:
family=authority-column
defect form: a key table row whose Authority cell names no test, file or page.
command: read the tables of 3.1 and 3.4 row by row
before-output: rows complexity, mcp-servers, personas of 3.1 (lines 361-363)
coupled sites: the ledger rows of those keys
after:

## Fixer results (T7 Q5 fix pass, 2026-12-23)

family=archetype-structure
command run: grep -n 'ends with\|ends in\|last section\|starts with\|start with' docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md (lines 324-455 only), and grep -n '^#' src/superclaude/commands/brainstorm.md
before-output: line 391 said the file "ends with `## Activation` ... and then `## Unattended mode`"; brainstorm.md headings continue after them: 161 Boundaries, 181 Related Commands, 191 CRITICAL BOUNDARIES
after-output: line 391 now says the file "has an `## Activation` section ... and an `## Unattended mode` section ...; other sections, such as Boundaries and Related Commands, may follow them". The same grep in the block now finds only line 332 (true: test_frontmatter_delimiters.py) and lines 375-376 (table rows that start with a code span, true). Siblings checked against files: help.md has no Activation heading (headings 11-121), its Will Not list says "Write, edit, or delete any file" (line 132); task.md has Activation at 158. No other false sibling found.
ledger rows rewritten: R07.39

family=authority-column
command run: read both key tables (3.1 and 3.4) row by row; sed -n '5,7p;9p' on pm.md, git.md, reflect.md; sed -n 2p on agent.md and business-panel.md; sed -n 86,89p tests/commands/test_git_command.py
before-output: complexity, mcp-servers, personas rows said only "Seen in real files."; spec/supersedes/command row named no file; name row named no file
after-output: complexity, mcp-servers, personas name src/superclaude/commands/pm.md and git.md (lines 5, 6, 7) and tests/commands/test_git_command.py (lines 87-89, pinned git values); spec/supersedes/command name brainstorm.md:9, reflect.md:9, business-panel.md:2; name row names agent.md:2. All lines re-read and match.
ledger rows rewritten: R07.12, R07.16, R07.17, R07.18, R07.63
