10f223c573a6a2c6d3d9164bbcb7dca2c63af815
family=example-mismatch
defect form: an example path given for a stated property that the file does not show (the sentence says a command can list personas, the example file lists none).
command: sed -n '1,154p' docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md | grep -n 'for example\|such as\|e\.g\.'
before-output:
39: ... (for example `src/superclaude/commands/analyze.md`)  [analyze.md:7 is personas: []]
43: such as documentation servers, browser automation, and semantic search  [no file path]
65: Take `/sc:adversarial` ... [Activation names the skill, checked at adversarial.md:148]
75: (for example, "use before starting any implementation")  [description of confidence-check, checked by the reader on row R05.17]
134: (for example `~/.claude/HOW-WE-WORK.md`)  [path form, not a property claim]
coupled sites: ledger row R05.08 (.dev/tasks/to-do/TASK-WF-designSpec-20261222-222717/artifacts/guide-evidence.md:18).
after:
39: the guide line now names brainstorm.md (personas on its line 7: architect, analyzer, scribe); the other example claims of the block are unchanged.
