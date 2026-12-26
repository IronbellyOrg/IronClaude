5d34f0d1ecc2196f2744de934b3e2de2677eb3aa
family: sync-dev
defect form: the development copy of the script under `.claude/` was not refreshed after the source edit (`make sync-dev` was not run), so it still holds the old default and the old reject text.
command: grep -n -F -e '"--grader-model", {"default": "sonnet"}' -e 'why missing or over 25 words for' -- .claude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py
before:
.claude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:811:            return None, f"why missing or over 25 words for {rec['cid']}"
.claude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:2013:        ("--grader-model", {"default": "sonnet"}),
coupled sites: none in the touched files; the source and the plugin copy have no hit. The `.claude/` copy is ignored by git, is never staged, and is written only by `make sync-dev`.
after: (no hit; grep exit 1) after `make sync-dev`; `make verify-sync` then ended with "All components in sync."
