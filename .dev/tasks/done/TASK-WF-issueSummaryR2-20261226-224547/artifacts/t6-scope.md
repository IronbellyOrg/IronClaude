argv: bash /tmp/issue1413-census/t6-checks.sh scope
exit code: 0
result: pass
complete: yes
summary: kind=command kept=35 of=35 truncated=no
raw: .dev/evidence/TASK-WF-issueSummaryR2-20261226-224547/t6-scope-20261226T232917Z-548c2795.log sha256=548c2795d10f410294d5c3f399f89a61b1a3b140f8ec292fa9c1da6528979fac bytes=2396 lines=35 redactions=0
@@ raw 1-35 sha256=548c2795d10f410294d5c3f399f89a61b1a3b140f8ec292fa9c1da6528979fac
== git status --short -- src tests docs plugins (expect 13 paths)
 M src/superclaude/agents/reflect-reviewer.md
 M src/superclaude/agents/rf-qa-qualitative.md
 M src/superclaude/agents/rf-qa.md
 M src/superclaude/output-styles/pragmatic.md
 M src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md
 M src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md
 M src/superclaude/rules/prompts/documentation_expert_qa_prompt.md
 M src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md
 M src/superclaude/templates/documents/agent_template_qa.md
 M src/superclaude/templates/workflow/01_mdtm_template_generic_task.md
 M src/superclaude/templates/workflow/02_mdtm_template_complex_task.md
 M tests/agents/test_agent_frontmatter_policy.py
 M tests/skills/test_workflow_remediation.py
== git diff --stat -- src tests
 src/superclaude/agents/reflect-reviewer.md                     |  2 +-
 src/superclaude/agents/rf-qa-qualitative.md                    |  2 +-
 src/superclaude/agents/rf-qa.md                                |  2 +-
 src/superclaude/output-styles/pragmatic.md                     |  2 +-
 .../rules/prompts/automated_qa_workflow_qa_prompt.md           |  2 +-
 src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md    |  2 +-
 .../rules/prompts/documentation_expert_qa_prompt.md            |  2 +-
 src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md   |  2 +-
 src/superclaude/templates/documents/agent_template_qa.md       |  2 +-
 .../templates/workflow/01_mdtm_template_generic_task.md        |  2 +-
 .../templates/workflow/02_mdtm_template_complex_task.md        |  2 +-
 tests/agents/test_agent_frontmatter_policy.py                  | 10 +++++++---
 tests/skills/test_workflow_remediation.py                      |  3 +--
 13 files changed, 19 insertions(+), 16 deletions(-)
== staged paths under .claude (expect no line)
== commits ahead of origin/integration (expect no line)
== body pins
reflect-reviewer 3a462869f51c2eb1d46596277e384f2ecb4a5fb8c58d367d416e1226b1d5bb08 pinned 3a462869f51c2eb1d46596277e384f2ecb4a5fb8c58d367d416e1226b1d5bb08
rf-qa-qualitative 6ca0a52b515fa78a81cb5c03fa256a4b9e62751efe7bd5fac01defded3cd4089 pinned 6ca0a52b515fa78a81cb5c03fa256a4b9e62751efe7bd5fac01defded3cd4089
rf-qa 7a8e559912061a3f0fe0afaa0832725a566564a283a8fc959e7a095ddfc2e532 pinned 7a8e559912061a3f0fe0afaa0832725a566564a283a8fc959e7a095ddfc2e532
