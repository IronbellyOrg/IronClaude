1f8521ca18985b69f411eac90b87782ced056ad4
## family named-fallback-two-pass (from r1-1)
defect form: named_fallback does more than the single read of curation(agent)["tiers"] the task text names
command: grep -n -F -e "for every in" -e "curation(every)" src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
before:
  449:    for every in (False, True) if agent else (False,):
  451:        for name, tier in curation(every)["tiers"].items():
coupled sites: the named_fallback docstring (describes the two-pass lookup); the agent=... argument handling in named_fallback only
after:
  (no output: both probe hits are gone)
