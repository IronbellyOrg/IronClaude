argv: bash /tmp/issue1413-census/t6-checks.sh grep
exit code: 0
result: pass
complete: yes
summary: kind=command kept=18 of=18 truncated=no
raw: .dev/evidence/TASK-WF-issueSummaryR2-20261226-224547/t6-grep-20261226T232848Z-0de8e676.log sha256=0de8e6769a259dac6d73886f5f28ef2d931679812e78c16fc2f6a877a7a82fb5 bytes=1141 lines=18 redactions=0
@@ raw 1-18 sha256=0de8e6769a259dac6d73886f5f28ef2d931679812e78c16fc2f6a877a7a82fb5
== old clause in src tests docs (expect no line)
old_clause_rc=1 (1 means no hit)
== new clause, hits per file (expect 11 files, 1 each)
src/superclaude/agents/reflect-reviewer.md:1
src/superclaude/agents/rf-qa-qualitative.md:1
src/superclaude/agents/rf-qa.md:1
src/superclaude/output-styles/pragmatic.md:1
src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md:1
src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md:1
src/superclaude/rules/prompts/documentation_expert_qa_prompt.md:1
src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md:1
src/superclaude/templates/documents/agent_template_qa.md:1
src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:1
src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:1
== user guide
docs_diff_printed_above (expect nothing)
1099:**How the repair route works:** after the advisory review, Wave 4R repairs the blocking findings first, in the surgical route (at most 3 fix cycles since 6
863:4. Fix loop: a failed row with a Blocking finding becomes a bug issue and a fix pull request into the staging branch (`/sc:pr-submit --monitor 3`), merged t
