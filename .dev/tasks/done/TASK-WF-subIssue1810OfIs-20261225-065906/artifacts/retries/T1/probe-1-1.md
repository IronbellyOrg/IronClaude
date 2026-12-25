1f78c2f7a7c40f7856eeb995dd31202de0b76be5
family=docstring-forward-reference
defect form: a docstring states as present fact a refusal that a later task adds
command: grep -n -F -e 'refuses such a' src/superclaude/cli/swarm/preflight.py tests/swarm/test_prompt_injection_neutralization.py
before:
src/superclaude/cli/swarm/preflight.py:1324:    the target is returned unchanged (the job schema refuses such a
coupled sites: none (the sentence is stated once, in the _neutralize_bypass docstring)
after:
no hit
