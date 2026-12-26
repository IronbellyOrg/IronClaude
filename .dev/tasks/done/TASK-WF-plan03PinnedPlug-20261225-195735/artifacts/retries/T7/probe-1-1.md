b497197735c723616128f5854fab256b590f66b6

## family: hook-optout-condition

defect form: the guide says the plugin's update check is off when one of three variables "is set", while the saved plugin review says it is off only when one is set to a true value.

command: grep -n -E -e "UA_NO_UPDATE_CHECK|NONESSENTIAL_TRAFFIC|a true value" -- docs/getting-started/installation.md

before:
461:`UA_NO_UPDATE_CHECK`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` or `CI` is set.

after:
461:`UA_NO_UPDATE_CHECK`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` or `CI` is set
462:to a true value. Its notice about a newer release is written for the unpinned

coupled sites:
- docs/getting-started/installation.md:461 is the only place that states the rule. CHANGELOG.md does not mention it (Task 8 has not run).
