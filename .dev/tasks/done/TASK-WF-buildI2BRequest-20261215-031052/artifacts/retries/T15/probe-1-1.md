e5018468b514a6cb13e01b310be92db407a0cfb7
family run-folder-lookup
defect form: a command row that names where a run folder is created but not how a later verb finds it, or that no rule exists
command: grep -n -F -e 'run_root' -e 'run folder' src/superclaude/commands/iteration-plan.md
before:
36:| `--resume` | ... the run id is the name of the run folder, which a start creates under the `run_root` of its team file ...
coupled sites: the --resume row and the --status row of the Options table; the user guide section (Task 17) must carry the same sentence
after: (filled below after the fix)
after:
36: ... no rule is stated for finding, from the run id alone, a run started with a team file whose `run_root` differs ...
40: ... the run folder is found as for `--resume`
