9dcae5881a3ad84ccfde70540395ecec9aae9eaf
family stale-stage-regex: a prompt-pattern regex listing four stages in the design docs
cmd: grep -n -F -e 'research|spec|plan|' -- docs/designs/issue-watcher.md docs/designs/issue-watcher-setup.md docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
before:
docs/designs/issue-watcher.md:700 (--stage (?:research|spec|plan|debug)$)
coupled sites: launch.py:36 PROMPT_PATTERN
after:
700:The prompt is built from t
