argv: git diff origin/integration -- .dev/eval-workspaces/exp-finding-followups/pass-rule.json
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=13 of=13 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-064227/t8-passrule-20261227T075052Z-d45d86c1.log sha256=d45d86c194d7bda169770553fc2e9256e0c8d20c269f7ff97b620ca334e00d24 bytes=698 lines=13 redactions=0
@@ raw 1-13 sha256=d45d86c194d7bda169770553fc2e9256e0c8d20c269f7ff97b620ca334e00d24
diff --git a/.dev/eval-workspaces/exp-finding-followups/pass-rule.json b/.dev/eval-workspaces/exp-finding-followups/pass-rule.json
index 9d01c286ab..127002b7fb 100644
--- a/.dev/eval-workspaces/exp-finding-followups/pass-rule.json
+++ b/.dev/eval-workspaces/exp-finding-followups/pass-rule.json
@@ -9,7 +9,7 @@
   "stage_packages": 15,
   "packet_size": 10,
   "quote_min_chars": 20,
-  "models": {"answer": "claude-sonnet-5-6", "reader-1": "gpt-6.1-sol", "reader-2": "grok-4.7"},
+  "models": {"answer": "claude-sonnet-5-6", "reader-1": "gpt-6.1-sol", "reader-2": "qwen4-max"},
   "controls": {"fixed_or_refuted": 10, "before_landing": 5, "recorded": 5},
   "p1_min": 10,
   "p2_min_percent": 60,
