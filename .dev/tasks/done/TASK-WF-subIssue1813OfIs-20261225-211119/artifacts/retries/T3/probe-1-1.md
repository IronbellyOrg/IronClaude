54ee152cccf2a1e6f825dd0d07cee258a111d7c9
family: misplaced-docstring
defect form: a new constant was inserted between an existing constant and the text that documents it, so the text now documents the wrong constant
command: grep -n -e '^RULE_FILENAME_TEMPLATE' -e 'required substring missing on a prompt-input path' src/superclaude/cli/swarm/preflight.py
before:
137:RULE_FILENAME_TEMPLATE: str = "output.filename_template"
138:"""§11.5 -- required substring missing on a prompt-input path."""
coupled sites: src/superclaude/cli/swarm/preflight.py line 134 (RULE_INJECTION_GUARD, which lost its text); no other constant was added by this task
after:
135:"""§11.5 -- required substring missing on a prompt-input path."""
137:RULE_FILENAME_TEMPLATE: str = "output.filename_template"
family: false-shortcut-comment
defect form: a comment on a known limit names a case (more than 100 workers) that the code does sample
command: grep -n -e 'more than' -e '100 workers' src/superclaude/cli/swarm/preflight.py
before:
1787:            # that starts with one digit and a hyphen, or a job of more than
1788:            # 100 workers, is not sampled; resume still refuses that clash.
coupled sites: none in the touched files (the same limit sentence is due in ./artifacts/pr-notes.md at Task 10, not written yet)
after:
(no hit)
family: same-file-after-dotdot
defect form: the same-name test compares the rendered names as text, so two names that resolve to one file (a /../ part that drops the worker number) are not seen as the same
command: grep -n -e 'len(set(plain))' -e '/\.\./' src/superclaude/cli/swarm/preflight.py tests/swarm/test_preflight.py
before:
src/superclaude/cli/swarm/preflight.py:1778:    if len(set(plain)) != count:
coupled sites: tests/swarm/test_preflight.py test_bad_filename_template_is_refused (the list of refused templates gets this case); src/superclaude/cli/swarm/preflight.py check_filename_template documentation text (says what the check refuses)
after:
src/superclaude/cli/swarm/preflight.py:1779:    # Compared as the files the run writes: a ``/../`` part can drop the
tests/swarm/test_preflight.py:511:        "{lens}-{index:02d}/../{model_slug}.md",  # the names differ, the file is one
