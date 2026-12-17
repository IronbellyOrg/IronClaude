4c7b5261843f21454ceb52ec0962386c8ae8a7c9
family wave-cell-unpinned
defect form: a table cell or a sentence changed by this task that no phrase pins
command: grep -n -F -e '| `E-ITER-' tests/skills/test_iteration_plan_protocol.py
before: only the cells of CONFIG-INVALID, SNAPSHOT-COUNT, WORKER-STALLED, REVIEW-CAP and LIVE-DRIFT were pinned by wave
after: ten wave cells are pinned
coupled sites: tests/commands/test_iteration_plan_command.py (the guide Output line)
family design-copy-not-patched
defect form: a design sentence that states what a corrected error row says
command: grep -n -F -e 'Before wave 0' -e 'Waves 1 to 4' docs/designs/sc-iteration-plan.md .dev/brainstorms/20261209-iteration-planning-skill/design-spec.md
before: the by-wave list stated the old waves
after: both copies carry the corrected waves
family design-cycle-wave
defect form: a design by-wave entry that names a wave where the code raises no code
command: grep -n -F 'E-ITER-CYCLE' docs/designs/sc-iteration-plan.md .dev/brainstorms/20261209-iteration-planning-skill/design-spec.md
after: both entries say the code is raised by check buckets only
