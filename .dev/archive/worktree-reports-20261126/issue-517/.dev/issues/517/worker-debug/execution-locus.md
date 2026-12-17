# Execution locus

PRINT-SITE: proxy audit log line `TIER tier3: glm-5.3 status=400 kind=request count=0; error=This model always engages in thinking and cannot be disabled; please use low, high, or max` (issue 517 body, supplied historical evidence)
RUN-SITE: src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:945 @ local ccsession proxy process (the 400 text itself is produced by the upstream gateway/GLM provider, not by this repo)
SAME-ENV: yes (the routing decision, which is the defect, runs entirely in the proxy; reproduced locally against the real proxy with a scripted stand-in gateway)
OBSERVE-VIA: same-shell
re-run permitted: yes (read-only local pytest of a throwaway file under the report dir)
