89e2bd5702c434b887e199a01c0ffc08aae326e2
## family quote-only-examples (review r1-1)
defect form: an example line whose only content is a quotation taken from a removed agent, left in the template with its agent attribution stripped
command: git grep -n -E -e 'Be adversarial' -e 'Fix nothing yourself' -e 'Counts must be accurate' -e 'Tables must be complete' -e 'Report what you DON.T find' -e 'Research-first' -e 'Contradictions are important' -- src/superclaude/templates/documents/agent_template_analysis.md
before:
src/superclaude/templates/documents/agent_template_analysis.md:284:     - "Be adversarial — your job is to find problems, not confirm thin
src/superclaude/templates/documents/agent_template_analysis.md:285:     - "Fix nothing yourself — report issues for the appropriate agent 
src/superclaude/templates/documents/agent_template_analysis.md:286:     - "Counts must be accurate — double-check totals against actual fi
src/superclaude/templates/documents/agent_template_analysis.md:287:     - "Tables must be complete — include EVERY relevant data point"
src/superclaude/templates/documents/agent_template_analysis.md:328:     - For an analysis agent: "Be adversarial", "Fix nothing yourself", "
src/superclaude/templates/documents/agent_template_analysis.md:330:     - For a research agent: "Research-first", "Report what you DON'T fin
src/superclaude/templates/documents/agent_template_analysis.md:560:- "Be adversarial — your job is to find problems, not confirm things wo
src/superclaude/templates/documents/agent_template_analysis.md:561:- "Fix nothing yourself — report issues for the appropriate agent to fi
src/superclaude/templates/documents/agent_template_analysis.md:562:- "Counts must be accurate — double-check totals against actual files"
src/superclaude/templates/documents/agent_template_analysis.md:563:- "Report what you DON'T find — negative findings are as valuable as po
src/superclaude/templates/documents/agent_template_analysis.md:812:- **Be adversarial** — your job is to find problems, not rubber-stamp. 
src/superclaude/templates/documents/agent_template_analysis.md:813:- **Fix nothing yourself** — report issues for the appropriate agent to
src/superclaude/templates/documents/agent_template_analysis.md:814:- **Contradictions are important** — when two sources disagree, flag bo
src/superclaude/templates/documents/agent_template_analysis.md:818:- **Counts must be accurate** — double-check totals against actual file
src/superclaude/templates/documents/agent_template_analysis.md:819:- **Tables must be complete** — include EVERY relevant data point, not 
src/superclaude/templates/documents/agent_template_analysis.md:822:- **Research-first, always** — never skip exploration to save time. Tho
src/superclaude/templates/documents/agent_template_analysis.md:823:- **Report what you DON'T find** — negative findings are as valuable as
coupled sites: the comment blocks that introduce these examples (the SPECIALIZATION comment ending at the line after the quotes, the 'Domain-specific evidence standards' Examples block, and the 'For an analysis agent' and 'For a research agent' lines of the shared-principles guidance); the template's own non-example guidance lines are not part of the family
after:
src/superclaude/templates/documents/agent_template_analysis.md:794:- **Be adversarial** — your job is to find problems, not rubber-stamp. 
src/superclaude/templates/documents/agent_template_analysis.md:795:- **Fix nothing yourself** — report issues for the appropriate agent to
src/superclaude/templates/documents/agent_template_analysis.md:796:- **Contradictions are important** — when two sources disagree, flag bo
src/superclaude/templates/documents/agent_template_analysis.md:800:- **Counts must be accurate** — double-check totals against actual file
src/superclaude/templates/documents/agent_template_analysis.md:801:- **Tables must be complete** — include EVERY relevant data point, not 
src/superclaude/templates/documents/agent_template_analysis.md:804:- **Research-first, always** — never skip exploration to save time. Tho
src/superclaude/templates/documents/agent_template_analysis.md:805:- **Report what you DON'T find** — negative findings are as valuable as
note: the remaining hits are the bold domain-rule bullets of the template's domain-rules example section, which are rule definitions and not quote-only example lines
