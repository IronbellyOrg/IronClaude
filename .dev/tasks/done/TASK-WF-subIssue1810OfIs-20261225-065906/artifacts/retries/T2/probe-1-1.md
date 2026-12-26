531d5292976e6b389fd9aad45b58660c8d022d3e
family=test-docstring-claim
defect form: a test docstring claims that another test covers a code path that the other test never calls
command: grep -n -F -e 'mutation test above' src/superclaude/cli/swarm/preflight.py src/superclaude/cli/swarm/commands.py tests/swarm/test_prompt_injection_neutralization.py tests/swarm/test_injection_guard_all_paths.py tests/swarm/test_preflight.py
before:
tests/swarm/test_prompt_injection_neutralization.py:770:    so the mutation test above also covers this path."""
coupled sites: none (the sentence is stated once, in the docstring of test_assembled_prompt_uses_neutralize_bypass_by_module_name)
after:
no hit
