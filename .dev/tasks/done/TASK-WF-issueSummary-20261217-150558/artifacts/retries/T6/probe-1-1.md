6201c0007dccbbd181412702f8b41839cfcf880c
family: changelog-session-subagent-wording
defect form: a flat statement that a session or subagent start sends no Ponytail rules, without the limits the evidence file gives (a manual /ponytail <level> in the project directory, and a compact after it).
command: grep -n -F -e "sends none" -e "no Ponytail rules" CHANGELOG.md
before-output:
9:- The shipped user settings now set `PONYTAIL_DEFAULT_MODE` to `off` instead of `lite`. `ponytail@ironclaude` stays enabled at i
coupled sites: the guide (docs/getting-started/installation.md:506-511) already states both limits and is the model for the wording; no other file states the rule.
after:
9:- The shipped user settings now set `PONYTAIL_DEFAULT_MODE` to `off` instead of `lite`. `ponytail@ironclaude` stays enabled at i
