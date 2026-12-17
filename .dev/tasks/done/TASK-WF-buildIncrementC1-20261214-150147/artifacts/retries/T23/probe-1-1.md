df5f36938acc177359803d46a6fd33ddeb537f10
# family probe for review r1-1

## family real-names-in-fixtures (F1.1)
defect form: a name taken from the real Iteration 4 preview (product, repository or feature name) stands in a fixture or a test of this skill.
command: grep -rn -F -e 'Jev preflight' -e IronOrca -e claude-pve -e Ironeye -e Ironbrain -e 'IronFlow repo' -e 'Worker safety and review quality' tests/skills/iteration_clickup
before-output (file:count):
  tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json:7
  tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.md:33
  tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json:11
  tests/skills/iteration_clickup/fixtures/preview/iteration4-items-golden.json:11
  tests/skills/iteration_clickup/fixtures/receipts/iteration4-shape.json:3
  tests/skills/iteration_clickup/test_request_parity.py:1
coupled sites: the Task 7 copy fixtures/planning/iteration4-shape.json (a copy of I-1's recorded shape file: rename in the copy only, never edit the planning skill's own file), fixtures/preview/*, fixtures/receipts/*, fixtures/handoff/*, replay_kit.py and every test that names these strings; also any other real feature or story-group name of the real Iteration 4 preview: find them by comparing the string values of the real preview file (read only, /home/coder/workspaces/IronFlow/.dev/onboarding-doc-20260831/clickup/) with the new fixtures through a script that prints only file names and counts, never a value.
after: (parent, fixed tree; same command over tests/skills/iteration_clickup, source files only)
after: tests/skills/iteration_clickup/test_request_parity.py:158
