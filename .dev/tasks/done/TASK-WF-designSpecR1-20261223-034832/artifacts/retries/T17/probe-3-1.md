30a27e6a38728796d7a4d0d6f27dc869807c1657

## Family: validator-input-undeclared

defect form: the skill passes an agent an input the agent's file does not define, and the explanation sits inside the value placeholder.

command:

```
grep -rn -o -E -e 'job_log_path|job-\*\.log' -- src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md src/superclaude/agents/evidence-validator.md tests/skills/test_raw_output_spool_wording.py
```

before:

```
src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:532:job_log_path
src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:532:job-*.log
src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:532:job-*.log
src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:544:job-*.log
src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:646:job-*.log
src/superclaude/agents/evidence-validator.md:54:job-*.log
tests/skills/test_raw_output_spool_wording.py:213:job_log_path
```

coupled sites: the Wave 5 spawn step of the troubleshoot skill and its wording test. The agent file is owner-gated (tests/agents/test_agent_frontmatter_policy.py pins it; issue 769 owner's yes), so the fix is in the skill.
after:

```
532:write this sentence, with the real path, into the spawn prompt
```
