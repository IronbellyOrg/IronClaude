a1e0051e66dfedbb9f0a749eb0d85147e7087b0a
## family removed-agent-reference-case-variant (review r1-1)
defect form: a removed agent name written in a case the whole-word lowercase search does not match (RF-ASSEMBLER)
command: git grep -n -i -e rf-analyst -e rf-assembler -e rf-task-researcher -e rf_analyst -e rf_assembler -- src/superclaude/templates/documents/skill_template.md
before:
src/superclaude/templates/documents/skill_template.md:487: Phase 6: Assembly & Validation with RF-ASSEMBLER + Structural QA + Qualitative QA,
after: no match (see the T10 log, section "case-insensitive probe")
note: other files with case variants (workflow templates, modularization-template-review) belong to Tasks 11 and 12; their checks and the final grep (Task 17) must use git grep -i
